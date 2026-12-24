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
share them with others, and weigh gossip by who tells it.**

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Environment](https://img.shields.io/badge/env-MiniGrid-green)
![LLM](https://img.shields.io/badge/LLM-optional-orange)
![Status](https://img.shields.io/badge/experiments-13%20of%2013%20run-brightgreen)

[**Paper (PDF)**](paper/main.pdf) ·
[Results](#-results) ·
[What we learned](#-what-we-learned) ·
[What is left](#-what-is-left) ·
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

## 📊 Results

Every number comes from trials run with the code in this repository. Square brackets are 95% confidence intervals over
independent training runs. Success = the NPC reaches the goal in worlds made only of tiles it has never met.

### 1. Forgetting decides how often an NPC dies (no LLM)

The NPC has 16 memory slots and the dangers change halfway. 20 new training runs, two rooms
([Level 13](conclusion/level_13/), [full table](results/level_13/tables/robustness.local-llama3.1_8b.md)):

| When memory is full, forget… | Deaths per life, 7×7 room | Deaths per life, 8×8 room | Success after the change, 7×7 |
|---|---|---|---|
| the oldest | 39.0 [36.5, 41.7] | 45.2 [41.0, 49.0] | 65.8% |
| a random one | 39.7 [37.0, 42.9] | 46.4 [41.6, 50.7] | 66.2% |
| the least recently used (LRU) | 41.4 [38.8, 44.2] | 48.9 [44.3, 52.9] | 65.1% |
| the least surprising | 17.5 [16.8, 18.2] | 19.4 [18.2, 20.4] | 70.0% |
| **the least attended (ours)** | **17.8 [17.0, 18.6]** | **19.6 [18.3, 20.7]** | **71.2%** |
| safe events first (hand-made rule) | 16.0 [15.4, 16.7] | 17.7 [16.6, 18.7] | 62.1% |
| nothing (unlimited memory) | 19.1 [18.2, 20.0] | 21.9 [20.1, 23.7] | 67.3% |

### 2. The hybrid with real LLMs

The LLM reads single memories and writes rules. A rule that fits the tile ahead gives its memory extra attention, and the NPC
**learns how much to listen to the LLM**. The three models had never seen our tiles or hypotheses. Village of five NPCs, two of
them liars, dangers change halfway, 10 training runs ([Level 12](conclusion/level_12/)):

| LLM | Matches it gets wrong | Learned weight | LLM rules only | **Hybrid** | Gain over memory only |
|---|---|---|---|---|---|
| [Qwen 2.5 7B](results/level_12/tables/hybrid.local-qwen2.5_7b.md) | 13% | 4.1 | 52.3% [48.4, 55.9] | **74.1%** [70.3, 77.5] | +2.2 (p = 0.004) |
| [Llama 3.1 8B](results/level_12/tables/hybrid.local-llama3.1_8b.md) | 19% | 2.1 | 57.3% [53.3, 61.1] | **72.6%** [68.9, 76.1] | +0.7 (p = 0.018) |
| [Llama 3.2 3B](results/level_12/tables/hybrid.local-llama3.2_3b.md) | 25% | 1.1 | 55.2% [51.8, 58.7] | **72.2%** [68.4, 75.7] | +0.3 (not significant) |
| *No LLM: memory only* | | | | *71.9%* [68.2, 75.3] | |
| *Perfect knowledge (cheat)* | | | | *87.8%* [84.2, 90.8] | |

**Repeated with 20 new training runs** (Llama 3.1 8B): 70.7% against 69.0% for memory only in the 7×7 room (+1.7, p < 0.001) and
54.9% against 53.9% in the 8×8 room (+1.0, p = 0.003).

![Gain of the hybrid by reading quality](paper/generated/fig_real.png)

The blue line is a simulated reader whose mistakes we control. The real models fall on it or just below it. With an ideal
reader (answers written by hand, so not a real model) the hybrid would reach 82.8%.

### 3. Sharing and recall (no LLM)

10 training runs ([Level 11](conclusion/level_11/), [full table](results/level_11/tables/memory.md)):

| Situation | Simple way | Attention memory | Difference |
|---|---|---|---|
| Two of five NPCs lie | copy the most similar memory: 62.9% | **71.9%** | **+9.0 points** (p = 0.018) |
| Recall, against equal weights | 64.5% | **68.3%** | **+3.9 points** (p = 0.018) |
| Recall, against copying the most similar memory | **71.0%** | 68.3% | **−2.6 points: attention loses** (p = 0.018) |

The first row uses the fresh exam tiles, the recall rows the original ones, as registered. In the 20 new runs of Level 13 the lead
of copying was only 0.7 points and not significant.

![Memory as attention](results/level_11/figures/memory.png)

### 4. All thirteen experiments

| Level | Question | What we measured | Evidence |
|---|---|---|---|
| [1](conclusion/level_1/) | Does remembering the exact killers help on new dangers? | No: 52.0% success with it and without it | ✅ no LLM |
| [2](conclusion/level_2/) | What if water kills and fire is safe? | Common sense alone 42.9%, no help 49.0%, with five deaths of experience 86.2% | ✍️ ideal reader |
| [3](conclusion/level_3/) | How should a rule be tested? | Watching the outcome settles 78–92% of rules, comparing rewards 18–27% | ✍️ ideal reader |
| [4](conclusion/level_4/) | When should the LLM be asked? | Once per new tile: 20 calls instead of 703–881 | ✍️ ideal reader |
| [5](conclusion/level_5/) | Does sharing help? | Safe after 1.1 rounds instead of 6.8 | ✍️ ideal reader |
| [6](conclusion/level_6/) | Does it work with 20 agents? | 86.8% with two chosen messages per round, 87.9% with unlimited sharing, 71.3% with none | ✍️ ideal reader |
| [7](conclusion/level_7/) | Is an LLM needed? | Not after 5 deaths (68.9% against 71.3% for copying); after 20 deaths 86.3% against 75.6% | ✍️ ideal reader |
| [8](conclusion/level_8/) | Can testing cost fewer deaths? | 13–16 deaths per rule become 1–2.4 | ✍️ ideal reader |
| [9](conclusion/level_9/) | Trust the sender or test the claim? | Testing: 87.7% under all four attacks. Trust: 84.8–86.8%, no clear benefit | ✍️ ideal reader |
| [10](conclusion/level_10/) | Does practice with a shield help the body? | No: it gets stuck more often, in the worst world 25.4% instead of 9.5% | ✅ no LLM |
| [11](conclusion/level_11/) | Memory as attention | See 3 | ✅ no LLM |
| [12](conclusion/level_12/) | The full hybrid | See 2 | ✅ three real LLMs |
| [13](conclusion/level_13/) | Does it hold up in new runs and a larger room? | See 1 and 2 | ✅ no LLM, and one real LLM |

✅ = final. ✍️ = the trials and statistics are real, but the LLM's answers were **written by hand** by Claude
([research/standin.py](research/standin.py)). They show what an LLM that understands every tile would achieve, not what a model
does.

## 🧠 What we learned

1. **What you forget matters more than how much you store.** With 16 well-chosen memories the NPC dies no more often than with
   unlimited memory. Forgetting the oldest or least recently used more than doubles the deaths, because the NPC avoids what
   killed it and so rarely "uses" that memory again.
2. **Surprise does most of that work.** Forgetting the least surprising event is about as good as our attention rule.
3. **An NPC must also be able to stop being afraid.** Never forgetting a death saves a few lives but costs 9–11 points of success
   once the world has changed.
4. **Simple recall is hard to beat.** Copying the most similar memory is at least as good as learned attention.
5. **With liars around, trust is what helps.** Most of the +9 points come from ignoring senders who were wrong before.
6. **Small LLMs are bad guides but harmless advisers.** Following their rules costs 15–20 points. As one weighted voice in memory
   they cost nothing in the exams and add 0.3–2.2 points.
7. **The NPC finds out how good its LLM is.** The better the model reads, the more weight it learns.
8. **An LLM must get about 9 of 10 matches right** to help clearly. Our three models get 75–87%.
9. **Better exams do not mean fewer deaths.** With a real LLM the hybrid dies as often as memory alone, or slightly more
   (+0.4 per life; with Qwen +2.2). We do not know why yet.
10. **Our own explanations can be wrong.** We thought Qwen wins because it is cautious, tested it, and it was the other way round:
    at the same number of mistakes, missing a match costs more than claiming a false one (4.3 points).

**Predictions:** we wrote down 45 hypotheses before the final runs. **33 held, 12 did not**, and all are in the
[paper](paper/main.pdf).

**Not new:** memory weights that are learned, forgetting by attention, and NPCs that forget or lie all existed before
([references](docs/references.md)). What we add is measuring them in deaths, with unseen dangers, a changing world and liars, and a
hybrid that learns how far to trust its LLM.

## 🚧 What is left

| | Done | Left |
|---|---|---|
| **Experiments** | 13 of 13 levels built and run | — |
| **Real LLM answers** | 2 of the 11 levels that depend on an LLM (12 and 13, the main result) | Levels 1–9 |
| **Models** | three small ones (3–8 billion parameters) | one large one |
| **Paper** | complete 23-page draft with every number filled in by script | shorten, check, submit |

**Needed before submitting**

1. **Run Level 12 with a large LLM**, for example Llama 3.3 70B. This is the most important open question: does a better reader give
   the clear gain our curve predicts? It needs about 200 questions and an API key or a GPU.
2. **Read the closest papers in full** (PRECEPT, RPMS, Chen & Cheng 2026, Zhang et al. 2025, Chua et al. 2025). So far most were
   checked only through abstracts and search listings.
3. **Choose a venue**, shorten the paper to its page limit, and hide names and this link if the review is anonymous.

**Would make it stronger**

4. Levels 1–9 with a real LLM (roughly 4 000 questions, about a day on a 4-core CPU).
5. Find out why the hybrid does not die less often.
6. A tile list written by someone who does not know our method.
7. A richer game than one room. This needs a better walker: ours cannot cross rooms with inner walls.

Details: [future_plan/future.md](future_plan/future.md) · Status: [future_plan/tracker.md](future_plan/tracker.md)

## ⚙️ How it works

```mermaid
flowchart LR
    W["🌍 World<br/>NPC steps on a tile:<br/>dies or survives"] -->|what happened| M["🗂️ Memory<br/>16 slots; forgets<br/>the least attended"]
    N["👥 Neighbours<br/>two of five lie"] -->|messages, weighed by trust| M
    M -->|one memory| L["🧠 LLM<br/>'the tile is covered in water'"]
    L -->|rule = extra attention,<br/>learned weight| A{"👁️ Attention<br/>similarity, age, surprise,<br/>trust, meaning"}
    M --> A
    A -->|dangerous| X["🛑 avoid the tile"]
    A -->|safe| G["🚶 walk on (RL body)"]
```

**Example.** The NPC dies in a *garden pond*. The LLM reads that memory and writes "covered in water". Later the NPC sees a *tidal
pool* for the first time. The rule fits, the old memory gets more attention, and the NPC walks around it.

## ▶️ Repeat the experiments

```bash
pip install -r requirements-research.txt
```

For the memory experiments also (small, downloads an 80 MB text encoder once):

```bash
pip install onnxruntime "tokenizers<1"
```

The main result with a real LLM (its answers are saved here, so you need no model and no key):

```bash
python -m research level 12 --provider local --model llama3.1-8b
```

Forgetting, recall and sharing without any LLM:

```bash
python -m research level 11
```

A level with the hand-written answers:

```bash
python -m research level 2 --provider claude-manual
```

Other models, API keys and running times: [docs/setup.md](docs/setup.md). Raw numbers of every run are in `results/level_*/tables/*.json`.

## 🧪 The Lab

A browser panel to **watch** the agent and **turn knobs** like a scientist: number of
hazards and decoys, how much the learner experienced, which LLM, how strict the
matching is. Every episode is replayed with the shield's reasoning under each frame.

**Online:** [huggingface.co/spaces/ashyou09/hybrid-rl-llm-explorer](https://huggingface.co/spaces/ashyou09/hybrid-rl-llm-explorer)
· **Locally:**

```bash
streamlit run lab.py
```

![The Lab](results/level_1/figures/lab_screenshot.png)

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

| Part | Choice |
|---|---|
| World | Gymnasium + MiniGrid with a text layer that describes every tile |
| Body | Tabular Q-learning, no GPU |
| Memory | MiniLM sentence embeddings + six learned weights |
| Real LLMs | Llama 3.1 8B, Qwen 2.5 7B, Llama 3.2 3B, 4-bit, on a 4-core CPU |
| Also supported | Groq, OpenRouter, Ollama, Claude |

**The v0 prototype** (first version of this project, runs locally) is described in [docs/legacy_demo.md](docs/legacy_demo.md).

## 📏 Research principles

1. **Every number comes from a script in this repo**, with fixed seeds and the command shown.
2. **Expected results are hypotheses, not facts**, until measured.
3. **Failures are reported too** — a hypothesis that turns out false is a result.
4. **Only checked references** are cited ([docs/references.md](docs/references.md)).

How we work: [CONTRIBUTING.md](CONTRIBUTING.md)

## 👤 Author

**Ashutosh Singh** ([@ashyou09](https://github.com/ashyou09)) — research project in progress.
