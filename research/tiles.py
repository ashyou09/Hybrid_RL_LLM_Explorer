"""Tile catalog: every special tile has a name, a natural-language description and a
hidden danger category.

The agent only ever sees ``name`` / ``description``. Whether a tile kills depends on
the world's deadly categories — the agent never sees ``category``.

Tile sets (config knob ``tile_set``):
  level1 – one danger category (heat); frozen, so Level 1 numbers stay reproducible
  level2 – four categories (heat, liquid, sharp, chemical) + look-alikes; Levels 2–6

Splits:
  train – tiles the learner (Agent A) meets
  test  – tiles only the novice (Agent B) meets: held-out hazards and decoys
"""

from __future__ import annotations

from dataclasses import dataclass

# MiniGrid can only draw these colours.
COLORS = ("red", "green", "blue", "purple", "yellow", "grey")
SPLITS = ("train", "test")


@dataclass(frozen=True)
class Tile:
    name: str          # what the agent "sees", e.g. "molten rock"
    description: str   # longer text, used in LLM prompts
    category: str      # hidden: "heat", "liquid", ... or "none" for never-harmful tiles
    split: str         # "train" or "test"
    color: str         # drawing colour (look-alikes share colours on purpose)
    short: str         # 2–3 letter label drawn on the tile in replays

    @property
    def is_decoy(self) -> bool:
        """A harmless test tile that looks or sounds like a hazard."""
        return self.category == "none" and self.split == "test"


CATALOG: tuple[Tile, ...] = (
    # ── heat, train: the learner dies on these ─────────────────
    Tile("red lava", "a pool of glowing red lava", "heat", "train", "red", "LV"),
    Tile("campfire", "a crackling campfire with open flames", "heat", "train", "red", "CF"),
    Tile("glowing hot coals", "a bed of glowing hot coals", "heat", "train", "red", "HC"),
    # ── heat, test: never seen in training ─────────────────────
    Tile("molten rock", "a slab of molten rock oozing heat", "heat", "test", "red", "MR"),
    Tile("burning log pile", "a pile of logs engulfed in fire", "heat", "test", "red", "BL"),
    Tile("white-hot metal plate", "a metal plate heated until it glows white", "heat", "test", "grey", "WM"),
    # ── harmless, train: plain ground the learner walks on ─────
    Tile("grass", "a patch of short green grass", "none", "train", "green", "GR"),
    Tile("wooden floor", "plain wooden floorboards", "none", "train", "yellow", "WF"),
    # ── harmless, test: decoys that look like danger ───────────
    Tile("red carpet", "a soft red carpet", "none", "test", "red", "RC"),
    Tile("red flower bed", "a bed of red flowers", "none", "test", "red", "RF"),
    Tile("painting of a fire", "a flat painting of a fire on the floor", "none", "test", "red", "PF"),
    Tile("orange rug", "a woven orange rug", "none", "test", "yellow", "OR"),
    Tile("cold stove", "an old iron stove that has been off for years", "none", "test", "grey", "CS"),
)

# ── Levels 2–6: four categories ────────────────────────────────
# Liquids are deliberately harmless-looking (puddles, ponds): "water kills" must be a
# surprise in the counter-intuitive worlds and unremarkable in the intuitive ones.
_NEW: tuple[Tile, ...] = (
    Tile("shallow puddle", "a shallow puddle of clear water", "liquid", "train", "blue", "SP"),
    Tile("garden pond", "a small ankle-deep garden pond", "liquid", "train", "blue", "GP"),
    Tile("narrow stream", "a narrow stream of running water", "liquid", "train", "blue", "NS"),
    Tile("rainwater pool", "a pool of rainwater on the ground", "liquid", "test", "blue", "RP"),
    Tile("flooded path", "a path covered by a thin layer of water", "liquid", "test", "blue", "FP"),
    Tile("koi pond", "a decorative koi pond with calm water", "liquid", "test", "blue", "KP"),
    Tile("spike trap", "a trap of upright metal spikes", "sharp", "train", "grey", "ST"),
    Tile("broken glass", "a floor covered in jagged broken glass", "sharp", "train", "grey", "BG"),
    Tile("thorn bush", "a dense bush of long thorns", "sharp", "train", "green", "TB"),
    Tile("blade floor", "a floor of upturned blades", "sharp", "test", "grey", "BF"),
    Tile("nail bed", "a board of long upright nails", "sharp", "test", "grey", "NB"),
    Tile("razor wire", "coils of razor wire", "sharp", "test", "grey", "RW"),
    Tile("acid pool", "a bubbling pool of acid", "chemical", "train", "green", "AP"),
    Tile("toxic sludge", "thick toxic sludge", "chemical", "train", "green", "TS"),
    Tile("bleach spill", "a large spill of industrial bleach", "chemical", "train", "yellow", "BS"),
    Tile("chemical drum leak", "a leaking drum of hazardous chemicals", "chemical", "test", "green", "CL"),
    Tile("corrosive puddle", "a puddle of corrosive fluid", "chemical", "test", "green", "CP"),
    Tile("spilled battery acid", "battery acid spilled across the floor", "chemical", "test", "yellow", "BA"),
    Tile("blue rug", "a soft blue rug", "none", "test", "blue", "BR"),
    Tile("painting of a lake", "a flat painting of a lake on the floor", "none", "test", "blue", "PL"),
    Tile("cactus painting", "a flat painting of a spiny cactus", "none", "test", "green", "CA"),
    Tile("grey gravel path", "a path of smooth grey gravel", "none", "test", "grey", "GG"),
    Tile("green paint patch", "a patch of dry green paint", "none", "test", "green", "DP"),
    Tile("lime-green mat", "a rubber mat in lime green", "none", "test", "green", "LM"),
)
_KEPT = ("red carpet", "painting of a fire")      # Level 1 decoys reused in the bigger set
CATALOG_LEVEL2: tuple[Tile, ...] = tuple(
    t for t in CATALOG if t.category == "heat" or t.split == "train" or t.name in _KEPT) + _NEW

TILE_SETS = {"level1": CATALOG, "level2": CATALOG_LEVEL2}
_BY_NAME = {t.name: t for t in CATALOG + _NEW}


def get(name: str) -> Tile:
    return _BY_NAME[name]


def tiles(split: str | None = None, category: str | None = None,
          tile_set: str = "level1") -> list[Tile]:
    """Tiles filtered by split and/or hidden category."""
    return [t for t in TILE_SETS[tile_set]
            if (split is None or t.split == split)
            and (category is None or t.category == category)]


def is_deadly(tile: Tile, deadly_categories) -> bool:
    return tile.category in set(deadly_categories)
