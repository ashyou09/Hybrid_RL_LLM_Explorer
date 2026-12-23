"""Level 5: does sharing rules beat learning alone, and does trust stop a corrupted agent?

Three agents live in regions with different dangers (heat / sharp / chemical) and are
tested in a world that mixes all of them, with tiles nobody has seen.
"""

from __future__ import annotations

from research import stats
from research.levels.common import (Plan, Report, RuleBook, axes, finish, line, pool, stamp, train_all, world)
from research.llm import LLM
from research.village import Setting, simulate

HOMES = ["heat", "sharp", "chemical"]
MODES = {"alone": dict(share=False), "share": dict(), "share+trust": dict(trust=True),
         "share+filter": dict(verify=True), "share+filter+trust": dict(verify=True, trust=True)}
LABEL = {"alone": "Learn alone", "share": "Share, believe everything", "share+trust": "Share + trust score",
         "share+filter": "Share + Truth Filter", "share+filter+trust": "Share + Truth Filter + trust"}
COLS = (("success_final", "Reached goal (last round)", "pct"), ("death_final", "Died (last round)", "pct"),
        ("rounds_to_safe", "Rounds until ≤5% deaths", "num"),
        ("explore_deaths_per_agent", "Deaths while exploring, per agent", "num"),
        ("probe_deaths", "Deaths spent on testing (all agents)", "num"),
        ("redundant_per_agent", "Redundant deaths per agent", "num"))


def table(data: dict, labels: dict, cols=COLS) -> str:
    rows = ["| Condition | " + " | ".join(c[1] for c in cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for n, d in data.items():
        rows.append(f"| {labels[n]} | " + " | ".join(
            stats.pct(d[k]) if kind == "pct" else stats.num(d[k], 1) for k, _, kind in cols) + " |")
    return "\n".join(rows)


def summarise(runs: list[dict], name) -> dict:
    keys = [k for k in runs[0][name] if k != "death_curve"]
    d = {k: stats.summary([r[name][k] for r in runs]) for k in keys}
    d["death_curve"] = [stats.summary([r[name]["death_curve"][i] for r in runs])
                        for i in range(len(runs[0][name]["death_curve"]))]
    return d


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(5, plan, llm)
    cfgs = [world("intuitive", s, plan) for s in range(plan.seeds)]
    train_all(cfgs, plan.jobs)
    written, covers = RuleBook(llm).fill().tables()
    small = dict(rounds=2, explore=2, evaluate=3) if plan.quick else dict(evaluate=40)
    settings = {(m, liars): Setting(3, liars, **kw, **small) for liars in (0, 1) for m, kw in MODES.items()}
    runs = pool(simulate, [(c, written, covers, settings, HOMES) for c in cfgs], plan.jobs)
    data = {liars: {m: summarise(runs, (m, liars)) for m in MODES} for liars in (0, 1)}

    def cmp(a, b, liars, m="success_final"):
        return stats.paired_test([r[(a, liars)][m] for r in runs], [r[(b, liars)][m] for r in runs])

    tests = stats.holm({
        "all honest, success: share − alone": cmp("share", "alone", 0),
        "all honest, success: share + filter − alone": cmp("share+filter", "alone", 0),
        "all honest, rounds until safe: share − alone": cmp("share", "alone", 0, "rounds_to_safe"),
        "all honest, redundant deaths per agent: share − alone": cmp("share", "alone", 0, "redundant_per_agent"),
        "one liar, success: share − alone": cmp("share", "alone", 1),
        "one liar, success: trust − believe everything": cmp("share+trust", "share", 1),
        "one liar, success: filter − believe everything": cmp("share+filter", "share", 1),
        "one liar, success: filter − trust": cmp("share+filter", "share+trust", 1),
        "one liar, testing deaths: filter + trust − filter": cmp("share+filter+trust", "share+filter", 1, "probe_deaths")})
    sections = [f"### {'All agents honest' if not liars else 'One of three agents is corrupted (its rules are flipped)'}\n\n"
                + table(data[liars], LABEL) for liars in (0, 1)]
    trust_rows = ["| Condition (one liar) | Mean trust in honest agents | Mean trust in the liar |", "|---|---|---|"]
    trust_rows += [f"| {LABEL[m]} | {stats.num(data[1][m]['trust_honest'])} | {stats.num(data[1][m]['trust_liar'])} |"
                   for m in ("share+trust", "share+filter+trust")]
    rep.save("sharing", {"liars": data, "tests": tests}, sections + ["\n".join(trust_rows), "\n".join(
        [stats.TEST_HEAD] + [stats.test_row(k, t, *((1, "") if "deaths" in k or "rounds" in k else ())) for k, t in tests.items()])],
        title="Level 5 — three agents share rules")
    fig, axs = axes(2)
    for ax, liars, title in zip(axs, (0, 1), ("All honest", "One corrupted agent")):
        for i, m in enumerate(MODES):
            curve = data[liars][m]["death_curve"]
            line(ax, range(1, len(curve) + 1), curve, LABEL[m], i)
        ax.set(title=title, xlabel="round", ylim=(-1, 40))
    axs[0].set_ylabel("died in the mixed test world (%)")
    finish(fig, rep.figure("sharing"), stamp(plan), legend_ax=axs[0], ncol=3)
    return {"data": data, "tests": tests}
