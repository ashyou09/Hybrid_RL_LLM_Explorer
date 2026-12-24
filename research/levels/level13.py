"""Level 13: does it hold up? New training runs, a larger room, and the baselines that were missing.

Predictions were committed before this level was run for the first time:
future_plan/follow_up_preregistration.md.
"""

from __future__ import annotations

from dataclasses import replace

import numpy as np

from research import stats
from research.hybrid import HybridWeights, Reader, maker
from research.levels.common import Plan, Report, axes, body, finish, pool, train_all, world
from research.llm import LLM
from research.memory import Store, fit
from research.npc import Mind, live, practice_cases, raw_keys

LIVES, PRACTICE_LIVES = 5, 8
FIRST_SEED, RUNS = 10, 20                 # runs 0-9 produced the results of Levels 11 and 12 and are not reused
WORLDS = {"A": ("the 7×7 room of all other levels", {}),
          "B": ("a larger 8×8 room with 4 dangers and 4 harmless tiles", dict(grid_size=8, hazard_count=4, decoy_count=4))}
METRICS = ("success", "before", "after", "exam_deaths", "life_deaths")
ALL = dict(reads="all")
# group -> (situation, {name: (changes to the situation, use of the LLM or None, label)})
GROUPS = {
    "forget": (Mind(slots=16, exam_tiles="fresh"), {
        "oldest": (dict(forget="oldest"), None, "Forget the oldest"),
        "random": (dict(forget="random"), None, "Forget at random"),
        "unused": (dict(forget="unused"), None, "Forget the least recently used (LRU)"),
        "safe": (dict(forget="safe"), None, "Hand-made rule: forget safe events first"),
        "unsurprising": (dict(forget="unsurprising"), None, "Forget the least surprising"),
        "unattended": (dict(forget="unattended"), None, "Forget the least attended"),
        "unlimited": (dict(slots=None), None, "Forget nothing (unlimited memory)")}),
    "recall": (Mind(merge=True, exam_tiles="fresh"), {
        "nearest": (dict(recall="nearest"), None, "Nearest experience"),
        "knn": (dict(recall="knn"), None, "Majority of the 5 nearest experiences"),
        "attention": ({}, None, "Learned attention")}),
    "village": (Mind(npcs=5, liars=2, exam=20, share="random", merge=True, exam_tiles="fresh"), {
        "memory": ({}, None, "Memory only (attention + trust)"),
        "nearest+trust": (dict(recall="nearest+trust"), None, "Memory only (nearest trusted experience)"),
        "llm+trust": (dict(recall="rules+trust"), ALL, "LLM only (newest trusted rule, else common sense)"),
        "llm strikes": (dict(recall="rules, strikes"), ALL, "LLM only, a rule is dropped after two failures"),
        "switch": (dict(recall="rules, nearest"), ALL, "Rules first, else nearest experience"),
        "hybrid": ({}, dict(), "Attention hybrid, LLM reads the 2 most attended per round"),
        "hybrid all": ({}, ALL, "Attention hybrid, LLM reads everything"),
        "oracle": (dict(recall="oracle"), None, "Perfect knowledge")})}
TITLE = {"forget": "What to forget (one NPC, 16 slots)", "recall": "How to recall (one NPC, unlimited memory)",
         "village": "The hybrid (5 NPCs, 2 of them liars)"}


def _learn(job) -> dict:
    """Weights for copied memories, merged memories, and merged memories with rules."""
    cfg, key, reader, lives, episodes = job
    agent, start = body(cfg), HybridWeights()
    return {"copies": fit(practice_cases(cfg, agent, key, lives, episodes))[0],
            "merged": fit(practice_cases(cfg, agent, key, lives, episodes, True))[0],
            "hybrid": fit(practice_cases(cfg, agent, key, lives, episodes, True, start, maker(reader)), start)[0]}


def _lives(job) -> dict:
    cfg, key, weights, reader, mind, use, n = job
    agent = body(cfg)
    make = Store if use is None else maker(reader, **use)
    w = weights["hybrid" if use is not None else "merged" if mind.merge else "copies"]
    runs = [live(cfg, agent, key, w, mind, k, make=make) for k in range(n)]
    return {m: float(np.mean([r[m] for r in runs])) for m in METRICS}


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    runs = plan.seeds if plan.quick else RUNS
    plan = replace(plan, seeds=runs)
    rep = Report(13, plan, llm)
    cfgs = {w: [world("surprise", FIRST_SEED + s, plan, **changes) for s in range(runs)] for w, (_, changes) in WORLDS.items()}
    train_all([c for cs in cfgs.values() for c in cs], plan.jobs)
    key, reader = raw_keys(), Reader.ask(llm, cfgs["A"][0])
    short = dict(episodes=40, exam=2) if plan.quick else {}
    flat_cfgs = [c for cs in cfgs.values() for c in cs]
    learned = pool(_learn, [(c, key, reader, 1 if plan.quick else PRACTICE_LIVES, short.get("episodes", 200)) for c in flat_cfgs], plan.jobs)
    weights = {w: learned[i * runs:(i + 1) * runs] for i, w in enumerate(WORLDS)}
    names = [(w, g, m) for w in WORLDS for g, (_, minds) in GROUPS.items() for m in minds]
    jobs = []
    for w, g, m in names:
        base, minds = GROUPS[g]
        jobs += [(c, key, ws, reader, replace(base, **(minds[m][0] | short)), minds[m][1], 1 if plan.quick else LIVES)
                 for c, ws in zip(cfgs[w], weights[w])]
    flat = pool(_lives, jobs, plan.jobs)
    got = {k: flat[i * runs:(i + 1) * runs] for i, k in enumerate(names)}
    data = {k: {m: stats.summary([r[m] for r in rs]) for m in METRICS} for k, rs in got.items()}

    def cmp(w, g, a, b, metric="success"):
        return stats.paired_test(*([r[metric] for r in got[(w, g, m)]] for m in (a, b)))

    tests, margins, extra = {}, {}, {}
    for w in WORLDS:
        tests |= {
            f"R1 · world {w}, deaths per life: forget least attended − forget oldest": cmp(w, "forget", "unattended", "oldest", "life_deaths"),
            f"R2 · world {w}, deaths per life: forget least attended − least recently used": cmp(w, "forget", "unattended", "unused", "life_deaths"),
            f"R4 · world {w}: nearest experience − learned attention": cmp(w, "recall", "nearest", "attention"),
            f"R5 · world {w}: hybrid − memory only": cmp(w, "village", "hybrid all", "memory"),
            f"R6 · world {w}: hybrid − LLM only, two strikes": cmp(w, "village", "hybrid all", "llm strikes"),
            f"R7 · world {w}: hybrid − rules first, else nearest": cmp(w, "village", "hybrid all", "switch")}
        margins[f"R3 · world {w}, deaths per life: forget least attended − safe events first (holds if the interval stays below +2)"] = \
            cmp(w, "forget", "unattended", "safe", "life_deaths")
        extra |= {
            f"world {w}, 16 slots, success: forget least attended − forget oldest": cmp(w, "forget", "unattended", "oldest"),
            f"world {w}, 16 slots, success: forget least attended − safe events first": cmp(w, "forget", "unattended", "safe"),
            f"world {w}, 16 slots, success: forget least attended − least surprising": cmp(w, "forget", "unattended", "unsurprising"),
            f"world {w}, deaths per life: forget least attended − least surprising": cmp(w, "forget", "unattended", "unsurprising", "life_deaths"),
            f"world {w}, deaths per life: 16 slots, least attended − unlimited": cmp(w, "forget", "unattended", "unlimited", "life_deaths"),
            f"world {w}: nearest experience − majority of 5": cmp(w, "recall", "nearest", "knn"),
            f"world {w}: hybrid − LLM only, trusted": cmp(w, "village", "hybrid all", "llm+trust"),
            f"world {w}: hybrid, 2 reads per round − memory only": cmp(w, "village", "hybrid", "memory"),
            f"world {w}, deaths per life: hybrid − memory only": cmp(w, "village", "hybrid all", "memory", "life_deaths"),
            f"world {w}, deaths per life: hybrid, 2 reads per round − memory only": cmp(w, "village", "hybrid", "memory", "life_deaths")}
    for family in (tests, margins, extra):
        stats.holm(family)
    tests, margins = dict(sorted(tests.items())), dict(sorted(margins.items()))

    def table(w, g):
        head = ["| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |", "|---|---|---|---|---|---|"]
        return "\n".join(head + [f"| {label} | " + " | ".join(stats.pct(data[(w, g, m)][k]) for k in METRICS[:4]) +
                                 f" | {stats.num(data[(w, g, m)]['life_deaths'], 1)} |" for m, (_, _, label) in GROUPS[g][1].items()])
    tt = lambda t: "\n".join([stats.TEST_HEAD] + [stats.test_row(k, v, *((1, "") if "deaths" in k else ())) for k, v in t.items()])   # noqa: E731
    rep.save("robustness", {"data": {" | ".join(k): v for k, v in data.items()}, "registered": tests | margins, "exploratory": extra,
                            "reading": reader.quality(), "llm_weight": {w: stats.summary([x["hybrid"].meaning for x in ws]) for w, ws in weights.items()}},
             [f"Training runs {FIRST_SEED}–{FIRST_SEED + runs - 1}, never used before. Only the village table uses the LLM."] +
             [f"### World {w} ({WORLDS[w][0]}): {TITLE[g][0].lower() + TITLE[g][1:]}\n\n" + table(w, g) for w in WORLDS for g in GROUPS] +
             ["### Registered predictions\n\n" + tt(tests | margins), "### Exploratory comparisons\n\n" + tt(extra)],
             title="Level 13 — does it hold up?")

    fig, axs = axes(3, width=4.3, height=3.9, sharey=False)
    shown = (("forget", "life_deaths", 1, "Deaths per life, 16 slots", ("oldest", "random", "unused", "safe", "unsurprising", "unattended")),
             ("recall", "success", 100, "Exam success (%), recall", ("knn", "attention", "nearest")),
             ("village", "success", 100, "Exam success (%), village", ("memory", "llm+trust", "llm strikes", "switch", "hybrid all", "oracle")))
    for ax, (g, metric, scale, title, minds) in zip(axs, shown):
        for i, w in enumerate(WORLDS):
            for y, m in enumerate(reversed(minds)):
                s = data[(w, g, m)][metric]
                y = y + 0.17 - 0.34 * i
                ax.plot([v * scale for v in s["ci95"]], [y, y], color=("#257de0", "#f2a600")[i], linewidth=2)
                ax.plot(s["mean"] * scale, y, "os"[i], color=("#257de0", "#f2a600")[i], markersize=7, label=f"World {w}" if not y > 0.2 else None)
        short_name = {"unused": "least recently\nused", "safe": "safe events\nfirst", "unsurprising": "least\nsurprising", "unattended": "least\nattended",
                      "knn": "majority\nof 5", "llm+trust": "LLM only", "llm strikes": "LLM only,\ntwo strikes", "switch": "rules first",
                      "memory": "memory only", "hybrid all": "hybrid", "oracle": "perfect"}
        ax.set_yticks(range(len(minds)), [short_name.get(m, m) for m in reversed(minds)], fontsize=8)
        ax.set(title=title)
    axs[0].legend(frameon=False, fontsize=8)
    finish(fig, rep.figure("robustness"), "Dots: mean of 20 new training runs, bars: 95% interval. Only the right chart uses the LLM"
           + (" (Claude, answers written by hand)" if plan.provider == "claude-manual" else f" ({llm.label})"))
    return {"data": data, "tests": tests}
