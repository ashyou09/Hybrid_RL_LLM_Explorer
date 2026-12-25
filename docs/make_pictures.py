"""Draw the pictures of the README from the result files and from two real episodes.

    python docs/make_pictures.py            # all
    python docs/make_pictures.py charts     # only the charts (a second)
"""

import json
import sys
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
OUT = ROOT / "docs" / "images"

from research.levels.common import INK, SOFT, axes, finish  # noqa: E402

BLUE, GREY, RED, GREEN = "#257de0", "#b9bec5", "#d64545", "#2a9d6f"


def results(level: int, name: str) -> dict:
    return json.loads((ROOT / "results" / f"level_{level}" / "tables" / f"{name}.json").read_text())["data"]


def bars(ax, labels, values, colors, fmt, limit) -> None:
    """Horizontal bars with 95% intervals; the number stands right of the interval."""
    for y, (s, c) in enumerate(zip(values, colors)):
        ax.barh(y, s["mean"], 0.62, color=c)
        ax.plot(s["ci95"], [y, y], color=INK, linewidth=1.2)
        ax.text(s["ci95"][1] + limit * 0.015, y, fmt(s["mean"]), va="center", fontsize=10, color=INK, fontweight="bold" if c == BLUE else "normal")
    ax.set_yticks(range(len(labels)), labels, fontsize=10, color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, limit)
    ax.grid(axis="y", visible=False)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)


def forgetting() -> None:
    d = results(13, "robustness.local-llama3.1_8b")["data"]
    kinds = {"unused": "least recently used", "random": "a random memory", "oldest": "the oldest", "unlimited": "nothing (unlimited memory)",
             "unattended": "the least attended (ours)", "unsurprising": "the least surprising", "safe": "safe events first (hand-made)"}
    fig, axs = axes(1, width=7.6, height=3.7)
    bars(axs[0], list(kinds.values()), [d[f"A | forget | {k}"]["life_deaths"] for k in kinds],
         [BLUE if k == "unattended" else GREY for k in kinds], lambda v: f"{v:.1f}", 52)
    axs[0].set_title("Deaths per life, by what the NPC forgets when its 16 slots are full", color=INK, fontsize=11.5, x=-0.42)
    finish(fig, OUT / "forgetting.png")


def language_models() -> None:
    names = {"groq-qwen_qwen3.8_27b": "Qwen 3.8 27B", "groq-openai_gpt_oss_120b": "gpt-oss-120b", "local-qwen2.5_7b": "Qwen 2.5 7B",
             "local-llama3.1_8b": "Llama 3.1 8B", "groq-openai_gpt_oss_20b": "gpt-oss-20b", "local-llama3.2_3b": "Llama 3.2 3B"}
    labels, values, colors = ["Memory only, no LLM"], [], [GREY]
    for tag, name in names.items():
        d = results(12, f"hybrid.{tag}")["data"]
        if not values:
            values.append(d["village | memory | 0.0"]["success"])
        labels += [f"{name}: follow its rules", f"{name}: hybrid (ours)"]
        values += [d["village | llm+trust | 0.0"]["success"], d["village | hybrid all | 0.0"]["success"]]
        colors += [GREY, BLUE]
    fig, axs = axes(1, width=7.6, height=6.0)
    bars(axs[0], labels, values, colors, lambda v: f"{v:.1%}", 0.95)
    axs[0].set_title("Exams passed on dangers nobody has met (two of five neighbours lie)", color=INK, fontsize=11.5, x=-0.36)
    finish(fig, OUT / "language_models.png")


class Recorder:
    """Passes everything on to the environment and remembers where the NPC was."""

    def __init__(self, env):
        self.env, self.trail, self.event = env, [], None

    def reset(self, **kw):
        out = self.env.reset(**kw)
        self.trail = [(tuple(self.env.agent_pos), self.env.agent_dir)]
        return out

    def step(self, action):
        out = self.env.step(action)
        self.trail.append((tuple(self.env.agent_pos), self.env.agent_dir))
        self.event = out[4]["event"]
        return out


def draw(env, trail, title, event, deadly):
    """One panel. Red and green are for the reader: the NPC sees only the names."""
    import math
    from PIL import Image, ImageDraw, ImageFont
    from research.env import DescribedTile
    from research.npc import is_deadly
    cell, top, foot = 92, 46, 44
    size = env.width - 2
    img = Image.new("RGB", (size * cell + 16, size * cell + top + foot), "white")
    d, font = ImageDraw.Draw(img), lambda s: ImageFont.load_default(size=s)
    d.text((8, 12), title, fill=INK, font=font(21))
    xy = lambda p: (8 + (p[0] - 1) * cell, top + (p[1] - 1) * cell)                                      # noqa: E731
    for x in range(1, size + 1):
        for y in range(1, size + 1):
            a, b = xy((x, y))
            obj = env.grid.get(x, y)
            fill, text = "#f3f4f6", ""
            if isinstance(obj, DescribedTile):
                bad = is_deadly(obj.tile.name, deadly)
                fill, text = ("#f6c9c9" if bad else "#cdeadd"), obj.tile.name.replace(" ", "\n")
            elif obj is not None and obj.type == "goal":
                fill, text = "#ffe08a", "GOAL"
            d.rounded_rectangle((a + 2, b + 2, a + cell - 2, b + cell - 2), 8, fill=fill)
            if text:
                d.multiline_text((a + cell / 2, b + cell / 2), text, fill="#333333", font=font(14), anchor="mm", align="center")
    mid = lambda p: (xy(p)[0] + cell / 2, xy(p)[1] + cell / 2)                                            # noqa: E731
    path = [mid(p) for p, _ in trail]
    if len(path) > 1:
        d.line(path, fill=BLUE, width=4, joint="curve")
    (pos, way), (cx, cy) = trail[-1], mid(trail[-1][0])
    color = RED if event == "died" else BLUE
    d.ellipse((cx - 19, cy - 19, cx + 19, cy + 19), fill=color, outline="white", width=3)
    if event == "died":
        for s in (-1, 1):
            d.line((cx - 8, cy - 8 * s, cx + 8, cy + 8 * s), fill="white", width=4)
    else:
        t = way * math.pi / 2
        d.polygon([(cx + 12 * math.cos(t + k), cy + 12 * math.sin(t + k)) for k in (0, 2.5, -2.5)], fill="white")
    note = {"died": ("died", RED), "goal": ("reached the goal", GREEN)}.get(event, (f"step {len(trail) - 1}", SOFT))
    d.text((8, img.height - 34), note[0], fill=note[1], font=font(20))
    return img


def replay() -> None:
    """The same room twice: the same trained body without a memory and with the memory of one life."""
    from PIL import Image
    from research.levels.common import Plan, body, play, world
    from research.memory import Weights
    from research.npc import EXAM_SEEDS, Mind, live, raw_keys, worlds
    cfg = world("surprise", 0, Plan())
    agent, last = body(cfg), {}
    learned = results(11, "memory")["weights"]["merged"]
    w = Weights(**{k: v["per_seed"][0] for k, v in learned.items()})
    live(cfg, agent, raw_keys(), w, Mind(merge=True, slots=16, forget="unattended", exam=0), 0,
         watch=lambda i, store, now, deadly: last.update(store=store, now=now, deadly=deadly))
    store, deadly = last["store"], last["deadly"]
    exam = worlds(replace(cfg), deadly, "surprise")[1]
    block = lambda t, _: store.danger([t], last["now"])[0] > 0.5                                        # noqa: E731
    for k in range(500):
        runs = []
        for b in (None, block):
            rec = Recorder(exam)
            play(rec, agent, EXAM_SEEDS + 77_000 + k, b, blind=True)
            runs.append(rec)
        if [r.event for r in runs] == ["died", "goal"] and 6 <= len(runs[0].trail) and len(runs[1].trail) <= 16:
            break
    else:
        raise SystemExit("no example found")
    exam.reset(seed=EXAM_SEEDS + 77_000 + k)
    frames, n = [], max(len(r.trail) for r in runs)
    for s in range(1, n + 1):
        panels = [draw(exam, r.trail[:min(s, len(r.trail))], t, r.event if s >= len(r.trail) else None, deadly)
                  for r, t in zip(runs, ("Without memory", "With the memory of one life"))]
        f = Image.new("RGB", (panels[0].width * 2 + 40, panels[0].height), "white")
        f.paste(panels[0], (0, 0))
        f.paste(panels[1], (panels[0].width + 40, 0))
        frames.append(f)
    frames[0].save(OUT / "replay.gif", save_all=True, append_images=frames[1:], loop=0, duration=[450] * (n - 1) + [3500], optimize=True)
    frames[-1].save(OUT / "replay_last.png")
    print("replay: exam room", k, "deadly:", deadly, "steps:", [len(r.trail) - 1 for r in runs])


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    forgetting()
    language_models()
    if "charts" not in sys.argv[1:]:
        replay()
