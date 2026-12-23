"""Level 3: does testing rules against reward stop wrong rules from being used?

The novice's memory holds one rule per tile the learner met (10 deaths of experience).
Noise flips each rule's verdict with probability p ("campfire: safe", "grass: avoid"),
which models hallucinated or corrupted memory (research doc E6 = 10%, E7 = 30%).
"""

from __future__ import annotations

import numpy as np

from research import experience, stats, tiles
from research.env import TextGridEnv
from research.levels.common import (FAMILIES, FAMILY_LABEL, Plan, Report, RuleBook, axes, body, eval_seed,
                                    finish, learner, line, names_of, over_seeds, play, pool, rates, stamp,
                                    train_all, world)
from research.llm import LLM
from research.truth import MYTH, VERIFIED, outcome_test, return_test, state_of_claim, vote

NOISE = [0.0, 0.1, 0.3, 0.5]
PAIRS = [10, 20, 40, 80, 160]
MEMORIES = 10        # independent noisy memories per training run and noise level
ROUNDS = 10          # reports per rule, for the Myth-archive count
CONDITIONS = ("none", "unverified", "filter", "filter+repair")
LABEL = {"none": "S0 · No rules", "unverified": "Rules used as received", "filter": "S5 · Truth Filter",
         "filter+repair": "S5 + repair (a Myth's opposite is adopted)"}


def _simulate(job) -> dict:
    cfg, memory, covers, plan = job
    agent = body(cfg)
    deadly, decoys = names_of(cfg)
    probe_env, test_env = TextGridEnv(cfg, split="train"), TextGridEnv(cfg, split="test")
    truth = {c: float(np.mean([t in deadly for t in cov])) > 0.5 for c, cov in covers.items() if cov}

    # how good and how expensive is each way of testing a claim?
    tested, methods = {}, {}
    pairs_grid = PAIRS[:1] if plan.quick else PAIRS
    for k, (cond, right) in enumerate(sorted(truth.items())):
        seed = cfg.seed * 100 + k
        tested[cond] = outcome_test(probe_env, agent, covers[cond], seed)
        for name, t in [("outcome", tested[cond])] + \
                [(f"return-{p}", return_test(probe_env, agent, covers[cond], seed, p)) for p in pairs_grid]:
            m = methods.setdefault(name, {"right": [], "wrong": [], "undecided": [], "episodes": [], "deaths": []})
            m["right"].append(t.deadly == right)
            m["wrong"].append(t.deadly is not None and t.deadly != right)
            m["undecided"].append(t.deadly is None)
            m["episodes"].append(t.episodes)
            m["deaths"].append(t.deaths)
    methods = {n: {k: float(np.mean(v)) for k, v in m.items()} for n, m in methods.items()}

    # noisy memories, used with and without the filter
    out = {}
    memories = 1 if plan.quick else MEMORIES
    per_memory = max(5, plan.eval_episodes // memories)
    for noise in NOISE:
        eps = {c: [] for c in CONDITIONS}
        used_wrong = {c: [] for c in CONDITIONS}
        tests_archive = tests_plain = 0
        for m in range(memories):
            rng = np.random.default_rng([cfg.seed, int(noise * 100), m])
            flip = rng.random(len(memory)) < noise
            noisy = [(r["if"], {"avoid": "safe", "safe": "avoid"}[r["then"]] if f else r["then"])
                     for r, f in zip(memory, flip)]
            state = {(c, then): state_of_claim(then, tested[c]) for c, then in noisy if c in tested}
            kept = [cl for cl in noisy if state.get(cl) == VERIFIED]
            repaired = kept + [(c, "safe" if then == "avoid" else "avoid")
                               for c, then in noisy if state.get((c, then)) == MYTH]
            for name, claims in (("none", []), ("unverified", noisy), ("filter", kept), ("filter+repair", repaired)):
                used_wrong[name].append(np.mean([(then == "avoid") != truth.get(c, False) for c, then in claims])
                                        if claims else 0.0)
                table = {t.name: vote([(then, 1.0) for c, then in claims if t.name in covers[c]])
                         for t in tiles.TILE_SETS[cfg.tile_set]}
                eps[name] += [play(test_env, agent, eval_seed(cfg.seed, m * per_memory + i),
                                   lambda t, _, tb=table: tb[t], blind=True) for i in range(per_memory)]
            # the same sources keep reporting: how many tests does the archive save?
            seen = set()
            for _ in range(ROUNDS):
                again = rng.random(len(memory)) < noise
                claims = [(r["if"], r["then"], bool(f)) for r, f in zip(memory, again)]
                tests_plain += len(claims)
                tests_archive += len(set(claims) - seen)
                seen |= set(claims)
        out[noise] = {c: rates(eps[c], deadly, decoys) | {"wrong_rules_used": float(np.mean(used_wrong[c]))}
                      for c in CONDITIONS}
        out[noise]["archive"] = {"with": tests_archive / memories, "without": tests_plain / memories}
    return {"methods": methods, "noise": out}


def run(plan: Plan) -> dict:
    llm = LLM(plan.provider, plan.model)
    rep = Report(3, plan, llm)
    cfgs = {f: [world(f, s, plan, experience_budget=10) for s in range(plan.seeds)] for f in FAMILIES}
    train_all([c for cs in cfgs.values() for c in cs], plan.jobs)
    book = RuleBook(llm)
    jobs = []
    for f, cs in cfgs.items():
        for c in cs:
            log = experience.build_log(learner(c)[1], c.experience_budget)
            memory = [book.write(e["tile"], e["event"] == "died_on") for e in log if e["tile"]]
            jobs.append((c, memory, book.covers, plan))
    flat = pool(_simulate, jobs, plan.jobs)
    runs = {f: flat[i * plan.seeds:(i + 1) * plan.seeds] for i, f in enumerate(FAMILIES)}

    # A. how to test a claim
    methods = {f: {n: {k: stats.summary([r["methods"][n][k] for r in rs]) for k in rs[0]["methods"][n]}
                   for n in rs[0]["methods"]} for f, rs in runs.items()}
    parts = []
    for f in FAMILIES:
        rows = ["| Test | Right verdict | Wrong verdict | Undecided (Rumor) | Probe episodes per claim | Deaths per claim |",
                "|---|---|---|---|---|---|"]
        for n, m in methods[f].items():
            label = "outcome: step on it and watch" if n == "outcome" else f"return: {n.split('-')[1]} paired episodes"
            rows.append(f"| {label} | " + " | ".join(stats.pct(m[k]) for k in ("right", "wrong", "undecided")) +
                        f" | {stats.num(m['episodes'], 1)} | {stats.num(m['deaths'], 1)} |")
        parts.append(f"### {FAMILY_LABEL[f]}\n\n" + "\n".join(rows))
    rep.save("verification_methods", methods, parts, title="Level 3 — how should a rule be tested?")

    # B. noisy memory
    data, tests, parts = {}, {}, []
    for f, rs in runs.items():
        data[f] = {p: {c: {m: stats.summary([r["noise"][p][c][m] for r in rs])
                           for m in ("success", "death", "timeout", "false_alarms", "wrong_rules_used")}
                       for c in CONDITIONS} for p in NOISE}
        rows = ["| Wrong rules in memory | Condition | Reached goal | Died | False alarms | Wrong rules among those used |",
                "|---|---|---|---|---|---|"]
        rows += [f"| {p:.0%} | {LABEL[c]} | " + " | ".join(stats.pct(data[f][p][c][m]) for m in
                 ("success", "death", "false_alarms", "wrong_rules_used")) + " |" for p in NOISE for c in CONDITIONS]
        parts.append(f"### {FAMILY_LABEL[f]}\n\n" + "\n".join(rows))
        for p in (0.1, 0.3):
            for c in ("filter", "filter+repair"):
                tests[f"{f}, {p:.0%} noise, success: {LABEL[c]} − as received"] = stats.paired_test(
                    over_seeds([r["noise"][p] for r in rs], c, "success"),
                    over_seeds([r["noise"][p] for r in rs], "unverified", "success"))
    stats.holm(tests)
    archive = {f: {p: {k: stats.summary([r["noise"][p]["archive"][k] for r in rs]) for k in ("with", "without")}
                   for p in NOISE} for f, rs in runs.items()}
    arch_rows = ["| World | Wrong rules | Tests without archive | Tests with archive | Saved |", "|---|---|---|---|---|"]
    arch_rows += [f"| {f} | {p:.0%} | {a['without']['mean']:.0f} | {a['with']['mean']:.1f} | "
                  f"{1 - a['with']['mean'] / a['without']['mean']:.0%} |" for f in FAMILIES for p, a in archive[f].items()]
    rep.save("noisy_memory", {"families": data, "tests": tests, "archive": archive},
             parts + ["\n".join([stats.TEST_HEAD] + [stats.test_row(k, t) for k, t in tests.items()]),
                      f"### Myth archive: tests needed when every rule is reported {ROUNDS} times\n\n" + "\n".join(arch_rows)],
             title="Level 3 — noisy memories with and without the Truth Filter")
    fig, axs = axes(2)
    for ax, f in zip(axs, FAMILIES):
        for i, c in enumerate(CONDITIONS):
            line(ax, [p * 100 for p in NOISE], [data[f][p][c]["success"] for p in NOISE], LABEL[c], i)
        ax.set(title=FAMILY_LABEL[f], xlabel="wrong rules in memory (%)", ylim=(0, 100))
    axs[0].set_ylabel("reached goal (%)")
    finish(fig, rep.figure("noisy_memory"), stamp(plan), legend_ax=axs[0], ncol=2)
    return {"methods": methods, "noise": data, "tests": tests}
