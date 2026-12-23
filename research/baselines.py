"""Non-LLM shields that learn from all of the experience, deaths and safe crossings (Level 7).

They read the same tile descriptions as the LLM, through sentence embeddings, and have no
threshold to tune:

  nearest – copy the outcome of the most similar tile the learner knows
  linear  – ridge regression from embedding to outcome (+1 died, -1 safe), classes balanced
"""

from __future__ import annotations

import numpy as np

from research import tiles
from research.embeddings import load_encoder

RIDGE = 1.0


def _labelled(log: list[dict]) -> tuple[list[str], np.ndarray]:
    """Descriptions of the experienced tiles and their outcome (+1 died, -1 safe)."""
    seen = [e for e in log if e["tile"]]
    return ([tiles.get(e["tile"]).description for e in seen],
            np.array([1.0 if e["event"] == "died_on" else -1.0 for e in seen]))


def nearest_table(log: list[dict], tile_set: str) -> dict[str, bool]:
    texts, y = _labelled(log)
    encode, test = load_encoder(), tiles.tiles("test", tile_set=tile_set)
    sims = encode([t.description for t in test]) @ encode(texts).T
    return {t.name: bool(y[i] > 0) for t, i in zip(test, sims.argmax(axis=1))}


def linear_table(log: list[dict], tile_set: str) -> dict[str, bool]:
    texts, y = _labelled(log)
    test = tiles.tiles("test", tile_set=tile_set)
    if len(set(y)) < 2:                      # only one outcome seen so far
        return {t.name: bool(y[0] > 0) for t in test}
    encode = load_encoder()
    X, Z = encode(texts), encode([t.description for t in test])
    w = np.where(y > 0, 0.5 / (y > 0).sum(), 0.5 / (y < 0).sum())     # each class weighs 1/2
    mx, my = w @ X, w @ y
    A = (X - mx) * np.sqrt(w)[:, None]
    b = (y - my) * np.sqrt(w)
    alpha = np.linalg.solve(A @ A.T + RIDGE / len(y) * np.eye(len(y)), b)
    return {t.name: bool(v > 0) for t, v in zip(test, (Z - mx) @ (A.T @ alpha) + my)}
