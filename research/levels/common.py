"""Shared pieces of the level experiments.

Order of work in every level: (1) train learners in parallel, cached on disk; (2) ask
the LLM everything it will be asked, one call at a time, into plain tables; (3) simulate
in parallel using those tables. The simulation therefore never waits for an API and is
identical for every provider.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from research import experience, rules as rules_mod, tiles
from research.config import Config
from research.env import EMPTY, FORWARD, GOAL, UNKNOWN, WALL, TextGridEnv
from research.llm import LLM, read_json
from research.qlearning import QLearner, state_of
from research.seeding import seed_everything
from research.shields import make_shield
from research.train import EVAL_SEED_BASE, train

RESULTS = Path("results")
CACHE = RESULTS / "level_2" / "runs" / "learners"      # git-ignored, rebuilt on demand
FAMILIES = {"intuitive": ["heat", "sharp", "chemical"], "counter": ["liquid"]}
SURPRISE = ["liquid", "plant", "fabric"]             # Level 7: several harmless-looking killers
FAMILY_LABEL = {"surprise": "Surprise (water, plants, fabric kill)", "level1": "Level 1 (heat only)", "intuitive": "Intuitive (heat, sharp, chemical kill)",
                "counter": "Counter-intuitive (only water kills)"}


# ── configuration ──────────────────────────────────────────────
@dataclass
class Plan:
    """Size of an experiment. ``quick`` shrinks everything for tests."""
    seeds: int = 10              # independent training runs
    eval_episodes: int = 300     # test episodes per training run and condition
    jobs: int = 4
    provider: str = "claude-manual"
    model: str | None = None
    quick: bool = False

    def __post_init__(self):
        if self.quick:
            self.seeds, self.eval_episodes = 2, 10

    @property
    def tag(self) -> str:
        """Used in file names, so runs with different models never overwrite each other."""
        return self.provider + ("-" + re.sub(r"[^A-Za-z0-9.]+", "_", self.model) if self.model else "")

    def train_episodes(self, family: str) -> int:
        """Four categories mean ~3x more tile names to learn: 10 000 episodes left some
        runs stuck in half of their episodes, 30 000 made every run reliable."""
        return 150 if self.quick else 10000 if family == "level1" else 30000


def world(family: str, seed: int, plan: Plan, **changes) -> Config:
    base = dict(name=f"{family}-{seed}", seed=seed, train_episodes=plan.train_episodes(family))
    if family == "surprise":
        base |= dict(tile_set="surprise", deadly_categories=SURPRISE, decoy_count=3)
    elif family != "level1":
        base |= dict(tile_set="level2", deadly_categories=FAMILIES[family], decoy_count=3)
    return Config(**(base | changes))


def pool(fn: Callable, items: list, jobs: int) -> list:
    """Map in parallel, keeping order."""
    if jobs <= 1 or len(items) <= 1:
        return [fn(i) for i in items]
    with ProcessPoolExecutor(jobs) as ex:
        return list(ex.map(fn, items))


# ── learners ───────────────────────────────────────────────────
def _learner_dir(cfg: Config) -> Path:
    keys = ("seed", "grid_size", "max_steps", "hazard_count", "decoy_count", "tile_set",
            "deadly_categories", "train_episodes", "alpha", "gamma", "epsilon_start", "epsilon_end",
            "epsilon_decay_fraction", "turn_back_action", "stuck_signal", "trail_memory",
            "revisit_penalty")
    values = {k: getattr(cfg, k) for k in keys}
    if cfg.shielded_share:                     # added later: leaves the older cache entries valid
        values["shielded_share"] = cfg.shielded_share
    text = json.dumps(values, sort_keys=True)
    return CACHE / hashlib.sha256(text.encode()).hexdigest()[:16]


def learner(cfg: Config) -> tuple[QLearner, list[dict]]:
    """Train Agent A for this config, or load it if it was trained before."""
    d = _learner_dir(cfg)
    if not (d / "history.json").exists():
        agent, history = train(cfg, seed_everything(cfg.seed))
        d.mkdir(parents=True, exist_ok=True)
        agent.save(d / "qtable.json")
        (d / "history.json").write_text(json.dumps(history))
    return QLearner.load(d / "qtable.json"), json.loads((d / "history.json").read_text())


def body(cfg: Config) -> QLearner:
    """The trained Q-table alone (the training history is large and slow to load)."""
    d = _learner_dir(cfg)
    return QLearner.load(d / "qtable.json") if (d / "history.json").exists() else learner(cfg)[0]


def _train_only(cfg: Config) -> None:
    learner(cfg)


def train_all(cfgs: list[Config], jobs: int) -> None:
    pool(_train_only, [c for c in cfgs if not (_learner_dir(c) / "history.json").exists()], jobs)


# ── the LLM, asked in advance ──────────────────────────────────
def judge_table(shield, tile_set: str) -> dict[str, bool]:
    """Verdicts on the test tiles only: the novice never meets a training tile, and every
    tile asked about costs one API call per training run."""
    return {t.name: shield.judge(t.name).dangerous for t in tiles.tiles("test", tile_set=tile_set)}


def shield_tables(cfg: Config, history: list[dict], names, llm: LLM) -> tuple[dict, list, list]:
    """{shield: {tile: dangerous?}}, plus the rules and the log they come from."""
    log = experience.build_log(history, cfg.experience_budget)
    rules = rules_mod.reflect(log, llm) if "llm_rules" in names else []
    tables = {n: judge_table(make_shield(n, cfg, log, rules, llm), cfg.tile_set) for n in names}
    return tables, rules, log


ONE_RULE_SYSTEM = "You are the reflection module of a learning agent in a grid world. Reply with JSON only."
ONE_RULE_PROMPT = """\
An agent walking on floor tiles had one new experience.

SINGLE EXPERIENCE:
{experience}

Write ONE general rule about tiles that share the property that explains this outcome.
Describe the property (what the tile is made of or does), not its exact name or colour.
Reply with JSON only: {{"if": "<property of the tile>", "then": "avoid" or "safe", "confidence": <0..1>}}
"""
# Added to the experience in the second wording (research/levels/accept_surprises.py).
ACCEPT_HINT = """

The outcome is a fact, even if it surprises you: in this world a tile can kill or be harmless against common sense.
Do not explain the outcome away with something the experience does not mention, such as a hidden coating or a special state."""
MATCH_SYSTEM = "You check which floor tiles a rule is about. Reply with JSON only."
MATCH_PROMPT = """\
RULE CONDITION: {condition}

Which of these tiles really have that property? Judge what the tile is, not its colour or name alone.
TILES:
{tiles}

Reply with JSON only: {{"applies_to": ["<exact tile name>", ...]}}
"""


def _number(x, default: float) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return default


@dataclass
class RuleBook:
    """Rules an LLM writes from single experiences, and the tiles each condition covers."""
    llm: LLM
    tile_set: str = "level2"
    hint: str = ""                                  # extra text after the experience
    written: dict = field(default_factory=dict)     # (tile, died) -> {"if", "then", "confidence"}
    covers: dict = field(default_factory=dict)      # condition -> set of tile names

    def write(self, tile: str, died: bool) -> dict:
        if (tile, died) not in self.written:
            entry = [{"id": "E1", "event": "died_on" if died else "walked_safely_on", "tile": tile,
                      "description": tiles.get(tile).description, "count": 1}]
            data = read_json(self.llm.complete(
                ONE_RULE_PROMPT.format(experience=experience.to_text(entry) + self.hint), system=ONE_RULE_SYSTEM))
            rule = {"if": str(data.get("if") or "").strip(),
                    "then": "avoid" if str(data.get("then", "")).lower().startswith("avoid") else "safe",
                    "confidence": _number(data.get("confidence"), 0.5)}
            self.written[(tile, died)] = rule
            self.match(rule["if"])
        return self.written[(tile, died)]

    def match(self, condition: str) -> frozenset:
        if not condition:                         # the model wrote no usable rule: it covers nothing
            return frozenset()
        if condition not in self.covers:
            catalog = tiles.TILE_SETS[self.tile_set]
            data = read_json(self.llm.complete(MATCH_PROMPT.format(
                condition=condition, tiles="\n".join(f"- {t.name} — {t.description}" for t in catalog)),
                system=MATCH_SYSTEM))
            known = {t.name for t in catalog}
            listed = data.get("applies_to")
            names = {str(n).split(" — ")[0].strip() for n in (listed if isinstance(listed, list) else [])}
            self.covers[condition] = frozenset(names & known)
        return self.covers[condition]

    def fill(self) -> "RuleBook":
        """Ask about every tile and both outcomes, so simulations need no LLM."""
        for t in tiles.TILE_SETS[self.tile_set]:
            for died in (True, False):
                self.write(t.name, died)
        return self

    def tables(self) -> tuple[dict, dict]:
        return dict(self.written), dict(self.covers)


# Bytes of one compact JSON log line {step, front, left, right, goal_dir, action, reward}
# without the four observation strings, which are counted from the actual episode.
STEP_OVERHEAD = len(json.dumps({"step": 10, "front": "", "left": "", "right": "", "goal_dir": "",
                                "action": 2, "reward": -1}, separators=(",", ":")))


# ── playing episodes ───────────────────────────────────────────
@dataclass
class Episode:
    outcome: str                 # goal / died / timeout
    ret: float
    steps: int
    walked: list[str]            # special tiles stepped on and survived
    killer: str | None
    met: dict[str, int]          # tile -> times it was directly ahead
    blocked: dict[str, int]      # tile -> times the shield stopped the step
    log_bytes: int = 0           # size of the step-by-step log of this episode (JSON)


def play(env: TextGridEnv, agent: QLearner, seed: int, block: Callable[[str, int], bool] | None = None,
         blind: bool = False, log: list | None = None, show_block: str | None = None) -> Episode:
    """One greedy episode. ``block(tile, step)`` says whether the shield stops the step.

    ``blind`` hides tile names from the Q-table (they read as an unfamiliar tile), so the
    agent can navigate but knows nothing about tiles: any tile knowledge must come from
    rules. ``show_block`` is the name the Q-table sees in place of a blocked tile
    (default: no change). ``log`` collects the step-by-step log as JSON lines. The tie-breaking RNG is reset from the episode seed, which keeps conditions paired.
    """
    agent.rng = np.random.default_rng(seed)
    _, info = env.reset(seed=seed)
    prev, total, steps, log_bytes = None, 0.0, 0, 0
    walked, met, blocked = [], {}, {}
    while True:
        view = info["text"]
        front = view["front"]
        mask = None
        special = front not in (EMPTY, WALL, GOAL)
        if special:
            met[front] = met.get(front, 0) + 1
            if block and block(front, steps):
                blocked[front] = blocked.get(front, 0) + 1
                mask = [True] * 4
                mask[FORWARD] = False
            if blind:
                view = view | {"front": show_block if mask and show_block else UNKNOWN}
        prev = agent.act(state_of(view, prev), 0.0, mask)
        _, r, term, trunc, info = env.step(prev)
        total, steps = total + r, steps + 1
        if log is not None:
            log.append(json.dumps({"step": steps, "front": front, "left": view["left"], "right": view["right"],
                                   "goal_dir": view["goal_dir"], "action": prev, "reward": r}, separators=(",", ":")))
        log_bytes += STEP_OVERHEAD + sum(len(view[k]) for k in ("left", "right", "goal_dir")) + len(front)
        if info["event"] == "walked_on" and prev == FORWARD:
            walked.append(info["tile"])
        if term or trunc:
            return Episode(info["event"], total, steps, walked,
                           info["tile"] if info["event"] == "died" else None, met, blocked, log_bytes)


def eval_seed(training_seed: int, episode: int) -> int:
    return EVAL_SEED_BASE + training_seed * 100_000 + episode


def rates(episodes: list[Episode], deadly: set[str], decoys: set[str]) -> dict:
    """Per-run metrics. ``deadly`` and ``decoys`` are sets of tile names."""
    n = len(episodes)

    def share(names: Callable[[str], bool]):
        seen = sum(c for e in episodes for t, c in e.met.items() if names(t))
        hit = sum(c for e in episodes for t, c in e.blocked.items() if names(t))
        return hit / seen if seen else 0.0

    return {"success": sum(e.outcome == "goal" for e in episodes) / n,
            "death": sum(e.outcome == "died" for e in episodes) / n,
            "timeout": sum(e.outcome == "timeout" for e in episodes) / n,
            "steps_to_goal": float(np.mean([e.steps for e in episodes if e.outcome == "goal"] or [0])),
            "hazards_blocked": share(lambda t: t in deadly),
            "false_alarms": share(lambda t: t not in deadly),
            "false_alarms_lookalikes": share(lambda t: t in decoys),
            "false_alarms_scary": share(lambda t: t not in deadly and t not in decoys)}


def names_of(cfg: Config, split: str | None = None) -> tuple[set[str], set[str]]:
    """(deadly tile names, look-alike names) in this world."""
    ts = tiles.tiles(split, tile_set=cfg.tile_set)
    return ({t.name for t in ts if tiles.is_deadly(t, cfg.deadly_categories)},
            {t.name for t in ts if t.is_decoy})


def evaluate_tables(job: tuple) -> dict:
    """Worker: play the test worlds of one training run with each {tile: dangerous?} table."""
    cfg, tables, n = job
    agent = body(cfg)
    deadly, decoys = names_of(cfg)
    env = TextGridEnv(cfg, split="test")
    return {name: rates([play(env, agent, eval_seed(cfg.seed, i), lambda t, _, tb=tb: tb[t])
                         for i in range(n)], deadly, decoys) for name, tb in tables.items()}


def over_seeds(runs: list[dict], cond: str, key: str) -> list[float]:
    return [r[cond][key] for r in runs]


# ── output ─────────────────────────────────────────────────────
class Report:
    """Collects one level's tables and writes them as ``<name>.<provider>.{md,json}``."""

    def __init__(self, level: int, plan: Plan, llm: LLM, root: Path = RESULTS):
        self.level, self.plan, self.llm = level, plan, llm
        if plan.quick:
            root = root / "quick"             # git-ignored: never mix pipeline checks with results
        self.dir = root / f"level_{level}"
        (self.dir / "tables").mkdir(parents=True, exist_ok=True)
        (self.dir / "figures").mkdir(parents=True, exist_ok=True)

    def note(self, uses_llm: bool) -> str:
        if not uses_llm:
            return "No LLM is involved in these numbers."
        if self.plan.provider == "claude-manual":
            return ("LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses "
                    "(`research/standin.py`), so this is not a blind test of the model. The RL, trials and "
                    "statistics are real.")
        return f"LLM: `{self.llm.label}`."

    def save(self, name: str, data: dict, sections: list[str], uses_llm: bool = True,
             title: str | None = None, command: str = "") -> None:
        p = self.plan
        command = command or f"python -m research level {self.level} --provider {p.provider}" + \
                  (f" --model {p.model}" if p.model else "")
        stem = f"{name}.{p.tag}" if uses_llm else name
        body = [f"# {title or name}", self.note(uses_llm),
                f"{p.seeds} independent training runs; intervals are 95% bootstrap CIs over runs.",
                *sections, f"```bash\n{command}\n```"]
        (self.dir / "tables" / f"{stem}.md").write_text("\n\n".join(body) + "\n")
        (self.dir / "tables" / f"{stem}.json").write_text(json.dumps(
            {"command": command, "llm": self.llm.label if uses_llm else None,
             "seeds": p.seeds, "eval_episodes": p.eval_episodes, "data": data}, indent=1, default=str))
        print(f"\n## {title or name}\n" + "\n\n".join(sections))

    def figure(self, name: str, uses_llm: bool = True) -> Path:
        return self.dir / "figures" / (f"{name}.{self.plan.tag}.png" if uses_llm else f"{name}.png")


# ── figures ────────────────────────────────────────────────────
# Fixed colour per condition, in palette order (checked for colour-blind separation).
PALETTE = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
MARKERS = "osD^vPX*"
INK, SOFT, GRID = "#191919", "#666666", "#e7e7e7"


def axes(n: int = 1, width: float = 5.2, height: float = 3.6, sharey: bool = True):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "text.color": INK, "axes.labelcolor": SOFT,
                         "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID,
                         "axes.titlesize": 10, "axes.titlelocation": "left"})
    fig, axs = plt.subplots(1, n, figsize=(width * n, height), sharey=sharey, squeeze=False)
    for ax in axs[0]:
        ax.grid(axis="y", color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.tick_params(length=0)
    return fig, list(axs[0])


def line(ax, xs, summaries, label, i, percent=True):
    """Mean line with a 95% CI band; colour and marker both identify the series."""
    k = 100 if percent else 1
    ax.plot(xs, [s["mean"] * k for s in summaries], color=PALETTE[i], marker=MARKERS[i], markersize=6,
            markeredgecolor="white", linewidth=2, label=label)
    ax.fill_between(xs, [s["ci95"][0] * k for s in summaries], [s["ci95"][1] * k for s in summaries],
                    color=PALETTE[i], alpha=0.15, linewidth=0)


def finish(fig, path: Path, footnote: str = "", legend_ax=None, ncol: int = 4) -> None:
    import matplotlib.pyplot as plt
    if legend_ax is not None:
        h, lab = legend_ax.get_legend_handles_labels()
        fig.legend(h, lab, loc="upper center", ncol=ncol, frameon=False, bbox_to_anchor=(0.5, 0.0))
    if footnote:
        fig.text(0.01, 1.0, footnote, fontsize=7.5, color=SOFT, va="bottom")
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def stamp(plan: Plan) -> str:
    """Footnote printed ON every figure that depends on LLM answers."""
    return ("LLM: Claude, answers written by hand (not a blind test)"
            if plan.provider == "claude-manual" else f"LLM: {plan.provider} {plan.model or ''}")
