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

### Memory for game characters — *what to save, what to recall, whom to believe*

**NPCs that learn from their own deaths, keep the memories that matter,
share them with others, and are not fooled by liars.**

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Environment](https://img.shields.io/badge/env-MiniGrid-green)
![LLM](https://img.shields.io/badge/LLM-optional-orange)
![Status](https://img.shields.io/badge/status-research%20in%20progress-yellow)

[**Paper (PDF)**](paper/main.pdf) ·
[What we can claim](conclusion/evidence_map.md) ·
[Research plan](future_plan/future.md) ·
[Tracker](future_plan/tracker.md) ·
[Research idea](docs/research_idea.md) ·
[Glossary](docs/glossary.md) ·
[Live Lab](https://huggingface.co/spaces/ashyou09/hybrid-rl-llm-explorer)

</div>

---

## 📌 The idea

Most game characters forget everything, or remember everything and believe anything. People do neither: a burn is
remembered longer than a hundred quiet steps, repeated events melt into one memory, and gossip counts for as much as the
person who tells it.

We treat memory like **attention in a transformer**. The present situation is the query, memories are the keys, and
what happened (it killed / it was safe) is the value:

```
attention = softmax( w_sim · similarity  −  w_time · age  +  w_surprise · surprise  +  w_trust · log trust )
```

The same learned weights are used to **recall** (what does this remind me of?), to **save** (which memory do I
forget?) and to **share** (what is worth telling?).

The project is a **hybrid of three parts**, and each does what the others cannot:

| Part | Its job |
|---|---|
| **Reinforcement learning** | the truth: what really killed me |
| **Attention memory** | what to keep, and whom to believe |
| **LLM** | the meaning: "covered in water" also fits a pond nobody has seen before |

## 🏆 Main result: the full hybrid (Level 12)

The LLM reads single memories and writes rules. A rule that fits the tile ahead gives its memory extra attention, and the
NPC **learns how much to listen to the LLM**. Village of five NPCs, two of them liars, dangers change halfway, tiles nobody
has met:

| NPC | Reached the goal | If the LLM gets half its answers wrong |
|---|---|---|
| Memory only | 71.9% | 71.9% (uses no LLM) |
| LLM rules only | 77.0% | 52.7% |
| **Hybrid** | **82.8%** | **71.5%** |
| Perfect knowledge (cheat) | 87.8% | |

![The full hybrid](results/level_12/figures/hybrid.claude-manual.png)

> ⚠️ The LLM is Claude with answers **written by hand**, so it reads every tile correctly by construction. This shows what
> the design does with a good reader. The middle chart shows what happens with worse ones: the hybrid needs about 9 of 10
> matches right for a clear gain. A run with a real LLM is the next step.

Not everywhere better: a lone NPC with honest memories does better with rules alone (86.0% against 83.4%).

## 📊 Memory as attention, without any LLM (Level 11)

No LLM is involved: these numbers are final. Ten training runs × five lives of 200 episodes, dangers change halfway,
exams on tiles nobody has met, hypotheses written down before the final run.

| Situation | Usual way | With attention | Difference |
|---|---|---|---|
| **Save:** only 16 memory slots | forget the oldest: **37.4 deaths** per life | forget the least attended: **16.9 deaths** | **−20.5** (p = 0.018) |
| **Share:** 2 of 5 NPCs lie | copy the most similar memory: 62.9% success | trust-weighted: **71.9%** | **+9.0 points** (p = 0.018) |
| **Recall:** weights | equal weights: 64.5% | learned weights: **68.3%** | **+3.9 points** (p = 0.018) |
| **Recall:** simplest baseline | copy the most similar memory: **71.0%** | learned weights: 68.3% | **−2.6 points: attention loses** (p = 0.018) |

![Memory as attention](results/level_11/figures/memory.png)

**In short:** the best 16-slot NPC recalls by plain similarity and forgets by attention: 73.5% success, the same as with
unlimited memory (73.6%). So: forget by attention (or simply by surprise), and weigh gossip by trust. Most
of the gain with liars comes from trust: a simple method that ignores proven liars is only 2.4 points behind, and one
that listens to nobody 1.4 points. (Recall rows: original exam tiles; share row: fresh tiles, as registered.)
Learned memory weights are not a new idea ([references](docs/references.md)); what we add is measuring them in deaths,
with unseen dangers, a changing world and liars.

## 🔬 Lessons in words: the language part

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

## 🪜 Twelve levels, smallest first

Each level is a complete mini-project: a question, code, results, and two write-ups.
"†" = the AI's answers were written by hand by Claude, so a run with a real LLM is still needed.

| Level | Question | Answer so far |
|---|---|---|
| [1](conclusion/level_1/) † | Do rules from a few deaths protect on never-seen hazards? | Exact memory does not help at all; correct reading would |
| [2](conclusion/level_2/) † | What if common sense is wrong (water kills, fire is safe)? | Common sense alone is worse than nothing; experience repairs it |
| [3](conclusion/level_3/) † | Does testing rules stop wrong ones? | Yes, if you watch the outcome instead of the total reward |
| [4](conclusion/level_4/) † | When should the LLM be asked? | Once per tile: remembering answers saves 97% of the calls |
| [5](conclusion/level_5/) † | Does sharing beat learning alone? | Safe after 1.1 rounds instead of 6.8 |
| [6](conclusion/level_6/) † | Does it scale to a village? | Two well-chosen messages per round are nearly enough |
| [7](conclusion/level_7/) † | Is an LLM needed at all? | Not after 5 deaths; it starts to pay off at about 10 |
| [8](conclusion/level_8/) † | Can testing cost fewer deaths? | Yes, 5–15× fewer |
| [9](conclusion/level_9/) † | What about clever liars? | Part-time liars fool trust; testing the claim is not fooled |
| [10](conclusion/level_10/) | Does practising with a shield help the body? | No, it gets stuck more often |
| [**11**](conclusion/level_11/) | **Memory as attention** | See above |
| [**12**](conclusion/level_12/) † | **The full hybrid: are the parts better together?** | See above |

Of 31 hypotheses written down before the final runs of Levels 7–12, **22 held and 9 did not**. All are in the paper.

➡️ Plan: [future_plan/future.md](future_plan/future.md) · Status: [future_plan/tracker.md](future_plan/tracker.md)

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

### 📊 Results with rules in words

> ⚠️ **The LLM here is Claude, and its answers were written by hand** ([research/standin.py](research/standin.py)) by an
> assistant that knew the tiles. AI rows therefore show what a *correct reader* would achieve; they do not test a model.
> Training, trials and statistics are real: 10 independent training runs. Rows marked ✔ involve no LLM and are final.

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
python -m research level 12 --provider claude-manual
```

```bash
python -m research level 11
```

```bash
python -m research level 2 --provider claude-manual
```

With a real LLM (needs `GROQ_API_KEY`, see [docs/setup.md](docs/setup.md)):

```bash
python -m research level 1 2 3 4 5 6 7 8 9 10 12 --provider groq
```

## 📁 Repository map

```
├── future_plan/        The plan: 12 levels, tracker, hypotheses, decisions
├── paper/              The paper: main.pdf, LaTeX, script that fills in the numbers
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
