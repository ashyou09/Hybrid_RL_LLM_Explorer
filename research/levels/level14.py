"""Level 14: rivals and objections from the literature.

After reading the closest papers in full, three questions were open: Is our forgetting rule better than the learned
worth of TokenWorth? Do attention weights learned in one room work in another? What if the mistakes of an LLM are
systematic and not random? Predictions were committed first: future_plan/follow_up_preregistration.md.
"""

from __future__ import annotations

from dataclasses import replace

import numpy as np

from research import stats
from research.hybrid import HybridWeights, Reader, maker
from research.levels.common import Plan, Report, axes, body, finish, pool, train_all, world
from research.levels.level12 import MINDS, VILLAGE
from research.levels.level13 import FIRST_SEED, LIVES, METRICS, PRACTICE_LIVES, RUNS, WORLDS
from research.llm import LLM
from research.memory import fit
from research.npc import Mind, live, practice_cases, raw_keys

SLOTS = Mind(slots=16, exam_tiles="fresh")
FORGET = {"unattended": ("unattended", "own", "Forget the least attended"),
          "worth": ("worth", "own", "TokenWorth: forget the lowest learned worth"),
          "transfer": ("unattended", "other", "Forget the least attended, weights learned in the other room")}
RATES = (0.1, 0.2, 0.3)
KINDS = {"random": "random mistakes", "systematic": "systematic mistakes"}
READERS = {"llm+trust": "LLM only, newest trusted rule", "hybrid all": "Hybrid, LLM reads everything"}


def _learn(job):
    cfg, key, lives, episodes = job
    return fit(practice_cases(cfg, body(cfg), key, lives, episodes))[0]


def _mean(runs: list[dict]) -> dict:
    return {m: float(np.mean([r[m] for r in runs])) for m in METRICS}


def _forget(job) -> dict:
    cfg, key, w, mind, n = job
    return _mean([live(cfg, body(cfg), key, w, mind, k) for k in range(n)])


def _misread(job) -> dict:
    """One training run in the village with one kind of reader; ``kind`` None = memory without an LLM."""
    cfg, key, reader, kind, rate, mind, lives, practice, episodes = job
    agent = body(cfg)
    if kind is None:
        w = fit(practice_cases(cfg, agent, key, practice, episodes, True))[0]
        return {"memory": _mean([live(cfg, agent, key, w, mind, k) for k in range(lives)])}
    bad = (reader.misreading if kind == "random" else reader.confused)(rate, cfg.seed)
    start = HybridWeights()
    w = fit(practice_cases(cfg, agent, key, practice, episodes, True, start, maker(bad)), start)[0]
    out = {"weight": w.meaning, "wrong": float(np.mean([(bad.covers[c] != reader.covers[c]).mean() for c in reader.covers]))}
    for name in READERS:
        recall, use = MINDS[name]
        out[name] = _mean([live(cfg, agent, key, w, replace(mind, recall=recall), k, make=maker(bad, **use)) for k in range(lives)])
    return out


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(14, plan, llm)
    n = plan.seeds if plan.quick else RUNS
    lives, practice, episodes = (1, 1, 40) if plan.quick else (LIVES, PRACTICE_LIVES, 200)
    short = dict(episodes=40, exam=2) if plan.quick else {}
    rooms = {w: [world("surprise", FIRST_SEED + s, plan, **changes) for s in range(n)] for w, (_, changes) in WORLDS.items()}
    village = [world("surprise", s, plan) for s in range(plan.seeds)]
    train_all([c for cs in rooms.values() for c in cs] + village, plan.jobs)
    key, reader = raw_keys(), Reader.ask(llm, village[0])

    # 1. forgetting: a rival, and weights from another room (no LLM)
    flat = pool(_learn, [(c, key, practice, episodes) for cs in rooms.values() for c in cs], plan.jobs)
    weights = {w: flat[i * n:(i + 1) * n] for i, w in enumerate(WORLDS)}
    names = [(w, m) for w in WORLDS for m in FORGET]
    jobs = [(c, key, weights[w if FORGET[m][1] == "own" else "AB".replace(w, "")][s], replace(SLOTS, forget=FORGET[m][0], **short), lives)
            for w, m in names for s, c in enumerate(rooms[w])]
    flat = pool(_forget, jobs, plan.jobs)
    got = {k: flat[i * n:(i + 1) * n] for i, k in enumerate(names)}

    # 2. systematic mistakes of the LLM
    conds = [(None, 0.0)] + [(k, r) for r in RATES for k in KINDS]
    mind = replace(VILLAGE, **short)
    flat = pool(_misread, [(c, key, reader, k, r, mind, lives, practice, episodes) for k, r in conds for c in village], plan.jobs)
    read = {c: flat[i * len(village):(i + 1) * len(village)] for i, c in enumerate(conds)}

    dead = lambda w, a, b: stats.paired_test(*([r["life_deaths"] for r in got[(w, m)]] for m in (a, b)))                  # noqa: E731
    v = lambda cond, name, metric="success": [r[name][metric] for r in read[cond]]                                        # noqa: E731
    memory = v((None, 0.0), "memory")
    tests = {f"N1 · world {w}, deaths per life: forget least attended − TokenWorth": dead(w, "unattended", "worth") for w in WORLDS}
    tests |= {"N3 · hybrid, 10% wrong: random mistakes − systematic mistakes": stats.paired_test(v(("random", 0.1), "hybrid all"), v(("systematic", 0.1), "hybrid all")),
              "N4 · 20% systematic mistakes: hybrid − LLM only": stats.paired_test(v(("systematic", 0.2), "hybrid all"), v(("systematic", 0.2), "llm+trust"))}
    margins = {f"N2 · world {w}, deaths per life: weights from the other room − own weights (holds if the interval stays below +2)": dead(w, "transfer", "unattended") for w in WORLDS}
    margins |= {"N5 · 30% systematic mistakes: hybrid − memory only (holds if the interval stays above −3 points)": stats.paired_test(v(("systematic", 0.3), "hybrid all"), memory)}
    extra = {f"world {w}, success: forget least attended − TokenWorth": stats.paired_test(*([r["success"] for r in got[(w, m)]] for m in ("unattended", "worth"))) for w in WORLDS}
    for r in RATES:
        extra[f"{r:.0%} systematic: hybrid − memory only"] = stats.paired_test(v(("systematic", r), "hybrid all"), memory)
        extra[f"{r:.0%} random: hybrid − memory only"] = stats.paired_test(v(("random", r), "hybrid all"), memory)
    for family in (tests, margins, extra):
        stats.holm(family)

    data = {f"{w} | {m}": {x: stats.summary([r[x] for r in rs]) for x in METRICS} for (w, m), rs in got.items()}
    data |= {f"village | {k or 'none'} | {r}": {name: {x: stats.summary([q[name][x] for q in rs]) for x in METRICS} for name in (READERS if k else ["memory"])} |
             ({x: stats.summary([q[x] for q in rs]) for x in ("weight", "wrong")} if k else {}) for (k, r), rs in read.items()}
    head = ["| What is forgotten | Room | Deaths per life | Exam success | After the change |", "|---|---|---|---|---|"]
    t1 = head + [f"| {FORGET[m][2]} | {w} | {stats.num(d['life_deaths'], 1)} | {stats.pct(d['success'])} | {stats.pct(d['after'])} |"
                 for w, m in names for d in [data[f"{w} | {m}"]]]
    t2 = ["| Reader | Matches wrong | Learned weight | LLM only | Hybrid | Hybrid: deaths per life |", "|---|---|---|---|---|---|",
          f"| none (memory only) | | | | {stats.pct(data['village | none | 0.0']['memory']['success'])} | {stats.num(data['village | none | 0.0']['memory']['life_deaths'], 1)} |"]
    t2 += [f"| {r:.0%} {KINDS[k]} | {stats.pct(d['wrong'])} | {stats.num(d['weight'], 1)} | {stats.pct(d['llm+trust']['success'])} | {stats.pct(d['hybrid all']['success'])} | {stats.num(d['hybrid all']['life_deaths'], 1)} |"
           for k, r in conds[1:] for d in [data[f"village | {k} | {r}"]]]
    tt = lambda t: "\n".join([stats.TEST_HEAD] + [stats.test_row(k, x, *((1, "") if "deaths" in k else ())) for k, x in t.items()])   # noqa: E731
    rep.save("literature", {"data": data, "registered": tests | margins, "exploratory": extra},
             [f"### Forgetting with 16 slots (no LLM; {n} training runs)\n\n" + "\n".join(t1),
              f"### Systematic mistakes (ideal reader with simulated errors; {len(village)} training runs)\n\n" + "\n".join(t2),
              "### Registered predictions\n\n" + tt(tests | margins), "### Exploratory comparisons\n\n" + tt(extra)],
             title="Level 14 — rivals and objections from the literature")

    draw(extra, rep.figure("systematic"))
    return {"data": data, "tests": tests | margins}


def draw(extra: dict, path) -> None:
    """The paired gain over memory alone, for both kinds of mistakes."""
    fig, axs = axes(1, width=5.6, height=3.6)
    for (kind, label), color, mark, shift in zip(KINDS.items(), ("#257de0", "#c2410c"), "os", (-0.4, 0.4)):
        ts = [extra[f"{r:.0%} {kind}: hybrid − memory only"] for r in RATES]
        x, y = [r * 100 + shift for r in RATES], [t["diff"] * 100 for t in ts]
        axs[0].errorbar(x, y, yerr=np.abs(np.array([t["ci95"] for t in ts]).T * 100 - y), fmt=mark + "-", color=color, label=label)
    axs[0].axhline(0, color="#888888", linewidth=1, linestyle="--")
    axs[0].set(xlabel="rule\u2013tile matches the reader gets wrong (%)", ylabel="hybrid \u2212 memory only (points)", xticks=[r * 100 for r in RATES])
    axs[0].legend(frameon=False, fontsize=9)
    finish(fig, path)
