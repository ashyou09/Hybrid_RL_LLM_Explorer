"""Which mistakes of the LLM hurt: matches it misses, or matches it claims by mistake?

    python -m research.levels.error_types [--quick]

Both kinds of simulated reader get the same expected number of rule-tile matches wrong.
Hypotheses M1 and M2: future_plan/follow_up_preregistration.md.
"""

from __future__ import annotations

import argparse
from dataclasses import replace

import numpy as np

from research import stats
from research.hybrid import HybridWeights, Reader, maker
from research.levels.common import Plan, Report, body, pool, train_all, world
from research.levels.level12 import LIVES, METRICS, MINDS, PRACTICE_LIVES, VILLAGE
from research.llm import LLM
from research.memory import fit
from research.npc import live, practice_cases, raw_keys

WRONG = (0.05, 0.10)
KINDS = {"missed": "only misses matches", "false": "only claims false matches"}
NAMES = {"hybrid all": "Hybrid, LLM reads everything", "llm+trust": "LLM only, newest trusted rule"}


def one_sided(reader: Reader, kind: str, wrong: float, seed: int) -> Reader:
    """The same reader, with ``wrong`` of all rule-tile pairs wrong in expectation, all of one kind."""
    conds = sorted(reader.covers)
    grid = np.stack([reader.covers[c] for c in conds])
    can_fail = grid if kind == "missed" else ~grid
    rng = np.random.default_rng([seed, int(wrong * 1000), 14, kind == "false"])
    flips = can_fail & (rng.random(grid.shape) < wrong * grid.size / can_fail.sum())
    return Reader(reader.conditions, dict(zip(conds, grid ^ flips)), reader.index, reader.fears)


def _run(job) -> dict:
    cfg, key, reader, kind, wrong, lives, practice, episodes, mind = job
    bad = one_sided(reader, kind, wrong, cfg.seed)
    agent, start = body(cfg), HybridWeights()
    w = fit(practice_cases(cfg, agent, key, practice, episodes, True, start, maker(bad)), start)[0]
    out = {"weight": w.meaning, "wrong": float(np.mean([(bad.covers[c] != reader.covers[c]).mean() for c in reader.covers]))}
    for name in NAMES:
        recall, use = MINDS[name]
        runs = [live(cfg, agent, key, w, replace(mind, recall=recall), k, make=maker(bad, **use)) for k in range(lives)]
        out[name] = {m: float(np.mean([r[m] for r in runs])) for m in METRICS}
    return out


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(12, plan, llm)
    cfgs = [world("surprise", s, plan) for s in range(plan.seeds)]
    train_all(cfgs, plan.jobs)
    key, reader = raw_keys(), Reader.ask(llm, cfgs[0])
    mind = replace(VILLAGE, episodes=40, exam=2) if plan.quick else VILLAGE
    size = (1, 1, 40) if plan.quick else (LIVES, PRACTICE_LIVES, 200)
    conds = [(k, w) for w in WRONG for k in KINDS]
    flat = pool(_run, [(c, key, reader, k, w, *size, mind) for k, w in conds for c in cfgs], plan.jobs)
    runs = {c: flat[i * len(cfgs):(i + 1) * len(cfgs)] for i, c in enumerate(conds)}

    def cmp(name, wrong, a, b, metric="success"):
        return stats.paired_test(*([r[name][metric] for r in runs[(k, wrong)]] for k in (a, b)))
    tests = stats.holm({"M1 · 10% wrong, hybrid: missed − false": cmp("hybrid all", 0.10, "missed", "false"),
                        "M2 · 10% wrong, LLM only: false − missed": cmp("llm+trust", 0.10, "false", "missed")})
    extra = stats.holm({"5% wrong, hybrid: missed − false": cmp("hybrid all", 0.05, "missed", "false"),
                        "5% wrong, LLM only: false − missed": cmp("llm+trust", 0.05, "false", "missed"),
                        "10% wrong, deaths per life, hybrid: missed − false": cmp("hybrid all", 0.10, "missed", "false", "life_deaths")})
    data = {f"{k} | {w}": {n: {m: stats.summary([r[n][m] for r in rs]) for m in METRICS} for n in NAMES} |
            {x: stats.summary([r[x] for r in rs]) for x in ("weight", "wrong")} for (k, w), rs in runs.items()}
    rows = ["| Reader | Matches wrong | Learned weight | " + " | ".join(f"{v}: success" for v in NAMES.values()) + " | Hybrid: deaths per life |", "|" + "---|" * 6]
    rows += [f"| {KINDS[k]} | {stats.pct(d['wrong'])} | {stats.num(d['weight'], 1)} | " + " | ".join(stats.pct(d[n]["success"]) for n in NAMES) +
             f" | {stats.num(d['hybrid all']['life_deaths'], 1)} |" for (k, w) in conds for d in [data[f"{k} | {w}"]]]
    tt = lambda t: "\n".join([stats.TEST_HEAD] + [stats.test_row(k, v, *((1, "") if "deaths" in k else ())) for k, v in t.items()])   # noqa: E731
    rep.save("error_types", {"data": data, "registered": tests, "exploratory": extra},
             ["The ideal reader with simulated errors of one kind.\n\n" + "\n".join(rows), "### Registered\n\n" + tt(tests), "### Exploratory\n\n" + tt(extra)],
             title="Which mistakes of the LLM hurt?", command="python -m research.levels.error_types")
    return {"data": data, "tests": tests}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    run(Plan(quick=a.quick, jobs=a.jobs, provider="claude-manual"))
