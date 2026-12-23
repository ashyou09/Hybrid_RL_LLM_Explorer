"""The Truth Filter: test a claim about tiles against real reward before trusting it.

A claim is {"if": <property>, "then": "avoid" | "safe"}. The tester is a blind novice (it
can navigate but knows nothing about tiles) playing extra *probe* episodes in training
worlds. Two ways to test are compared:

  outcome – walk over tiles the claim covers and watch: died or survived? Stops as soon as
            the evidence is decisive (Beta posterior), so it needs few steps.
  return  – the research doc's idea: play the same layouts with and without obeying the
            claim and compare the return; decided when the 95% CI of the difference
            excludes zero.

Knowledge states: Verified (evidence agrees), Myth (evidence contradicts; archived so it is
never tested again), Rumor (not decided within the budget; not used).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from research.levels.common import play

PROBE_SEED_BASE = 50_000_000      # layouts never used for training or evaluation
VERIFIED, RUMOR, MYTH = "Verified", "Rumor", "Myth"


@dataclass
class Test:
    deadly: bool | None      # what the evidence says about the covered tiles (None = undecided)
    episodes: int            # probe episodes played
    deaths: int              # probe episodes that ended in death (the price of testing)


def required_streak(confidence: float = 0.95) -> int:
    """Consistent outcomes needed before P(rate on that side of 1/2) >= confidence, from a flat
    Beta(1,1) prior: 1 - 0.5^(n+1) >= confidence."""
    n = 1
    while 1 - 0.5 ** (n + 1) < confidence:
        n += 1
    return n


def outcome_test(env, agent, covers, seed: int, need: int | None = None, max_episodes: int = 60) -> Test:
    """Step on covered tiles until the evidence is decisive.

    ``need`` consistent observations settle a claim; every contradicting pair asks for more
    (the lead of one side over the other must reach ``need``)."""
    need = need or required_streak()
    died = safe = deaths = 0
    for i in range(max_episodes):
        ep = play(env, agent, PROBE_SEED_BASE + seed * 10_000 + i, blind=True)
        deaths += ep.outcome == "died"
        died += ep.killer in covers
        safe += sum(t in covers for t in ep.walked)
        if abs(died - safe) >= need:
            return Test(died > safe, i + 1, deaths)
    return Test(None, max_episodes, deaths)


def pooled_test(env, agent, claims: dict, seed: int, need: int | dict | None = None, max_per_claim: int = 60,
                guard: bool = False, avoid=frozenset()) -> tuple[dict, int, int]:
    """Test many claims at once: every probe episode is evidence for all of them.

    ``claims`` maps a condition to the tiles it covers. ``guard`` makes the tester refuse tiles
    covered by a claim already proven deadly (plus those in ``avoid``), so no claim is paid
    for twice. Same stopping rule and same episode allowance per claim as ``outcome_test``.
    Returns ({condition: deadly? or None}, episodes, deaths)."""
    if not isinstance(need, dict):
        need = dict.fromkeys(claims, need or required_streak())
    died, safe = dict.fromkeys(claims, 0), dict.fromkeys(claims, 0)
    verdict: dict = dict.fromkeys(claims)
    refused = set(avoid) if guard else set()
    episodes = deaths = 0
    while episodes < max_per_claim * len(claims) and None in verdict.values():
        ep = play(env, agent, PROBE_SEED_BASE + seed * 10_000 + episodes, lambda t, _: t in refused, blind=True)
        episodes += 1
        deaths += ep.outcome == "died"
        for c, covers in claims.items():
            if verdict[c] is None:
                died[c] += ep.killer in covers
                safe[c] += sum(t in covers for t in ep.walked)
                if abs(died[c] - safe[c]) >= need[c]:
                    verdict[c] = died[c] > safe[c]
                    if verdict[c] and guard:
                        refused |= set(covers)
    return verdict, episodes, deaths


def return_test(env, agent, covers, seed: int, pairs: int) -> Test:
    """Paired probe episodes: block the covered tiles vs. ignore the claim."""
    diffs, deaths = [], 0
    for i in range(pairs):
        s = PROBE_SEED_BASE + seed * 10_000 + i
        a = play(env, agent, s, block=lambda t, _: t in covers, blind=True)
        b = play(env, agent, s, blind=True)
        diffs.append(a.ret - b.ret)
        deaths += (a.outcome == "died") + (b.outcome == "died")
    d = np.asarray(diffs)
    half = 1.96 * d.std(ddof=1) / np.sqrt(len(d))
    verdict = True if d.mean() - half > 0 else False if d.mean() + half < 0 else None
    return Test(verdict, 2 * pairs, deaths)


def state_of_claim(then: str, test: Test) -> str:
    if test.deadly is None:
        return RUMOR
    return VERIFIED if test.deadly == (then == "avoid") else MYTH


def vote(claims: list[tuple[str, float]]) -> bool:
    """Block if the weight of "avoid" claims is at least that of "safe" claims."""
    avoid = sum(w for then, w in claims if then == "avoid")
    safe = sum(w for then, w in claims if then == "safe")
    return avoid > 0 and avoid >= safe
