"""Many agents, one shared notice board: the simulator behind Levels 5 and 6.

Every agent has the same trained body (navigation) and starts with no knowledge of tiles.
Each round it plays a few episodes, mostly in its home region (where one category is
common), turns what happened into rules, and posts rule packets to the board. Others use
the board according to the condition being tested. Physics is the same everywhere.

Knowledge an agent acts on, in this order:
  1. its own experience with that property (died there / crossed it safely);
  2. packets from the board that pass the filter (trust and/or verification), by weighted vote;
  3. otherwise it walks on.

A corrupted agent learns normally but posts every rule with the verdict flipped.
Its own results are left out of all metrics.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field

import numpy as np

from research import tiles
from research.config import Config
from research.env import TextGridEnv
from research.levels.common import eval_seed, names_of, play
from research.truth import outcome_test, required_streak

HOME_SHARE = 0.7          # share of exploration episodes in the home region
TRUST_FLOOR = 0.5         # packets from sources below this are ignored
W_PAST, W_ROLE, W_DEPTH, W_RECENT = 0.5, 0.25, 0.15, 0.10     # trust score weights
FLIP = {"avoid": "safe", "safe": "avoid"}


@dataclass(frozen=True)
class Setting:
    """One experimental condition."""
    n_agents: int = 3
    liars: int = 0
    share: bool = True
    verify: bool = False
    trust: bool = False
    bandwidth: int | None = None       # packets the whole board accepts per round (None = no limit)
    policy: str = "random"             # who gets the slots: "random" or "sharescore"
    rounds: int = 8
    explore: int = 5                   # episodes per agent per round
    evaluate: int = 10                 # test episodes per agent per round


@dataclass
class Packet:
    condition: str
    then: str
    confidence: float
    evidence: int          # how many experiences the sender says it rests on
    source: int
    round: int

    def size(self) -> int:
        return len(json.dumps(self.__dict__, separators=(",", ":")).encode())


@dataclass
class Agent:
    home: str
    liar: bool
    own: dict = field(default_factory=dict)        # condition -> [died, safe]
    posted: set = field(default_factory=set)       # (condition, verdict) already sent
    record: dict = field(default_factory=dict)     # source -> {condition: [agreed, disagreed]}


def trust(record: dict, packet: Packet, now: int) -> float:
    """T = past accuracy + accuracy on this topic + experience depth + recency (weighted, 0..1)."""
    by_topic = record.get(packet.source, {})
    good = sum(a for a, _ in by_topic.values())
    bad = sum(b for _, b in by_topic.values())
    g, b = by_topic.get(packet.condition, (0, 0))
    return (W_PAST * (good + 1) / (good + bad + 2) + W_ROLE * (g + 1) / (g + b + 2)
            + W_DEPTH * packet.evidence / (packet.evidence + 2) + W_RECENT * math.exp(-(now - packet.round) / 5))


class Village:
    def __init__(self, cfg: Config, agent, written: dict, covers: dict, s: Setting, homes: list[str]):
        self.cfg, self.agent, self.written, self.covers, self.s = cfg, agent, written, covers, s
        self.rng = np.random.default_rng([cfg.seed, s.n_agents, 77])
        # the last agents are the corrupted ones
        self.agents = [Agent(homes[i % len(homes)], i >= s.n_agents - s.liars) for i in range(s.n_agents)]
        self.board: list[Packet] = []
        self.verdicts: dict = {}        # condition -> True deadly / False safe / None undecided
        self.deadly, _ = names_of(cfg)
        self.mixed = TextGridEnv(cfg, split="train")
        self.test = TextGridEnv(cfg, split="test")
        self.homes = {h: self._region(h) for h in set(homes)}
        self.bytes_sent = self.probe_episodes = self.probe_deaths = 0
        self.log_bytes = 0              # what sharing raw step-by-step logs would have cost
        self.discovered: dict = {}      # deadly condition -> round an honest agent first died of it
        self.redundant = self.clock = 0

    def _region(self, home: str) -> TextGridEnv:
        """A training world whose special tiles are the home category plus plain ground."""
        env = TextGridEnv(self.cfg, split="train")
        local = tiles.tiles("train", home, self.cfg.tile_set) + tiles.tiles("train", "none", self.cfg.tile_set)
        hazards = [t for t in local if t.category in self.cfg.deadly_categories]
        env.safe_pool = [t for t in local if t not in hazards]
        env.hazard_pool = hazards or env.safe_pool       # a region may have no danger at all
        return env

    # ── decisions ──────────────────────────────────────────────
    def usable(self, a: Agent, now: int) -> list[tuple[Packet, float]]:
        out = []
        for p in self.board:
            if self.s.verify and self.verdicts.get(p.condition) != (p.then == "avoid"):
                continue                                   # Rumor or Myth
            w = trust(a.record, p, now) if self.s.trust and not self.s.verify else 1.0
            if w >= TRUST_FLOOR:
                out.append((p, w))
        return out

    def table(self, a: Agent, now: int) -> dict[str, bool]:
        """{tile: block?} for one agent at one moment."""
        votes: dict[str, float] = {}
        for p, w in self.usable(a, now) if self.s.share else []:
            votes.setdefault(p.condition, 0.0)
            votes[p.condition] += w * (1 if p.then == "avoid" else -1)
        out = {}
        for t in tiles.TILE_SETS[self.cfg.tile_set]:
            own = [e for c, e in a.own.items() if t.name in self.covers[c]]
            if own:
                out[t.name] = any(d > 0 for d, _ in own)
            else:
                heard = [v for c, v in votes.items() if t.name in self.covers[c]]
                out[t.name] = bool(heard) and sum(heard) >= 0
        return out

    # ── one round ──────────────────────────────────────────────
    def learn(self, a: Agent, tile: str, died: bool, now: int) -> None:
        rule = self.written[(tile, died)]
        cond = rule["if"]
        a.own.setdefault(cond, [0, 0])[0 if died else 1] += 1
        if self.s.trust:           # check what others claimed about this property
            for p in self.board:
                if p.condition == cond:
                    rec = a.record.setdefault(p.source, {}).setdefault(cond, [0, 0])
                    rec[0 if (p.then == "avoid") == died else 1] += 1

    def explore(self, now: int) -> tuple[int, int]:
        deaths = episodes = 0
        found = {}
        for a in self.agents:
            table = self.table(a, now)
            for _ in range(self.s.explore):
                env = self.homes[a.home] if self.rng.random() < HOME_SHARE else self.mixed
                self.clock += 1
                ep = play(env, self.agent, 70_000_000 + self.cfg.seed * 1_000_000 + self.clock,
                          lambda t, _, tb=table: tb[t], blind=True)
                self.log_bytes += ep.log_bytes
                for t in ep.walked:
                    self.learn(a, t, False, now)
                if ep.killer:
                    cond = self.written[(ep.killer, True)]["if"]
                    if not a.liar:
                        self.redundant += cond in self.discovered
                        found.setdefault(cond, now)
                    self.learn(a, ep.killer, True, now)
                table = self.table(a, now)
                if not a.liar:
                    episodes += 1
                    deaths += ep.outcome == "died"
        for c, r in found.items():
            self.discovered.setdefault(c, r)
        return deaths, episodes

    def candidates(self, now: int) -> list[Packet]:
        out = []
        for i, a in enumerate(self.agents):
            for cond, (d, s) in a.own.items():
                then = "avoid" if d else "safe"
                if (cond, then) in a.posted:
                    continue
                out.append(Packet(cond, FLIP[then] if a.liar else then, 0.8, d + s, i, now))
        return out

    def share_score(self, p: Packet, now: int) -> float:
        """Value of a packet: danger first, new topics first, trusted and well-supported senders first."""
        same = sum(1 for q in self.board if q.condition == p.condition and q.then == p.then)
        novelty = 1 / (1 + same)
        value = 1.0 if p.then == "avoid" else 0.3
        t = float(np.mean([trust(a.record, p, now) for a in self.agents])) if self.s.trust else 1.0
        return value * novelty * t * p.confidence * p.evidence / (p.evidence + 1)

    def post(self, now: int) -> None:
        queue = self.candidates(now)
        self.rng.shuffle(queue)
        slots = len(queue) if self.s.bandwidth is None else self.s.bandwidth
        while queue and slots:
            i = max(range(len(queue)), key=lambda k: self.share_score(queue[k], now)) \
                if self.s.policy == "sharescore" else 0
            p = queue.pop(i)
            slots -= 1
            self.board.append(p)
            self.bytes_sent += p.size()
            a = self.agents[p.source]
            a.posted.add((p.condition, FLIP[p.then] if a.liar else p.then))

    def verify(self, now: int) -> None:
        """Test each new topic once for the whole village; trusted senders need less evidence."""
        for p in [q for q in self.board if q.round == now]:
            if p.condition not in self.verdicts:
                need = required_streak()
                if self.s.trust:
                    t = float(np.mean([trust(a.record, p, now) for a in self.agents]))
                    need = need - 1 if t >= 0.7 else need + 1 if t < TRUST_FLOOR else need
                test = outcome_test(self.mixed, self.agent, self.covers[p.condition],
                                    self.cfg.seed * 100 + len(self.verdicts), need)
                self.verdicts[p.condition] = test.deadly
                self.probe_episodes += test.episodes
                self.probe_deaths += test.deaths
            verdict = self.verdicts[p.condition]
            if self.s.trust and verdict is not None:       # the sender's record is public
                for a in self.agents:
                    rec = a.record.setdefault(p.source, {}).setdefault(p.condition, [0, 0])
                    rec[0 if (p.then == "avoid") == verdict else 1] += 1

    def run(self) -> dict:
        s = self.s
        curve, success, total_deaths = [], [], 0
        for now in range(s.rounds):
            total_deaths += self.explore(now)[0]
            if s.share:
                self.post(now)
                if s.verify:
                    self.verify(now)
            outcomes = []
            for i, a in enumerate(self.agents):
                if a.liar:
                    continue
                table = self.table(a, now)
                outcomes += [play(self.test, self.agent, eval_seed(self.cfg.seed, now * 1000 + i * s.evaluate + k),
                                  lambda t, _, tb=table: tb[t], blind=True).outcome for k in range(s.evaluate)]
            curve.append(outcomes.count("died") / len(outcomes))
            success.append(outcomes.count("goal") / len(outcomes))
        honest = s.n_agents - s.liars
        safe_at = next((r + 1 for r, d in enumerate(curve) if d <= 0.05), s.rounds + 1)
        liar_ids = {i for i, a in enumerate(self.agents) if a.liar}
        judge = [a for a in self.agents if not a.liar]
        last = {}
        for p in self.board:
            last[p.source] = p
        t_of = {i: float(np.mean([trust(a.record, p, s.rounds) for a in judge])) for i, p in last.items()}
        return {"success_final": success[-1], "death_final": curve[-1], "success_mean": float(np.mean(success)),
                "death_curve": curve, "rounds_to_safe": safe_at,
                "explore_deaths_per_agent": total_deaths / honest,
                "redundant_per_agent": self.redundant / honest,
                "bytes": self.bytes_sent, "raw_log_bytes": self.log_bytes, "packets": len(self.board),
                "probe_episodes": self.probe_episodes, "probe_deaths": self.probe_deaths,
                "deaths_with_probes_per_agent": (total_deaths + self.probe_deaths) / honest,
                "trust_honest": float(np.mean([t for i, t in t_of.items() if i not in liar_ids] or [0.5])),
                "trust_liar": float(np.mean([t for i, t in t_of.items() if i in liar_ids] or [0.5]))}


def simulate(job: tuple) -> dict:
    """Worker: {condition name: metrics} for one training run."""
    from research.levels.common import body
    cfg, written, covers, settings, homes = job
    agent = body(cfg)
    return {name: Village(cfg, agent, written, covers, s, homes).run() for name, s in settings.items()}
