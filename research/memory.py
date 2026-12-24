"""Memory as attention: how an NPC saves, recalls and shares what happened to it (Level 11).

query  = embedding of the tile ahead
key    = embedding of the tile a memory is about
value  = +1 (it killed) or -1 (it was safe)
weight = softmax(w_sim * similarity - w_time * age + w_surprise * surprise + w_trust * log trust)

The NPC avoids a tile when sigmoid(gain * weighted value + bias) > 1/2. The six numbers are
learned from other lives (``fit``). No LLM is involved.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace

import numpy as np

TERMS = ("sim", "time", "surprise", "trust")
AGE_UNIT = 100.0          # ages are measured in hundreds of episodes
TOP_K = 5                 # "equal weights" recall: memories retrieved
DECAY = 0.995             # "equal weights" recall: recency decay per episode


@dataclass
class Weights:
    sim: float = 10.0
    time: float = 1.0
    surprise: float = 0.0
    trust: float = 1.0
    gain: float = 3.0
    bias: float = 0.0

    def vector(self) -> np.ndarray:
        return np.array([self.sim, self.time, self.surprise, self.trust, self.gain, self.bias])

    @classmethod
    def from_vector(cls, v) -> "Weights":
        return cls(*(float(x) for x in v))

    def without(self, term: str) -> "Weights":
        return type(self)(**(self.__dict__ | {term: 0.0}))


@dataclass
class Memory:
    tile: str
    value: int            # +1 deadly, -1 safe (as reported)
    time: int             # episode it happened in
    surprise: float       # |value - expectation| / 2 at that moment, 0..1
    source: int = -1      # -1 = own experience, otherwise the sender
    rule: str | None = None                       # Level 12: the condition an LLM wrote about this event
    checks: dict = field(default_factory=dict)    # Level 12: tile -> did the rule predict its last outcome?
    used: int = -1                                # Level 13: last episode in which it was the most attended memory
    utility: float = 1.0                          # Level 14: running usefulness, TokenWorth's update rule
    hits: int = 0                                 # Level 14: times it was the most attended memory and right
    misses: int = 0                               # ... and wrong


@dataclass
class Store:
    """The memory of one NPC. ``key`` maps a tile name to its unit embedding."""
    key: dict
    weights: Weights
    recall: str = "attention"         # none, lookup, nearest, nearest+trust, knn, equal, attention
    slots: int | None = None          # None = unlimited
    forget: str = "oldest"            # oldest, random, unsurprising, unattended, unused, safe, worth
    merge: bool = False               # a repeated experience refreshes the old memory instead of adding a copy
    rng: np.random.Generator = field(default_factory=np.random.default_rng)
    items: list[Memory] = field(default_factory=list)
    record: dict = field(default_factory=dict)       # sender -> [claims confirmed, claims contradicted]
    gate: bool = False              # Level 14: a full memory only takes what TokenWorth's admission rule lets in
    worth: "Worth | None" = None                     # Level 14: the learned worth of TokenWorth, made on first use

    # ── trust ──────────────────────────────────────────────────
    def trust(self, source: int) -> float:
        if source < 0:
            return 1.0
        good, bad = self.record.get(source, (0, 0))
        return (good + 1) / (good + bad + 2)

    def check_senders(self, tile: str, value: int) -> None:
        """Own experience with a tile confirms or contradicts what others said about it."""
        for m in self.items:
            if m.source >= 0 and m.tile == tile:
                self.record.setdefault(m.source, [0, 0])[0 if m.value == value else 1] += 1

    # ── recall ─────────────────────────────────────────────────
    def features(self, tiles: list[str], now: int) -> tuple[np.ndarray, np.ndarray]:
        """(queries × memories × 4 terms, values)."""
        M = self.items
        sim = np.stack([self.key[t] for t in tiles]) @ np.stack([self.key[m.tile] for m in M]).T
        rest = np.array([[-(now - m.time) / AGE_UNIT, m.surprise, np.log(self.trust(m.source))] for m in M])
        F = np.concatenate([sim[..., None], np.broadcast_to(rest, (len(tiles), *rest.shape))], axis=2)
        return F, np.array([m.value for m in M], float)

    def attention(self, tiles: list[str], now: int) -> tuple[np.ndarray, np.ndarray]:
        F, v = self.features(tiles, now)
        s = F @ self.weights.vector()[:-2]
        a = np.exp(s - s.max(axis=1, keepdims=True))
        return a / a.sum(axis=1, keepdims=True), v

    def danger(self, tiles: list[str], now: int) -> np.ndarray:
        """How dangerous each tile seems, 0..1. Above 1/2 means avoid; with no memory nothing is feared."""
        if not self.items or self.recall == "none":
            return np.zeros(len(tiles))
        if self.recall == "lookup":
            last = {m.tile: m.value for m in self.items}
            return np.array([float(last.get(t, -1) > 0) for t in tiles])
        if self.recall == "attention":
            a, v = self.attention(tiles, now)
            z = self.weights.gain * (a @ v) + self.weights.bias
            return 1 / (1 + np.exp(-z))
        F, v = self.features(tiles, now)
        if self.recall in ("nearest", "nearest+trust"):       # most similar memory; the newest wins ties
            sims = np.round(F[..., 0], 6)
            if self.recall == "nearest+trust":                # senders that were wrong more often than right are ignored
                sims[:, np.exp(F[0, :, 3]) < 0.5] = -2.0
            best = sims.shape[1] - 1 - sims[:, ::-1].argmax(axis=1)
            return (v[best] > 0).astype(float)
        if self.recall == "knn":                              # majority of the most similar memories; the nearest breaks ties
            top = np.argsort(-np.round(F[..., 0], 6)[:, ::-1], axis=1, kind="stable")[:, :TOP_K]
            near = v[::-1][top]
            return (near.sum(axis=1) + 0.5 * near[:, 0] > 0).astype(float)
        if self.recall == "equal":            # relevance + recency + importance, each scaled to 0..1
            def unit(x):
                lo, hi = x.min(axis=-1, keepdims=True), x.max(axis=-1, keepdims=True)
                return (x - lo) / np.where(hi > lo, hi - lo, 1)
            score = unit(F[..., 0]) + unit(DECAY ** (-F[..., 1] * AGE_UNIT)) + unit(F[..., 2])
            top = np.argsort(-score, axis=1, kind="stable")[:, :TOP_K]
            w = np.take_along_axis(score, top, axis=1)
            return ((w * v[top]).sum(axis=1) > 0).astype(float)
        raise ValueError(self.recall)

    # ── save ───────────────────────────────────────────────────
    def experience(self, tile: str, value: int, now: int) -> None:
        expected = 2 * float(self.danger([tile], now)[0]) - 1 if self.items and self.recall != "oracle" else 0.0
        self.check_senders(tile, value)
        if self.forget == "unused" and self.items:
            self.items[int(self.attention([tile], now)[0].argmax())].used = now
        if self.forget == "worth":
            self.worth = self.worth or Worth()
            if self.items:
                self.worth.learn(self.key, tile, self.items[int(self.attention([tile], now)[0].argmax())], value, now)
        self.add(Memory(tile, value, now, abs(value - expected) / 2), now)

    def add(self, m: Memory, now: int) -> None:
        if self.merge:
            for i, old in enumerate(self.items):
                if (old.tile, old.value, old.source) == (m.tile, m.value, m.source):
                    m = replace(old, time=max(m.time, old.time), surprise=max(m.surprise, old.surprise), rule=old.rule or m.rule)
                    del self.items[i]
                    break
        if self.gate and self.slots is not None and len(self.items) >= self.slots and not self._admit(m, now):
            return
        self.items.append(m)
        if self.slots is not None and len(self.items) > self.slots:
            self.items.pop(self._least_worth(now))

    def _admit(self, m: Memory, now: int) -> bool:
        """TokenWorth's gate for a full memory (Appendix B.1): new enough, or worth more than everything stored.
        Otherwise the event may only replace its nearest memory, if that one has proved useless."""
        near = int(np.argmax([self.key[m.tile] @ self.key[x.tile] for x in self.items]))
        v = (self.worth or Worth()).of(self.key, [*self.items, m], now)
        positive = (self.worth or Worth()).positive(self.key, m, now)
        if 1 - self.key[m.tile] @ self.key[self.items[near].tile] > 0.35 or (v[-1] > v[:-1].max() + 0.02 and positive >= 0.45):
            return True
        if self.items[near].utility < 0.5 and v[-1] > v[near] + 0.10:
            self.items[near] = m
        return False

    def end_round(self, now: int) -> None:
        """Called every ``EXAM_EVERY`` episodes, after sharing. The hybrid NPC reflects here (Level 12)."""

    def usefulness(self, now: int) -> np.ndarray:
        """Attention each memory receives when the NPC thinks once about every tile it remembers."""
        a, _ = self.attention(sorted({m.tile for m in self.items}), now)
        return a.sum(axis=0)

    def _least_worth(self, now: int) -> int:
        if self.forget == "oldest":
            return min(range(len(self.items)), key=lambda i: self.items[i].time)
        if self.forget == "random":
            return int(self.rng.integers(len(self.items)))
        if self.forget == "unsurprising":
            return min(range(len(self.items)), key=lambda i: (self.items[i].surprise, self.items[i].time))
        if self.forget == "unused":                           # least recently used (LRU)
            return min(range(len(self.items)), key=lambda i: max(self.items[i].used, self.items[i].time))
        if self.forget == "safe":                             # hand-made rule: safe memories go first, oldest first
            return min(range(len(self.items)), key=lambda i: (self.items[i].value > 0, self.items[i].time))
        if self.forget == "unattended":
            return int(self.usefulness(now).argmin())
        if self.forget == "worth":
            return int((self.worth or Worth()).of(self.key, self.items, now).argmin())
        raise ValueError(self.forget)

    # ── share ──────────────────────────────────────────────────
    def choose(self, policy: str, n: int, now: int, already: set) -> list[Memory]:
        """The memories of its own an NPC passes on, never the same event twice."""
        mine = [(i, m) for i, m in enumerate(self.items) if m.source < 0 and (m.tile, m.time, m.value) not in already]
        if not mine:
            return []
        if policy == "random":
            order = self.rng.permutation(len(mine))
        elif policy == "newest":
            order = np.argsort([-m.time for _, m in mine], kind="stable")
        elif policy == "surprising":
            order = np.argsort([-m.surprise for _, m in mine], kind="stable")
        elif policy == "attended":
            use = self.usefulness(now)
            order = np.argsort([-use[i] for i, _ in mine], kind="stable")
        else:
            raise ValueError(policy)
        return [mine[k][1] for k in order[:n]]


class Worth:
    """The forgetting rule of TokenWorth (Lai et al. 2026, arXiv:2610.26453, Section 4 and Appendix B.1), rebuilt for this memory.

    worth = w · (similarity, utility, reliability, recency), averaged over the last nine situations; the memory
    with the lowest worth is forgotten. w starts at the paper's prior and is refitted during life, every 50 feedbacks:
    was the memory that decided right? All constants are the paper's. Different from the paper: deaths are stored too
    (it stores only successes, which would leave an NPC without dangers), and the
    small correction by kernel regression is left out (it added 0.8 points in the paper).
    The paper's rule for what may enter a full memory is ``Store.gate``."""
    PRIOR, TOP = np.array([1.0, 0.10, 0.10, 0.02]), np.array([2.0, 1.0, 1.0, 1.0])

    def __init__(self):
        self.w, self.cases, self.new, self.asked = self.PRIOR.copy(), [], 0, []

    @staticmethod
    def traits(sims, items: list[Memory], now: int) -> np.ndarray:
        rest = [(m.utility, (m.hits + 1) / (m.hits + m.misses + 2), np.exp(-0.02 * (now - max(m.used, m.time)))) for m in items]
        return np.column_stack([sims, np.array(rest)])

    def of(self, key: dict, items: list[Memory], now: int) -> np.ndarray:
        asked = np.stack([key[t] for t in self.asked or [items[-1].tile]])
        return self.traits((asked @ np.stack([key[m.tile] for m in items]).T).mean(axis=0), items, now) @ self.w

    def positive(self, key: dict, m: Memory, now: int) -> float:
        """Share of the recent situations in which ``m`` has a worth above zero."""
        return float(np.mean([self.traits([key[t] @ key[m.tile]], [m], now)[0] @ self.w > 0 for t in self.asked or [m.tile]]))

    def learn(self, key: dict, tile: str, m: Memory, value: int, now: int) -> None:
        """``m`` decided about ``tile``; was it right?"""
        right = m.value == value
        self.cases = (self.cases + [(self.traits([key[tile] @ key[m.tile]], [m], now)[0], 1.0 if right else -1.0)])[-256:]
        self.asked = (self.asked + [tile])[-9:]
        m.utility = float(np.clip(m.utility + (0.25 if right else -0.45), -2, 5))
        m.hits, m.misses, m.used = m.hits + right, m.misses + (not right), now
        self.new += 1
        if self.new == 50:
            self.new, w = 0, self.PRIOR.copy()
            X, y = np.stack([x for x, _ in self.cases]), np.array([y for _, y in self.cases])
            loss = lambda w: np.logaddexp(0, -y * (X @ w)).sum() + 0.1 * ((w - self.PRIOR) ** 2).sum()                 # noqa: E731
            for _ in range(30):                                    # Newton with step halving
                p = 1 / (1 + np.exp(y * (X @ w)))
                g = -(X.T @ (y * p)) + 0.2 * (w - self.PRIOR)
                step = np.linalg.solve((X.T * (p * (1 - p))) @ X + 0.2 * np.eye(4), g)
                size = 1.0
                while loss(w - size * step) > loss(w) and size > 1e-4:
                    size /= 2
                w = w - size * step
                if np.abs(size * step).max() < 1e-8:
                    break
            self.w = np.clip(0.5 * self.w + 0.5 * w, 0, self.TOP)


# ── learning the weights ───────────────────────────────────────
# bounds and step sizes of the terms (sim, time, surprise, trust and, in Level 12, meaning), then gain and bias
LOWER = np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.1, -5.0])
UPPER = np.array([60.0, 20.0, 10.0, 10.0, 60.0, 20.0, 5.0])
SCALE = np.array([10.0, 2.0, 1.0, 1.0, 10.0, 2.0, 0.5])


def fit(cases: list[tuple[np.ndarray, np.ndarray, np.ndarray]], start: Weights | None = None) -> tuple[Weights, float]:
    """Minimise the class-balanced log loss by projected gradient (Adam).

    Each case is (features [Q, M, terms], values [M], truth [Q]) from one moment of one life."""
    start = start or Weights()
    w = start.vector()
    n = len(w) - 2                                      # number of attention terms
    used = [*range(n), 5, 6]
    lower, upper, scale = LOWER[used], UPPER[used], SCALE[used]
    size = max(F.shape[1] for F, _, _ in cases)
    X = np.concatenate([np.pad(F, ((0, 0), (0, size - F.shape[1]), (0, 0))) for F, _, _ in cases])
    V = np.concatenate([np.broadcast_to(np.pad(v, (0, size - len(v))), (F.shape[0], size)) for F, v, _ in cases])
    real = np.concatenate([np.broadcast_to(np.arange(size) < len(v), (F.shape[0], size)) for F, v, _ in cases])
    y = np.concatenate([t for _, _, t in cases]).astype(float)
    c = np.where(y > 0, 0.5 / y.sum(), 0.5 / (1 - y).sum())

    def loss_grad(w):
        s = np.where(real, X @ w[:n], -1e9)
        a = np.exp(s - s.max(axis=1, keepdims=True))
        a /= a.sum(axis=1, keepdims=True)
        m = (a * V).sum(axis=1)
        z = w[n] * m + w[n + 1]
        p = 1 / (1 + np.exp(-z))
        loss = float((c * (np.logaddexp(0, z) - y * z)).sum())
        dz = c * (p - y)
        dm = np.einsum("qm,qmt->qt", a * (V - m[:, None]), X)       # d(weighted value) / d(term weight)
        return loss, np.concatenate([(dz * w[n]) @ dm, [dz @ m, dz.sum()]])

    m1 = m2 = np.zeros(n + 2)
    best, best_w = np.inf, w
    for i in range(1, 401):
        loss, g = loss_grad(w)
        if loss < best:
            best, best_w = loss, w
        g = g * scale
        m1, m2 = 0.9 * m1 + 0.1 * g, 0.999 * m2 + 0.001 * g * g
        w = np.clip(w - 0.03 * scale * (m1 / (1 - 0.9 ** i)) / (np.sqrt(m2 / (1 - 0.999 ** i)) + 1e-9), lower, upper)
    return start.from_vector(best_w), best
