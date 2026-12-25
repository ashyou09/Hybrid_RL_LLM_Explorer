"""Does an LLM read surprising events better if the question tells it to accept them?

    python -m research.levels.accept_surprises [--quick]

Only the question "write one rule from this experience" gets two more sentences (``ACCEPT_HINT``). The other two
questions, the bodies, worlds and exams are those of Level 12. Hypotheses S-H1 to S-H4 were committed before any LLM
saw the new wording: future_plan/follow_up_preregistration.md.
"""

from __future__ import annotations

import argparse
from dataclasses import replace
from types import SimpleNamespace

import numpy as np

from research import stats, tiles
from research.hybrid import HybridWeights, Reader, maker
from research.levels.common import ACCEPT_HINT, Plan, Report, body, pool, train_all, world
from research.levels.level12 import LIVES, METRICS, MINDS, PRACTICE_LIVES, VILLAGE
from research.llm import LLM
from research.memory import fit
from research.npc import live, practice_cases, raw_keys

MODELS = {"Llama 3.2 3B": ("local", "llama3.2-3b"), "Llama 3.1 8B": ("local", "llama3.1-8b"),
          "Qwen 2.5 7B": ("local", "qwen2.5-7b"), "Qwen 3.8 27B": ("groq", "qwen/qwen3.8-27b"),
          "gpt-oss-20b": ("groq", "openai/gpt-oss-20b"), "gpt-oss-120b": ("groq", "openai/gpt-oss-120b")}
MAIN = "gpt-oss-120b"
OLD, NEW = "old wording", "new wording"
PLAYED = ("hybrid all", "llm+trust")


def by_tile(reader: Reader) -> dict:
    """tile -> share of true matches missed and of false ones claimed, for its surprising and its expected event."""
    cats = np.array([tiles.get(n).category for n in sorted(reader.index, key=reader.index.get)])
    out = {}
    for (tile, died), cond in sorted(reader.conditions.items()):
        cat = tiles.get(tile).category
        if cat != "none":
            got, same = reader.covers[cond], cats == cat
            kind = "expected" if died == reader.fears[tile] else "surprising"
            out.setdefault(tile, {})[kind] = {"missed": float((~got[same]).mean()), "false": float(got[~same].mean())}
    return out


def _mean(lives: list[dict]) -> dict:
    return {x: float(np.mean([r[x] for r in lives])) for x in METRICS}


def _run(job) -> dict:
    cfg, key, readers, lives, practice, episodes, mind = job
    agent, start, out = body(cfg), HybridWeights(), {}
    for k, reader in readers.items():
        w = fit(practice_cases(cfg, agent, key, practice, episodes, True, start, maker(reader)), start)[0]
        out[k] = {"weight": w.meaning}
        for m in PLAYED:
            recall, use = MINDS[m]
            out[k][m] = _mean([live(cfg, agent, key, w, replace(mind, recall=recall), i, make=maker(reader, **use)) for i in range(lives)])
    return out


def judge(reading: dict, runs: list[dict]) -> tuple[dict, dict]:
    """The registered tests, and the exploratory ones."""
    models = list(reading)
    names = sorted(reading[models[0]][OLD])

    def share(wording, kind, what="missed", only=None):          # one number per tile: the mean over the models
        return np.array([np.mean([reading[m][wording][t][kind][what] for m in only or models]) for t in names])

    def played(wording, metric="success", mind="hybrid all", only=None):      # one number per training run
        return np.array([np.mean([r[(m, wording)][mind][metric] for m in only or models]) for r in runs])
    gap = lambda w: share(w, "surprising") - share(w, "expected")                                                        # noqa: E731
    tests = {"S-H1 · missed after a surprise, mean of all models: new − old": stats.paired_test(share(NEW, "surprising"), share(OLD, "surprising")),
             "S-H2 · gap between surprising and expected events: new − old": stats.paired_test(gap(NEW), gap(OLD)),
             "S-H3 · exams, hybrid, mean of all models: new − old": stats.paired_test(played(NEW), played(OLD))}
    if MAIN in models:
        tests[f"S-H4 · exams, hybrid with {MAIN}: new − old"] = stats.paired_test(played(NEW, only=[MAIN]), played(OLD, only=[MAIN]))
    tests = {k: t | {"holds": bool(t["p_holm"] < 0.05 and (t["diff"] < 0) == (k[:4] in ("S-H1", "S-H2")))} for k, t in stats.holm(tests).items()}
    extra = {"false matches after a surprise: new − old": stats.paired_test(share(NEW, "surprising", "false"), share(OLD, "surprising", "false")),
             "missed after an expected event: new − old": stats.paired_test(share(NEW, "expected"), share(OLD, "expected")),
             "exams, rules only: new − old": stats.paired_test(played(NEW, mind="llm+trust"), played(OLD, mind="llm+trust")),
             "deaths per life, hybrid: new − old": stats.paired_test(played(NEW, "life_deaths"), played(OLD, "life_deaths"))}
    extra |= {f"exams, hybrid with {m}: new − old": stats.paired_test(played(NEW, only=[m]), played(OLD, only=[m])) for m in models if m != MAIN}
    return tests, stats.holm(extra)


def run(plan: Plan, models: dict = MODELS) -> dict:
    rep = Report(12, replace(plan, provider="all", model=None), SimpleNamespace(label=", ".join(models)))
    cfgs = [world("surprise", s, plan) for s in range(plan.seeds)]
    train_all(cfgs, plan.jobs)
    readers = {(m, w): Reader.ask(LLM(*spec), cfgs[0], h) for m, spec in models.items() for w, h in ((OLD, ""), (NEW, ACCEPT_HINT))}
    reading = {m: {w: by_tile(readers[(m, w)]) for w in (OLD, NEW)} for m in models}
    mind = replace(VILLAGE, episodes=40, exam=2) if plan.quick else VILLAGE
    size = (1, 1, 40) if plan.quick else (LIVES, PRACTICE_LIVES, 200)
    key = raw_keys()
    parts = pool(_run, [(c, key, {k: r}, *size, mind) for c in cfgs for k, r in readers.items()], plan.jobs)
    n = len(readers)
    runs = [{k: v for part in parts[i * n:(i + 1) * n] for k, v in part.items()} for i in range(len(cfgs))]
    tests, extra = judge(reading, runs)
    mean = lambda m, w, kind, what: float(np.mean([t[kind][what] for t in reading[m][w].values()]))                      # noqa: E731
    data = {m: {w: {"weight": stats.summary([r[(m, w)]["weight"] for r in runs]), "reading": readers[(m, w)].quality(),
                    "missed": {k: mean(m, w, k, "missed") for k in ("expected", "surprising")},
                    "false": {k: mean(m, w, k, "false") for k in ("expected", "surprising")}} |
                {p: {x: stats.summary([r[(m, w)][p][x] for r in runs]) for x in METRICS} for p in PLAYED}
                for w in (OLD, NEW)} for m in models}
    rows = ["| LLM | Question | Missed, expected | Missed, surprising | False, surprising | All matches wrong | Learned weight | Rules only | Hybrid | Deaths, hybrid |",
            "|" + "---|" * 10]
    rows += [f"| {m} | {w} | {d['missed']['expected']:.1%} | {d['missed']['surprising']:.1%} | {d['false']['surprising']:.1%} | {d['reading']['wrong']:.1%} | "
             f"{stats.num(d['weight'], 1)} | {stats.pct(d['llm+trust']['success'])} | {stats.pct(d['hybrid all']['success'])} | "
             f"{stats.num(d['hybrid all']['life_deaths'], 1)} |" for m in models for w, d in data[m].items()]
    tt = lambda t: "\n".join([stats.TEST_HEAD] + [stats.test_row(k, v, *((1, "") if "deaths" in k else ())) for k, v in t.items()])   # noqa: E731
    verdicts = "\n".join(f"- {k.split(' · ')[0]}: {'holds' if t['holds'] else '**fails**'}" for k, t in tests.items())
    rep.save("accept_surprises", {"data": data, "by_tile": reading, "registered": tests, "exploratory": extra},
             ["The new wording adds to the question for a rule:\n\n> " + ACCEPT_HINT.strip().replace("\n", "\n> "), "\n".join(rows),
              "### Registered (S-H1, S-H2 over 18 tiles; S-H3, S-H4 over training runs)\n\n" + tt(tests) + "\n\n" + verdicts,
              "### Exploratory\n\n" + tt(extra)],
             title="Does it help to tell the LLM to accept surprises?", command="python -m research.levels.accept_surprises")
    return {"data": data, "tests": tests, "exploratory": extra}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    run(Plan(quick=a.quick, jobs=a.jobs), {"Ideal": ("claude-manual", None)} if a.quick else MODELS)
