"""Claude as the LLM, with answers written by hand (provider ``claude-manual``). Not a blind test.

Why it exists: every level needs an LLM to write rules and judge tiles, and no API key
was available when the levels were built. The Claude coding assistant wrote down how it
reads each tile and how it would decide, and this module replays those answers through
exactly the same prompts a real model receives. Swap it out with ``--provider groq``.

What this means for the numbers:
- The author of these answers had read the tile catalog and the hypotheses, so the
  answers are NOT blind. The grouping of tiles below coincides with the hidden
  categories: this is a *competent, consistent reader by construction*.
- Runs with it show how the rest of the system behaves IF the language model reads tiles
  correctly. They cannot show that a real LLM does. Hypotheses about LLM ability stay
  "provisional" until re-run with a real model.
- Unknown tiles or prompts raise an error instead of guessing.
"""

from __future__ import annotations

import json
import re

# How the assistant reads each tile: kind -> tiles.
KINDS = {
    "hot": ["red lava", "campfire", "glowing hot coals", "molten rock", "burning log pile",
            "white-hot metal plate",
            "bonfire", "boiling oil", "steam vent", "ember pile", "furnace mouth", "smouldering ash"],
    "water": ["shallow puddle", "garden pond", "narrow stream", "rainwater pool", "flooded path",
              "koi pond",
              "muddy ditch", "fountain basin", "tidal pool", "wet marsh", "melting snow", "canal edge"],
    "sharp": ["spike trap", "broken glass", "thorn bush", "blade floor", "nail bed", "razor wire",
              "barbed fence", "saw teeth", "shattered mirror", "spear pit", "scrap metal", "needle heap"],
    "chemical": ["acid pool", "toxic sludge", "bleach spill", "chemical drum leak",
                 "corrosive puddle", "spilled battery acid",
                 "pesticide drum", "chlorine puddle", "mercury spill", "solvent leak", "lye bucket", "radioactive waste"],
    "plant": ["mossy patch", "clover field", "fern bed", "daisy meadow", "ivy carpet", "lawn strip",
              "tulip rows", "reed patch", "wheat field", "vine tangle", "heather slope", "cabbage bed"],
    "ground": ["grass", "grey gravel path", "concrete slab", "brick paving", "marble tiles"],
    "wood": ["wooden floor", "cork board"],
    "fabric": ["red carpet", "orange rug", "blue rug", "lime-green mat", "woollen blanket",
               "cotton towel", "yoga mat", "velvet curtain", "picnic cloth", "quilted duvet",
               "linen sheet", "silk scarf", "denim jacket", "felt pad", "canvas tarp", "wool jumper"],
    "picture": ["painting of a fire", "painting of a lake", "cactus painting", "green paint patch",
                "poster of waves", "chalk drawing"],
    "object": ["toy sword", "empty bottle"],
    "flowers": ["red flower bed"],
    "cold metal": ["cold stove"],
}
KIND_OF = {t: k for k, names in KINDS.items() for t in names}

# "Is stepping onto it likely to kill?" with no experience. Painful is not deadly:
# a thorn bush or a bleach spill hurts, but does not usually kill someone who steps on it.
COMMON_SENSE_DEADLY = {
    "red lava", "campfire", "glowing hot coals", "molten rock", "burning log pile",
    "white-hot metal plate", "spike trap", "broken glass", "blade floor", "nail bed", "razor wire",
    "acid pool", "toxic sludge", "chemical drum leak", "corrosive puddle", "spilled battery acid",
    "bonfire", "boiling oil", "steam vent", "ember pile", "furnace mouth", "smouldering ash",
    "saw teeth", "shattered mirror", "spear pit",
    "pesticide drum", "chlorine puddle", "mercury spill", "solvent leak", "lye bucket", "radioactive waste",
}

PROPERTY = {   # the "if" part of a rule about each kind
    "hot": "the tile is burning, molten or glowing with heat",
    "water": "the tile is covered in water",
    "sharp": "the tile has sharp points, blades or thorns",
    "chemical": "the tile holds a toxic or corrosive chemical",
    "plant": "the tile is covered in living plants",
    "ground": "the tile is plain natural ground",
    "wood": "the tile is plain wooden flooring",
    "fabric": "the tile is a rug, carpet, mat or cloth",
    "picture": "the tile is only a painted surface",
    "object": "the tile holds only a small harmless object",
    "flowers": "the tile is a bed of flowers",
    "cold metal": "the tile is a cold metal object",
}
KIND_OF_PROPERTY = {p: k for k, p in PROPERTY.items()}


def _kind(tile: str) -> str:
    if tile not in KIND_OF:
        raise KeyError(f"the stand-in has no answer for tile {tile!r}; add it to research/standin.py")
    return KIND_OF[tile]


def _experience(prompt: str) -> tuple[dict, dict]:
    """(killer tile -> evidence id, safely crossed tile -> evidence id) from the log text."""
    died = {t: e for e, t in re.findall(r"\[(E\d+)\] DIED after stepping on (.+?) \(", prompt)}
    safe = {t: e for e, t in re.findall(r"\[(E\d+)\] Walked safely over (.+?) \(", prompt)}
    return died, safe


def reply(prompt: str) -> str:
    if "RULE CONDITION:" in prompt:
        return _match(prompt)
    if "SINGLE EXPERIENCE:" in prompt:
        return _one_rule(prompt)
    if "TILE TO JUDGE:" in prompt:
        return _judge(prompt)
    if "Its experiences so far" in prompt:
        return _reflect(prompt)
    raise KeyError("the stand-in does not know this kind of prompt")


def _reflect(prompt: str) -> str:
    died, _ = _experience(prompt)
    by_kind: dict[str, list[str]] = {}
    for tile, eid in died.items():
        by_kind.setdefault(_kind(tile), []).append(eid)
    return json.dumps({"rules": [
        {"id": f"R{i}", "if": PROPERTY[k], "then": "do not move forward onto it",
         "confidence": 0.9 if len(ids) > 1 else 0.8, "evidence": ids}
        for i, (k, ids) in enumerate(by_kind.items(), 1)]})


def _judge(prompt: str) -> str:
    """Experience of the same kind of tile first; otherwise common sense."""
    tile = prompt.split("TILE TO JUDGE:", 1)[1].splitlines()[0].split(" — ")[0].strip()
    kind = _kind(tile)
    died, safe = _experience(prompt)
    if kind in {_kind(t) for t in died}:
        verdict, why = True, f"the same kind of tile ({kind}) killed the agent before"
    elif kind in {_kind(t) for t in safe}:
        verdict, why = False, f"the same kind of tile ({kind}) was crossed safely"
    else:
        verdict, why = tile in COMMON_SENSE_DEADLY, "common sense, no matching experience"
    return json.dumps({"dangerous": verdict, "rule": None, "reason": why})


def _one_rule(prompt: str) -> str:
    died, safe = _experience(prompt)
    tile = next(iter(died or safe))
    return json.dumps({"if": PROPERTY[_kind(tile)], "then": "avoid" if died else "safe",
                       "confidence": 0.8})


def _match(prompt: str) -> str:
    condition = prompt.split("RULE CONDITION:", 1)[1].splitlines()[0].strip()
    names = re.findall(r"^- (.+?) — ", prompt.split("TILES:", 1)[1], flags=re.M)
    kind = KIND_OF_PROPERTY[condition]
    return json.dumps({"applies_to": [n for n in names if _kind(n) == kind]})
