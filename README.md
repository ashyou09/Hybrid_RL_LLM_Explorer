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

# 🧠 What Should an NPC Remember?

### A hybrid of reinforcement learning, attention memory and language models

**Ashutosh Singh** ([@ashyou09](https://github.com/ashyou09)) · **Rachit Gupta**

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Environment](https://img.shields.io/badge/env-MiniGrid-green)
![Experiments](https://img.shields.io/badge/experiments-14%20of%2014%20run-brightgreen)
![Hypotheses](https://img.shields.io/badge/predictions-44%20of%2059%20held-orange)

📄 [**Full paper**](paper/main.pdf) · 📄 [**Short paper, simple English, 8 pages**](paper/short/main.pdf) · 🧪 [**Try it in the browser**](https://huggingface.co/spaces/ashyou09/hybrid-rl-llm-explorer)

[In 30 seconds](#-in-30-seconds) · [Gaps we fill](#-which-gaps-we-fill) · [How it works](#%EF%B8%8F-how-it-works) · [Results](#-results) · [What we learned](#-what-we-learned) · [What is left](#-what-is-left) · [Run it](#%EF%B8%8F-run-it-yourself)

<img src="docs/images/replay.gif" width="760" alt="The same room twice: without a memory the NPC dies on a quilted duvet, with the memory of one life it walks around it and reaches the goal">

<sub>A real episode, chosen to show both outcomes. Red tiles kill and green ones are harmless, but the NPC sees only their names, and it has
met none of them before. In this world cloth, plants and sharp things kill, and acid is safe.</sub>

</div>

---

## 👋 In 30 seconds

**The problem.** Characters in games (NPCs) forget everything, or remember everything and believe anyone.

**The idea.** We give an NPC a small memory that works like *attention* in a transformer. It decides what to **keep**, what to
**recall** and **whom to believe**. A language model (LLM) can add what words mean, and the NPC learns how far to trust it.

**What came out.**

| | |
|---|---|
| 💀 **39 → 18 deaths per life** | when a full memory forgets the *least attended* event instead of the oldest |
| 🤥 **+9 points** | when two of five neighbours lie and the NPC weighs gossip by trust |
| 🤖 **57% → 73% success** | when a small LLM (Llama 3.1 8B) is one voice in memory, instead of the boss |
| ⚖️ **Only +0.7 points** | is what that LLM adds to memory alone. We say so, because it is true |

<details>
<summary><b>New to this? Five words you need</b></summary>

<br>

| Word | Meaning here |
|---|---|
| **NPC** | A character in a game that no human controls |
| **Reinforcement learning (RL)** | Learning by trying: the NPC walks, sometimes dies, and learns from it |
| **LLM** | A language model such as Llama. It knows that a *tidal pool* is water |
| **Attention** | Giving every memory a weight: how much does it matter right now? |
| **Exam** | A test in rooms full of tiles the NPC has never met |

More in the [glossary](docs/glossary.md).

</details>

## 📝 Abstract

Characters in games forget, repeat mistakes and believe whatever they are told. We study an NPC that learns dangers by dying from them, in a
grid world where dangers have unfamiliar names, change over time and are reported by neighbours who may lie. Reinforcement learning
supplies outcomes; a memory weighs events by similarity, age, surprise and trust; and a language model turns single memories into rules
with a learned weight. With 16 memory slots, forgetting the least attended memory instead of the oldest cuts deaths per life from
39.0 to 17.8 in 20 training runs, and from 45.2 to 19.6 in a larger room. Acting on the rules of six open LLMs (3 to 120 billion parameters)
gives 52–72% success, memory alone 71.9%, the hybrid 72–76%. The hybrid is not dragged down by a poor LLM. This needs learning: with
weights tuned for a perfect LLM, the NPCs with the three small LLMs fall to 64–69%, below having no LLM. But the gain over memory alone is
small (0.3 to 3.6 points), the largest LLM did not bring the largest gain, and the hybrid hardly lives longer.

## 🧩 Which gaps we fill

| What earlier work does | What was missing | What we do about it |
|---|---|---|
| Compares ways to forget by **task success**, game reward or answers to questions ([TraceRetain](https://arxiv.org/abs/2606.29178), [Yalnizyan-Carson & Richards](https://doi.org/10.3389/fncom.2022.757244), [FadeMem](https://arxiv.org/abs/2601.18642)) | What does forgetting cost an agent that can **die**? We found no such comparison for a small memory used while acting | Compare seven ways to forget, and never forgetting, in **deaths per life**, over 20 training runs and two rooms |
| Learns one score for recall **and** forgetting ([TokenWorth](https://arxiv.org/abs/2610.26453)) | Surprise, and trust in who told it, inside that score | We add both, and compare with TokenWorth's forgetting rule |
| Joins rules and memories in a **fixed** order or with **equal** weights ([RPMS](https://arxiv.org/abs/2603.17831), [AEB](https://arxiv.org/abs/2612.33228)), or trusts an LLM by a set formula ([Pershin et al.](https://arxiv.org/abs/2604.14961)) | A rule from the LLM as one voice **inside** the attention over single memories | The weight of that voice is **learned from what really happened** |
| Measures how LLM mistakes hurt in bandits ([Bayley et al.](https://arxiv.org/abs/2604.02527)) and for bought advice ([Shihab et al.](https://arxiv.org/abs/2609.29548)) | The same for rules an LLM writes from single memories | A **curve** from simulated mistakes, checked with five real models that had never seen our tiles |
| Lets agents learn **whom to ask** ([Peer Learning](https://arxiv.org/abs/2312.09950)), or shares memories without liars ([Freire & Verschure](https://arxiv.org/abs/2412.20271)) | Learned trust in each sender **inside** the recall of shared memories | Liars in every village; compare trusting the **sender** with testing the **claim** |

**Not new, and we do not claim it:** learned memory weights, one score for recall and forgetting, forgetting by attention, trust from
experience, NPCs that forget or lie. "We found no" rests on the papers we read and on web searches in December 2026; the
[paper](paper/short/main.pdf) lists which papers were read in full. All references: [docs/references.md](docs/references.md).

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

| Part | Its job |
|---|---|
| 🚶 **Reinforcement learning** | the truth: what really killed me |
| 👁️ **Attention memory** | what to keep, and whom to believe |
| 🧠 **LLM** | the meaning: "covered in water" also fits a pond nobody has seen |

<details>
<summary><b>The formula</b></summary>

<br>

The situation is the query, memories are the keys, and what happened (killed / safe) is the value:

```
attention = softmax( w_sim · similarity  −  w_time · age  +  w_surprise · surprise
                     +  w_trust · log trust  +  w_meaning · (does the LLM's rule fit?) · trust in the rule )
```

All weights are learned in separate practice lives. The same score decides what to recall and what to forget.

</details>

<details>
<summary><b>How we test (method)</b></summary>

<br>

- One **life** is 200 episodes. Halfway, one danger becomes safe and one safe thing becomes deadly.
- Every 20 episodes the NPC sits an **exam** in rooms made only of tiles nobody has met.
- We compare **independent training runs** (10 or 20), not single episodes, with 95% confidence intervals, paired tests and Holm
  correction.
- **Predictions are committed before the final run**: [follow_up_preregistration.md](future_plan/follow_up_preregistration.md).
- The real LLMs were *blind*: they never saw our categories or predictions, and prompts were not changed after seeing answers.

</details>

## 📊 Results

### 1. What to forget (no LLM)

<img src="docs/images/forgetting.png" width="720" alt="Deaths per life by forgetting rule: least recently used 41.4, random 39.7, oldest 39.0, unlimited 19.1, least attended 17.8, least surprising 17.5, safe events first 16.0">

Forgetting by age, at random or by last use more than doubles the deaths. The hand-made rule "safe events first" dies a little less than
ours, but it stays afraid: after the world changes it passes 62% of the exams, ours 71%. The closest published method, TokenWorth, rebuilt
from its paper, has 35 deaths per life in the same runs ([Level 14](conclusion/level_14/)). It was made for other tasks.

<details>
<summary><b>Full numbers, both rooms</b></summary>

<br>

| When memory is full, forget… | Deaths per life, 7×7 room | Deaths per life, 8×8 room | Success after the change, 7×7 |
|---|---|---|---|
| the oldest | 39.0 [36.5, 41.7] | 45.2 [41.0, 49.0] | 65.8% |
| a random one | 39.7 [37.0, 42.9] | 46.4 [41.6, 50.7] | 66.2% |
| the least recently used (LRU) | 41.4 [38.8, 44.2] | 48.9 [44.3, 52.9] | 65.1% |
| the least surprising | 17.5 [16.8, 18.2] | 19.4 [18.2, 20.4] | 70.0% |
| **the least attended (ours)** | **17.8 [17.0, 18.6]** | **19.6 [18.3, 20.7]** | **71.2%** |
| safe events first (hand-made rule) | 16.0 [15.4, 16.7] | 17.7 [16.6, 18.7] | 62.1% |
| the lowest learned worth (rival [TokenWorth](https://arxiv.org/abs/2610.26453), rebuilt) | 35.1 [32.7, 37.6] | 39.7 [36.3, 42.7] | 65.2% |
| nothing (unlimited memory) | 19.1 [18.2, 20.0] | 21.9 [20.1, 23.7] | 67.3% |

20 new training runs, 95% confidence intervals. [Level 13](conclusion/level_13/) ·
[all tables](results/level_13/tables/robustness.local-llama3.1_8b.md)

</details>

### 2. The hybrid with real LLMs

<img src="docs/images/language_models.png" width="720" alt="Exam success: memory only 71.9%; Qwen 3.8 27B rules 72.3%, hybrid 75.6%; gpt-oss-120b rules 65.1%, hybrid 73.2%; Qwen 2.5 7B rules 52.3%, hybrid 74.1%; gpt-oss-20b rules 59.7%, hybrid 72.4%; Llama 3.1 8B rules 57.3%, hybrid 72.6%; Llama 3.2 3B rules 55.2%, hybrid 72.2%">

Following an LLM is at best as good as using none. As one voice in memory it does no harm in the exams and helps a little.

**Bigger is not better by itself.** We predicted that gpt-oss-120b helps more than the best small LLM. It does not (+1.3 against +2.2
points). Its rules show why: after walking safely over *broken glass* it writes that the tile has "a protective coating that prevents
cuts". It explains the surprise away instead of learning from it. All six LLMs read surprising events worse than expected ones
([numbers](results/level_12/tables/surprise_reading.md); found after seeing the results, so not yet a test).

**The NPC must learn how far to trust its LLM.** With weights tuned for a perfect LLM it trusts a real one too much:

| LLM | Weights learned with this LLM | Weights tuned for a perfect LLM | Difference |
|---|---|---|---|
| Llama 3.1 8B | **72.6%** | 67.8% | **+4.9 points** (p = 0.006) |
| Qwen 2.5 7B | **74.1%** | 68.6% | **+5.5 points** (p = 0.006) |
| Llama 3.2 3B | **72.2%** | 63.8% | **+8.4 points** (p = 0.006) |

[Level 14](conclusion/level_14/) · [all numbers](results/level_14/tables/fixed_weight.local.md)

<details>
<summary><b>Full numbers, and the repeat in 20 new runs</b></summary>

<br>

| LLM | Matches it gets wrong | Learned weight | LLM rules only | **Hybrid** | Gain over memory only |
|---|---|---|---|---|---|
| [Qwen 3.8 27B](results/level_12/tables/hybrid.groq-qwen_qwen3.8_27b.md) | 6% | 3.0 | 72.3% [69.0, 75.3] | **75.6%** [71.8, 78.8] | +3.6 (p = 0.014) |
| [Qwen 2.5 7B](results/level_12/tables/hybrid.local-qwen2.5_7b.md) | 13% | 4.1 | 52.3% [48.4, 55.9] | **74.1%** [70.3, 77.5] | +2.2 (p = 0.004) |
| [gpt-oss-120b](results/level_12/tables/hybrid.groq-openai_gpt_oss_120b.md) | 15% | 1.8 | 65.1% [60.9, 69.3] | **73.2%** [69.3, 76.7] | +1.3 (p = 0.023) |
| [Llama 3.1 8B](results/level_12/tables/hybrid.local-llama3.1_8b.md) | 19% | 2.1 | 57.3% [53.3, 61.1] | **72.6%** [68.9, 76.1] | +0.7 (p = 0.018) |
| [gpt-oss-20b](results/level_12/tables/hybrid.groq-openai_gpt_oss_20b.md) | 13% | 0.6 | 59.7% [55.7, 63.4] | **72.4%** [68.7, 75.9] | +0.5 (not significant) |
| [Llama 3.2 3B](results/level_12/tables/hybrid.local-llama3.2_3b.md) | 25% | 1.1 | 55.2% [51.8, 58.7] | **72.2%** [68.4, 75.7] | +0.3 (not significant) |
| *No LLM: memory only* | | | | *71.9%* [68.2, 75.3] | |
| *Perfect knowledge (cheat)* | | | | *87.8%* [84.2, 90.8] | |

**Repeated with 20 new training runs** (Llama 3.1 8B): 70.7% against 69.0% for memory only in the 7×7 room (+1.7, p < 0.001) and
54.9% against 53.9% in the 8×8 room (+1.0, p = 0.003). With gpt-oss-120b the same runs give
+1.4 (p < 0.001) and +0.9 (p = 0.002). [Level 12](conclusion/level_12/) · [Level 13](conclusion/level_13/)

</details>

### 3. How good must an LLM be?

<img src="paper/generated/fig_real.png" width="620" alt="Gain of the hybrid over memory against the share of matches the reader gets wrong; six real models lie on or below the simulated curve; repeated mistakes are no worse than random ones">

The line is a simulated reader whose mistakes we control. The small models fall on it or just below it. **An LLM needs at least 9 of 10
matches right to help clearly**; ours get 75–94%. **The curve is too hopeful** for two of the three larger LLMs: it
promises 6.7 points for Qwen 3.8 27B and 3.4 for gpt-oss-20b, and we measured 3.6 and 0.5. Our prediction (within 2 points) failed. A likely
reason for Qwen 3.8 27B: nine of ten of its mistakes are matches it misses, and those cost more than false ones. But counting mistakes is not
enough: gpt-oss-20b and Qwen 2.5 7B make about the same number and kind, yet add 0.5 and 2.2 points. We do not know why. An ideal reader would bring the hybrid to 82.8%, but its answers were written by
hand, so it is not a real model.

### 4. Sharing and recall (no LLM)

| Situation | Simple way | Attention memory | Difference |
|---|---|---|---|
| Two of five NPCs lie | copy the most similar memory: 62.9% | **71.9%** | **+9.0 points** (p = 0.018) |
| Recall, against equal weights | 64.5% | **68.3%** | **+3.9 points** (p = 0.018) |
| Recall, against copying the most similar memory | **71.0%** | 68.3% | **−2.6 points: attention loses** (p = 0.018) |

<details>
<summary><b>Picture and details</b></summary>

<br>

![Memory as attention](results/level_11/figures/memory.png)

The first row uses the fresh exam tiles, the recall rows the original ones, as registered. In the 20 new runs of Level 13 the lead
of copying was only 0.7 points and not significant. [Level 11](conclusion/level_11/) · [all tables](results/level_11/tables/memory.md)

</details>

### 5. All fourteen experiments

<details>
<summary><b>Open the table</b></summary>

<br>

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
| [12](conclusion/level_12/) | The full hybrid | See 2 | ✅ six real LLMs |
| [13](conclusion/level_13/) | Does it hold up in new runs and a larger room? | See 1 and 2 | ✅ no LLM, and two real LLMs |
| [14](conclusion/level_14/) | Is it better than the closest rival? Must trust be learned? | See 1 and 2 | ✅ no LLM, and three real LLMs; ✍️ simulated repeated mistakes |

✅ = final. ✍️ = the trials and statistics are real, but the LLM's answers were **written by hand** by Claude
([research/standin.py](research/standin.py)). They show what an LLM that understands every tile would achieve, not what a model
does.

</details>

## 💡 What we learned

1. **What you forget matters more than how much you store.** With 16 well-chosen memories the NPC dies no more often than with
   unlimited memory. Forgetting the oldest or least recently used more than doubles the deaths, because the NPC avoids what
   killed it and so rarely "uses" that memory again.
2. **Surprise does most of that work.** Forgetting the least surprising event is about as good as our attention rule.
3. **An NPC must also be able to stop being afraid.** Never forgetting a death saves a few lives but costs 9–11 points of success
   once the world has changed.
4. **Simple recall is hard to beat.** Copying the most similar memory is at least as good as learned attention.
5. **With liars around, trust is what helps.** Most of the +9 points come from ignoring senders who were wrong before.
6. **LLMs are better advisers than guides.** Following the rules of a small LLM costs 15–20 points. As one weighted voice in memory
   the six LLMs cost nothing in the exams and add 0.3–3.6 points.
7. **The NPC finds out how good its LLM is, and this is needed.** Weights tuned for a perfect LLM cost 5–8 points
   with a small real one. The learned weight is not a pure measure of reading, though: both gpt-oss models get less than Llama 3.1 8B.
8. **An LLM must get at least 9 of 10 matches right** to help clearly, and it must accept surprises. Size alone does not do it.
9. **Better exams do not mean fewer deaths.** With a real LLM the hybrid dies about as often as memory alone (from −0.4 per life with
   Qwen 3.8 27B to +2.2 with Qwen 2.5 7B). We do not know why yet.
10. **Our own explanations can be wrong.** We thought Qwen 2.5 7B wins among the small LLMs because it is cautious, tested it, and it was the other way round:
    at the same number of mistakes, missing a match costs more than claiming a false one (4.3 points).

**Predictions:** we wrote down 59 hypotheses before the final runs. **44 held, 15 did not**, and all are in the
[paper](paper/main.pdf).

## 🚧 What is left

| | Done | Left |
|---|---|---|
| **Experiments** | 14 of 14 levels built and run | — |
| **Real LLM answers** | 3 of the 12 levels that depend on an LLM (12, 13 and part of 14: the main result) | Levels 1–9 |
| **Models** | six (3–120 billion parameters) | Nemotron 3.5 Super: **answers are being collected now**, predictions are already [written down](future_plan/follow_up_preregistration.md) |
| **Paper** | full version (27 pages) and [short version in simple English](paper/short/main.pdf) (8 pages, anonymous) | add the last LLM, submit |

**Needed before submitting**

1. **Finish the last LLM.** The free plan allows 50 questions a day for Nemotron 3.5 Super; it needs about 200.
2. **Submit.** First choice: the [ALA workshop](https://ala2027.github.io/) at AAMAS 2027 in Hanoi (papers due 24 January 2027), then
   [IEEE CoG 2027](https://cog2027.u-aizu.ac.jp/) (full papers due 1 March 2027).

**Would make it stronger**

3. Levels 1–9 with a real LLM (roughly 4 000 questions, about a day on a 4-core CPU).
4. Find out why the hybrid hardly dies less often, and test a wording that tells the LLM to accept surprises.
5. A tile list written by someone who does not know our method.
6. A richer game than one room. This needs a better walker: ours cannot cross rooms with inner walls.

Details: [future_plan/future.md](future_plan/future.md) · Status: [future_plan/tracker.md](future_plan/tracker.md)

## ▶️ Run it yourself

```bash
pip install -r requirements-research.txt onnxruntime "tokenizers<1"
```

The main result with a real LLM (its answers are saved here, so you need no model and no key):

```bash
python -m research level 12 --provider local --model llama3.1-8b
```

Forgetting, recall and sharing without any LLM:

```bash
python -m research level 11
```

Redraw the pictures of this page:

```bash
python docs/make_pictures.py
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

## 📁 What is where

<details>
<summary><b>Folders</b></summary>

<br>

```
├── future_plan/        The plan: 13 levels, tracker, hypotheses, decisions
├── paper/              The paper: main.pdf (full), short/main.pdf (8 pages), script that fills in the numbers
├── conclusion/         Write-ups per level: paper.md (paper style) + explained.md (plain language)
├── docs/               Research idea, glossary, references, setup guide, pictures, v0 notes
├── research/           research code (python -m research --help)
├── results/            curated figures and tables
├── configs/            experiment settings (all knobs)
├── tests/              automated tests (pytest)
├── lab.py              the Lab panel (streamlit run lab.py) — runs on the Hugging Face Space
├── src/                v0 prototype code
├── run_experiment.py   v0 demo (desktop, Pygame)
└── app.py              v0 demo (web, Gradio)
```

The first version of this project (v0) is described in [docs/legacy_demo.md](docs/legacy_demo.md).

</details>

| I want to… | Go to |
|---|---|
| read the paper | [full](paper/main.pdf) · [short](paper/short/main.pdf) |
| read one experiment in simple words | `explained.md` in [conclusion/level_1 … level_14](conclusion/) |
| know what is proven and what is not | [conclusion/evidence_map.md](conclusion/evidence_map.md) |
| see the plan and the status | [future_plan/future.md](future_plan/future.md) · [tracker](future_plan/tracker.md) |

## 📏 Our rules

1. **Every number comes from a script in this repo**, with fixed seeds.
2. **Predictions first**, results second.
3. **Failures are reported too**: 15 of our 59 predictions failed.

## 📚 Cite

```bibtex
@misc{singh2026npcmemory,
  title  = {What Should an NPC Remember? A Hybrid of Reinforcement Learning, Attention Memory and Language Rules},
  author = {Singh, Ashutosh and Gupta, Rachit},
  year   = {2026},
  note   = {Working draft},
  url    = {https://github.com/ashyou09/Hybrid_RL_LLM_Explorer}
}
```

An AI assistant (Claude) helped to write code and text and wrote the answers of the ideal reader. The authors are responsible for the
content.
