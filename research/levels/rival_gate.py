"""The rival of Level 14 again, now with its own rule for what may enter a full memory.

    python -m research.levels.rival_gate [--quick]

In Level 14 our rebuilt TokenWorth did worse than random forgetting. The reason: we had left out its admission gate, so
repeats of harmless tiles flooded the memory. This run adds the gate. Prediction P1: future_plan/follow_up_preregistration.md.
"""

from __future__ import annotations

import argparse
from dataclasses import replace
from types import SimpleNamespace

from research import stats
from research.levels.common import Plan, Report, pool, train_all, world
from research.levels.level13 import FIRST_SEED, LIVES, METRICS, PRACTICE_LIVES, RUNS, WORLDS
from research.levels.level14 import SLOTS, _forget, _learn
from research.npc import raw_keys

RULES = {"unattended": (dict(forget="unattended"), "Forget the least attended"),
         "worth": (dict(forget="worth"), "TokenWorth without its gate (as in Level 14)"),
         "gate": (dict(forget="worth", gate=True), "TokenWorth with its gate")}


def run(plan: Plan) -> dict:
    rep = Report(14, replace(plan, seeds=plan.seeds if plan.quick else RUNS), SimpleNamespace(label="none"))
    n = plan.seeds if plan.quick else RUNS
    lives, practice, episodes = (1, 1, 40) if plan.quick else (LIVES, PRACTICE_LIVES, 200)
    short = dict(episodes=40, exam=2) if plan.quick else {}
    rooms = {w: [world("surprise", FIRST_SEED + s, plan, **changes) for s in range(n)] for w, (_, changes) in WORLDS.items()}
    cfgs = [c for cs in rooms.values() for c in cs]
    train_all(cfgs, plan.jobs)
    key = raw_keys()
    weights = pool(_learn, [(c, key, practice, episodes) for c in cfgs], plan.jobs)
    flat = pool(_forget, [(c, key, w, replace(SLOTS, **RULES[m][0], **short), lives) for m in RULES for c, w in zip(cfgs, weights)], plan.jobs)
    got = {(w, m): flat[(i * len(WORLDS) + j) * n:(i * len(WORLDS) + j + 1) * n] for i, m in enumerate(RULES) for j, w in enumerate(WORLDS)}
    cmp = lambda w, a, b, k: stats.paired_test(*([r[k] for r in got[(w, m)]] for m in (a, b)))                           # noqa: E731
    tests = stats.holm({f"P1 · world {w}, deaths per life: forget least attended − TokenWorth with its gate": cmp(w, "unattended", "gate", "life_deaths") for w in WORLDS})
    extra = stats.holm({f"world {w}, success: forget least attended − TokenWorth with its gate": cmp(w, "unattended", "gate", "success") for w in WORLDS} |
                       {f"world {w}, deaths per life: TokenWorth with − without its gate": cmp(w, "gate", "worth", "life_deaths") for w in WORLDS})
    data = {f"{w} | {m}": {x: stats.summary([r[x] for r in got[(w, m)]]) for x in METRICS if x in got[(w, m)][0]} for w, m in got}
    rows = ["| What is forgotten | Room | Deaths per life | Exam success | After the change |", "|" + "---|" * 5]
    rows += [f"| {RULES[m][1]} | {w} | {stats.num(d['life_deaths'], 1)} | {stats.pct(d['success'])} | {stats.pct(d['after'])} |"
             for w in WORLDS for m in RULES for d in [data[f"{w} | {m}"]]]
    tt = lambda t: "\n".join([stats.TEST_HEAD] + [stats.test_row(k, v, *((1, "") if "deaths" in k else ())) for k, v in t.items()])   # noqa: E731
    rep.save("rival_gate", {"data": data, "registered": tests, "exploratory": extra},
             ["\n".join(rows), "### Registered\n\n" + tt(tests), "### Exploratory\n\n" + tt(extra)],
             uses_llm=False, title="TokenWorth's forgetting rule, with and without its gate", command="python -m research.levels.rival_gate")
    return {"data": data, "tests": tests}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    run(Plan(quick=a.quick, jobs=a.jobs))
