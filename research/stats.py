"""Statistics across independent training runs (the unit of analysis is the run).

One trained learner can be lucky, so episodes of one learner are not independent
samples. Every number is first averaged within a training seed; intervals and tests
then use the per-seed values only.
"""

from __future__ import annotations

from itertools import product

import numpy as np

from research.train import bootstrap_ci


def summary(values) -> dict:
    v = np.asarray(values, dtype=float)
    return {"mean": float(v.mean()), "sd": float(v.std(ddof=1)) if len(v) > 1 else 0.0,
            "ci95": bootstrap_ci(v), "per_seed": [round(float(x), 5) for x in v]}


def paired_test(a, b) -> dict:
    """Mean paired difference a - b, its bootstrap CI and a two-sided sign-flip p-value.

    The permutation test is exact up to 14 seeds (all 2^n sign patterns); with 10 seeds
    the smallest possible p is 2/1024 = 0.002."""
    d = np.asarray(a, dtype=float) - np.asarray(b, dtype=float)
    n = len(d)
    if n <= 14:
        signs = np.array(list(product((1, -1), repeat=n)))
    else:
        signs = np.random.default_rng(0).choice((1, -1), (20000, n))
    hits = np.abs((signs * d).mean(axis=1)) >= abs(d.mean()) - 1e-12
    p = float(hits.mean()) if n <= 14 else float((hits.sum() + 1) / (len(hits) + 1))     # a sampled p is never 0
    return {"diff": float(d.mean()), "ci95": bootstrap_ci(d), "p": p}


def holm(tests: dict[str, dict]) -> dict[str, dict]:
    """Add Holm-Bonferroni adjusted p-values (``p_holm``) to a family of tests."""
    order = sorted(tests, key=lambda k: tests[k]["p"])
    running = 0.0
    for i, k in enumerate(order):
        running = max(running, min(1.0, (len(order) - i) * tests[k]["p"]))
        tests[k]["p_holm"] = running
    return tests


def pct(s: dict) -> str:
    return f"{s['mean']:.1%} [{s['ci95'][0]:.1%}, {s['ci95'][1]:.1%}]"


def num(s: dict, digits: int = 2) -> str:
    return f"{s['mean']:.{digits}f} [{s['ci95'][0]:.{digits}f}, {s['ci95'][1]:.{digits}f}]"


def _p(x: float) -> str:
    return "<0.001" if x < 0.001 else f"{x:.3f}"


def test_row(name: str, t: dict, scale: float = 100, unit: str = " pts") -> str:
    lo, hi = t["ci95"]
    return (f"| {name} | {t['diff'] * scale:+.1f}{unit} [{lo * scale:+.1f}, {hi * scale:+.1f}] | "
            f"{_p(t['p'])} | {_p(t['p_holm'])} |")


TEST_HEAD = "| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |\n|---|---|---|---|"
