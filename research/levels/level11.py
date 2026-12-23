"""Level 11: memory as attention. How should an NPC save, recall and share memories?

Hypotheses were committed before the final run: future_plan/follow_up_preregistration.md.
No LLM is involved.
"""

from __future__ import annotations

import numpy as np

from research import stats
from research.levels.common import (Plan, Report, axes, body, finish, line, pool, train_all, world)
from research.llm import LLM
from research.memory import Weights, fit
from research.npc import EXAM_EVERY, Mind, live, practice_cases, raw_keys

LIVES = 5
PRACTICE_LIVES = 8
_V = dict(npcs=5, liars=2, exam=20)
RECALL = {"none": Mind(recall="none"), "lookup": Mind(recall="lookup"), "equal": Mind(recall="equal"),
          "nearest": Mind(recall="nearest"), "attention": Mind(), "merged": Mind(merge=True),
          "no sim": Mind(without="sim"), "no time": Mind(without="time"), "no surprise": Mind(without="surprise"),
          "oracle": Mind(recall="oracle")}
SAVE = {f: Mind(slots=16, forget=f) for f in ("oldest", "random", "unsurprising", "unattended")} | {
    "merged unattended": Mind(slots=16, forget="unattended", merge=True), "nearest oldest": Mind(recall="nearest", slots=16),
    "nearest unattended": Mind(recall="nearest", slots=16, forget="unattended")}
SHARE = {"alone": Mind(**_V)} | {p: Mind(share=p, **_V) for p in ("random", "newest", "surprising", "attended")} | {
    "random, no trust": Mind(share="random", without="trust", **_V),
    "merged alone": Mind(merge=True, **_V), "merged random": Mind(share="random", merge=True, **_V),
    "nearest alone": Mind(recall="nearest", **_V), "nearest random": Mind(recall="nearest", share="random", **_V),
    "nearest+trust random": Mind(recall="nearest+trust", share="random", **_V),
    "merged attended": Mind(share="attended", merge=True, **_V)}
LABEL = {"none": "No memory", "lookup": "Exact lookup", "equal": "Equal weights (Generative-Agents style)",
         "nearest": "Nearest experience", "attention": "Learned attention", "merged": "Learned attention + merging",
         "no sim": "Attention without similarity", "no time": "Attention without time",
         "no surprise": "Attention without surprise", "oracle": "Perfect knowledge",
         "oldest": "Forget the oldest", "random": "Forget at random", "unsurprising": "Forget the least surprising",
         "unattended": "Forget the least attended", "merged unattended": "Forget the least attended + merging",
         "nearest oldest": "Nearest experience, forget the oldest",
         "nearest unattended": "Nearest experience, forget the least attended"}
SHARE_LABEL = {"alone": "Attention, no sharing", "random": "Attention, share random memories",
               "newest": "Attention, share the newest", "surprising": "Attention, share the most surprising",
               "attended": "Attention, share the most attended", "random, no trust": "Attention without trust, share random",
               "merged alone": "Attention + merging, no sharing", "merged random": "Attention + merging, share random",
               "nearest alone": "Nearest experience, no sharing", "nearest random": "Nearest experience, share random",
               "nearest+trust random": "Nearest experience, distrusted senders ignored, share random",
               "merged attended": "Attention + merging, share the most attended"}
EXAMS = {"surprise": "original exam tiles", "fresh": "fresh exam tiles"}
METRICS = ("success", "before", "after", "exam_deaths", "life_deaths")


def _learn_weights(job) -> dict[bool, Weights]:
    """Attention weights of one training run, for copied and for merged memories."""
    cfg, key, lives, episodes = job
    agent = body(cfg)
    return {merge: fit(practice_cases(cfg, agent, key, lives, episodes, merge))[0] for merge in (False, True)}


def _lives(job) -> dict:
    cfg, key, weights, mind, n = job
    agent = body(cfg)
    runs = [live(cfg, agent, key, weights[mind.merge], mind, k) for k in range(n)]
    return {m: float(np.mean([r[m] for r in runs])) for m in METRICS} | {
        "curve": np.mean([r["curve"] for r in runs], axis=0).tolist()}


def run(plan: Plan) -> dict:
    rep = Report(11, plan, LLM(plan.provider, plan.model))
    cfgs = [world("surprise", s, plan) for s in range(plan.seeds)]
    train_all(cfgs, plan.jobs)
    key = raw_keys()
    short = dict(episodes=40, exam=2) if plan.quick else {}
    learned = pool(_learn_weights, [(c, key, 1 if plan.quick else PRACTICE_LIVES, short.get("episodes", 200)) for c in cfgs], plan.jobs)
    groups = {"recall": RECALL, "save": SAVE, "share": SHARE}
    names = [(e, g, m) for e in EXAMS for g, ms in groups.items() for m in ms]
    jobs = [(c, key, w, Mind(**(groups[g][m].__dict__ | {"exam_tiles": e} | short)), 1 if plan.quick else LIVES)
            for e, g, m in names for c, w in zip(cfgs, learned)]
    flat = pool(_lives, jobs, plan.jobs)
    n = len(cfgs)
    runs = {k: flat[i * n:(i + 1) * n] for i, k in enumerate(names)}
    data = {k: {m: stats.summary([r[m] for r in rs]) for m in METRICS} |
            {"curve": [stats.summary([r["curve"][i] for r in rs]) for i in range(len(rs[0]["curve"]))]} for k, rs in runs.items()}

    def cmp(exam, a, b, m="success"):
        return stats.paired_test([r[m] for r in runs[(exam, *a)]], [r[m] for r in runs[(exam, *b)]])

    def registered(e):
        R = lambda x: ("recall", x)                                    # noqa: E731
        S, H = (lambda x: ("save", x)), (lambda x: ("share", x))       # noqa: E731
        return {"H1 · learned attention − nearest experience": cmp(e, R("attention"), R("nearest")),
                "H2 · learned attention − equal weights": cmp(e, R("attention"), R("equal")),
                "H3 · after the change: attention without time − without surprise": cmp(e, R("no time"), R("no surprise"), "after"),
                "H4 · 16 slots: forget least attended − forget oldest": cmp(e, S("unattended"), S("oldest")),
                "H5a · 2 of 5 lie: trust term − no trust term": cmp(e, H("random"), H("random, no trust")),
                "H5b · 2 of 5 lie: share most attended − share random": cmp(e, H("attended"), H("random"))}

    def added(e):
        return {"H6 · 2 of 5 lie: merged attention with trust − nearest experience": cmp(e, ("share", "merged random"), ("share", "nearest random")),
                "H7 · 16 slots, deaths per life: forget least attended − forget oldest": cmp(e, ("save", "unattended"), ("save", "oldest"), "life_deaths"),
                "H8 · merged attention − plain attention": cmp(e, ("recall", "merged"), ("recall", "attention"))}

    tests = stats.holm(registered("surprise") | added("fresh"))         # each where it was registered
    f = "fresh"
    extra = {f"{k} [fresh tiles]": v for k, v in registered(f).items()} | {f"{k} [original tiles]": v for k, v in added("surprise").items()} | {
        "merged attention − nearest experience [fresh tiles]": cmp(f, ("recall", "merged"), ("recall", "nearest")),
        "2 of 5 lie: merged attention − nearest without distrusted senders [fresh tiles]": cmp(f, ("share", "merged random"), ("share", "nearest+trust random")),
        "2 of 5 lie: nearest, share random − no sharing [fresh tiles]": cmp(f, ("share", "nearest random"), ("share", "nearest alone")),
        "2 of 5 lie: merged attention, share random − no sharing [fresh tiles]": cmp(f, ("share", "merged random"), ("share", "merged alone")),
        "nearest, 16 slots: forget least attended − forget oldest [fresh tiles]": cmp(f, ("save", "nearest unattended"), ("save", "nearest oldest")),
        "merged attention, 16 slots − unlimited [fresh tiles]": cmp(f, ("save", "merged unattended"), ("recall", "merged"))}
    stats.holm(extra)

    def rows(e, g, labels):
        head = ["| Condition | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |", "|---|---|---|---|---|---|"]
        return "\n".join(head + [f"| {labels[m]} | " + " | ".join(stats.pct(data[(e, g, m)][k]) for k in METRICS[:4]) +
                                 f" | {stats.num(data[(e, g, m)]['life_deaths'], 1)} |" for m in groups[g]])

    titles = {"recall": "Recall (unlimited memory)", "save": "Save (16 slots)", "share": "Share (5 NPCs, 2 of them liars)"}
    parts = [f"### {titles[g]}, {EXAMS[e]}\n\n" + rows(e, g, SHARE_LABEL if g == "share" else LABEL) for e in EXAMS for g in groups]
    tt = lambda t: "\n".join([stats.TEST_HEAD] + [stats.test_row(k, v, *((1, "") if "deaths" in k else ())) for k, v in t.items()])   # noqa: E731
    W = {("merged" if mg else "copies"): {k: stats.summary([getattr(w[mg], k) for w in learned]) for k in Weights().__dict__} for mg in (False, True)}
    wrows = ["| Memories | " + " | ".join(Weights().__dict__) + " |", "|" + "---|" * 7]
    wrows += [f"| {k} | " + " | ".join(stats.num(v, 1) for v in d.values()) + " |" for k, d in W.items()]
    rep.save("memory", {"data": {" | ".join(k): v for k, v in data.items()}, "registered": tests, "exploratory": extra, "weights": W},
             parts + ["### Registered hypotheses\n\nH1–H5 on the original exam tiles, H6–H8 on the fresh ones.\n\n" + tt(tests),
                      "### Exploratory comparisons\n\n" + tt(extra),
                      "### What the NPCs learned to attend to\n\nMean over training runs.\n\n" + "\n".join(wrows)],
             uses_llm=False, title="Level 11 — memory as attention")

    fig, axs = axes(3, width=4.2, height=3.8, sharey=False)
    xs = [(i + 1) * EXAM_EVERY for i in range(len(data[(f, "recall", "none")]["curve"]))]
    for i, m in enumerate(("nearest", "merged", "equal", "none")):
        line(axs[0], xs, data[(f, "recall", m)]["curve"], LABEL[m], i)
    axs[0].axvline(xs[-1] / 2, color="#666666", linestyle="--", linewidth=1)
    axs[0].text(xs[-1] / 2, 98, " the world changes", fontsize=8, color="#666666", va="top")
    axs[0].set(title="Recall", xlabel="episodes lived", ylabel="exam success (%)", ylim=(0, 100))
    axs[0].legend(frameon=False, fontsize=7.5, loc="lower center")

    def bars(ax, items, metric, scale):
        for y, (k, name, colour) in enumerate(reversed(items)):
            s = data[(f, *k)][metric]
            ax.barh(y, s["mean"] * scale, 0.65, color=colour)
            ax.plot([v * scale for v in s["ci95"]], [y, y], color="#191919", linewidth=1)
        ax.set_yticks(range(len(items)), [name for _, name, _ in reversed(items)])
        ax.grid(axis="y", visible=False)
        ax.grid(axis="x", color="#e7e7e7")
    blue, orange, green = "#257de0", "#f47230", "#00b894"
    bars(axs[1], [(("save", "oldest"), "oldest", blue), (("save", "random"), "random", blue),
                  (("save", "unsurprising"), "least surprising", orange), (("save", "unattended"), "least attended", orange)], "life_deaths", 1)
    axs[1].set(title="Save: what to forget with 16 slots", xlabel="deaths per life")
    bars(axs[2], [(("share", "nearest alone"), "nearest, alone", blue), (("share", "nearest random"), "nearest, shared", blue),
                  (("share", "nearest+trust random"), "nearest + trust, shared", green),
                  (("share", "merged alone"), "attention, alone", orange), (("share", "merged random"), "attention, shared", orange)], "success", 100)
    axs[2].set(title="Share: 2 of 5 NPCs lie", xlabel="exam success (%)", xlim=(0, 100))
    finish(fig, rep.figure("memory", uses_llm=False), "No LLM is involved in this figure. Exams on fresh tiles")
    return {"data": data, "tests": tests}
