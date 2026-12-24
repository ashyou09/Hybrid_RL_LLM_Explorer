"""Is it worth learning how far to trust the LLM? Real models with their own learned weights, and with fixed ones.

    python -m research.levels.fixed_weight [--quick]

The fixed weights were learned with the ideal reader: a designer who tunes the NPC with a perfect LLM and then ships a
real one, or an LLM that gets worse after training. Hypotheses W1-W3: future_plan/follow_up_preregistration.md.
"""

from __future__ import annotations

import argparse
from dataclasses import replace
from types import SimpleNamespace

from research import stats
from research.hybrid import HybridWeights, Reader, maker
from research.levels.common import Plan, Report, body, pool, train_all, world
from research.levels.level12 import LIVES, METRICS, PRACTICE_LIVES, VILLAGE
from research.levels.level14 import _mean
from research.llm import LLM
from research.memory import fit
from research.npc import live, practice_cases, raw_keys

MODELS = {"llama3.1-8b": "Llama 3.1 8B", "qwen2.5-7b": "Qwen 2.5 7B", "llama3.2-3b": "Llama 3.2 3B"}


def _run(job) -> dict:
    cfg, key, ideal, readers, lives, practice, episodes, mind = job
    agent, start = body(cfg), HybridWeights()
    learn = lambda r: fit(practice_cases(cfg, agent, key, practice, episodes, True, start, maker(r)), start)[0]          # noqa: E731
    play = lambda w, r: _mean([live(cfg, agent, key, w, mind, k, make=maker(r, reads="all")) for k in range(lives)])     # noqa: E731
    fixed = learn(ideal)
    out = {"fixed weight": fixed.meaning}
    for m, r in readers.items():
        own = learn(r)
        out[m] = {"learned": play(own, r), "fixed": play(fixed, r), "weight": own.meaning}
    return out


def run(plan: Plan) -> dict:
    ideal_llm = LLM("claude-manual")
    rep = Report(14, replace(plan, provider="local", model=None), SimpleNamespace(label="local: " + ", ".join(MODELS)))
    cfgs = [world("surprise", s, plan) for s in range(plan.seeds)]
    train_all(cfgs, plan.jobs)
    key, ideal = raw_keys(), Reader.ask(ideal_llm, cfgs[0])
    readers = {m: Reader.ask(LLM("local", m), cfgs[0]) for m in MODELS}
    mind = replace(VILLAGE, episodes=40, exam=2) if plan.quick else VILLAGE
    size = (1, 1, 40) if plan.quick else (LIVES, PRACTICE_LIVES, 200)
    rs = pool(_run, [(c, key, ideal, readers, *size, mind) for c in cfgs], plan.jobs)
    cmp = lambda m, metric: stats.paired_test(*([r[m][k][metric] for r in rs] for k in ("learned", "fixed")))            # noqa: E731
    tests = stats.holm({f"W{i} · {MODELS[m]}: learned weight − fixed weight": cmp(m, "success") for i, m in enumerate(MODELS, 1)})
    extra = stats.holm({f"{MODELS[m]}, deaths per life: learned weight − fixed weight": cmp(m, "life_deaths") for m in MODELS})
    data = {m: {k: {x: stats.summary([r[m][k][x] for r in rs]) for x in METRICS if x in rs[0][m][k]} for k in ("learned", "fixed")} |
            {"weight": stats.summary([r[m]["weight"] for r in rs])} for m in MODELS}
    data["fixed weight"] = stats.summary([r["fixed weight"] for r in rs])
    rows = ["| LLM | Weight it learns | Success, learned weight | Success, fixed weight | Deaths, learned | Deaths, fixed |", "|" + "---|" * 6]
    rows += [f"| {MODELS[m]} | {stats.num(d['weight'], 1)} | {stats.pct(d['learned']['success'])} | {stats.pct(d['fixed']['success'])} | "
             f"{stats.num(d['learned']['life_deaths'], 1)} | {stats.num(d['fixed']['life_deaths'], 1)} |" for m in MODELS for d in [data[m]]]
    tt = lambda t: "\n".join([stats.TEST_HEAD] + [stats.test_row(k, v, *((1, "") if "deaths" in k else ())) for k, v in t.items()])   # noqa: E731
    rep.save("fixed_weight", {"data": data, "registered": tests, "exploratory": extra},
             [f"Real models. The fixed weight was learned with the ideal reader: {stats.num(data['fixed weight'], 1)}.\n\n" + "\n".join(rows),
              "### Registered\n\n" + tt(tests), "### Exploratory\n\n" + tt(extra)],
             title="Is it worth learning how far to trust the LLM?", command="python -m research.levels.fixed_weight")
    return {"data": data, "tests": tests}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    run(Plan(quick=a.quick, jobs=a.jobs, provider="claude-manual"))
