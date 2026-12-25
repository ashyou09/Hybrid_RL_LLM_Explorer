"""Tests for the follow-up experiments, Levels 7-10 (tiny runs, no API, no downloads)."""

import numpy as np
import pytest

from research import baselines, tiles
from research.env import BLOCKED, FORWARD, UNKNOWN, TextGridEnv
from research.levels.common import SURPRISE, Plan, RuleBook, play, world
from research.levels.level9 import without
from research.levels.level10 import kendall
from research.llm import LLM
from research.hybrid import HybridStore, HybridWeights, Reader
from research.memory import Memory, Store, Weights, fit
from research.npc import Mind, history, live
from research.qlearning import NEVER, QLearner
from research.seeding import seed_everything
from research.train import as_novice, train
from research.truth import pooled_test
from research.village import SLEEPER_WAKES, Setting, Village


@pytest.fixture
def agent():
    return QLearner(rng=np.random.default_rng(0))


def cfg(family="intuitive", **kw):
    return world(family, 0, Plan(quick=True), **kw)


# ── Level 7 ────────────────────────────────────────────────────
def test_surprise_catalog_is_balanced():
    names = [t.name for t in tiles.CATALOG_SURPRISE]
    shorts = [t.short for t in tiles.CATALOG_SURPRISE]
    assert len(set(names)) == len(names) and len(set(shorts)) == len(shorts)
    for cat in ("heat", "liquid", "sharp", "chemical", "plant", "fabric"):
        for split in ("train", "test"):
            assert len(tiles.tiles(split, cat, "surprise")) == 3
    env = TextGridEnv(cfg("surprise"), split="test")
    assert {t.category for t in env.hazard_pool} == set(SURPRISE)
    second = [n for group in tiles.SECOND_LIST.values() for n, _ in group]
    assert not set(second) & {t.name for t in tiles.CATALOG_LEVEL2 if t.category != "none"}


def fake_encoder(texts):
    """Unit vectors that only know two topics: water words and everything else."""
    wet = [any(w in t for w in ("water", "pond", "stream", "pool", "flood")) for t in texts]
    return np.array([[1.0, 0.0] if w else [0.0, 1.0] for w in wet])


@pytest.mark.parametrize("table", [baselines.nearest_table, baselines.linear_table])
def test_baselines_learn_from_deaths_and_safe_crossings(table, monkeypatch):
    monkeypatch.setattr(baselines, "load_encoder", lambda: fake_encoder)
    log = [{"tile": "shallow puddle", "event": "died_on"}, {"tile": "grass", "event": "walked_safely_on"}]
    got = table(log, "level2")
    assert got["koi pond"] and got["flooded path"] and not got["razor wire"]
    only_deaths = table(log[:1], "level2")
    assert all(only_deaths.values())             # knows nothing but death, so avoids everything


# ── Level 8 ────────────────────────────────────────────────────
def test_pooled_and_guarded_tests_find_the_truth_for_fewer_deaths(agent):
    env = TextGridEnv(cfg(), split="train")
    claims = {"hot": frozenset(t.name for t in tiles.tiles("train", "heat", "level2")),
              "wet": frozenset(t.name for t in tiles.tiles("train", "liquid", "level2"))}
    pooled, _, d1 = pooled_test(env, agent, claims, seed=1)
    guarded, _, d2 = pooled_test(env, agent, claims, seed=1, guard=True)
    assert pooled == guarded == {"hot": True, "wet": False}
    assert d2 <= d1


def test_guard_never_steps_on_known_killers(agent):
    env = TextGridEnv(cfg("counter"), split="train")
    wet = {t.name for t in tiles.tiles("train", "liquid", "level2")}
    claims = {"sharp": frozenset(t.name for t in tiles.tiles("train", "sharp", "level2"))}
    verdict, _, deaths = pooled_test(env, agent, claims, seed=2, guard=True, avoid=wet)
    assert verdict == {"sharp": False} and deaths == 0


# ── Level 9 ────────────────────────────────────────────────────
def village(tmp_path, agent, attack, **kw):
    written, covers = RuleBook(LLM("claude-manual", cache_dir=tmp_path)).fill().tables()
    s = Setting(3, liars=1, attack=attack, **({"rounds": 5, "explore": 4, "evaluate": 1} | kw))
    v = Village(cfg(), agent, written, covers, s, ["heat", "sharp", "chemical"])
    return v, v.run(), written


@pytest.mark.parametrize("attack,lies", [("flip", {"avoid", "safe"}), ("hide", {"avoid"}), ("scare", {"safe"})])
def test_attacks_lie_only_where_they_should(attack, lies, tmp_path, agent):
    v, _, written = village(tmp_path, agent, attack)
    truth = {r["if"]: r["then"] for (t, died), r in written.items()
             if died == (tiles.get(t).category in ("heat", "sharp", "chemical"))}
    for p in v.board:
        if v.agents[p.source].liar:
            assert (p.then != truth[p.condition]) == (truth[p.condition] in lies)
        else:
            assert p.then == truth[p.condition]


def test_sleeper_retracts_and_then_lies(tmp_path, agent):
    v, _, _ = village(tmp_path, agent, "sleeper")
    mine = [p for p in v.board if v.agents[p.source].liar]
    assert mine and all(p.round >= SLEEPER_WAKES for p in mine)
    assert not v.lies("avoid", SLEEPER_WAKES - 1) and v.lies("avoid", SLEEPER_WAKES)


def test_message_sizes_and_ablated_weights(tmp_path, agent):
    _, r, _ = village(tmp_path, agent, "flip", keep_logs=True)
    assert r["size_logs"] >= r["size_logs_zip"] > r["size_counts_zip"] > 0
    assert abs(r["size_logs"] - r["raw_log_bytes"]) / r["size_logs"] < 0.05       # the estimate of Level 6
    for term in ("past", "topic", "depth", "recent"):
        w = without(term)
        assert sum(w) == pytest.approx(1) and w.count(0.0) == 1


# ── Level 10 ───────────────────────────────────────────────────
def test_novice_view_hides_names_and_blocks_killers():
    view = {"front": "red lava", "left": "wall"}
    seen, mask = as_novice(view, set())
    assert seen["front"] == UNKNOWN and mask is None
    seen, mask = as_novice(view, {"red lava"})
    assert seen["front"] == BLOCKED and mask[FORWARD] is False
    assert as_novice({"front": "wall"}, {"red lava"}) == ({"front": "wall"}, None)


def test_shield_aware_training_leaves_the_default_alone():
    base, aware = cfg(train_episodes=60), cfg(train_episodes=60, shielded_share=0.5)
    a, h = train(base, seed_everything(0))
    b, _ = train(aware, seed_everything(0))
    assert not any(s.startswith((UNKNOWN, BLOCKED)) for s in a.q)
    blocked = [v for s, v in b.q.items() if s.startswith(BLOCKED)]
    assert blocked and all(v[FORWARD] == NEVER for v in blocked)
    assert train(base, seed_everything(0))[1] == h


def test_blocked_tile_can_be_shown_as_something_else(agent):
    env = TextGridEnv(cfg(), split="test")
    seen = []
    act = agent.act
    agent.act = lambda s, e, m=None: seen.append((s.split("|")[0], m)) or act(s, e, m)
    play(env, agent, 3, lambda t, _: True, blind=True, show_block=BLOCKED)
    assert any(name == BLOCKED for name, _ in seen)
    assert all((name == BLOCKED) == (mask is not None) for name, mask in seen)


def test_kendall():
    assert kendall([1, 2, 3], [4, 5, 6]) == 1 and kendall([1, 2, 3], [6, 5, 4]) == -1


# ── Level 11 ───────────────────────────────────────────────────
KEY = {"lava": np.array([1.0, 0.0]), "embers": np.array([0.9, 0.435889894]), "pond": np.array([0.0, 1.0])}


def store(**kw):
    return Store(KEY, Weights(sim=20, time=1, surprise=1, trust=4, gain=4), **kw)


def test_attention_recalls_similar_memories_and_trusts_the_newer_one():
    s = store()
    assert s.danger(["embers"], 0)[0] == 0                       # no memory, no fear
    s.experience("lava", 1, 0)
    s.experience("pond", -1, 0)
    assert s.danger(["embers"], 1)[0] > 0.5 > s.danger(["pond"], 1)[0]
    s.experience("lava", -1, 300)                                # the world changed
    assert s.danger(["lava"], 300)[0] < 0.5


def test_forgetting_and_merging():
    s = store(slots=2)
    for t, (tile, v) in enumerate([("lava", 1), ("pond", -1), ("pond", -1)]):
        s.experience(tile, v, t)
    assert [m.tile for m in s.items] == ["pond", "pond"]         # the oldest was dropped, danger forgotten
    s = store(slots=2, merge=True)
    for t, (tile, v) in enumerate([("lava", 1), ("pond", -1), ("pond", -1)]):
        s.experience(tile, v, t)
    assert {(m.tile, m.time) for m in s.items} == {("lava", 0), ("pond", 2)}


def test_a_contradicted_sender_loses_trust_and_influence():
    s = store()
    s.add(Memory("lava", -1, 0, 0.5, source=3), 0)
    before = s.trust(3)
    s.experience("lava", 1, 1)
    assert s.trust(3) < before and s.trust(-1) == 1.0
    s.add(Memory("pond", 1, 1, 0.5, source=3), 1)
    s.recall = "nearest"
    assert s.danger(["pond"], 1)[0] == 1.0
    s.recall = "nearest+trust"
    assert s.danger(["pond"], 1)[0] == 1.0                       # nearest trusted memory left is lava
    s.experience("pond", -1, 2)
    assert s.danger(["pond"], 2)[0] == 0.0


def test_fit_finds_that_similarity_matters():
    rng = np.random.default_rng(0)
    cases = []
    for _ in range(200):
        F = np.stack([rng.random(6), -rng.random(6), rng.random(6), np.zeros(6)], axis=1)
        v = rng.choice([-1.0, 1.0], 6)
        cases.append((F[None], v, np.array([v[F[:, 0].argmax()] > 0])))
    w, loss = fit(cases)
    assert w.sim > 10 and loss < 0.4


def test_world_change_swaps_one_category_and_fresh_tiles_are_new():
    before, after = history(np.random.default_rng(1))
    assert len(before) == len(after) == 3 and len(set(before) & set(after)) == 2
    old = {t.name for s in ("level1", "level2", "surprise") for t in tiles.TILE_SETS[s]}
    assert not old & {t.name for t in tiles.CATALOG_FRESH}


def test_life_runs_and_conditions_are_paired(agent):
    key = {t.name: np.eye(80)[i] for i, t in enumerate(tiles.CATALOG_SURPRISE)}
    mind = Mind(npcs=5, liars=2, share="attended", episodes=40, exam=2)
    a = live(cfg("surprise"), agent, key, Weights(), mind, 0)
    assert a == live(cfg("surprise"), agent, key, Weights(), mind, 0)
    assert len(a["curve"]) == 2


# ── Level 12 ───────────────────────────────────────────────────
def hybrid(recall="attention", weights=None, **kw):
    index = {"lava": 0, "embers": 1, "pond": 2}
    reader = Reader({(t, d): ("wet" if t == "pond" else "hot") for t in index for d in (True, False)},
                    {"hot": np.array([True, True, False]), "wet": np.array([False, False, True])}, index,
                    {"lava": True, "embers": True, "pond": False})
    key = {"lava": np.array([1.0, 0.0]), "embers": np.array([0.0, 1.0]), "pond": np.array([0.28, 0.96])}    # embers look like a pond
    return HybridStore(key, weights or HybridWeights(sim=10, time=1, surprise=0, trust=4, gain=4, meaning=20), recall, reader=reader, **kw)


def test_a_rule_reaches_tiles_that_similarity_misses():
    plain, s = hybrid(reads="random"), hybrid(reads="all")
    for x in (plain, s):
        x.experience("lava", 1, 0)
        x.experience("pond", -1, 0)
    assert plain.danger(["embers"], 1)[0] < 0.5 < s.danger(["embers"], 1)[0]
    plain.end_round(1)                                            # now the LLM has read both memories
    assert plain.n_reads == 2 and plain.danger(["embers"], 1)[0] > 0.5


def test_rules_lose_trust_when_the_world_contradicts_them():
    s = hybrid(reads="all")
    s.experience("lava", 1, 0)
    s.experience("embers", -1, 10)
    assert s.items[0].checks == {"embers": False}
    F, _ = s.features(["pond", "lava", "embers"], 10)
    assert F[1, 0, 4] == 0.5 and F[2, 0, 4] == 1.0                # a tile's own outcome does not count for itself


def test_llm_only_minds():
    for recall in ("rules", "rules+trust", "rules, vote"):
        s = hybrid(recall, reads="all")
        assert list(s.danger(["lava", "pond"], 0)) == [1, 0]      # common sense
        s.experience("pond", 1, 0)
        assert s.danger(["pond"], 1)[0] == 1
    liar = hybrid("rules+trust", reads="all")
    liar.record[3] = [0, 5]
    liar.add(Memory("pond", 1, 0, 1.0, 3), 0)
    assert liar.danger(["pond"], 1)[0] == 0                       # ignored: this sender was always wrong


def test_misreading_flips_about_the_requested_share():
    r = Reader({}, {f"c{i}": np.zeros(500, bool) for i in range(4)}, {str(i): i for i in range(500)}, {})
    wrong = np.mean([c.mean() for c in r.misreading(0.2, 1).covers.values()])
    assert 0.16 < wrong < 0.24 and r.misreading(0.0, 1) is r


def test_fit_learns_to_listen_only_to_a_good_reader():
    rng = np.random.default_rng(0)

    def cases(noise):
        out = []
        for _ in range(300):
            truth = rng.random() < 0.5
            v = np.array([1.0, -1.0])
            covers = (v > 0) == truth
            covers = covers ^ (rng.random(2) < noise)
            out.append((np.concatenate([rng.random((1, 2, 1)) * 0.1, np.zeros((1, 2, 3)), covers[None, :, None].astype(float)], axis=2), v, np.array([truth])))
        return out
    good, bad = (fit(cases(n), HybridWeights())[0].meaning for n in (0.0, 0.5))
    assert good > 3 > 1.5 > bad


def memory_with(forget, slots=2):
    key = {"a": np.array([1.0, 0.0]), "b": np.array([0.0, 1.0]), "c": np.array([0.7, 0.7])}
    return Store(key, Weights(), slots=slots, forget=forget)


def test_forgetting_safe_events_first_keeps_the_deaths():
    s = memory_with("safe")
    for t, (tile, v) in enumerate([("a", 1), ("b", -1), ("c", -1)]):
        s.experience(tile, v, t)
    assert [(m.tile, m.value) for m in s.items] == [("a", 1), ("c", -1)]


def test_least_recently_used_keeps_a_memory_that_was_recalled():
    s = memory_with("unused")
    s.add(Memory("a", 1, 0, 1.0), 0)
    s.add(Memory("b", -1, 1, 1.0), 1)
    s.experience("a", 1, 5)                       # recalls the first memory, so the second one goes
    assert [m.tile for m in s.items] == ["a", "a"]


def test_majority_of_nearest():
    key = {t: np.array([np.cos(x), np.sin(x)]) for t, x in dict(q=0, a=.1, b=.2, c=.3, d=2, e=2.1, f=3).items()}
    s = Store(key, Weights(), "knn")
    for t, v in dict(a=1, b=1, c=1, d=-1, e=-1, f=-1).items():
        s.items.append(Memory(t, v, 0, 1.0))
    assert s.danger(["q", "f"], 1).tolist() == [1, 0]


def test_two_strikes_drop_a_rule():
    s = hybrid("rules, strikes", reads="all")
    s.experience("lava", 1, 0)
    assert s.danger(["embers"], 1)[0] == 1
    s.items[0].checks = {"embers": False}
    assert s.danger(["pond"], 1)[0] == 0 and s.danger(["embers"], 1)[0] == 1
    s.items[0].checks = {"embers": False, "x": False}
    s.reader.fears["embers"] = False
    assert s.danger(["embers"], 1)[0] == 0


def test_large_models_are_judged_as_registered():
    from research.levels import large_models as lm
    ideal = lm.saved(12, "hybrid", "claude-manual")
    assert abs(lm.predicted(ideal, 0.0) - lm.gain(ideal).mean()) < 1e-12
    middle = (lm.gain(ideal, 0.1).mean() + lm.gain(ideal, 0.2).mean()) / 2
    assert abs(lm.predicted(ideal, 0.15) - middle) < 1e-12                  # straight lines between the points
    tests = lm.better({"worse": {"diff": -0.1, "p": 0.001}, "better": {"diff": 0.1, "p": 0.002}, "unsure": {"diff": 0.1, "p": 0.2}})
    assert [tests[k]["holds"] for k in ("worse", "better", "unsure")] == [False, True, False]
    assert "waiting" in lm.report({"tests": {}, "curve": {}, "G-H4": None})


def test_second_wording_changes_only_the_rule_question(tmp_path):
    from research.levels.common import ACCEPT_HINT
    asked = {}
    for hint in ("", ACCEPT_HINT):
        llm = LLM("claude-manual", cache_dir=tmp_path / str(len(hint)))
        reader = Reader.ask(llm, world("surprise", 0, Plan()), hint)
        asked[hint] = {v["prompt"] for v in llm._cache.values()}
        assert len(reader.conditions) == 40
    rule = {h: {p for p in ps if "SINGLE EXPERIENCE" in p} for h, ps in asked.items()}
    assert asked[""] - rule[""] == asked[ACCEPT_HINT] - rule[ACCEPT_HINT]          # the other questions stay the same
    assert {p.replace(ACCEPT_HINT, "") for p in rule[ACCEPT_HINT]} == rule[""]
    assert all(ACCEPT_HINT in p for p in rule[ACCEPT_HINT])
    names = [t.name for c in ("surprise", "fresh") for t in tiles.TILE_SETS[c]]
    assert not any(n in ACCEPT_HINT for n in names)                                # the hint names no tile
