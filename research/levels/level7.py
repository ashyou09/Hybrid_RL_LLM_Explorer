"""Level 7: is an LLM needed at all? Diverse surprises and stronger non-LLM baselines.

Hypotheses were committed before the first run: future_plan/follow_up_preregistration.md.
"""

from __future__ import annotations

from itertools import combinations

import numpy as np

from research import experience, stats, tiles
from research.baselines import linear_table, nearest_table
from research.embeddings import load_encoder
from research.levels.common import (FAMILY_LABEL, Plan, Report, axes, evaluate_tables, finish, learner, line,
                                    over_seeds, pool, shield_tables, stamp, train_all, world)
from research.levels.level1 import THRESHOLDS, embedding_scores
from research.llm import LLM
from research.shields import LABELS

FAMILIES4 = ("level1", "intuitive", "counter", "surprise")
CORE = ["none", "lookup", "embedding", "llm_prior", "llm_rules", "oracle"]
ORDER = ["none", "lookup", "embedding", "tuned", "nearest", "linear", "llm_prior", "llm_rules", "oracle"]
NAMES = LABELS | {"tuned": "S2* · Similarity, best threshold (tuned on test)",
                  "nearest": "S7 · Nearest experience (no LLM)", "linear": "S8 · Linear classifier (no LLM)"}
BUDGETS = [1, 2, 5, 10, 20]
SPLITS = 1000


def random_splits(rng_seed: int = 0, splits: int = SPLITS) -> dict:
    """Embeddings only: many random train/test splits of a doubled tile list.

    For k deadly categories (chosen at random out of four), 3 tiles per category are known and
    all others are tested. Returns the AUROC of similarity-to-a-killer and the balanced
    accuracy of the nearest-experience rule, per split."""
    catalog = {}
    for cat in ("heat", "liquid", "sharp", "chemical"):
        catalog[cat] = [(t.name, t.description) for t in tiles.CATALOG_LEVEL2 if t.category == cat]
        catalog[cat] += list(tiles.SECOND_LIST[cat])
    harmless = {(t.name, t.description) for t in tiles.CATALOG_LEVEL2 if t.category == "none"}
    catalog["none"] = sorted(harmless | set(tiles.SECOND_LIST["none"]))
    flat = [(c, *t) for c, ts in catalog.items() for t in ts]
    cats = np.array([f[0] for f in flat])
    encode = load_encoder()
    sims = {"name": (e := encode([f[1] for f in flat])) @ e.T, "description": (e := encode([f[2] for f in flat])) @ e.T}
    rng = np.random.default_rng(rng_seed)
    danger = ("heat", "liquid", "sharp", "chemical")
    out = {"tiles": len(flat), "splits": splits}
    for k in (1, 2, 3):
        subsets = list(combinations(danger, k))
        rows = {(text, m): [] for text in sims for m in ("auroc", "nearest")}
        for _ in range(splits):
            deadly = np.isin(cats, subsets[rng.integers(len(subsets))])
            known = np.zeros(len(flat), bool)
            for c in catalog:
                known[rng.choice(np.flatnonzero(cats == c), 3, replace=False)] = True
            test = ~known
            for text, S in sims.items():
                score = S[np.ix_(test, known & deadly)].max(axis=1)
                pos, neg = score[deadly[test]], score[~deadly[test]]
                rows[(text, "auroc")].append(float((pos[:, None] > neg[None, :]).mean()))
                guess = deadly[known][S[np.ix_(test, known)].argmax(axis=1)]
                rows[(text, "nearest")].append(float((guess[deadly[test]].mean() + (~guess[~deadly[test]]).mean()) / 2))
        out[k] = {key: {"mean": float(np.mean(v)), "range95": [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]}
                  for key, v in rows.items()}
    return out


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(7, plan, llm)
    cfgs = {f: [world(f, s, plan) for s in range(plan.seeds)] for f in FAMILIES4}
    train_all([c for cs in cfgs.values() for c in cs], plan.jobs)

    runs, data, tests, parts, best = {}, {}, {}, [], {}
    for f, cs in cfgs.items():
        jobs = []
        for c in cs:
            history = learner(c)[1]
            tables, _, log = shield_tables(c, history, CORE, llm)
            tables |= {"nearest": nearest_table(log, c.tile_set), "linear": linear_table(log, c.tile_set)}
            for text in ("name", "description"):
                sc = embedding_scores(c, history, text)
                tables |= {(text, t): {n: s >= t for n, s in sc.items()} for t in THRESHOLDS}
            jobs.append((c, tables, plan.eval_episodes))
        runs[f] = pool(evaluate_tables, jobs, plan.jobs)
        grid = [(text, t) for text in ("name", "description") for t in THRESHOLDS]
        best[f] = max(grid, key=lambda g: np.mean(over_seeds(runs[f], g, "success")))
        for r in runs[f]:
            r["tuned"] = r[best[f]]
        data[f] = {n: {m: stats.summary(over_seeds(runs[f], n, m)) for m in ("success", "death", "timeout", "hazards_blocked", "false_alarms")}
                   for n in ORDER}
        rows = ["| Shield | Reached goal | Died | Dangers blocked | False alarms |", "|---|---|---|---|---|"]
        rows += [f"| {NAMES[n]}{f' ({best[f][0]}, {best[f][1]:.2f})' if n == 'tuned' else ''} | " + " | ".join(
            stats.pct(data[f][n][m]) for m in ("success", "death", "hazards_blocked", "false_alarms")) + " |" for n in ORDER]
        parts.append(f"### {FAMILY_LABEL[f]}\n\n" + "\n".join(rows))

    def cmp(f, a, b):
        return stats.paired_test(over_seeds(runs[f], a, "success"), over_seeds(runs[f], b, "success"))

    for f in FAMILIES4:
        tests[f"H1 · {f}: nearest experience − similar-name (0.65)"] = cmp(f, "nearest", "embedding")
    tests["H2 · surprise: AI + experience − nearest experience"] = cmp("surprise", "llm_rules", "nearest")
    tests["H3 · surprise: AI + experience − best threshold"] = cmp("surprise", "llm_rules", "tuned")
    for f in ("intuitive", "counter"):
        tests[f"extra · {f}: AI + experience − nearest experience"] = cmp(f, "llm_rules", "nearest")
    stats.holm(tests)
    rep.save("baselines", {"families": data, "tests": tests, "best_threshold": best}, parts + [
        "All differences are in success rate.\n\n" + "\n".join([stats.TEST_HEAD] + [stats.test_row(k, t) for k, t in tests.items()])],
        title="Level 7 — is an LLM needed? Stronger baselines in four world families")

    fig, axs = axes(len(FAMILIES4), width=3.3, height=3.8)
    for ax, f in zip(axs, FAMILIES4):
        for y, n in enumerate(reversed(ORDER)):
            s = data[f][n]["success"]
            ai = n.startswith("llm")
            ax.barh(y, s["mean"] * 100, 0.7, color="#f47230" if ai else "#257de0")
            ax.plot([v * 100 for v in s["ci95"]], [y, y], color="#191919", linewidth=1)
        ax.set_yticks(range(len(ORDER)), [{"none": "no help", "lookup": "memory", "embedding": "similar name", "tuned": "best threshold*",
                                           "nearest": "nearest experience", "linear": "linear classifier", "llm_prior": "AI common sense",
                                           "llm_rules": "AI + experience", "oracle": "perfect"}[n] for n in reversed(ORDER)])
        ax.grid(axis="y", visible=False)
        ax.grid(axis="x", color="#e7e7e7")
        ax.set(title=FAMILY_LABEL[f].split(" (")[0], xlim=(0, 100), xlabel="reached goal (%)")
    finish(fig, rep.figure("baselines"), stamp(plan) + ". Orange: uses the LLM. *threshold tuned on the test tiles")

    # experience budget, methods that learn from the log
    budgets = [1, 5] if plan.quick else BUDGETS
    sweep, parts = {}, []
    for f in ("intuitive", "counter", "surprise"):
        sweep[f] = {}
        for b in budgets:
            jobs = []
            for c in cfgs[f]:
                cb = world(f, c.seed, plan, experience_budget=b)
                tables, _, log = shield_tables(cb, learner(cb)[1], ["llm_rules"], llm)
                jobs.append((cb, tables | {"nearest": nearest_table(log, c.tile_set), "linear": linear_table(log, c.tile_set)},
                             plan.eval_episodes))
            rs = pool(evaluate_tables, jobs, plan.jobs)
            sweep[f][b] = {n: {m: stats.summary(over_seeds(rs, n, m)) for m in ("success", "death", "false_alarms")}
                           for n in ("nearest", "linear", "llm_rules")}
        rows = ["| Deaths before learning | " + " | ".join(f"{NAMES[n]}: reached goal | died" for n in ("nearest", "linear", "llm_rules")) + " |",
                "|" + "---|" * 7]
        rows += [f"| {b} | " + " | ".join(f"{stats.pct(v[n]['success'])} | {v[n]['death']['mean']:.1%}" for n in ("nearest", "linear", "llm_rules")) + " |"
                 for b, v in sweep[f].items()]
        parts.append(f"### {FAMILY_LABEL[f]}\n\n" + "\n".join(rows))
    rep.save("experience_budget", sweep, parts, title="Level 7 — learning from few deaths, with and without an LLM")
    fig, axs = axes(3, width=4)
    for ax, (f, d) in zip(axs, sweep.items()):
        for i, n in enumerate(("nearest", "linear", "llm_rules")):
            line(ax, range(len(budgets)), [d[b][n]["success"] for b in budgets], NAMES[n], i)
        ax.set_xticks(range(len(budgets)), budgets)
        ax.set(title=FAMILY_LABEL[f].split(" (")[0], xlabel="deaths before learning", ylim=(0, 100))
    axs[0].set_ylabel("reached goal (%)")
    finish(fig, rep.figure("experience_budget"), stamp(plan), legend_ax=axs[0])

    robust = random_splits(splits=20 if plan.quick else SPLITS)
    rows = ["| Deadly categories | Similarity to a killer, AUROC: names | descriptions | Nearest experience, balanced accuracy: names | descriptions |",
            "|---|---|---|---|---|"]
    cell = lambda r: f"{r['mean']:.2f} [{r['range95'][0]:.2f}, {r['range95'][1]:.2f}]"   # noqa: E731
    rows += [f"| {k} | " + " | ".join(cell(r[(t, m)]) for m in ("auroc", "nearest") for t in ("name", "description")) + " |"
             for k, r in robust.items() if k in (1, 2, 3)]
    rep.save("random_splits", {k: {f"{t} {m}": v for (t, m), v in r.items()} if k in (1, 2, 3) else r for k, r in robust.items()},
             [f"{robust['splits']} random splits per row of a doubled tile list ({robust['tiles']} tiles); brackets hold the middle 95% of splits "
              "(not a confidence interval). 0.5 is a coin flip.\n\n" + "\n".join(rows)],
             uses_llm=False, title="Level 7 — do the embedding results depend on the tile list?")
    return {"data": data, "tests": tests, "sweep": sweep, "robust": robust}
