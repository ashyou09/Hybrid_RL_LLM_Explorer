"""Exploratory: does the LLM read a surprising event as well as an expected one?

    python -m research.levels.surprise_reading

Not registered: written after the results of Qwen 3.8 27B and gpt-oss-120b were seen. An event is *expected* when it
agrees with what the same LLM says about the tile beforehand (broken glass kills) and *surprising* when it does not
(broken glass was safe). Uses only cached answers.
"""

from __future__ import annotations

import json

import numpy as np

from research import tiles
from research.hybrid import Reader
from research.levels.common import RESULTS, Plan, world
from research.llm import LLM

MODELS = {"Llama 3.2 3B": ("local", "llama3.2-3b"), "Llama 3.1 8B": ("local", "llama3.1-8b"),
          "Qwen 2.5 7B": ("local", "qwen2.5-7b"), "Qwen 3.8 27B": ("groq", "qwen/qwen3.8-27b"),
          "gpt-oss-20b": ("groq", "openai/gpt-oss-20b"), "gpt-oss-120b": ("groq", "openai/gpt-oss-120b"),
          "Ideal reader (written by hand)": ("claude-manual", None)}


def split(reader: Reader) -> dict:
    """Share of right matches the rules miss and share of wrong tiles they claim, by kind of event."""
    names = sorted(reader.index, key=reader.index.get)
    cats = np.array([tiles.get(n).category for n in names])
    out = {k: {"missed": [], "false": []} for k in ("expected", "surprising")}
    for (tile, died), cond in sorted(reader.conditions.items()):
        cat = tiles.get(tile).category
        if cat == "none":
            continue
        got, same = reader.covers[cond], cats == cat
        kind = out["expected" if died == reader.fears[tile] else "surprising"]
        kind["missed"].append((~got[same]).mean())
        kind["false"].append(got[~same].mean())
    return {k: {"rules": len(v["missed"])} | {m: float(np.mean(x)) for m, x in v.items()} for k, v in out.items()}


def main() -> None:
    cfg = world("surprise", 0, Plan())
    res = {name: split(Reader.ask(LLM(*spec), cfg)) for name, spec in MODELS.items()}
    lines = ["# Reading expected and surprising events (exploratory)", "",
             "Written by `python -m research.levels.surprise_reading` from cached answers. Not registered.", "",
             "| LLM | Missed, expected event | Missed, surprising event | False, expected | False, surprising | Rules (exp. / surpr.) |",
             "|---|---|---|---|---|---|"]
    for name, r in res.items():
        e, s = r["expected"], r["surprising"]
        lines.append(f"| {name} | {e['missed']:.1%} | {s['missed']:.1%} | {e['false']:.1%} | {s['false']:.1%} | {e['rules']} / {s['rules']} |")
    out = RESULTS / "level_12" / "tables" / "surprise_reading"
    out.with_suffix(".md").write_text("\n".join(lines) + "\n")
    out.with_suffix(".json").write_text(json.dumps(res, indent=1) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
