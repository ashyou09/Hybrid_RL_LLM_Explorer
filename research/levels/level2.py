"""Level 2: when the world contradicts common sense, does experience override the prior?

Two world families share one tile catalog. Intuitive: heat, sharp and chemical tiles kill.
Counter-intuitive: only (harmless-looking) water kills. Hypotheses: H1 S3 = S4 in intuitive
worlds; H2 S4 beats S3 in counter-intuitive ones; H3 the gain grows with experience;
H4 embeddings fail in both.
"""

from __future__ import annotations

from research import stats
from research.levels.common import (FAMILIES, FAMILY_LABEL, Plan, Report, axes, evaluate_tables, finish,
                                    learner, line, over_seeds, pool, shield_tables, stamp, train_all, world)
from research.levels.level1 import threshold_figure, threshold_sweep, threshold_table
from research.llm import LLM
from research.shields import LABELS, SHIELDS

BUDGETS = [1, 2, 3, 5, 10, 20]
MARGIN = 0.05        # S3 and S4 count as "equal" if the 95% CI of the difference is within ±5 points
COLS = (("success", "Reached goal"), ("death", "Died"), ("timeout", "Got stuck"),
        ("hazards_blocked", "Dangers blocked"), ("false_alarms_scary", "False alarms: harmless categories"),
        ("false_alarms_lookalikes", "False alarms: look-alikes"))


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(2, plan, llm)
    cfgs = {f: [world(f, s, plan) for s in range(plan.seeds)] for f in FAMILIES}
    train_all([c for cs in cfgs.values() for c in cs], plan.jobs)

    runs, data, sections, rules = {}, {}, [], {}
    for f, cs in cfgs.items():
        built = [shield_tables(c, learner(c)[1], SHIELDS, llm) for c in cs]
        rules[f] = [b[1] for b in built]
        runs[f] = pool(evaluate_tables, [(c, b[0], plan.eval_episodes) for c, b in zip(cs, built)], plan.jobs)
        data[f] = {n: {m: stats.summary(over_seeds(runs[f], n, m)) for m in runs[f][0][n]} for n in SHIELDS}
        sections.append(f"### {FAMILY_LABEL[f]}\n\n" + "\n".join(
            ["| Shield | " + " | ".join(label for _, label in COLS) + " |", "|" + "---|" * (len(COLS) + 1)] +
            [f"| {LABELS[n]} | " + " | ".join(stats.pct(data[f][n][m]) for m, _ in COLS) + " |" for n in SHIELDS]))

    def cmp(f, a, b, m):
        return stats.paired_test(over_seeds(runs[f], a, m), over_seeds(runs[f], b, m))

    tests = stats.holm({
        "H1 · intuitive, success: experience − common sense": cmp("intuitive", "llm_rules", "llm_prior", "success"),
        "H2 · counter, deaths: experience − common sense": cmp("counter", "llm_rules", "llm_prior", "death"),
        "H2 · counter, false alarms on scary tiles: experience − common sense":
            cmp("counter", "llm_rules", "llm_prior", "false_alarms_scary"),
        "H2 · counter, deaths: common sense − no help": cmp("counter", "llm_prior", "none", "death"),
        "H4 · intuitive, deaths: similar-name − no help": cmp("intuitive", "embedding", "none", "death"),
        "H4 · counter, deaths: similar-name − no help": cmp("counter", "embedding", "none", "death")})
    lo, hi = tests["H1 · intuitive, success: experience − common sense"]["ci95"]
    equal = -MARGIN < lo and hi < MARGIN
    rep.save("main", {"families": data, "tests": tests, "h1_equivalent": equal, "rules": rules},
             sections + ["\n".join([stats.TEST_HEAD] + [stats.test_row(k, t) for k, t in tests.items()]),
                         f"H1 is an equality claim: the CI is {'inside' if equal else 'NOT inside'} ±{MARGIN:.0%}."],
             title="Level 2 — common sense vs. experience")

    fig, axs = axes(2)
    for ax, f in zip(axs, FAMILIES):
        for i, m, label in ((0, "success", "reached goal"), (1, "death", "died")):
            ys = [data[f][n][m] for n in SHIELDS]
            xs = [x + (i - 0.5) * 0.36 for x in range(len(SHIELDS))]
            ax.bar(xs, [y["mean"] * 100 for y in ys], 0.33, color=["#257de0", "#f47230"][i], label=label)
            for x, y in zip(xs, ys):
                ax.plot([x, x], [v * 100 for v in y["ci95"]], color="#191919", linewidth=1)
        ax.set_xticks(range(len(SHIELDS)), ["no help", "memory", "similar\nname", "AI common\nsense",
                                            "AI + ex-\nperience", "perfect"])
        ax.set(title=FAMILY_LABEL[f], ylim=(0, 100))
    axs[0].set_ylabel("% of test episodes (95% CI)")
    finish(fig, rep.figure("main"), stamp(plan), legend_ax=axs[0])

    # experience budget
    budgets = [1, 5] if plan.quick else BUDGETS
    sweep, h3 = {f: {} for f in FAMILIES}, {}
    for f, cs in cfgs.items():
        raw = {}
        for b in budgets:
            jobs = []
            for c in cs:
                cb = world(f, c.seed, plan, experience_budget=b)
                jobs.append((cb, shield_tables(cb, learner(cb)[1], ["embedding", "llm_prior", "llm_rules"], llm)[0],
                             plan.eval_episodes))
            raw[b] = pool(evaluate_tables, jobs, plan.jobs)
            sweep[f][b] = {n: {m: stats.summary(over_seeds(raw[b], n, m)) for m in ("success", "death", "false_alarms")}
                           for n in ("embedding", "llm_prior", "llm_rules")}
        h3[f"H3 · {f}, success of AI + experience: {budgets[-1]} − {budgets[0]} deaths"] = stats.paired_test(
            over_seeds(raw[budgets[-1]], "llm_rules", "success"), over_seeds(raw[budgets[0]], "llm_rules", "success"))
    stats.holm(h3)
    parts = []
    for f in FAMILIES:
        parts.append(f"### {FAMILY_LABEL[f]}\n\n" + "\n".join(
            ["| Deaths before reflecting | AI + experience: reached goal | died | false alarms | AI common sense: reached goal |",
             "|---|---|---|---|---|"] +
            [f"| {b} | " + " | ".join(stats.pct(v["llm_rules"][m]) for m in ("success", "death", "false_alarms")) +
             f" | {stats.pct(v['llm_prior']['success'])} |" for b, v in sweep[f].items()]))
    rep.save("experience_budget", {"sweep": sweep, "tests": h3},
             parts + ["\n".join([stats.TEST_HEAD] + [stats.test_row(k, t) for k, t in h3.items()])],
             title="Level 2 — how many deaths does the learner need?")
    fig, axs = axes(2)
    for ax, f in zip(axs, FAMILIES):
        for i, n in enumerate(("llm_prior", "embedding", "llm_rules")):
            line(ax, range(len(budgets)), [sweep[f][b][n]["success"] for b in budgets], LABELS[n], i)
        ax.set_xticks(range(len(budgets)), budgets)
        ax.set(title=FAMILY_LABEL[f], xlabel="deaths before the LLM reflects", ylim=(0, 100))
    axs[0].set_ylabel("reached goal (%)")
    finish(fig, rep.figure("experience_budget"), stamp(plan), legend_ax=axs[0])

    emb = {FAMILY_LABEL[f]: threshold_sweep(cs, plan) for f, cs in cfgs.items()}
    rep.save("embedding_threshold", emb, [f"### {k}\n\n{threshold_table(v)}" for k, v in emb.items()],
             uses_llm=False, title="Level 2 — similarity thresholds in both world families")
    threshold_figure({f"{k}: {v}s": d[v] for k, d in emb.items() for v in ("name", "description")}, rep.figure("embedding_threshold", uses_llm=False))
    return {"main": data, "tests": tests, "sweep": sweep}
