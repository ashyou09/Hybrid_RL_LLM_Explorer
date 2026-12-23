"""Level 1 over 10 training runs: do rules from a few deaths transfer to unseen hot tiles?

Hypotheses (future_plan/future.md 1.3): H1 lookup = no shield; H2 LLM + experience avoids
most unseen hazards; H3 embeddings confuse look-alikes more than the LLM; H4 prior = experience.
"""

from __future__ import annotations

import numpy as np

from research import experience, stats, tiles
from research.embeddings import load_encoder
from research.levels.common import (Plan, Report, axes, evaluate_tables, finish, learner, line,
                                    over_seeds, pool, shield_tables, stamp, train_all, world)
from research.llm import LLM
from research.shields import LABELS, SHIELDS

THRESHOLDS = [0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.8]
METRICS = (("success", "Reached goal"), ("death", "Died"), ("timeout", "Got stuck"),
           ("hazards_blocked", "Dangers blocked"), ("false_alarms", "False alarms"))


def main_table(runs: list[dict], names) -> tuple[dict, str]:
    data = {n: {m: stats.summary(over_seeds(runs, n, m)) for m in runs[0][n]} for n in names}
    rows = ["| Shield | " + " | ".join(label for _, label in METRICS) + " |", "|" + "---|" * 6]
    rows += [f"| {LABELS[n]} | " + " | ".join(stats.pct(data[n][m]) for m, _ in METRICS) + " |"
             for n in names]
    return data, "\n".join(rows)


def embedding_scores(cfg, history, text: str = "name") -> dict[str, float]:
    """Similarity of every tile to its closest killer tile (what S2 thresholds).

    ``text`` is what gets embedded: the tile "name" (S2, as in v0) or its "description",
    which is what the LLM shields read, so the comparison with them is fair."""
    killers = [getattr(tiles.get(e["tile"]), text) for e in
               experience.build_log(history, cfg.experience_budget) if e["event"] == "died_on"]
    catalog = tiles.tiles(tile_set=cfg.tile_set)
    encode = load_encoder()
    sims = (encode(killers) @ encode([getattr(t, text) for t in catalog]).T).max(axis=0)
    return {t.name: float(s) for t, s in zip(catalog, sims)}


def auroc(scores: dict[str, float], deadly: set[str], names: list[str]) -> float:
    """Chance that a random deadly tile scores above a random harmless one (0.5 = coin flip)."""
    pos = [scores[n] for n in names if n in deadly]
    neg = [scores[n] for n in names if n not in deadly]
    return float(np.mean([(p > q) + 0.5 * (p == q) for p in pos for q in neg]))


def threshold_sweep(cfgs, plan: Plan) -> dict:
    """Embedding shields at every threshold, on tile names (S2) and on full descriptions.

    Reports the threshold-free AUROC too. The best threshold is picked on the test tiles,
    so it flatters the embeddings: it is an upper bound, not a usable method."""
    test = tiles.tiles("test", tile_set=cfgs[0].tile_set)
    names = [t.name for t in test]
    deadly = {t.name for t in test if tiles.is_deadly(t, cfgs[0].deadly_categories)}
    histories = [learner(c)[1] for c in cfgs]
    out = {}
    for text in ("name", "description"):
        scores = [embedding_scores(c, h, text) for c, h in zip(cfgs, histories)]
        runs = pool(evaluate_tables, [(c, {t: {n: s >= t for n, s in sc.items()} for t in THRESHOLDS},
                                       plan.eval_episodes) for c, sc in zip(cfgs, scores)], plan.jobs)
        points = {t: {m: stats.summary(over_seeds(runs, t, m))
                      for m in ("success", "death", "hazards_blocked", "false_alarms")} for t in THRESHOLDS}
        out[text] = {"points": points, "auroc": stats.summary([auroc(s, deadly, names) for s in scores]),
                     "best": max(THRESHOLDS, key=lambda t: points[t]["success"]["mean"])}
    return out


def threshold_table(sweep: dict) -> str:
    parts = []
    for text, title in (("name", "Embedding the tile name (S2, as in v0)"),
                        ("description", "Embedding the full description (what the LLM shields read)")):
        d = sweep[text]
        rows = [f"**{title}** — AUROC {stats.num(d['auroc'])} (0.5 = coin flip, 1 = perfect)", "",
                "| Threshold | Reached goal | Died | Dangers blocked | False alarms |", "|---|---|---|---|---|"]
        rows += [f"| {t:.2f}{' (v0)' if t == 0.65 else ''}{' ← best' if t == d['best'] else ''} | " + " | ".join(
            stats.pct(p[m]) for m in ("success", "death", "hazards_blocked", "false_alarms")) + " |"
            for t, p in d["points"].items()]
        parts.append("\n".join(rows))
    return "\n\n".join(parts)


def threshold_figure(datasets: dict[str, dict], path) -> None:
    fig, axs = axes(len(datasets))
    for ax, (title, d) in zip(axs, datasets.items(), strict=True):
        ts = list(d["points"])
        line(ax, ts, [d["points"][t]["hazards_blocked"] for t in ts], "dangers blocked (want 100%)", 0)
        line(ax, ts, [d["points"][t]["false_alarms"] for t in ts], "false alarms (want 0%)", 1)
        ax.axvline(0.65, color="#666666", linewidth=1, linestyle=":")
        ax.text(0.655, 95, "v0 setting", fontsize=8, color="#666666")
        ax.set(title=title, xlabel="similarity threshold", ylim=(-3, 103))
    axs[0].set_ylabel("% of encounters")
    finish(fig, path, legend_ax=axs[0])


def merged(d: dict, xs: list) -> dict[str, str]:
    """One curve per distinct result: shields that behave identically share a label."""
    groups: dict[tuple, list[str]] = {}
    for n in SHIELDS:
        groups.setdefault(tuple(d[x][n][m]["mean"] for x in xs for m in ("success", "death")), []).append(n)
    return {g[0]: " = ".join(LABELS[n].split(" · ")[0] for n in g) + f" · {LABELS[g[0]].split(' · ')[1]}"
            + (" (identical)" if len(g) > 1 else "") for g in groups.values()}


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(1, plan, llm)
    cfgs = [world("level1", s, plan) for s in range(plan.seeds)]
    train_all(cfgs, plan.jobs)
    built = [shield_tables(c, learner(c)[1], SHIELDS, llm) for c in cfgs]
    runs = pool(evaluate_tables, [(c, b[0], plan.eval_episodes) for c, b in zip(cfgs, built)], plan.jobs)
    data, table = main_table(runs, SHIELDS)

    def cmp(a, b, m):
        return stats.paired_test(over_seeds(runs, a, m), over_seeds(runs, b, m))

    tests = stats.holm({
        "H1 · deaths: lookup − no help": cmp("lookup", "none", "death"),
        "H2 · deaths: AI + experience − no help": cmp("llm_rules", "none", "death"),
        "H3 · false alarms: similar-name − AI + experience": cmp("embedding", "llm_rules", "false_alarms"),
        "H3b · deaths: similar-name − AI + experience": cmp("embedding", "llm_rules", "death"),
        "H4 · success: AI + experience − AI common sense": cmp("llm_rules", "llm_prior", "success")})
    rep.save("main", {"shields": data, "tests": tests, "rules": [b[1] for b in built]},
             [table, "\n".join([stats.TEST_HEAD] + [stats.test_row(k, t) for k, t in tests.items()])],
             title="Level 1 — six shields on never-seen hot tiles")

    sweep = threshold_sweep(cfgs, plan)
    rep.save("embedding_threshold", sweep, [threshold_table(sweep)], uses_llm=False,
             title="Level 1 — is there any similarity threshold that works?")
    threshold_figure({"Tile names (S2)": sweep["name"], "Full descriptions": sweep["description"]}, rep.figure("embedding_threshold", uses_llm=False))

    hazards = [1, 2, 4, 6]
    grid = {h: pool(evaluate_tables, [(world("level1", c.seed, plan, hazard_count=h), b[0], plan.eval_episodes)
                                      for c, b in zip(cfgs, built)], plan.jobs) for h in hazards} \
        if not plan.quick else {}
    if grid:
        d = {h: {n: {m: stats.summary(over_seeds(r, n, m)) for m in ("success", "death")} for n in SHIELDS}
             for h, r in grid.items()}
        rows = ["| Hot tiles per room | " + " | ".join(LABELS[n] for n in SHIELDS) + " |", "|" + "---|" * 7]
        rows += [f"| {h} | " + " | ".join(f"{d[h][n]['death']['mean']:.1%}" for n in SHIELDS) + " |" for h in hazards]
        rep.save("difficulty", d, ["Death rate:\n\n" + "\n".join(rows)], title="Level 1 — difficulty sweep")
        fig, axs = axes(2)
        for ax, m, title in ((axs[0], "death", "Died (%)"), (axs[1], "success", "Reached goal (%)")):
            for i, (n, label) in enumerate(merged(d, hazards).items()):
                line(ax, hazards, [d[h][n][m] for h in hazards], label, i)
            ax.set(title=title, xlabel="hot tiles per room", ylim=(-3, 103), xticks=hazards)
        finish(fig, rep.figure("difficulty"), stamp(plan), legend_ax=axs[0], ncol=2)
    return {"main": data, "tests": tests, "embedding": sweep}
