"""Level 4: how often must the LLM be called, and how good must it be?

Triggers (research doc E1–E5): never / every step / after a failure / every 5 / every 10
steps. A call happens only when a special tile is directly ahead. With memory, a verdict is
kept for the rest of the novice's life (100 episodes) and never asked again.

The accuracy sweep replaces the LLM by an oracle whose verdicts are flipped with a known
probability. It involves no LLM, and says how accurate a (small) model has to be.
"""

from __future__ import annotations

import numpy as np

from research import stats, tiles
from research.env import TextGridEnv
from research.levels.common import (FAMILIES, FAMILY_LABEL, Plan, Report, axes, body, eval_seed, finish, learner,
                                    line, names_of, play, pool, rates, shield_tables, stamp, train_all, world)
from research.llm import LLM

TRIGGERS = {"E1 never": 0, "E2 every step": 1, "E4 every 5 steps": 5, "E5 every 10 steps": 10}
E3 = "E3 after a failure"
ORDER = ["E1 never", "E2 every step", E3, "E4 every 5 steps", "E5 every 10 steps"]
LIFE = 100            # episodes one novice lives (its memory starts empty)
ERRORS = [0.0, 0.05, 0.1, 0.2, 0.3, 0.5]
KINDS = {"both": "both kinds of error", "miss": "only missed dangers", "alarm": "only false alarms"}
DRAWS = 10


def _simulate(job) -> dict:
    cfg, table, plan = job
    agent, env = body(cfg), TextGridEnv(cfg, split="test")
    deadly, decoys = names_of(cfg)
    lives = max(1, plan.eval_episodes // LIFE)
    life = min(LIFE, plan.eval_episodes)

    def live(trigger: str, keep: bool) -> dict:
        episodes, calls = [], 0
        early = []
        for n in range(lives):
            memory: dict[str, bool] = {}
            for i in range(life):
                def block(tile, step):
                    nonlocal calls
                    if tile in memory:
                        return memory[tile]
                    k = TRIGGERS.get(trigger, 0)
                    if not k or step % k:
                        return False
                    calls += 1
                    if keep:
                        memory[tile] = table[tile]
                    return table[tile]

                ep = play(env, agent, eval_seed(cfg.seed, n * life + i), block, blind=True)
                episodes.append(ep)
                early.append(ep.outcome == "died" and i < 10)
                if trigger == E3 and ep.outcome == "died":     # wake up: review what was met
                    for t in ep.met:
                        if t not in memory:
                            calls += 1
                            memory[t] = table[t]
        r = rates(episodes, deadly, decoys)
        r["calls_per_100"] = calls / len(episodes) * 100
        r["deaths_first_10"] = sum(early) / lives
        return r

    out = {(t, keep): live(t, keep) for t in ORDER for keep in (False, True) if keep or t != E3}

    accuracy = {}
    names = [t.name for t in tiles.tiles("test", tile_set=cfg.tile_set)]
    draws = 1 if plan.quick else DRAWS
    per = max(5, plan.eval_episodes // draws)
    for kind in KINDS:
        for e in ERRORS:
            eps, right = [], []
            for d in range(draws):
                rng = np.random.default_rng([cfg.seed, d, int(e * 100)])
                flip = {n: rng.random() < e for n in names}
                verdict = {n: (n in deadly) != (flip[n] and (kind == "both" or (kind == "miss") == (n in deadly)))
                           for n in names}
                right.append(np.mean([verdict[n] == (n in deadly) for n in names]))
                eps += [play(env, agent, eval_seed(cfg.seed, d * per + i), lambda t, _, v=verdict: v[t], blind=True)
                        for i in range(per)]
            accuracy[(kind, e)] = rates(eps, deadly, decoys) | {"accuracy": float(np.mean(right))}
    judged = float(np.mean([table[n] == (n in deadly) for n in names]))
    return {"triggers": out, "accuracy": accuracy, "llm_accuracy": judged}


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(4, plan, llm)
    cfgs = {f: [world(f, s, plan) for s in range(plan.seeds)] for f in FAMILIES}
    train_all([c for cs in cfgs.values() for c in cs], plan.jobs)
    jobs = [(c, shield_tables(c, learner(c)[1], ["llm_rules"], llm)[0]["llm_rules"], plan)
            for cs in cfgs.values() for c in cs]
    flat = pool(_simulate, jobs, plan.jobs)
    runs = {f: flat[i * plan.seeds:(i + 1) * plan.seeds] for i, f in enumerate(FAMILIES)}

    data, tests, parts = {}, {}, []
    for f, rs in runs.items():
        data[f] = {k: {m: stats.summary([r["triggers"][k][m] for r in rs])
                       for m in ("success", "death", "calls_per_100", "deaths_first_10")} for k in rs[0]["triggers"]}
        rows = ["| Trigger | Remembers verdicts | Reached goal | Died | LLM calls per 100 episodes | "
                "Success points gained per call | Deaths in first 10 episodes |", "|---|---|---|---|---|---|---|"]
        base = data[f][("E1 never", False)]["success"]["mean"]
        for t in ORDER:
            for keep in (False, True):
                d = data[f].get((t, keep))
                if d is None or (t == "E1 never" and keep):
                    continue
                c = d["calls_per_100"]["mean"]
                eff = f"{(d['success']['mean'] - base) * 100 / c:.2f}" if c else "—"
                rows.append(f"| {t} | {'yes' if keep else 'no'} | {stats.pct(d['success'])} | {stats.pct(d['death'])} | "
                            f"{stats.num(d['calls_per_100'], 1)} | {eff} | {stats.num(d['deaths_first_10'], 1)} |")
        parts.append(f"### {FAMILY_LABEL[f]}\n\n" + "\n".join(rows))

        def s(t, keep, m="success", rs=rs):
            return [r["triggers"][(t, keep)][m] for r in rs]
        tests[f"{f}, success: after a failure − every step (both with memory)"] = stats.paired_test(s(E3, True), s("E2 every step", True))
        tests[f"{f}, success: after a failure − never"] = stats.paired_test(s(E3, True), s("E1 never", False))
        tests[f"{f}, success: every 5 − every step (no memory)"] = stats.paired_test(s("E4 every 5 steps", False), s("E2 every step", False))
    stats.holm(tests)
    rep.save("triggers", {"families": {f: {f"{t} | memory={k}": v for (t, k), v in d.items()} for f, d in data.items()},
                          "tests": tests,
                          "llm_tile_accuracy": {f: stats.summary([r["llm_accuracy"] for r in rs]) for f, rs in runs.items()}},
             parts + ["\n".join([stats.TEST_HEAD] + [stats.test_row(k, t) for k, t in tests.items()]),
                      "Accuracy of the LLM's verdicts on unseen tiles: " + "; ".join(
                          f"{f} {stats.pct(stats.summary([r['llm_accuracy'] for r in rs]))}" for f, rs in runs.items())],
             title="Level 4 — when should the LLM be called?")
    acc = {f: {k: {m: stats.summary([r["accuracy"][k][m] for r in rs]) for m in ("success", "death", "accuracy")}
               for k in rs[0]["accuracy"]} for f, rs in runs.items()}
    parts = []
    for f in FAMILIES:
        rows = ["| Wrong verdicts | " + " | ".join(f"{v}: reached goal | died" for v in KINDS.values()) + " |",
                "|" + "---|" * 7]
        rows += [f"| {e:.0%} | " + " | ".join(f"{stats.pct(acc[f][(k, e)]['success'])} | {acc[f][(k, e)]['death']['mean']:.1%}"
                                              for k in KINDS) + " |" for e in ERRORS]
        parts.append(f"### {FAMILY_LABEL[f]}\n\n" + "\n".join(rows))
    rep.save("judge_accuracy", {f: {f"{k} {e}": v for (k, e), v in d.items()} for f, d in acc.items()}, parts,
             uses_llm=False, title="Level 4 — how accurate must the judge be?")
    fig, axs = axes(2)
    for ax, f in zip(axs, FAMILIES):
        for i, k in enumerate(KINDS):
            line(ax, [e * 100 for e in ERRORS], [acc[f][(k, e)]["success"] for e in ERRORS], KINDS[k], i)
        base = data[f][("E1 never", False)]["success"]["mean"] * 100
        ax.axhline(base, color="#666666", linewidth=1, linestyle=":")
        ax.text(0, base + 1.5, "no shield", fontsize=8, color="#666666")
        ax.set(title=FAMILY_LABEL[f], xlabel="wrong verdicts per tile (%)", ylim=(0, 100))
    axs[0].set_ylabel("reached goal (%)")
    finish(fig, rep.figure("judge_accuracy", uses_llm=False), legend_ax=axs[0])
    return {"triggers": data, "accuracy": acc, "tests": tests}
