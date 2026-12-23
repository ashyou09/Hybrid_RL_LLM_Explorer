"""Level 6: does rule sharing scale to a village with limited bandwidth?

N agents over four regions (heat, sharp, chemical, and a harmless water region). The board
accepts only a few packets per round; ShareScore decides which. 20% corrupted agents test
whether the Truth Filter still holds at scale.
"""

from __future__ import annotations

from research import stats
from research.levels.common import (Plan, Report, RuleBook, axes, finish, line, pool, stamp, train_all, world)
from research.levels.level5 import summarise, table
from research.llm import LLM
from research.village import Setting, simulate

HOMES = ["heat", "liquid", "sharp", "chemical"]
SIZES = [2, 5, 10, 20]
SLOTS = 2          # packets the board accepts per round, whatever the village size
MODES = {"alone": dict(share=False),
         "all": dict(),
         "random": dict(bandwidth=SLOTS, policy="random"),
         "sharescore": dict(bandwidth=SLOTS, policy="sharescore"),
         "liars": dict(bandwidth=SLOTS, policy="sharescore", liars=True),
         "liars+filter": dict(bandwidth=SLOTS, policy="sharescore", liars=True, verify=True, trust=True)}
LABEL = {"alone": "No sharing", "all": "Share everything", "random": f"{SLOTS} packets/round, random",
         "sharescore": f"{SLOTS} packets/round, ShareScore", "liars": "ShareScore, 20% liars",
         "liars+filter": "ShareScore, 20% liars, Truth Filter + trust"}
COLS = (("success_mean", "Reached goal (mean over rounds)", "pct"), ("death_final", "Died (last round)", "pct"),
        ("rounds_to_safe", "Rounds until ≤5% deaths", "num"),
        ("redundant_per_agent", "Redundant deaths per agent", "num"),
        ("deaths_with_probes_per_agent", "All deaths per agent (with testing)", "num"),
        ("bytes", "Bytes shared", "num"))


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(6, plan, llm)
    cfgs = [world("intuitive", s, plan) for s in range(plan.seeds)]
    train_all(cfgs, plan.jobs)
    written, covers = RuleBook(llm).fill().tables()
    sizes = [2, 5] if plan.quick else SIZES
    size = dict(rounds=2, explore=2, evaluate=3) if plan.quick else dict(rounds=10, explore=3, evaluate=6)
    settings = {}
    for n in sizes:
        for m, kw in MODES.items():
            liars = max(1, round(0.2 * n)) if kw.get("liars") else 0
            if n == 2 and liars:
                continue                                  # 20% of two agents is nobody
            settings[(m, n)] = Setting(n, **(kw | {"liars": liars}), **size)
    # one job per (training run, village size), biggest villages first, to keep all cores busy
    order = [(n, c) for n in reversed(sizes) for c in cfgs]
    flat = pool(simulate, [(c, written, covers, {k: s for k, s in settings.items() if k[1] == n}, HOMES)
                           for n, c in order], plan.jobs)
    runs = [{} for _ in cfgs]
    for (_, c), r in zip(order, flat):
        runs[c.seed] |= r
    data = {k: summarise(runs, k) for k in settings}

    def cmp(a, b, m):
        return stats.paired_test([r[a][m] for r in runs], [r[b][m] for r in runs])

    big = sizes[-1]
    tests = stats.holm({
        f"N={big}, redundant deaths per agent: share everything − no sharing": cmp(("all", big), ("alone", big), "redundant_per_agent"),
        f"redundant deaths per agent, share everything: N={big} − N={sizes[0]}": cmp(("all", big), ("all", sizes[0]), "redundant_per_agent"),
        f"N={big}, mean success: ShareScore − random slots": cmp(("sharescore", big), ("random", big), "success_mean"),
        f"N={big}, mean success: ShareScore − share everything": cmp(("sharescore", big), ("all", big), "success_mean"),
        f"N={big}, mean success: 20% liars − all honest": cmp(("liars", big), ("sharescore", big), "success_mean"),
        f"N={big}, mean success: filter + trust − no filter (20% liars)": cmp(("liars+filter", big), ("liars", big), "success_mean")})
    sections = [f"### {n} agents\n\n" + table({m: data[(m, n)] for m in MODES if (m, n) in data}, LABEL, COLS) for n in sizes]
    d = data[("all", big)]
    ratio = d["raw_log_bytes"]["mean"] / d["bytes"]["mean"]
    sections += ["\n".join([stats.TEST_HEAD] + [stats.test_row(k, t, *((1, "") if "deaths" in k else ()))
                                                for k, t in tests.items()]),
                 f"Rule packets vs. raw logs (N={big}, share everything): {d['bytes']['mean']:,.0f} bytes of packets instead "
                 f"of about {d['raw_log_bytes']['mean']:,.0f} bytes of step-by-step logs ({ratio:,.0f}× smaller)."]
    rep.save("village", {"data": {f"{m} N={n}": v for (m, n), v in data.items()}, "tests": tests}, sections,
             title="Level 6 — a village with limited bandwidth")
    fig, axs = axes(2, sharey=False)
    for i, m in enumerate(MODES):
        ns = [n for n in sizes if (m, n) in data]
        line(axs[0], [sizes.index(n) for n in ns], [data[(m, n)]["redundant_per_agent"] for n in ns], LABEL[m], i, percent=False)
        curve = data[(m, big)]["death_curve"]
        line(axs[1], range(1, len(curve) + 1), curve, LABEL[m], i)
    axs[0].set_xticks(range(len(sizes)), sizes)
    axs[0].set(title="Deaths from a danger the village already knew", xlabel="agents in the village",
               ylabel="redundant deaths per agent")
    axs[0].set_ylim(bottom=0)
    axs[1].set(title=f"Safety over time ({big} agents)", xlabel="round", ylabel="died in the test world (%)")
    axs[1].set_ylim(bottom=-1)
    finish(fig, rep.figure("village"), stamp(plan), legend_ax=axs[0], ncol=3)
    return {"data": data, "tests": tests}
