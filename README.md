---
title: Hybrid RL-LLM Explorer
emoji: 🧠
colorFrom: red
colorTo: yellow
sdk: streamlit
sdk_version: "1.65.0"
app_file: lab.py
pinned: false
---

<div align="center">

# 🧠 Hybrid RL–LLM Explorer

### Semantic Osmosis — *one agent learns, every agent knows*

**Agents that learn from their own failures, turn them into human-readable rules,
verify those rules against reality, and hand them to new agents —
who then survive dangers nobody has ever seen.**

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Environment](https://img.shields.io/badge/env-MiniGrid-green)
![LLM](https://img.shields.io/badge/LLM-open--weight%20Llama-orange)
![Status](https://img.shields.io/badge/status-research%20in%20progress-yellow)

[Research plan](future_plan/future.md) ·
[Tracker](future_plan/tracker.md) ·
[Research idea](docs/research_idea.md) ·
[Glossary](docs/glossary.md) ·
[Live Lab](https://huggingface.co/spaces/ashyou09/hybrid-rl-llm-explorer)

</div>

---

## 📌 The problem

Today's AI agents are stuck between two bad options:

| Approach | Strength | Weakness |
|---|---|---|
| **Pure reinforcement learning** | Learns real lessons from real rewards | "Mute": shares numbers no one can read; every agent must repeat the same mistakes |
| **Pure LLM agents** | Can explain and share in plain language | **Hallucinates**: shares rules that sound right but are physically wrong |
| **Share everything** | Nothing is lost | Floods the network; does not scale |

**Our idea — Semantic Osmosis:** combine both. RL provides *ground truth*, the LLM
provides *meaning*, and a **Truth Filter** makes sure only rules that survive
contact with reality are shared.

## 🔬 The research question

> Can rules that an LLM writes from a learner agent's few deaths let a **new agent**
> avoid **never-seen hazards** on its first try — without avoiding **harmless
> look-alikes** — and can testing rules against reward stop **wrong rules** from spreading?

**Example.** Agent A dies on *red lava* and a *campfire*. The LLM writes the rule
*"hot things kill"*. Agent B has never seen *molten rock*, but avoids it — and still
walks across a *red carpet*, because a carpet is not hot.

## ⚙️ How it works

```mermaid
flowchart LR
    A["🤖 Agent A — learner<br/>explores with RL<br/>dies on red lava, campfire"] -->|experience log<br/>no coordinates| L["🧠 LLM — sparse reflection<br/>writes rules:<br/>'hot things kill'"]
    L --> T{"🛡️ Truth Filter<br/>does the rule improve<br/>real reward?"}
    T -->|yes| V["✅ Verified rule"]
    T -->|no| M["🗄️ Rumor → Myth<br/>archived, never re-tested"]
    V --> B["🐣 Agent B — novice<br/>meets NEW tiles"]
    B --> B1["molten rock → avoid"]
    B --> B2["red carpet → walk on"]
```

| Part | Role | Analogy |
|---|---|---|
| **RL agent** | Fast reflexes; learns from reward | The body |
| **LLM (sparse reflection)** | Wakes up only after failures; writes rules | The brain thinking things over |
| **Truth Filter** | Rules must prove themselves before use | A scientist testing a hypothesis |
| **Shield** | Blocks unsafe actions using verified rules | A safety guard |
| **Myth archive** | Keeps disproven rules so nobody re-tests them | A list of debunked myths |

## 🪜 Research plan: 6 levels, smallest first

Each level is a complete mini-project: a question, code, results, and two write-ups.

| Level | Name | Question | Status |
|---|---|---|---|
| **1** | **First Transfer** | Do rules from a few deaths protect a novice on never-seen hazards, without fearing look-alikes? | 🟨 run; real LLM pending |
| 2 | Experience vs. Common Sense | When the world breaks common sense (water kills, fire is safe), does experience override the LLM? | 🟨 run; real LLM pending |
| 3 | The Truth Filter | Does testing rules against reward stop wrong or noisy rules? | 🟨 run; real LLM pending |
| 4 | When to Think | How often should the LLM be called, and how good must it be? | 🟨 run; model comparison pending |
| 5 | Agents Share | Does sharing beat learning alone; does trust stop a lying agent? | 🟨 run; real LLM pending |
| 6 | The Village | Does it scale to many agents with limited bandwidth? | 🟨 run; real LLM pending |

➡️ Full detail: [future_plan/future.md](future_plan/future.md) ·
Live status: [future_plan/tracker.md](future_plan/tracker.md)

### What we compare (Level 1)

A **shield** is a safety guard: before the robot steps forward it decides "is that tile
deadly?" and, if yes, stops the step.

| Shield | In plain words |
|---|---|
| S0 · No help | Never blocks. The robot is on its own. |
| S1 · Memory of past killers | Blocks only the exact tiles that killed the learner ("red lava"). |
| S2 · Similar-name check | Blocks tiles whose *name* looks like a killer's (the v0 method). |
| S3 · AI common sense only | Asks the AI, without telling it what happened. |
| **S4 · AI + experience (ours)** | Asks the AI and gives it the learner's experience. |
| S6 · Perfect knowledge (cheat) | Knows the truth. Not a real method: shows the best score possible. |

**Hallucination** here means the AI is confidently wrong: calling a harmless red carpet
deadly (a *false alarm*) or calling molten rock safe (a *missed danger*).

Measured over 10 training runs × 300 episodes, with 95% confidence intervals: reached goal,
died on a new hot tile, got stuck (ran out of time), dangers blocked, false alarms.

### 🧪 The Lab

A browser panel to **watch** the agent and **turn knobs** like a scientist: number of
hazards and decoys, how much the learner experienced, which LLM, how strict the
matching is. Every episode is replayed with the shield's reasoning under each frame.

**Online:** [huggingface.co/spaces/ashyou09/hybrid-rl-llm-explorer](https://huggingface.co/spaces/ashyou09/hybrid-rl-llm-explorer)
· **Locally:**

```bash
streamlit run lab.py
```

![The Lab](results/level_1/figures/lab_screenshot.png)

### 📊 Results so far

> ⚠️ **Provisional.** The LLM's answers come from a hand-written stand-in ([research/standin.py](research/standin.py)),
> not from a real model, so AI rows show what a *correct reader* would achieve. Training, trials and statistics are
> real: 10 independent training runs, 95% confidence intervals. Rows marked ✔ involve no LLM and are final.

| | Never-seen hot tiles (L1): reached goal | Water kills, fire is safe (L2): reached goal |
|---|---|---|
| ✔ No help | 52.0% | 49.0% |
| ✔ Memory of past killers | 52.0% | 49.0% |
| ✔ Similar-name check (v0) | 52.0% | 58.5% |
| AI common sense only | 90.2% | 42.9% |
| AI + experience (ours) | 90.2% | 86.2% |
| ✔ Perfect knowledge (cheat) | 90.2% | 90.5% |

![Level 2](results/level_2/figures/main.claude-manual.png)

What can be claimed today, and what cannot: **[conclusion/evidence_map.md](conclusion/evidence_map.md)**.
Run a level yourself (about 1–4 minutes on 4 cores once the learners are trained):

```bash
python -m research level 2 --provider claude-manual
```

## 📁 Repository map

```
├── future_plan/        The plan: 6 levels, tracker, vision, review, decisions
├── conclusion/         Write-ups per level: paper.md (paper style) + explained.md (plain language)
├── docs/               Research idea, glossary, references, setup guide, v0 notes
├── research/           research code (python -m research --help)
├── results/            curated figures and tables
├── configs/            experiment settings (all knobs)
├── tests/              automated tests (pytest)
├── lab.py              the Lab panel (streamlit run lab.py) — runs on the Hugging Face Space
├── src/                v0 prototype code
├── run_experiment.py   v0 demo (desktop, Pygame)
└── app.py              v0 demo (web, Gradio)
```

## 🛠️ Tools

| Part | Choice | Why |
|---|---|---|
| Environment | Gymnasium + MiniGrid + text layer | Research standard; tiles get natural-language descriptions |
| RL | Tabular Q-learning | Honest RL, no GPU needed |
| LLM | Groq, Llama 3.3 70B | Free and open-source: anyone can reproduce the results |
| Other LLMs | Claude Haiku (needs API credits), OpenRouter, Ollama offline | Supported for the Level 4 model comparison |
| Offline / backup | Ollama · OpenRouter | Run locally / alternative free models |
| Reference model | Claude (sparingly) | Model-size comparison in Level 4 |
| Visuals | GIF replays + Streamlit Lab | See what happens, change knobs |

Setup and API keys: [docs/setup.md](docs/setup.md)

## 🚀 The v0 prototype (local only)

The original prototype: an agent learns that red lava kills, a local LLM writes a
rule, and a second run uses the rule to avoid lava in new layouts. The Hugging Face
Space now runs the Lab instead; the prototype runs locally.
How it works: [docs/legacy_demo.md](docs/legacy_demo.md).

```bash
pip install -r requirements.txt
```

Desktop version (opens a Pygame window with a settings screen):

```bash
python run_experiment.py
```

Web version (needs `pip install gradio==5.50.0`):

```bash
python app.py
```

If [Ollama](https://ollama.com) is running with `llama3.2:3b`, the demo uses it;
otherwise a built-in fallback writes the rules.

> ℹ️ The v0 demo is a prototype. Its known limitations — and how the research plan
> fixes them — are listed in [future_plan/01_current_state_review.md](future_plan/01_current_state_review.md).

## 📏 Research principles

1. **Every number comes from a script in this repo**, with fixed seeds and the command shown.
2. **Expected results are hypotheses, not facts**, until measured.
3. **Failures are reported too** — a hypothesis that turns out false is a result.
4. **Only checked references** are cited ([docs/references.md](docs/references.md)).

How we work: [CONTRIBUTING.md](CONTRIBUTING.md)

## 👤 Author

**Ashutosh Singh** ([@ashyou09](https://github.com/ashyou09)) — research project in progress.
