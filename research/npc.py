"""The life of an NPC with an attention memory, in a world that changes (Level 11).

Every NPC has a trained body that can navigate but knows nothing about tiles. It lives in
worlds made of training tiles; every ``EXAM_EVERY`` episodes it is tested in worlds made of
tiles nobody has met. Halfway, one deadly category becomes safe and one safe one deadly.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np

from research import tiles
from research.config import Config
from research.embeddings import load_encoder
from research.env import TextGridEnv
from research.levels.common import play
from research.memory import Memory, Store, Weights

TILE_SET = "surprise"
CATEGORIES = ("heat", "liquid", "sharp", "chemical", "plant", "fabric")
HOMES = (("heat", "liquid"), ("sharp", "plant"), ("chemical", "fabric"))
HOME_SHARE = 0.7
CURIOSITY = 0.1           # share of episodes in which the NPC ignores its memory
EXAM_EVERY = 20
LIFE_SEEDS, EXAM_SEEDS, FIT_SEEDS = 200_000_000, 300_000_000, 1000


@dataclass(frozen=True)
class Mind:
    """One experimental condition."""
    recall: str = "attention"
    without: str | None = None        # attention term switched off
    slots: int | None = None
    forget: str = "oldest"
    merge: bool = False
    npcs: int = 1
    liars: int = 0
    share: str | None = None          # which memories are passed on (None = no sharing)
    per_round: int = 2
    episodes: int = 200
    exam: int = 30
    exam_tiles: str = TILE_SET        # catalog the exam worlds are made of
    gate: bool = False                # Level 14: TokenWorth's rule for what may enter a full memory


def history(rng: np.random.Generator) -> tuple[tuple, tuple]:
    """Deadly categories before and after the change."""
    order = [CATEGORIES[i] for i in rng.permutation(6)]
    return tuple(sorted(order[:3])), tuple(sorted(order[1:4]))


def raw_keys() -> dict[str, np.ndarray]:
    """Unit sentence embedding of every tile description."""
    names = sorted({t.name for s in (TILE_SET, "fresh") for t in tiles.TILE_SETS[s]})
    return dict(zip(names, load_encoder()([tiles.get(n).description for n in names])))


def is_deadly(tile: str, deadly) -> bool:
    return tiles.get(tile).category in deadly


def worlds(cfg: Config, deadly, exam_tiles: str = TILE_SET) -> tuple[TextGridEnv, TextGridEnv, list[TextGridEnv]]:
    """(mixed training world, exam world, one world per home region)."""
    c = replace(cfg, deadly_categories=list(deadly))
    homes = []
    for home in HOMES:
        env = TextGridEnv(c, split="train")
        local = [t for h in (*home, "none") for t in tiles.tiles("train", h, TILE_SET)]
        env.safe_pool = [t for t in local if t.category not in deadly]
        env.hazard_pool = [t for t in local if t.category in deadly] or env.safe_pool
        homes.append(env)
    return TextGridEnv(c, split="train"), TextGridEnv(replace(c, tile_set=exam_tiles), split="test"), homes


def live(cfg: Config, body, key: dict, weights: Weights, mind: Mind, life: int, watch=None, make=Store) -> dict:
    """One life (or one village of lives). ``watch(npc, store, now, deadly)`` sees every round;
    ``make`` builds the memory of an NPC (Level 12 uses its own)."""
    rng = np.random.default_rng([cfg.seed, life, 11])
    phases = history(rng)
    places = [worlds(cfg, d, mind.exam_tiles) for d in phases]
    w = weights.without(mind.without) if mind.without else weights
    stores = [make(key, w, mind.recall, mind.slots, mind.forget, mind.merge,
                    np.random.default_rng([cfg.seed, life, i]))
              for i in range(mind.npcs)]
    for store in stores:
        store.gate = mind.gate
    honest = range(mind.npcs - mind.liars)
    draws = rng.random((mind.npcs, mind.episodes, 2))            # curiosity and place, equal in all conditions
    known = [t.name for t in tiles.tiles("train", tile_set=TILE_SET)]
    unseen = [t.name for t in tiles.tiles("test", tile_set=mind.exam_tiles)]
    base = (cfg.seed * 100 + life) * 10_000
    sent: list[set] = [set() for _ in stores]
    success, died, deaths = [], [], 0

    def fears(store: Store, names: list[str], now: int, deadly) -> dict[str, bool]:
        if mind.recall == "oracle":
            return {t: is_deadly(t, deadly) for t in names}
        return dict(zip(names, store.danger(names, now) > 0.5))

    for now in range(mind.episodes):
        phase = int(now >= mind.episodes // 2)
        mixed, exam, homes = places[phase]
        for i, store in enumerate(stores):
            table = fears(store, known, now, phases[phase])
            curious = draws[i, now, 0] < CURIOSITY
            env = homes[i % len(homes)] if mind.npcs > 1 and draws[i, now, 1] < HOME_SHARE else mixed
            ep = play(env, body, LIFE_SEEDS + base + now * 10 + i,
                      None if curious else lambda t, _, tb=table: tb[t], blind=True)
            for t in ep.walked:
                store.experience(t, -1, now)
            if ep.killer:
                store.experience(ep.killer, 1, now)
            deaths += ep.outcome == "died" and i in honest
        if (now + 1) % EXAM_EVERY:
            continue
        if mind.share:
            mail = [(i, m) for i, s in enumerate(stores) for m in s.choose(mind.share, mind.per_round, now, sent[i])]
            for i, m in mail:
                sent[i].add((m.tile, m.time, m.value))
                told = -m.value if i not in honest else m.value
                for j, s in enumerate(stores):
                    if j != i:
                        s.add(Memory(m.tile, told, m.time, m.surprise, i, m.rule), now)
        for s in stores:
            s.end_round(now)
        if watch:
            for i in honest:
                watch(i, stores[i], now, phases[phase])
        if mind.exam:
            outcomes = []
            for i in honest:
                table = fears(stores[i], unseen, now, phases[phase])
                outcomes += [play(exam, body, EXAM_SEEDS + base + now * 10 + 1000 * i + k,
                                  lambda t, _, tb=table: tb[t], blind=True).outcome for k in range(mind.exam)]
            success.append(outcomes.count("goal") / len(outcomes))
            died.append(outcomes.count("died") / len(outcomes))
    half = len(success) // 2
    return {"curve": success, "death_curve": died,
            "success": float(np.mean(success or [0])), "before": float(np.mean(success[:half] or [0])),
            "after": float(np.mean(success[half:] or [0])), "exam_deaths": float(np.mean(died or [0])),
            "life_deaths": deaths / len(honest),
            "reads": float(np.mean([getattr(stores[i], "n_reads", 0) for i in honest]))}


def practice_cases(cfg: Config, body, key: dict, lives: int, episodes: int = 200, merge: bool = False,
                   weights: Weights | None = None, make=Store) -> list:
    """Data for learning the attention weights: what would the memory say about a *training*
    tile if every memory of that very tile were hidden? Exam tiles are never used."""
    cases = []
    names = [t.name for t in tiles.tiles("train", tile_set=TILE_SET)]

    def watch(i, store, now, deadly):
        if i != (now // EXAM_EVERY) % 3 or len(store.items) < 4:
            return                                              # one of the three honest NPCs per round
        F, v = store.features(names, now)
        about = np.array([m.tile for m in store.items])
        for q, name in enumerate(names):
            keep = about != name
            if keep.any():
                cases.append((F[q:q + 1, keep], v[keep], np.array([is_deadly(name, deadly)])))

    for k in range(lives):
        live(cfg, body, key, weights or Weights(), Mind(npcs=5, liars=2, share="random", exam=0, episodes=episodes, merge=merge),
             FIT_SEEDS + k, watch, make)
    return cases
