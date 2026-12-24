"""Level 12: the full hybrid. RL experience + attention memory + LLM rules in one NPC.

Hypotheses were committed before the final run: future_plan/follow_up_preregistration.md.
"""

from __future__ import annotations

from dataclasses import replace

import numpy as np

from research import stats
from research.hybrid import HybridWeights, Reader, maker
from research.levels.common import (Plan, Report, axes, body, finish, line, pool, train_all, world)
from research.llm import LLM
from research.memory import Store, fit
from research.npc import EXAM_EVERY, Mind, live, practice_cases, raw_keys

LIVES = 5
PRACTICE_LIVES = 8
MISREADS = (0.0, 0.1, 0.2, 0.3, 0.5)
METRICS = ("success", "before", "after", "exam_deaths", "life_deaths", "reads")
VILLAGE = Mind(npcs=5, liars=2, exam=20, share="random", merge=True, exam_tiles="fresh")
ALONE = Mind(merge=True, exam_tiles="fresh")

# name -> (recall, how the LLM is used; None = no LLM)
MINDS = {
    "memory": ("attention", None),
    "nearest+trust": ("nearest+trust", None),
    "llm": ("rules", dict(reads="all")),
    "llm+trust": ("rules+trust", dict(reads="all")),
    "llm vote": ("rules, vote", dict(reads="all")),
    "switch": ("rules, nearest", dict(reads="all")),
    "hybrid": ("attention", dict()),
    "hybrid random": ("attention", dict(reads="random")),
    "hybrid all": ("attention", dict(reads="all")),
    "hybrid no rule trust": ("attention", dict(rule_trust=False)),
    "oracle": ("oracle", None),
}
LABEL = {"memory": "Memory only (attention + trust)", "nearest+trust": "Memory only (nearest trusted experience)",
         "llm": "LLM only (newest rule, else common sense)", "llm+trust": "LLM only, distrusted senders ignored",
         "llm vote": "LLM only, trust-weighted vote of all fitting rules",
         "switch": "Simple hybrid (trusted rule if one fits, else nearest)", "hybrid": "Attention hybrid (LLM reads the 2 most attended per round)",
         "hybrid random": "Attention hybrid, LLM reads 2 random memories", "hybrid all": "Attention hybrid, LLM reads everything",
         "hybrid no rule trust": "Attention hybrid without trust in rules", "oracle": "Perfect knowledge"}
PLACES = {"village": (VILLAGE, tuple(MINDS)),
          "village, 16 slots": (replace(VILLAGE, slots=16, forget="unattended"), ("memory", "hybrid", "hybrid all")),
          "alone": (ALONE, ("memory", "nearest+trust", "llm", "llm vote", "switch", "hybrid", "hybrid all", "oracle"))}
TITLE = {"village": "Village: 5 NPCs, 2 of them liars, the world changes", "village, 16 slots": "The same village, 16 memory slots per NPC",
         "alone": "One NPC alone, honest memory, the world changes"}
READ_BY_MISREADER = ("llm+trust", "llm vote", "switch", "hybrid", "hybrid all")


def _learn(job) -> dict:
    """Attention weights of one training run: without an LLM, and for each LLM error rate."""
    cfg, key, reader, lives, episodes, rates = job
    agent = body(cfg)
    out = {None: fit(practice_cases(cfg, agent, key, lives, episodes, merge=True))[0]}
    for rate in rates:
        make = maker(reader.misreading(rate, cfg.seed))
        start = HybridWeights()
        out[rate] = fit(practice_cases(cfg, agent, key, lives, episodes, True, start, make), start)[0]
    return out


def _lives(job) -> dict:
    cfg, key, weights, reader, mind, name, rate, n = job
    recall, use = MINDS[name]
    make = Store if use is None else maker(reader.misreading(rate, cfg.seed), **use)
    w = weights[None if use is None else rate]
    agent = body(cfg)
    runs = [live(cfg, agent, key, w, replace(mind, recall=recall), k, make=make) for k in range(n)]
    return {m: float(np.mean([r[m] for r in runs])) for m in METRICS} | {
        "curve": np.mean([r["curve"] for r in runs], axis=0).tolist()}


def simulate(cfgs, plan: Plan, llm: LLM, exam_tiles: str = "fresh", lives: int = LIVES) -> tuple[dict, list]:
    train_all(cfgs, plan.jobs)
    key, reader = raw_keys(), Reader.ask(llm, cfgs[0])
    # simulated errors make sense only on top of a reader without errors of its own
    rates = (0.0,) if plan.provider != "claude-manual" else MISREADS[::2] if plan.quick else MISREADS
    episodes = 40 if plan.quick else 200
    learned = pool(_learn, [(c, key, reader, 1 if plan.quick else PRACTICE_LIVES, episodes, rates) for c in cfgs], plan.jobs)
    names = [(place, m, 0.0) for place, (_, minds) in PLACES.items() for m in minds]
    names += [("village", m, r) for r in rates[1:] for m in READ_BY_MISREADER]
    short = dict(episodes=40, exam=2) if plan.quick else {}
    jobs = [(c, key, w, reader, replace(PLACES[p][0], exam_tiles=exam_tiles, **short), m, r, 1 if plan.quick else lives)
            for p, m, r in names for c, w in zip(cfgs, learned)]
    flat, n = pool(_lives, jobs, plan.jobs), len(cfgs)
    return {k: flat[i * n:(i + 1) * n] for i, k in enumerate(names)}, learned, reader


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(12, plan, llm)
    cfgs = [world("surprise", s, plan) for s in range(plan.seeds)]
    runs, learned, reader = simulate(cfgs, plan, llm)
    data = {k: {m: stats.summary([r[m] for r in rs]) for m in METRICS} |
            {"curve": [stats.summary([r["curve"][i] for r in rs]) for i in range(len(rs[0]["curve"]))]} for k, rs in runs.items()}

    def cmp(a, b, metric="success", place="village", rate=0.0):
        return stats.paired_test(*([r[metric] for r in runs[(place, m, rate)]] for m in (a, b)))
    rates = sorted({r for _, _, r in runs})
    worst = rates[-1]
    memory_only = [r["success"] for r in runs[("village", "memory", 0.0)]]

    def against_memory(name, rate):
        return stats.paired_test([r["success"] for r in runs[("village", name, rate)]], memory_only)
    tests = {
        "H1 · hybrid − memory only": cmp("hybrid all", "memory"),
        "H2a · hybrid − LLM only, distrusted senders ignored": cmp("hybrid all", "llm+trust"),
        "H2b · hybrid − LLM only, trust-weighted vote": cmp("hybrid all", "llm vote"),
        "H3 · hybrid − simple hybrid": cmp("hybrid all", "switch"),
        "H6 · LLM reads 2 memories per round: most attended − random": cmp("hybrid", "hybrid random"),
        "H7 · after the change: with trust in rules − without": cmp("hybrid", "hybrid no rule trust", "after"),
        "H8 · one NPC, honest memory: LLM only − hybrid": cmp("llm", "hybrid all", place="alone")}
    if 0.2 in rates:
        tests["H4 · LLM misreads 20%: hybrid − LLM only, distrusted senders ignored"] = cmp("hybrid all", "llm+trust", rate=0.2)
    tests = stats.holm(dict(sorted(tests.items())))
    margin = {} if worst == 0 else {"H5 · LLM misreads 50%: hybrid − memory only (holds if the interval stays above −3 points)": against_memory("hybrid all", worst)}
    stats.holm(margin)                   # judged by its interval, on its own
    extra = {f"LLM misreads {r:.0%}: hybrid − memory only": against_memory("hybrid all", r) for r in rates[1:]} | {
        "hybrid, LLM reads 2 per round − memory only": cmp("hybrid", "memory"),
        "hybrid, LLM reads 2 per round − LLM only, distrusted senders ignored": cmp("hybrid", "llm+trust"),
        "hybrid − hybrid, LLM reads 2 per round": cmp("hybrid all", "hybrid"),
        "after the change: hybrid − LLM only, trust-weighted vote": cmp("hybrid all", "llm vote", "after"),
        "deaths per life: hybrid − memory only": cmp("hybrid all", "memory", "life_deaths"),
        "deaths per life: hybrid, LLM reads 2 per round − memory only": cmp("hybrid", "memory", "life_deaths"),
        "deaths per life: hybrid − LLM only, distrusted senders ignored": cmp("hybrid all", "llm+trust", "life_deaths"),
        "16 slots: hybrid − memory only": cmp("hybrid all", "memory", place="village, 16 slots"),
        "one NPC: hybrid − memory only": cmp("hybrid all", "memory", place="alone")}
    stats.holm(extra)

    def table(place):
        head = ["| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |",
                "|---|---|---|---|---|---|---|"]
        return "\n".join(head + [f"| {LABEL[m]} | " + " | ".join(stats.pct(data[(place, m, 0.0)][k]) for k in METRICS[:4]) +
                                 f" | {stats.num(data[(place, m, 0.0)]['life_deaths'], 1)} | {data[(place, m, 0.0)]['reads']['mean']:.0f} |"
                                 for m in PLACES[place][1]])
    tt = lambda t: "\n".join([stats.TEST_HEAD] + [stats.test_row(k, v, *((1, "") if "deaths" in k else ())) for k, v in t.items()])   # noqa: E731
    curve = ["| Rule–tile matches the LLM gets wrong | " + " | ".join(LABEL[m] for m in READ_BY_MISREADER) + " | Learned weight of the LLM |", "|" + "---|" * (len(READ_BY_MISREADER) + 2)]
    W = {r: stats.summary([w[r].meaning for w in learned]) for r in rates}
    curve += [f"| {r:.0%} | " + " | ".join(stats.pct(data[("village", m, r)]["success"]) for m in READ_BY_MISREADER) + f" | {stats.num(W[r], 1)} |" for r in rates]
    curve += [f"\nMemory only, for comparison: {stats.pct(data[('village', 'memory', 0.0)]['success'])}."]
    rep.save("hybrid", {"data": {f"{p} | {m} | {r}": v for (p, m, r), v in data.items()}, "registered": tests | margin, "exploratory": extra,
                        "llm_weight": W, "reading": reader.quality(), "weights": [{str(r): x.__dict__ for r, x in w.items()} for w in learned]},
             [f"### {TITLE[p]}\n\n" + table(p) for p in PLACES] +
             ["### How well does the LLM read?\n\nRules written from the 18 training tiles of a category, against the hidden categories of all "
              "86 tiles: " + ", ".join(f"{v:.1%} {k}" for k, v in reader.quality().items()) + f". Learned weight of the LLM: {stats.num(W[0.0], 1)}."] +
             ([] if len(rates) == 1 else ["### What if the LLM reads badly?\n\nThe errors are simulated: each \"does this rule cover this tile?\" is flipped with the given "
              "probability.\nThe NPC meets the same errors in its practice lives.\n\n" + "\n".join(curve)]) +
             ["### Registered hypotheses\n\n" + tt(tests | margin), "### Exploratory comparisons\n\n" + tt(extra)],
             title="Level 12 — the full hybrid")

    fig, axs = axes(3, width=4.3, height=3.9, sharey=True)
    xs = [(i + 1) * EXAM_EVERY for i in range(len(data[("village", "memory", 0.0)]["curve"]))]
    shown = (("memory", "Memory only"), ("llm+trust", "LLM only (+ trust)"), ("hybrid all", "Hybrid"))
    for i, (m, name) in enumerate(shown):
        line(axs[0], xs, data[("village", m, 0.0)]["curve"], name, i)
    axs[0].axvline(xs[-1] / 2, color="#666666", linestyle="--", linewidth=1)
    axs[0].text(xs[-1] / 2, 12, " the world changes", fontsize=8, color="#666666")
    axs[0].set(title="A changing world with liars", xlabel="episodes lived", ylabel="exam success (%)", ylim=(0, 100))
    axs[0].legend(frameon=False, fontsize=8, loc="lower left", bbox_to_anchor=(0, 0.15))
    line(axs[1], [r * 100 for r in rates], [data[("village", "memory", 0.0)]["success"]] * len(rates), "Memory only", 0)   # one point for real models
    for i, (m, name) in enumerate(shown[1:], 1):
        line(axs[1], [r * 100 for r in rates], [data[("village", m, r)]["success"] for r in rates], name, i)
    axs[1].set(title="When the LLM reads badly", xlabel="rule–tile matches it gets wrong (%)")
    items = [("village", "memory", "memory only"), ("village", "hybrid random", "LLM reads 2 random"), ("village", "hybrid", "LLM reads 2 most attended"),
             ("village", "hybrid all", "LLM reads everything"), ("village", "oracle", "perfect knowledge")]
    for x, (p, m, name) in enumerate(items):
        s = data[(p, m, 0.0)]["success"]
        axs[2].bar(x, s["mean"] * 100, 0.65, color=["#257de0", "#f2a600", "#00b894", "#00b894", "#9a9a9a"][x])
        axs[2].plot([x, x], [v * 100 for v in s["ci95"]], color="#191919", linewidth=1)
    axs[2].set_xticks(range(len(items)), [n.replace(" ", "\n", 1).replace("2 most ", "2 most\n") for *_, n in items], fontsize=7)
    axs[2].set(title="What should the LLM read?")
    finish(fig, rep.figure("hybrid"), rep.note(True).replace("**", "").replace("`", "") if plan.provider != "claude-manual"
           else "LLM: Claude, answers written by hand (not a blind test). Middle: simulated errors")
    return {"data": data, "tests": tests}
