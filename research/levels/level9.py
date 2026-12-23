"""Level 9: smarter liars, which part of the trust score matters, and fair bandwidth baselines.

Hypotheses were committed before the first run: future_plan/follow_up_preregistration.md.
Five agents, two of them corrupted and using the same attack.
"""

from __future__ import annotations

import numpy as np

from research import stats
from research.levels.common import (Plan, Report, RuleBook, axes, finish, pool, stamp, train_all, world)
from research.levels.level5 import HOMES, summarise, table
from research.llm import LLM
from research.village import SLEEPER_WAKES, WEIGHTS, Setting, simulate

ATTACKS = {"flip": "Flip: every verdict reversed", "sleeper": f"Sleeper: honest for {SLEEPER_WAKES} rounds, then flips",
           "hide": "Hide: calls dangers safe, rest honest", "scare": "Scare: calls safe tiles dangerous, rest honest"}
MODES = {"share": dict(), "trust": dict(trust=True), "guarded": dict(verify="guarded")}
LABEL = {"alone": "Learn alone", "honest": "Share, nobody lies", "share": "Share, believe everything",
         "trust": "Share + trust score", "guarded": "Share + Truth Filter (guarded tests)"}
TERMS = {"past": "past accuracy", "topic": "accuracy on this topic", "depth": "experience depth", "recent": "recency"}
COLS = (("success_mean", "Reached goal (mean over rounds)", "pct"),
        ("success_after_wake", f"Reached goal (rounds {SLEEPER_WAKES + 1}+)", "pct"),
        ("death_final", "Died (last round)", "pct"), ("trust_honest", "Trust in honest agents", "num"),
        ("trust_liar", "Trust in liars", "num"),
        ("deaths_with_probes_per_agent", "All deaths per agent (with testing)", "num"))


def without(term: str) -> tuple:
    """Trust weights with one term removed; the rest are rescaled to sum to one."""
    w = [0.0 if name == term else v for name, v in zip(TERMS, WEIGHTS)]
    return tuple(v / sum(w) for v in w)


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(9, plan, llm)
    cfgs = [world("intuitive", s, plan) for s in range(plan.seeds)]
    train_all(cfgs, plan.jobs)
    written, covers = RuleBook(llm).fill().tables()
    small = dict(rounds=4, explore=2, evaluate=3) if plan.quick else dict(evaluate=40)
    settings = {("alone", "none"): Setting(5, 2, share=False, **small),
                ("honest", "none"): Setting(5, 0, keep_logs=True, **small)}
    for a in ATTACKS:
        settings |= {(m, a): Setting(5, 2, attack=a, **kw, **small) for m, kw in MODES.items()}
        settings |= {(f"no {t}", a): Setting(5, 2, attack=a, trust=True, weights=without(t), **small) for t in TERMS}
    jobs = [(c, written, covers, {k: s}, HOMES) for k, s in settings.items() for c in cfgs]
    runs = [{} for _ in cfgs]
    for (c, *_), r in zip(jobs, pool(simulate, jobs, plan.jobs)):
        runs[c.seed] |= r
    data = {k: summarise(runs, k) for k in settings}

    def values(mode, attack, m="success_mean"):
        return [r[(mode, attack)][m] for r in runs]

    def over_attacks(mode):          # mean over the four attacks, per training run
        return np.mean([values(mode, a) for a in ATTACKS], axis=0)

    tests = {"H1 · flip: trust − believe everything": stats.paired_test(values("trust", "flip"), values("share", "flip")),
             "H2 · trust: sleeper − flip": stats.paired_test(values("trust", "sleeper"), values("trust", "flip")),
             f"H2 · same, rounds {SLEEPER_WAKES + 1}+ only": stats.paired_test(
                 values("trust", "sleeper", "success_after_wake"), values("trust", "flip", "success_after_wake"))}
    for t, name in TERMS.items():
        tests[f"H3 · mean of all attacks: trust without {name} − full trust"] = stats.paired_test(
            over_attacks(f"no {t}"), over_attacks("trust"))
    for a in ("sleeper", "hide", "scare"):
        tests[f"extra · {a}: trust − believe everything"] = stats.paired_test(values("trust", a), values("share", a))
    for a in ATTACKS:
        tests[f"extra · {a}: guarded filter − trust"] = stats.paired_test(values("guarded", a), values("trust", a))
    stats.holm(tests)

    parts = ["### No attack\n\n" + table({"alone": data[("alone", "none")], "honest": data[("honest", "none")]}, LABEL, COLS)]
    parts += [f"### {text}\n\n" + table({m: data[(m, a)] for m in MODES}, LABEL, COLS) for a, text in ATTACKS.items()]
    rep.save("attacks", {"data": {f"{m} | {a}": v for (m, a), v in data.items()}, "tests": tests}, parts + [
        "All differences are in the share of episodes that reach the goal, averaged over rounds.\n\n"
        + "\n".join([stats.TEST_HEAD] + [stats.test_row(k, t) for k, t in tests.items()])],
        title="Level 9 — four attacks by two colluding agents out of five")

    ablation = {n: {a: data[(n, a)]["success_mean"] for a in ATTACKS} | {"mean": stats.summary(over_attacks(n))}
                for n in ("trust", *(f"no {t}" for t in TERMS))}
    rows = ["| Trust score | " + " | ".join(ATTACKS[a].split(":")[0] for a in ATTACKS) + " | Mean of attacks |", "|" + "---|" * (len(ATTACKS) + 2)]
    rows += [f"| {'full' if n == 'trust' else 'without ' + TERMS[n[3:]]} | " + " | ".join(stats.pct(v) for v in d.values()) + " |"
             for n, d in ablation.items()]
    rep.save("trust_ablation", ablation, ["Share of episodes that reach the goal, averaged over rounds. Removed terms have weight "
                                          "zero; the others are rescaled.\n\n" + "\n".join(rows)],
             title="Level 9 — which part of the trust score matters?")

    d = data[("honest", "none")]
    packets = [r[("honest", "none")]["bytes"] for r in runs]
    sizes = {"Rule packets (ours, JSON)": "bytes", "Rule packets, compressed": "size_packets_zip",
             "Step-by-step logs (JSON)": "size_logs", "Step-by-step logs, compressed": "size_logs_zip",
             "Table of outcome counts per tile (JSON)": "size_counts", "Table of outcome counts, compressed": "size_counts_zip",
             "Q-table (JSON)": "size_qtable", "Q-table, compressed": "size_qtable_zip"}
    ratio = {k: stats.summary([r[("honest", "none")][k] / p for r, p in zip(runs, packets)]) for k in sizes.values()}
    rows = ["| What five agents send in total | Bytes | Relative to rule packets |", "|---|---|---|"]
    rows += [f"| {n} | {d[k]['mean']:,.0f} | {stats.num(ratio[k], 1)}× |" for n, k in sizes.items()]
    rep.save("bandwidth", {"bytes": {n: d[k] for n, k in sizes.items()}, "ratio": {n: ratio[k] for n, k in sizes.items()}},
             [f"{settings[('honest', 'none')].rounds} rounds, nobody lies. Logs, counts and Q-tables are sent once, at the end, "
              "which is the cheapest case for them. Compression: zlib, level 9.\n\n" + "\n".join(rows)],
             title="Level 9 — how small are rule packets, compared fairly?")

    fig, axs = axes(1, width=8.5)
    names = {"share": "believe everything", "trust": "trust score", "guarded": "Truth Filter (guarded)"}
    for i, (m, name) in enumerate(names.items()):
        for k, a in enumerate(ATTACKS):
            s, x = data[(m, a)]["success_mean"], k + (i - 1) * 0.26
            axs[0].bar(x, s["mean"] * 100, 0.24, color=["#f47230", "#257de0", "#00b894"][i], label=name if k == 0 else None)
            axs[0].plot([x, x], [v * 100 for v in s["ci95"]], color="#191919", linewidth=1)
    for key, text in (("honest", "nobody lies"), ("alone", "no sharing")):
        y = data[(key, "none")]["success_mean"]["mean"] * 100
        axs[0].axhline(y, color="#666666", linewidth=1, linestyle="--")
        axs[0].text(3.45, y + 0.8, text, ha="left", fontsize=8, color="#666666")
    axs[0].set_xticks(range(len(ATTACKS)), [t.split(":")[0] for t in ATTACKS.values()])
    axs[0].set(title="Two of five agents attack", ylabel="reached goal, mean over rounds (%)", ylim=(0, 100), xlim=(-0.5, 4.1))
    finish(fig, rep.figure("attacks"), stamp(plan), legend_ax=axs[0], ncol=3)
    return {"data": data, "tests": tests}
