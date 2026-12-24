"""Level 14: TokenWorth's forgetting rule and systematic reader mistakes."""

import numpy as np

from research import tiles
from research.hybrid import Reader
from research.memory import Memory, Store, Weights, Worth


def unit(*v):
    v = np.array(v, float)
    return v / np.linalg.norm(v)


KEY = {"pond": unit(1, 0), "lake": unit(1, 0.1), "rock": unit(0, 1)}


def test_worth_uses_the_paper_statistics():
    m = Memory("pond", 1, 0, 0.5)
    w = Worth()
    w.learn(KEY, "lake", m, 1, 3)
    assert (m.utility, m.hits, m.misses, m.used) == (1.25, 1, 0, 3)
    w.learn(KEY, "lake", m, -1, 4)
    assert np.isclose(m.utility, 0.80) and m.misses == 1
    x = Worth.traits([0.5], [m], 14)[0]
    assert np.allclose(x, [0.5, 0.80, 0.5, np.exp(-0.2)])
    assert np.allclose(w.w, Worth.PRIOR)                      # no refit before 50 feedbacks


def test_worth_is_refitted_after_50_feedbacks_and_stays_in_bounds():
    w, good, bad = Worth(), Memory("pond", 1, 0, 0.5), Memory("rock", 1, 0, 0.5)
    for i in range(25):
        w.learn(KEY, "lake", good, 1, i)
        w.learn(KEY, "lake", bad, -1, i)
    assert not np.allclose(w.w, Worth.PRIOR) and (w.w >= 0).all() and (w.w <= Worth.TOP).all()
    assert w.of(KEY, [good, bad], 30).argmin() == 1


def test_store_forgets_the_lowest_worth():
    s = Store(KEY, Weights(), slots=2, forget="worth")
    s.experience("pond", 1, 0)
    s.experience("rock", 1, 1)
    s.items[1].utility = -2.0
    s.experience("lake", 1, 2)
    assert [m.tile for m in s.items] == ["pond", "lake"]


def test_systematic_mistakes_hit_whole_categories_and_have_the_right_rate():
    names = sorted({t.name for t in tiles.TILE_SETS["surprise"]})
    index = {n: i for i, n in enumerate(names)}
    cats = np.array([tiles.get(n).category for n in names])
    covers = {f"rule {c}": cats == c for c in sorted(set(cats))} | {"same as heat": cats == "heat"}
    r = Reader({}, covers, index, {})
    wrong = []
    for seed in range(200):
        bad = r.confused(0.2, seed).covers
        for c in covers:
            flips = bad[c] != covers[c]
            assert all(len(set(flips[cats == k])) == 1 for k in set(cats))
            wrong.append(flips.mean())
        assert (bad["same as heat"] == bad["rule heat"]).all()
    assert abs(np.mean(wrong) - 0.2) < 0.02
