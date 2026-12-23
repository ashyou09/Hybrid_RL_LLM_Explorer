"""Level 8: can a rule be verified without paying a death for every claim?

Hypotheses were committed before the first run: future_plan/follow_up_preregistration.md.
Part A repeats Level 3's claims with three ways of testing them; part B puts the best one
into the village of Level 6.
"""

from __future__ import annotations

import numpy as np

from research import experience, stats
from research.env import TextGridEnv
from research.levels.common import (FAMILIES, FAMILY_LABEL, Plan, Report, RuleBook, axes, body, finish, learner, line,
                                    names_of, pool, stamp, train_all, world)
from research.levels.level5 import summarise, table
from research.levels.level6 import HOMES, SLOTS
from research.llm import LLM
from research.truth import outcome_test, pooled_test
from research.village import Setting, simulate

METHODS = {"separate": "Separate: every claim alone (Level 3)", "pooled": "Pooled: one episode, evidence for all claims",
           "guarded": "Guarded: pooled, and proven killers are avoided"}
REPEATS = 10        # independent probe layouts per training run
_BOARD = dict(bandwidth=SLOTS, policy="sharescore")
MODES = {"alone": dict(share=False), "liars": _BOARD | dict(liars=True),
         "separate": _BOARD | dict(liars=True, verify=True, trust=True),
         "pooled": _BOARD | dict(liars=True, verify="pooled", trust=True),
         "guarded": _BOARD | dict(liars=True, verify="guarded", trust=True)}
LABEL = {"alone": "No sharing", "liars": "ShareScore, 20% liars, no filter", "separate": "+ filter, separate tests",
         "pooled": "+ filter, pooled tests", "guarded": "+ filter, guarded tests"}
COLS = (("success_mean", "Reached goal (mean over rounds)", "pct"), ("death_final", "Died (last round)", "pct"),
        ("explore_deaths_per_agent", "Deaths while exploring, per agent", "num"),
        ("probe_deaths", "Deaths spent on testing (whole village)", "num"),
        ("deaths_with_probes_per_agent", "All deaths per agent (with testing)", "num"))


def _test_claims(job) -> dict:
    cfg, conditions, covers, repeats = job
    agent, env = body(cfg), TextGridEnv(cfg, split="train")
    deadly, _ = names_of(cfg)
    claims = {c: covers[c] for c in sorted(conditions) if covers[c]}
    truth = {c: float(np.mean([t in deadly for t in cov])) > 0.5 for c, cov in claims.items()}
    out = {m: {"right": [], "wrong": [], "undecided": [], "episodes": [], "deaths": []} for m in METHODS}
    for r in range(repeats):
        for m, acc in out.items():
            if m == "separate":
                ts = {c: outcome_test(env, agent, cov, cfg.seed * 100 + k + 1000 * r)
                      for k, (c, cov) in enumerate(claims.items())}
                verdict = {c: t.deadly for c, t in ts.items()}
                episodes, deaths = sum(t.episodes for t in ts.values()), sum(t.deaths for t in ts.values())
            else:
                verdict, episodes, deaths = pooled_test(env, agent, claims, cfg.seed * 100 + 50 + 1000 * r, guard=m == "guarded")
            n = len(claims)
            acc["right"].append(sum(verdict[c] == truth[c] for c in claims) / n)
            acc["undecided"].append(sum(v is None for v in verdict.values()) / n)
            acc["wrong"].append(sum(v is not None and v != truth[c] for c, v in verdict.items()) / n)
            acc["episodes"].append(episodes / n)
            acc["deaths"].append(deaths / n)
    return {m: {k: float(np.mean(v)) for k, v in acc.items()} for m, acc in out.items()} | {"claims": len(claims)}


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(8, plan, llm)
    families = (*FAMILIES, "surprise")
    cfgs = {f: [world(f, s, plan, experience_budget=10) for s in range(plan.seeds)] for f in families}
    train_all([c for cs in cfgs.values() for c in cs], plan.jobs)

    # A. price and accuracy of testing
    data, tests, parts = {}, {}, []
    for f, cs in cfgs.items():
        book, jobs = RuleBook(llm, cs[0].tile_set), []
        for c in cs:
            log = experience.build_log(learner(c)[1], c.experience_budget)
            jobs.append((c, {book.write(e["tile"], e["event"] == "died_on")["if"] for e in log if e["tile"]},
                         book.covers, 1 if plan.quick else REPEATS))
        runs = pool(_test_claims, jobs, plan.jobs)
        data[f] = {m: {k: stats.summary([r[m][k] for r in runs]) for k in runs[0][m]} for m in METHODS}
        data[f]["claims_per_run"] = stats.summary([r["claims"] for r in runs])
        half = [0.5 * r["separate"]["deaths"] for r in runs]
        tests[f"H1 · {f}: deaths per claim, guarded − half of separate"] = stats.paired_test(
            [r["guarded"]["deaths"] for r in runs], half)
        tests[f"H2 · {f}: wrong verdicts, guarded − separate"] = stats.paired_test(
            [r["guarded"]["wrong"] for r in runs], [r["separate"]["wrong"] for r in runs])
        rows = ["| Test | Right verdict | Wrong verdict | Undecided | Probe episodes per claim | Deaths per claim |",
                "|---|---|---|---|---|---|"]
        rows += [f"| {METHODS[m]} | " + " | ".join(stats.pct(data[f][m][k]) for k in ("right", "wrong", "undecided")) +
                 f" | {stats.num(data[f][m]['episodes'], 1)} | {stats.num(data[f][m]['deaths'], 1)} |" for m in METHODS]
        parts.append(f"### {FAMILY_LABEL[f]} ({data[f]['claims_per_run']['mean']:.1f} claims per run)\n\n" + "\n".join(rows))

    # B. the village
    vc = [world("intuitive", s, plan) for s in range(plan.seeds)]
    written, covers = RuleBook(llm).fill().tables()
    n = 5 if plan.quick else 20
    size = dict(rounds=2, explore=2, evaluate=3) if plan.quick else dict(rounds=10, explore=3, evaluate=6)
    settings = {m: Setting(n, **(kw | {"liars": max(1, round(0.2 * n)) if kw.get("liars") else 0}), **size)
                for m, kw in MODES.items()}
    jobs = [(c, written, covers, {m: s}, HOMES) for m, s in settings.items() for c in vc]
    flat = pool(simulate, jobs, plan.jobs)
    runs = [{} for _ in vc]
    for (c, *_), r in zip(jobs, flat):
        runs[c.seed] |= r
    village = {m: summarise(runs, m) for m in MODES}

    def cmp(a, b, m):
        return stats.paired_test([r[a][m] for r in runs], [r[b][m] for r in runs])

    tests["H3 · village: all deaths per agent, guarded − no sharing"] = cmp("guarded", "alone", "deaths_with_probes_per_agent")
    tests["extra · village: all deaths per agent, guarded − separate"] = cmp("guarded", "separate", "deaths_with_probes_per_agent")
    tests["extra · village: mean success, guarded − no filter"] = cmp("guarded", "liars", "success_mean")
    tests["extra · village: mean success, guarded − no sharing"] = cmp("guarded", "alone", "success_mean")
    stats.holm(tests)
    rows = [stats.TEST_HEAD] + [stats.test_row(k, t, *((1, "") if "deaths" in k else ())) for k, t in tests.items()]
    rep.save("cheaper_tests", {"claims": data, "village": village, "tests": tests}, parts + [
        f"### Village of {n} agents, 20% liars\n\n" + table(village, LABEL, COLS), "\n".join(rows)],
        title="Level 8 — testing rules at a lower price")

    fig, axs = axes(2, sharey=False)
    for i, m in enumerate(METHODS):
        xs = [k + (i - 1) * 0.26 for k in range(len(families))]
        s = [data[f][m]["deaths"] for f in families]
        axs[0].bar(xs, [v["mean"] for v in s], 0.24, color=["#257de0", "#f47230", "#00b894"][i], label=METHODS[m].split(":")[0])
        for x, v in zip(xs, s):
            axs[0].plot([x, x], v["ci95"], color="#191919", linewidth=1)
    axs[0].set_xticks(range(len(families)), [FAMILY_LABEL[f].split(" (")[0] for f in families])
    axs[0].set(title="Price of testing one claim", ylabel="deaths per claim")
    axs[0].set_ylim(0, 22)
    axs[0].legend(frameon=False, ncol=3, loc="upper left")
    for i, m in enumerate(MODES):
        line(axs[1], range(1, len(village[m]["death_curve"]) + 1), village[m]["death_curve"], LABEL[m], i)
    axs[1].set(title=f"Village of {n}", xlabel="round", ylabel="died in the test world (%)")
    axs[1].set_ylim(bottom=-1)
    axs[1].legend(frameon=False, fontsize=8)
    finish(fig, rep.figure("cheaper_tests"), stamp(plan))
    return {"data": data, "village": village, "tests": tests}
