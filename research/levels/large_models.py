"""Judge the predictions about the larger, blind LLMs (G-H1 to G-H5, O-H1 to O-H3) from the saved results.

    python -m research level 12 --provider groq --model openai/gpt-oss-120b     # and the other models
    python -m research level 13 --provider groq --model openai/gpt-oss-120b
    python -m research.levels.large_models

Nothing is simulated here. The hypotheses are in future_plan/follow_up_preregistration.md, and this file was written
before any result of a large model existed. A hypothesis whose results are missing is reported as "waiting".
"""

from __future__ import annotations

import json

import numpy as np

from research import stats
from research.levels.common import RESULTS, Plan

GROQ = {"openai/gpt-oss-120b": "gpt-oss-120b", "qwen/qwen3.8-27b": "Qwen 3.8 27B", "openai/gpt-oss-20b": "gpt-oss-20b"}
MAIN, NEMOTRON, BEST_SMALL = "openai/gpt-oss-120b", "nvidia/nemotron-3.5-super-vl:free", "qwen2.5-7b"
HYBRID, MEMORY, LLM_ONLY = "hybrid all", "memory", "llm+trust"
CLOSE = 0.02                                       # G-H4, O-H3: "within 2 points of the error curve"


def saved(level: int, name: str, provider: str, model: str | None = None) -> dict | None:
    f = RESULTS / f"level_{level}" / "tables" / f"{name}.{Plan(provider=provider, model=model).tag}.json"
    return json.loads(f.read_text())["data"] if f.exists() else None


def success(result: dict, mind: str, rate: float = 0.0) -> np.ndarray:
    return np.array(result["data"][f"village | {mind} | {rate}"]["success"]["per_seed"])


def gain(result: dict, rate: float = 0.0) -> np.ndarray:
    """Hybrid minus memory only, one number per training run."""
    return success(result, HYBRID, rate) - success(result, MEMORY)


def predicted(ideal: dict, wrong: float) -> float:
    """The gain that the error curve gives for this share of wrong matches: straight lines between its points."""
    rates = sorted(float(k.split(" | ")[2]) for k in ideal["data"] if k.startswith(f"village | {HYBRID} | "))
    return float(np.interp(wrong, rates, [gain(ideal, r).mean() for r in rates]))


def on_curve(ideal: dict, result: dict) -> dict:
    wrong = result["reading"]["wrong"]
    line, got = predicted(ideal, wrong), float(gain(result).mean())
    return {"wrong": wrong, "predicted": line, "measured": got, "off": abs(got - line), "holds": bool(abs(got - line) <= CLOSE)}


def better(tests: dict) -> dict:
    """Holm over the family; a hypothesis "A beats B" holds if the difference is positive and p (Holm) is below 0.05."""
    return {k: t | {"holds": bool(t["diff"] > 0 and t["p_holm"] < 0.05)} for k, t in stats.holm(tests).items()}


def judge() -> dict:
    ideal, small = saved(12, "hybrid", "claude-manual"), saved(12, "hybrid", "local", BEST_SMALL)
    groq = {m: r for m in GROQ if (r := saved(12, "hybrid", "groq", m))}
    out = {"tests": {}, "curve": {GROQ[m]: on_curve(ideal, r) for m, r in groq.items()}}
    if main := groq.get(MAIN):
        out["tests"] |= better({
            "G-H1 · gpt-oss-120b: hybrid − memory only": stats.paired_test(success(main, HYBRID), success(main, MEMORY)),
            "G-H2 · gpt-oss-120b: hybrid − LLM only": stats.paired_test(success(main, HYBRID), success(main, LLM_ONLY)),
            "G-H3 · gain with gpt-oss-120b − gain with Qwen 2.5 7B": stats.paired_test(gain(main), gain(small))})
    close = [c["holds"] for c in out["curve"].values()]          # registered: one model that misses is enough to fail
    out["G-H4"] = False if not all(close) else True if len(close) == len(GROQ) else None
    if twin := groq.get("openai/gpt-oss-20b"):                    # not registered: as many mistakes as Qwen 2.5 7B, another gain
        out["exploratory"] = {"gain with Qwen 2.5 7B − gain with gpt-oss-20b": stats.paired_test(gain(small), gain(twin))}
    if rooms := saved(13, "robustness", "groq", MAIN):
        out["tests"] |= better({f"G-H5 · room {k.split('world ')[1][0]}: hybrid − memory only": {x: t[x] for x in ("diff", "ci95", "p")}
                                for k, t in rooms["registered"].items() if k.startswith("R5")})
    if nemotron := saved(12, "hybrid", "openrouter", NEMOTRON):
        out["tests"] |= better({
            "O-H1 · Nemotron 3.5 Super: hybrid − memory only": stats.paired_test(success(nemotron, HYBRID), success(nemotron, MEMORY)),
            "O-H2 · Nemotron 3.5 Super: hybrid − LLM only": stats.paired_test(success(nemotron, HYBRID), success(nemotron, LLM_ONLY))})
        out["O-H3"] = on_curve(ideal, nemotron)
    return out


def report(out: dict) -> str:
    say = lambda x: "waiting" if x is None else "holds" if x else "**fails**"                                            # noqa: E731
    row = lambda name, c: (f"| {name} | {c['wrong']:.1%} | {c['predicted'] * 100:+.1f} | {c['measured'] * 100:+.1f} | "   # noqa: E731
                           f"{c['off'] * 100:.1f} | {'yes' if c['holds'] else 'no'} |")
    lines = ["# The larger LLMs against their predictions", "",
             "Written by `python -m research.levels.large_models` from the saved results of Levels 12 and 13. A missing row is still waiting for answers.", "",
             stats.TEST_HEAD.replace("p (Holm) |\n|---", "p (Holm) | Verdict |\n|---|---")]
    lines += [stats.test_row(k, t) + f" {say(t['holds'])} |" for k, t in out["tests"].items()]
    lines += ["", f"**G-H4** (the error curve predicts the gain of all three Groq models within 2 points): {say(out['G-H4'])}.  ",
              f"**O-H3** (the same for Nemotron 3.5 Super): {say(out['O-H3']['holds'] if 'O-H3' in out else None)}.", "",
              "| Model | Matches it gets wrong | Gain the curve predicts | Gain measured | Distance | Within 2 points |", "|---|---|---|---|---|---|"]
    lines += [row(m, c) for m, c in out["curve"].items()] + ([row("Nemotron 3.5 Super", out["O-H3"])] if "O-H3" in out else [])
    lines += [f"\nExploratory: {k}: {t['diff'] * 100:+.1f} points [{t['ci95'][0] * 100:+.1f}, {t['ci95'][1] * 100:+.1f}], p = {t['p']:.3f}."
              for k, t in out.get("exploratory", {}).items()]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    result = judge()
    folder = RESULTS / "level_12" / "tables"
    (folder / "large_models.json").write_text(json.dumps(result, indent=1) + "\n")
    (folder / "large_models.md").write_text(report(result))
    print(report(result))
