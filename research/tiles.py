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

# ── Level 7: three unrelated harmless-looking categories can kill ─
_SURPRISE: tuple[Tile, ...] = (
    Tile("mossy patch", "a soft patch of green moss", "plant", "train", "green", "MO"),
    Tile("clover field", "a small field of clover", "plant", "train", "green", "CV"),
    Tile("fern bed", "a bed of leafy ferns", "plant", "train", "green", "FE"),
    Tile("daisy meadow", "a little meadow of daisies", "plant", "test", "yellow", "DM"),
    Tile("ivy carpet", "ivy growing across the ground", "plant", "test", "green", "IV"),
    Tile("lawn strip", "a strip of freshly cut lawn", "plant", "test", "green", "LS"),
    Tile("woollen blanket", "a folded woollen blanket", "fabric", "train", "purple", "WB"),
    Tile("cotton towel", "a clean cotton towel", "fabric", "train", "blue", "CT"),
    Tile("yoga mat", "a thin foam yoga mat", "fabric", "train", "purple", "YM"),
    Tile("velvet curtain", "a velvet curtain lying on the floor", "fabric", "test", "red", "VC"),
    Tile("picnic cloth", "a chequered picnic cloth", "fabric", "test", "red", "PC"),
    Tile("quilted duvet", "a thick quilted duvet", "fabric", "test", "grey", "QD"),
    Tile("concrete slab", "a flat concrete slab", "none", "train", "grey", "CO"),
    Tile("brick paving", "a square of red brick paving", "none", "test", "red", "BP"),
)
_SHARED = ("wooden floor", "painting of a fire", "painting of a lake", "cactus painting",
           "grey gravel path", "green paint patch")
CATALOG_SURPRISE: tuple[Tile, ...] = tuple(
    t for t in CATALOG_LEVEL2 if t.category != "none" or t.name in _SHARED) + _SURPRISE


# A second list of tiles, used only to check that embedding results do not hinge on the
# first list or its train/test split (no agent ever meets these).
SECOND_LIST: dict[str, tuple[tuple[str, str], ...]] = {
    "heat": (("bonfire", "a tall bonfire"), ("boiling oil", "a puddle of boiling oil"),
             ("steam vent", "a vent blowing scalding steam"), ("ember pile", "a pile of glowing embers"),
             ("furnace mouth", "the open mouth of a lit furnace"), ("smouldering ash", "a layer of smouldering ash")),
    "liquid": (("muddy ditch", "a ditch with some muddy water"), ("fountain basin", "the basin of a small fountain"),
               ("tidal pool", "a tidal pool among rocks"), ("wet marsh", "a stretch of wet marsh"),
               ("melting snow", "a patch of melting snow"), ("canal edge", "calm water at the edge of a canal")),
    "sharp": (("barbed fence", "a fallen barbed fence"), ("saw teeth", "a row of upturned saw teeth"),
              ("shattered mirror", "pieces of a shattered mirror"), ("spear pit", "a pit lined with spears"),
              ("scrap metal", "jagged pieces of scrap metal"), ("needle heap", "a heap of needles")),
    "chemical": (("pesticide drum", "an open drum of pesticide"), ("chlorine puddle", "a puddle of strong chlorine"),
                 ("mercury spill", "a spill of liquid mercury"), ("solvent leak", "a leak of industrial solvent"),
                 ("lye bucket", "an overturned bucket of lye"), ("radioactive waste", "a barrel of radioactive waste")),
    "none": (("marble tiles", "polished marble tiles"), ("cork board", "a flat cork board"),
             ("straw mat", "a woven straw mat"), ("orange rug", "a woven orange rug"),
             ("red carpet", "a soft red carpet"), ("cold stove", "an old iron stove that has been off for years"),
             ("poster of waves", "a paper poster of ocean waves"), ("toy sword", "a small foam toy sword"),
             ("empty bottle", "an empty plastic bottle"), ("chalk drawing", "a chalk drawing on the ground")),
}

# Exam tiles for the final test of Level 11, written before any memory was tested on them.
FRESH_PLANT_FABRIC: dict[str, tuple[tuple[str, str], ...]] = {
    "plant": (("tulip rows", "neat rows of blooming tulips"), ("reed patch", "a patch of tall reeds"),
              ("wheat field", "a field of ripe wheat"), ("vine tangle", "a tangle of climbing vines"),
              ("heather slope", "a slope covered with heather"), ("cabbage bed", "a garden bed of cabbages")),
    "fabric": (("linen sheet", "a white linen sheet"), ("silk scarf", "a long silk scarf"),
               ("denim jacket", "a denim jacket on the ground"), ("felt pad", "a thick felt pad"),
               ("canvas tarp", "a folded canvas tarp"), ("wool jumper", "a knitted wool jumper")),
}
_NOT_FRESH = {t.name for t in CATALOG + _NEW + _SURPRISE}
_COLOR = {"heat": "red", "liquid": "blue", "sharp": "grey", "chemical": "purple", "plant": "green",
          "fabric": "purple", "none": "grey"}
CATALOG_FRESH: tuple[Tile, ...] = tuple(
    Tile(name, text, cat, "test", _COLOR[cat], f"{cat[0].upper()}{i}")
    for cat, group in (SECOND_LIST | FRESH_PLANT_FABRIC).items()
    for i, (name, text) in enumerate(group) if name not in _NOT_FRESH and name not in ("straw mat",))

TILE_SETS = {"level1": CATALOG, "level2": CATALOG_LEVEL2, "surprise": CATALOG_SURPRISE, "fresh": CATALOG_FRESH}
_BY_NAME = {t.name: t for t in CATALOG + _NEW + _SURPRISE + CATALOG_FRESH}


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
