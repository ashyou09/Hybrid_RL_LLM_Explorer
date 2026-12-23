"""Level 10: does a body trained to live with a shield get stuck less?

Hypotheses were committed before the first run: future_plan/follow_up_preregistration.md.
Every shield uses the knowledge of the standard learner; only the walking skill changes.
"""

from __future__ import annotations

from research import stats
from research.baselines import linear_table, nearest_table
from research.env import BLOCKED, WALL, TextGridEnv
from research.levels.common import (FAMILY_LABEL, Plan, Report, axes, body, eval_seed, finish, learner, names_of, play,
                                    pool, rates, shield_tables, stamp, train_all, world)
from research.levels.level7 import CORE, FAMILIES4, NAMES
from research.llm import LLM

SHARE = 0.3
BODIES = {"standard": "Standard training", "aware": f"Shield-aware training ({SHARE:.0%} of episodes)",
          "wall": "Standard training, blocked tile shown as a wall"}
SHIELDS = [*CORE[:3], "nearest", "linear", *CORE[3:]]
METRICS = ("success", "death", "timeout", "steps_to_goal")


def _play_bodies(job) -> dict:
    cfg, aware_cfg, tables, n = job
    env = TextGridEnv(cfg, split="test")
    deadly, decoys = names_of(cfg)
    std, aware = body(cfg), body(aware_cfg)
    look = {"standard": (std, None), "aware": (aware, BLOCKED), "wall": (std, WALL)}
    return {(b, s): rates([play(env, agent, eval_seed(cfg.seed, i), lambda t, _, tb=tb: tb[t], blind=True, show_block=shown)
                           for i in range(n)], deadly, decoys)
            for b, (agent, shown) in look.items() for s, tb in tables.items()}


def kendall(a: list[float], b: list[float]) -> float:
    """Rank agreement (tau-b, corrected for ties): 1 = same order, -1 = reversed."""
    pairs = [(i, j) for i in range(len(a)) for j in range(i)]
    sign = lambda x: (x > 0) - (x < 0)          # noqa: E731
    sa, sb = [sign(a[i] - a[j]) for i, j in pairs], [sign(b[i] - b[j]) for i, j in pairs]
    untied = (sum(map(abs, sa)) * sum(map(abs, sb))) ** 0.5
    return sum(x * y for x, y in zip(sa, sb)) / untied if untied else 0.0


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(10, plan, llm)
    cfgs = {f: [world(f, s, plan) for s in range(plan.seeds)] for f in FAMILIES4}
    aware = {f: [world(f, s, plan, shielded_share=SHARE) for s in range(plan.seeds)] for f in FAMILIES4}
    train_all([c for group in (cfgs, aware) for cs in group.values() for c in cs], plan.jobs)

    data, tests, parts, order, core = {}, {}, [], {}, {}
    for f in FAMILIES4:
        jobs = []
        for c, ca in zip(cfgs[f], aware[f]):
            tables, _, log = shield_tables(c, learner(c)[1], CORE, llm)
            tables |= {"nearest": nearest_table(log, c.tile_set), "linear": linear_table(log, c.tile_set)}
            jobs.append((c, ca, {s: tables[s] for s in SHIELDS}, plan.eval_episodes))
        runs = pool(_play_bodies, jobs, plan.jobs)
        data[f] = {b: {s: {m: stats.summary([r[(b, s)][m] for r in runs]) for m in METRICS} for s in SHIELDS} for b in BODIES}
        stuck = {b: [r[(b, "oracle")]["timeout"] for r in runs] for b in BODIES}
        core[f] = {b: data[f][b]["oracle"] for b in BODIES}
        tests[f"H1 · {f}: stuck with perfect shield, shield-aware − half of standard"] = stats.paired_test(
            stuck["aware"], [0.5 * v for v in stuck["standard"]])
        tests[f"extra · {f}: stuck with perfect shield, shield-aware − standard"] = stats.paired_test(stuck["aware"], stuck["standard"])
        tests[f"extra · {f}: stuck with perfect shield, shown as wall − standard"] = stats.paired_test(stuck["wall"], stuck["standard"])
        means = {b: [data[f][b][s]["success"]["mean"] for s in SHIELDS] for b in BODIES}
        order[f] = {"kendall_tau": kendall(means["standard"], means["aware"]),
                    **{b: sorted(SHIELDS, key=lambda s: -data[f][b][s]["success"]["mean"]) for b in ("standard", "aware")}}
        rows = ["| Shield | " + " | ".join(f"{BODIES[b]}: reached goal | died | stuck" for b in ("standard", "aware")) + " |", "|" + "---|" * 7]
        rows += [f"| {NAMES[s]} | " + " | ".join(f"{stats.pct(data[f][b][s]['success'])} | {data[f][b][s]['death']['mean']:.1%} | "
                                                 f"{data[f][b][s]['timeout']['mean']:.1%}" for b in ("standard", "aware")) + " |" for s in SHIELDS]
        parts.append(f"### {FAMILY_LABEL[f]}\n\n" + "\n".join(rows) + f"\n\nRank agreement of the shields between the two bodies "
                     f"(Kendall's tau; 1 = same order): {order[f]['kendall_tau']:.2f}")
    stats.holm(tests)
    head = ["| World | Body | Reached goal | Stuck | Steps to the goal |", "|---|---|---|---|---|"]
    head += [f"| {FAMILY_LABEL[f]} | {BODIES[b]} | {stats.pct(v['success'])} | {stats.pct(v['timeout'])} | {stats.num(v['steps_to_goal'], 1)} |"
             for f, d in core.items() for b, v in d.items()]
    rep.save("perfect_shield", {"families": core, "tests": tests}, [
        "The shield knows every danger, so every failure left is a failure to walk.\n\n" + "\n".join(head),
        "\n".join([stats.TEST_HEAD] + [stats.test_row(k, t) for k, t in tests.items()])],
        uses_llm=False, title="Level 10 — getting stuck under a perfect shield")
    rep.save("all_shields", {"families": data, "order": order}, parts, title="Level 10 — all shields with the better body")

    fig, axs = axes(2, width=5)
    for i, b in enumerate(BODIES):
        for k, f in enumerate(FAMILIES4):
            x, s = k + (i - 1) * 0.26, core[f][b]["timeout"]
            axs[0].bar(x, s["mean"] * 100, 0.24, color=["#257de0", "#f47230", "#00b894"][i], label=BODIES[b] if k == 0 else None)
            axs[0].plot([x, x], [v * 100 for v in s["ci95"]], color="#191919", linewidth=1)
            s = data[f][b]["none"]["death"]
            axs[1].bar(x, s["mean"] * 100, 0.24, color=["#257de0", "#f47230", "#00b894"][i])
            axs[1].plot([x, x], [v * 100 for v in s["ci95"]], color="#191919", linewidth=1)
    for ax, title in zip(axs, ("Stuck, with a perfect shield (%)", "Died, with no shield at all (%)")):
        ax.set_xticks(range(len(FAMILIES4)), [FAMILY_LABEL[f].split(" (")[0] for f in FAMILIES4])
        ax.set(title=title)
    finish(fig, rep.figure("bodies", uses_llm=False), "No LLM is involved in this figure", legend_ax=axs[0], ncol=2)
    return {"data": data, "tests": tests, "order": order}
