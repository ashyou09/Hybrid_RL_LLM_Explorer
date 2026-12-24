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

Most game characters forget everything, or remember everything and believe anything. The design is inspired by people: a burn is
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

## 🏆 Main results

### 1. Forgetting: what an NPC throws away decides how often it dies (no LLM)

An NPC with only 16 memory slots, dangers change halfway. 20 new training runs, two rooms, predictions written down first
(Level 13):

| What it forgets | Deaths per life, 7×7 room | Deaths per life, 8×8 room |
|---|---|---|
| The oldest memory | 39.0 | 45.2 |
| The least recently used (LRU) | 41.4 | 48.9 |
| **The least attended (ours)** | **17.8** | **19.6** |
| Safe events before deaths (hand-made rule) | 16.0 | 17.7 |
| Nothing (unlimited memory) | 19.1 | 21.9 |

The hand-made rule dies a little less, but it stays afraid: after the world changes it reaches the goal in 62% of the exams,
ours in 71%.

### 2. The hybrid with real LLMs

The LLM reads single memories and writes rules. A rule that fits the tile ahead gives its memory extra attention, and the NPC
**learns how much to listen to the LLM**. Three open models, which had never seen our tiles or hypotheses. Village of five NPCs,
two of them liars, dangers change halfway, tiles nobody has met (Level 12):

| LLM | Matches it gets wrong | Learned weight | Memory only | LLM rules only | **Hybrid** | Gain over memory |
|---|---|---|---|---|---|---|
| Qwen 2.5 7B | 13% | 4.1 | 71.9% | 52.3% | **74.1%** | +2.2 (p = 0.004) |
| Llama 3.1 8B | 19% | 2.1 | 71.9% | 57.3% | **72.6%** | +0.7 (p = 0.018) |
| Llama 3.2 3B | 25% | 1.1 | 71.9% | 55.2% | **72.2%** | +0.3 (not significant) |
| *Ideal reader (answers written by hand)* | *0%* | *5.1* | *71.9%* | *77.0%* | *82.8%* | *+10.9* |

- **Small LLMs are bad guides.** Following their rules directly costs 15–20 points.
- **The hybrid is not dragged down.** It learns how good its LLM is and never falls below memory only.
- **The gain is small but repeats:** with Llama 3.1 8B +1.7 and +1.0 points in 20 new runs and two rooms (p < 0.005).
- **The NPC does not die less often:** about the same, or slightly more (+0.4 deaths per life; with Qwen +2.2).
- **How good must an LLM be?** About 9 of 10 matches right for a clear gain. The real models fall on or just below our
  simulated curve:

![Gain of the hybrid by reading quality](paper/generated/fig_real.png)

### 3. Recall and sharing (Level 11, no LLM)

| Situation | Usual way | With attention | Difference |
|---|---|---|---|
| **Share:** 2 of 5 NPCs lie | copy the most similar memory: 62.9% success | trust-weighted: **71.9%** | **+9.0 points** (p = 0.018) |
| **Recall:** weights | equal weights: 64.5% | learned weights: **68.3%** | **+3.9 points** (p = 0.018) |
| **Recall:** simplest baseline | copy the most similar memory: **71.0%** | learned weights: 68.3% | **−2.6 points: attention loses** (p = 0.018) |

![Memory as attention](results/level_11/figures/memory.png)

Most of the gain with liars comes from trust: a simple method that ignores proven liars is only 2.4 points behind, and one
that listens to nobody 1.4 points. In the 20 new runs of Level 13 the lead of copying over attention was only 0.7 points
and not significant. Learned memory weights are not a new idea ([references](docs/references.md)); what we add is measuring them
in deaths, with unseen dangers, a changing world and liars.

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

## 🪜 Thirteen levels, smallest first

Each level is a complete mini-project: a question, code, results, and two write-ups.
"†" = the AI's answers were written by hand by Claude: these show what a *correct reader* would achieve, not what a model does.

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
| [9](conclusion/level_9/) † | What about clever liars? | Trust showed no benefit against part-time liars; testing the claim works against all four attacks |
| [10](conclusion/level_10/) | Does practising with a shield help the body? | No, it gets stuck more often |
| [**11**](conclusion/level_11/) | **Memory as attention** | See above |
| [**12**](conclusion/level_12/) | **The full hybrid: are the parts better together?** | Yes; a little with real 3–8B models, clearly with an ideal reader |
| [**13**](conclusion/level_13/) | **Does it hold up?** 20 new runs, a larger room, more baselines | Forgetting: yes. Attention for recall: no better than copying |

Of 43 hypotheses written down before the final runs, **32 held and 11 did not**. All are in the paper.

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

### 📊 Results with rules in words (Levels 1 and 2)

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

With a real model (its answers are saved here, so no model or key is needed to repeat our numbers):

```bash
python -m research level 12 --provider local --model llama3.1-8b
```

With Groq (needs `GROQ_API_KEY`, see [docs/setup.md](docs/setup.md)):

```bash
python -m research level 1 2 3 4 5 6 7 8 9 10 12 --provider groq
```

## 📁 Repository map

```
├── future_plan/        The plan: 13 levels, tracker, hypotheses, decisions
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
| LLM | Llama 3.1 8B, Qwen 2.5 7B, Llama 3.2 3B on the CPU | Open models: anyone can reproduce the results without a key |
| Larger LLM | Groq, Llama 3.3 70B | Supported, not run yet |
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
