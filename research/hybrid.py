"""The full hybrid: RL experience, attention memory and LLM rules in one NPC (Level 12).

RL       supplies the values: what really killed the NPC and what did not.
The LLM  reads single memories and writes down which *property* of the tile mattered.
Memory   joins them. A memory whose rule covers the tile ahead gets extra attention:

    ... + w_meaning * covers(rule, tile) * trust(rule)

``w_meaning`` is learned on training tiles together with the other weights, so the NPC finds
out how much this particular LLM is worth listening to. ``trust(rule)`` falls when the rule's
prediction for *another* tile turns out wrong, for example after the world has changed.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import partial

import numpy as np

from research import tiles
from research.levels.common import RuleBook
from research.llm import LLM
from research.memory import Memory, Store, Weights
from research.shields import make_shield

CATALOGS = ("surprise", "fresh")
READS = 2                     # memories the LLM reads per NPC and round


@dataclass
class HybridWeights(Weights):
    meaning: float = 5.0

    def vector(self) -> np.ndarray:
        return np.array([self.sim, self.time, self.surprise, self.trust, self.meaning, self.gain, self.bias])

    @classmethod
    def from_vector(cls, v) -> "HybridWeights":
        sim, time, surprise, trust, meaning, gain, bias = (float(x) for x in v)
        return cls(sim, time, surprise, trust, gain, bias, meaning)


@dataclass
class Reader:
    """Everything the LLM said, asked once in advance, so that lives need no LLM."""
    conditions: dict          # (tile, died) -> condition of the rule written from that event
    covers: dict              # condition -> bool array over ``index``
    index: dict               # tile name -> position
    fears: dict               # tile -> common sense says deadly

    @classmethod
    def ask(cls, llm: LLM, cfg, hint: str = "") -> "Reader":
        index = {n: i for i, n in enumerate(sorted({t.name for c in CATALOGS for t in tiles.TILE_SETS[c]}))}
        books = {c: RuleBook(llm, c, hint) for c in CATALOGS}
        conditions = {(t.name, died): books["surprise"].write(t.name, died)["if"]
                      for t in tiles.tiles("train", tile_set="surprise") for died in (True, False)}
        covers = {}
        for cond in set(conditions.values()):
            row = np.zeros(len(index), bool)
            for book in books.values():
                row[[index[n] for n in book.match(cond)]] = True
            covers[cond] = row
        common_sense = make_shield("llm_prior", cfg, [], [], llm)
        fears = {n: common_sense.judge(n).dangerous for n in index}
        return cls(conditions, covers, index, fears)

    def quality(self) -> dict:
        """How well the rules match the hidden categories, over every rule written from a tile of a
        category and every tile of both catalogs: share wrong, missed and falsely covered."""
        wrong, missed, false = [], [], []
        names = sorted(self.index, key=self.index.get)
        for (tile, _), cond in sorted(self.conditions.items()):
            cat = tiles.get(tile).category
            if cat == "none":
                continue
            same = np.array([tiles.get(n).category == cat for n in names])
            got = self.covers[cond]
            wrong.append((got != same).mean())
            missed.append((~got[same]).mean())
            false.append(got[~same].mean())
        return {"wrong": float(np.mean(wrong)), "missed": float(np.mean(missed)), "false": float(np.mean(false))}

    def precision(self) -> dict:
        """Of all rule-tile matches the LLM claims, the share that is right; and the share of matches a
        reader gets wrong that always answers "no"."""
        names = sorted(self.index, key=self.index.get)
        right, claimed, always_no = 0, 0, []
        for (tile, _), cond in self.conditions.items():
            cat = tiles.get(tile).category
            if cat != "none":
                same = np.array([tiles.get(n).category == cat for n in names])
                right, claimed = right + int((self.covers[cond] & same).sum()), claimed + int(self.covers[cond].sum())
                always_no.append(same.mean())
        return {"precision": right / max(claimed, 1), "always no": float(np.mean(always_no))}

    def misreading(self, rate: float, seed: int) -> "Reader":
        """The same LLM, but each "does this rule cover this tile?" is wrong with probability ``rate``."""
        if not rate:
            return self
        rng = np.random.default_rng([seed, int(rate * 1000), 12])
        covers = {c: self.covers[c] ^ (rng.random(len(self.index)) < rate) for c in sorted(self.covers)}
        return Reader(self.conditions, covers, self.index, self.fears)

    def confused(self, rate: float, seed: int) -> "Reader":
        """The same LLM with *systematic* mistakes: for a share ``rate`` of all pairs (what a rule means, category of
        tile) it is always wrong. It may, for example, find that every rule about water also covers every chemical."""
        rng = np.random.default_rng([seed, int(rate * 1000), 15])
        cats = np.array([tiles.get(n).category for n in sorted(self.index, key=self.index.get)])
        kinds, wrong, covers = sorted(set(cats)), {}, {}
        for c in sorted(self.covers):
            meaning = self.covers[c].tobytes()                      # rules that cover the same tiles share their mistakes
            if meaning not in wrong:
                bad = [k for k in kinds if rng.random() < rate]
                wrong[meaning] = np.isin(cats, bad)
            covers[c] = self.covers[c] ^ wrong[meaning]
        return Reader(self.conditions, covers, self.index, self.fears)


@dataclass
class HybridStore(Store):
    """Attention memory in which some memories carry a rule.

    recall: "attention" (hybrid), "rules" (LLM only: the newest rule that covers the tile, else common
    sense), "rules+trust" (same, distrusted senders ignored), "rules, vote" (trust-weighted
    vote of all rules that cover the tile, else common sense), "rules, nearest" (the newest trusted rule
    that covers the tile, else the nearest trusted experience), "rules, strikes" (as "rules+trust", but a
    rule is dropped once it has been wrong about two tiles)."""
    reader: Reader | None = None
    reads: str = "attended"           # which memories the LLM reads: attended, random, all
    rule_trust: bool = True
    n_reads: int = 0                  # memories this NPC had read by the LLM

    def read(self, m: Memory) -> None:
        self.n_reads += 1
        m.rule = self.reader.conditions[(m.tile, m.value > 0)]

    def add(self, m: Memory, now: int) -> None:
        if self.reads == "all" and m.rule is None:
            self.read(m)
        super().add(m, now)

    def experience(self, tile: str, value: int, now: int) -> None:
        super().experience(tile, value, now)
        for m in self.items:                                      # does this event confirm the rules about it?
            if m.rule and m.tile != tile and self.covered(m, tile):
                m.checks[tile] = m.value == value

    def covered(self, m: Memory, tile: str) -> bool:
        return bool(self.reader.covers[m.rule][self.reader.index[tile]])

    def end_round(self, now: int) -> None:
        unread = [i for i, m in enumerate(self.items) if m.rule is None]
        if not unread:
            return
        if self.reads == "random":
            order = self.rng.permutation(unread)
        else:
            use = self.usefulness(now)
            order = sorted(unread, key=lambda i: -use[i])
        for i in order[:READS]:
            self.read(self.items[i])

    def features(self, names: list[str], now: int) -> tuple[np.ndarray, np.ndarray]:
        F, v = super().features(names, now)
        if self.recall != "attention" or len(self.weights.vector()) == 6:
            return F, v
        where = [self.reader.index[t] for t in names]
        meaning = np.zeros(F.shape[:2])
        for j, m in enumerate(self.items):
            if m.rule is None:
                continue
            row = self.reader.covers[m.rule][where].astype(float)
            if self.rule_trust and m.checks:
                ok, n = sum(m.checks.values()), len(m.checks)
                trust = np.full(len(names), (ok + 1) / (n + 1))
                for q, t in enumerate(names):                      # a tile's own outcome never vouches for itself
                    if t in m.checks:
                        trust[q] = (ok - m.checks[t] + 1) / n
                row *= trust
            meaning[:, j] = row
        return np.concatenate([F, meaning[..., None]], axis=2), v

    def danger(self, names: list[str], now: int) -> np.ndarray:
        if not self.recall.startswith("rules"):
            return super().danger(names, now)
        believed = [m for m in self.items if self.recall == "rules" or self.trust(m.source) >= 0.5]
        if self.recall == "rules, strikes":
            believed = [m for m in believed if list(m.checks.values()).count(False) < 2]
        out = np.array([float(self.reader.fears[t]) for t in names])
        if self.recall == "rules, nearest":
            if not believed:
                return np.zeros(len(names))
            sims = np.round(np.stack([self.key[t] for t in names]) @ np.stack([self.key[m.tile] for m in believed]).T, 6)
            best = sims.shape[1] - 1 - sims[:, ::-1].argmax(axis=1)
            out = np.array([float(believed[b].value > 0) for b in best])
        where = np.array([self.reader.index[t] for t in names])
        if self.recall == "rules, vote":
            votes = np.zeros(len(names))
            for m in self.items:
                votes += self.reader.covers[m.rule][where] * m.value * self.trust(m.source)
            return np.where(votes == 0, out, votes > 0).astype(float)
        for m in believed:                                         # later rules overwrite earlier ones
            out[self.reader.covers[m.rule][where]] = float(m.value > 0)
        return out


def maker(reader: Reader, reads: str = "attended", rule_trust: bool = True):
    return partial(HybridStore, reader=reader, reads=reads, rule_trust=rule_trust)
