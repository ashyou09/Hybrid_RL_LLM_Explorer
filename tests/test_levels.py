"""Pipeline tests for the multi-seed level experiments (tiny runs, no API, no downloads)."""

import json

import numpy as np
import pytest

from research import standin, stats, tiles
from research.config import Config
from research.env import TextGridEnv
from research.levels import common
from research.levels.common import FAMILIES, Plan, RuleBook, play, world
from research.llm import LLM
from research.qlearning import QLearner
from research.truth import MYTH, RUMOR, VERIFIED, Test as Verdict, outcome_test, required_streak, state_of_claim, vote
from research.village import Packet, Setting, Village, trust


@pytest.fixture
def llm(tmp_path):
    return LLM("claude-manual", cache_dir=tmp_path)


@pytest.fixture
def agent():
    return QLearner(rng=np.random.default_rng(0))        # untrained: random walk


def cfg(family="intuitive", **kw):
    return world(family, 0, Plan(quick=True), **kw)


# ── catalog and worlds ─────────────────────────────────────────
def test_level2_catalog_is_balanced_and_level1_is_untouched():
    assert len(tiles.CATALOG) == 13
    names = [t.name for t in tiles.CATALOG_LEVEL2]
    shorts = [t.short for t in tiles.CATALOG_LEVEL2]
    assert len(set(names)) == len(names) and len(set(shorts)) == len(shorts)
    for cat in ("heat", "liquid", "sharp", "chemical"):
        for split in ("train", "test"):
            assert len(tiles.tiles(split, cat, "level2")) == 3
    assert not any(ch.isdigit() for t in tiles.CATALOG_LEVEL2 for ch in t.name + t.description)
    assert all(t.color in tiles.COLORS for t in tiles.CATALOG_LEVEL2)


@pytest.mark.parametrize("family", list(FAMILIES))
def test_family_decides_what_kills(family):
    env = TextGridEnv(cfg(family), split="test")
    assert {t.category for t in env.hazard_pool} == set(FAMILIES[family])
    assert not {t.category for t in env.safe_pool} & set(FAMILIES[family])


# ── stand-in ───────────────────────────────────────────────────
def test_standin_covers_the_catalog_and_refuses_to_guess(llm):
    assert {t.name for ts in tiles.TILE_SETS.values() for t in ts} <= set(standin.KIND_OF)
    with pytest.raises(KeyError):
        standin.reply("something else")
    with pytest.raises(KeyError):
        standin.reply("TILE TO JUDGE: unknown thing — x")


def test_standin_lets_experience_override_common_sense(llm):
    log = [{"id": "E1", "event": "died_on", "tile": "garden pond", "description": "d", "count": 1},
           {"id": "E2", "event": "walked_safely_on", "tile": "campfire", "description": "d", "count": 1}]
    from research.rules import reflect
    from research.shields import make_shield
    prior = make_shield("llm_prior", Config(), log, llm=llm)
    ours = make_shield("llm_rules", Config(), log, reflect(log, llm), llm)
    assert prior.judge("molten rock").dangerous and not prior.judge("koi pond").dangerous
    assert ours.judge("koi pond").dangerous and not ours.judge("molten rock").dangerous
    assert ours.judge("razor wire").dangerous              # no experience of sharp things: common sense


def test_rulebook_writes_and_matches(llm):
    book = RuleBook(llm)
    r = book.write("campfire", True)
    assert r["then"] == "avoid" and "molten rock" in book.covers[r["if"]]
    assert "red carpet" not in book.covers[r["if"]]
    assert book.write("grass", False)["then"] == "safe"


# ── statistics ─────────────────────────────────────────────────
def test_sign_flip_test_is_exact():
    assert stats.paired_test([1] * 10, [0] * 10)["p"] == pytest.approx(2 / 1024)
    assert stats.paired_test([1, 2], [1, 2])["p"] == 1.0


def test_holm_is_monotone_and_never_smaller():
    t = stats.holm({"a": {"p": 0.01}, "b": {"p": 0.04}, "c": {"p": 0.03}})
    assert t["a"]["p_holm"] == pytest.approx(0.03)
    assert t["c"]["p_holm"] == pytest.approx(0.06) and t["b"]["p_holm"] == pytest.approx(0.06)


# ── playing and testing claims ─────────────────────────────────
def test_play_is_deterministic_and_shield_stops_deaths(agent):
    c = cfg()
    env = TextGridEnv(c, split="test")
    deadly, _ = common.names_of(c)
    a, b = play(env, agent, 5, blind=True), play(env, agent, 5, blind=True)
    assert a == b
    assert all(play(env, agent, i, lambda t, _: t in deadly, blind=True).outcome != "died" for i in range(20))


def test_blind_agent_ignores_what_its_q_table_knows_about_a_tile(agent):
    env = TextGridEnv(cfg(), split="train")
    before = [play(env, agent, i, blind=True).outcome for i in range(5)]
    for d in ("ahead", "left", "right", "behind"):
        agent.q[f"red lava|open|open|{d}|F|moving"] = np.array([9.0, 0.0, 0.0])
    assert [play(env, agent, i, blind=True).outcome for i in range(5)] == before


def test_outcome_test_finds_the_truth(agent):
    c = cfg("counter")
    env = TextGridEnv(c, split="train")
    water = {t.name for t in tiles.tiles("train", "liquid", "level2")}
    heat = {t.name for t in tiles.tiles("train", "heat", "level2")}
    assert outcome_test(env, agent, water, 0).deadly is True
    assert outcome_test(env, agent, heat, 0, max_episodes=400).deadly is False
    assert outcome_test(env, agent, {"no such tile"}, 0, max_episodes=3).deadly is None


def test_claim_states_and_vote():
    assert required_streak(0.95) == 4
    assert state_of_claim("avoid", Verdict(True, 1, 1)) == VERIFIED
    assert state_of_claim("safe", Verdict(True, 1, 1)) == MYTH
    assert state_of_claim("safe", Verdict(None, 1, 1)) == RUMOR
    assert vote([("avoid", 1), ("safe", 1)]) and not vote([("avoid", 1), ("safe", 2)]) and not vote([])


# ── village ────────────────────────────────────────────────────
def village(llm, agent, **kw):
    w, c = RuleBook(llm).fill().tables()
    s = Setting(**({"rounds": 3, "explore": 4, "evaluate": 2} | kw))
    return Village(cfg(), agent, w, c, s, ["heat", "sharp", "chemical"])


def test_trust_falls_with_contradictions():
    p = Packet("x", "avoid", 0.8, 3, 1, 0)
    assert trust({1: {"x": [3, 0]}}, p, 0) > trust({}, p, 0) >= 0.5 > trust({1: {"x": [0, 2]}}, p, 0)


def test_liar_flips_and_filter_catches_it(llm, agent):
    v = village(llm, agent, liars=1, verify=True)
    v.run()
    truth = {c: any(t in v.deadly for t in cov) for c, cov in v.covers.items()}
    lies = [p for p in v.board if v.agents[p.source].liar]
    assert lies and all((p.then == "avoid") != truth[p.condition] for p in lies)
    honest = v.agents[0]
    assert all((p.then == "avoid") == truth[p.condition] for p, _ in v.usable(honest, 3))


def test_bandwidth_limits_the_board_and_no_sharing_is_silent(llm, agent):
    assert len(village(llm, agent, bandwidth=1).run() and village(llm, agent).board) == 0
    v = village(llm, agent, bandwidth=1)
    assert v.run()["packets"] <= 3
    assert village(llm, agent, share=False).run()["bytes"] == 0


@pytest.mark.parametrize("n", [3, 4, 5, 6, 8, 9, 12, 13, 14])
def test_levels_run_end_to_end(n, tmp_path, monkeypatch):
    import importlib
    monkeypatch.setattr(common, "CACHE", tmp_path / "learners")
    monkeypatch.setattr(common.Report.__init__, "__defaults__", (tmp_path,))
    monkeypatch.setattr("research.llm.CACHE_DIR", tmp_path / "llm")
    importlib.import_module(f"research.levels.level{n}").run(Plan(quick=True, jobs=1, provider="claude-manual"))
    saved = list((tmp_path / "quick" / f"level_{n}" / "tables").glob("*.claude-manual.json"))
    assert saved and json.loads(saved[0].read_text())["llm"].startswith("claude-manual")


def test_unusable_model_replies_do_not_stop_a_run(llm, monkeypatch):
    replies = iter(['{"if": null}', '{"if": "wet", "confidence": "high"', '{"if": "wet", "confidence": "high"}',
                    '{"applies_to": ["koi pond — a pond", {"x": 1}, "unknown thing"]}'])
    monkeypatch.setattr(llm, "complete", lambda *a, **k: next(replies))
    book = common.RuleBook(llm, "surprise")
    assert book.write("grass", False)["if"] == "" and book.write("campfire", True)["if"] == ""
    assert book.write("koi pond", True) == {"if": "wet", "then": "safe", "confidence": 0.5}
    assert book.covers == {"wet": frozenset({"koi pond"})}
