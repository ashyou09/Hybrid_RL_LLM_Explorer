# Level 12 — The Full Hybrid

*Sections 1–4 use an ideal reader; **Section 5 uses real, blind models**. Hypotheses were committed before the final run:
[follow_up_preregistration.md](../../future_plan/follow_up_preregistration.md). The LLM is Claude, with answers written by
hand and not blind (`research/standin.py`): at 0% error it reads every tile correctly **by construction**. The error curve
simulates a worse reader.*

## Abstract

One NPC joins the three parts of the project: reinforcement learning supplies outcomes, attention memory decides what
counts and whom to believe, and an LLM turns single memories into rules. A rule is one more attention term, and its weight
is learned. In a changing village with two liars among five NPCs, the hybrid reaches 82.8% success on unseen tiles, against
71.9% for memory alone and 77.0% for rules alone (perfect knowledge: 87.8%). If the LLM reads badly, rules alone fall to
52.7%, while the hybrid learns to ignore it and stays at 71.5%. All nine registered tests hold, including one *against* the
hybrid: a lone NPC with honest memories does better with rules alone.

## 1. Introduction

Levels 1–10 tested rules in words, Level 11 tested memory as attention. Whether they are better together was open.

## 2. Method

`score = Level 11 terms + w_meaning · covers(rule, tile) · trust(rule)`

- The LLM reads one memory ("died after stepping on garden pond") and writes the property that mattered ("covered in
  water"). A second question asks which tiles have it. Answers are collected once; lives need no LLM calls.
- `trust(rule)` falls when the rule's prediction for *another* tile was wrong.
- `w_meaning` is learned with the other weights on training tiles, with the same LLM (and the same errors).
- Setting: the village of Level 11, exams on the 42 fresh tiles, 10 training runs × 5 lives, paired exact sign-flip tests,
  Holm. Code: `research/hybrid.py`, `research/levels/level12.py`.

## 3. Results

Table: `results/level_12/tables/hybrid.claude-manual.md`.

![The full hybrid](../../results/level_12/figures/hybrid.claude-manual.png)

| Hypothesis | Difference [95% CI] | p (Holm) | Verdict |
|---|---|---|---|
| H1 hybrid − memory only | +10.9 [+10.1, +11.9] | 0.016 | **holds** |
| H2a hybrid − LLM only, newest trusted rule | +5.9 [+4.6, +6.8] | 0.016 | **holds** |
| H2b hybrid − LLM only, trust-weighted vote | +7.0 [+6.1, +7.9] | 0.016 | **holds** |
| H3 hybrid − simple hybrid (rule if one fits, else nearest) | +8.8 [+7.9, +9.7] | 0.016 | **holds** |
| H4 LLM 20% wrong: hybrid − LLM only | +14.3 [+13.1, +15.7] | 0.016 | **holds** |
| H5 LLM 50% wrong: hybrid − memory only, margin −3 | −0.4 [−0.7, −0.1] | — | **holds** |
| H6 two reads per round: most attended − random | +7.2 [+6.3, +8.0] | 0.016 | **holds** |
| H7 after the change: trust in rules − none | +2.5 [+1.8, +3.3] | 0.016 | **holds** |
| H8 lone, honest NPC: LLM only − hybrid | +2.6 [+1.4, +3.8] | 0.016 | **holds** (against the hybrid) |

| Wrong rule–tile matches | 0% | 10% | 20% | 30% | 50% |
|---|---|---|---|---|---|
| LLM only (trusted senders) | 77.0% | 65.8% | 58.4% | 54.5% | 52.7% |
| Hybrid | 82.8% | 76.3% | 72.8% | 71.8% | 71.5% |
| Learned weight of the LLM | 5.1 | 2.9 | 1.2 | 0.9 | 0.1 |

Memory only: 71.9%.

## 4. Discussion

- **The parts cover for each other.** Memory confuses meanings; rules break when a sender lies, the world changes or the
  reader errs.
- **The NPC learns how good its LLM is.** The gain is +4.4 points at 10% errors and only +0.8 at 20%.
- **Attention tells the LLM what to read.** 20 well-chosen reads per life keep 70% of the gain of 259 reads. Random reads
  bring nothing.
- **Exam success is not survival.** The full hybrid dies 14.2 times per life (memory 15.6, LLM only 14.2). With two reads
  per round it dies 17.8 times, *more* than memory alone. We do not know why. Perfect knowledge dies 9.3 times, all in the
  10% curious episodes.

## 5. Real, blind models

Six open models that had never seen the tiles or the hypotheses. Same village, bodies and exams.
Memory only: 71.9%. The three small ones ran 4-bit on the CPU, the three larger ones on Groq.

| Model | Matches wrong | Learned weight | LLM only (trusted) | Hybrid | Hybrid − memory | Deaths per life, hybrid − memory |
|---|---|---|---|---|---|---|
| Qwen 3.8 27B | 6.5% | 3.0 | 72.3% | **75.6%** | +3.6 [+2.6, +4.6], p = 0.014 | −0.4 |
| Qwen 2.5 7B | 12.6% | 4.1 | 52.3% | **74.1%** | +2.2 [+1.1, +3.2], p = 0.004 | +2.2 |
| gpt-oss-120b | 14.5% | 1.8 | 65.1% | **73.2%** | +1.3 [+0.6, +1.9], p = 0.023 | −0.1 (n.s.) |
| Llama 3.1 8B | 19.0% | 2.1 | 57.3% | **72.6%** | +0.7 [+0.3, +1.1], p = 0.018 | +0.1 (n.s.) |
| gpt-oss-20b | 12.7% | 0.6 | 59.7% | **72.4%** | +0.5 [−0.1, +1.0], n.s. | −0.1 (n.s.) |
| Llama 3.2 3B | 25.0% | 1.1 | 55.2% | **72.2%** | +0.3 [+0.0, +0.6], n.s. | +0.2 (n.s.) |

| Hypothesis | Verdict |
|---|---|
| R-H1 Llama 3.1 8B: hybrid beats memory only | **holds**, small |
| R-H2 Llama 3.1 8B: hybrid beats LLM only (+15.3) | **holds** |
| R-H3 every model: hybrid at most 3 points behind memory only | **holds** |
| R-H4 better reader, larger learned weight | **holds** (three models only) |
| G-H1 gpt-oss-120b: hybrid beats memory only | **holds**, small |
| G-H2 gpt-oss-120b: hybrid beats LLM only (+8.1) | **holds** |
| G-H3 gpt-oss-120b gains more than Qwen 2.5 7B | **fails**: −0.9 [−1.9, +0.3] |
| G-H4 each larger model gains within 2 points of the error curve | **fails**: Qwen 3.8 27B +3.6, curve +6.7; gpt-oss-20b +0.5, curve +3.4 |
| M1 same number of errors: missing matches hurts the hybrid less than false ones | **fails**, reversed: −4.3 [−5.5, −3.2] |
| M2 rules alone: missing hurts more | **holds**: +7.5 [+5.2, +9.9] |

- Llama 3.1 8B turns a death in the *garden pond* into "water" and then finds water in the acid pool and the steam vent.
- **Surprises are explained away (exploratory).** After walking safely over broken glass, gpt-oss-120b writes "a protective coating that
  prevents cuts". It misses 79% of the true matches after a surprising event and 46% after an expected one. All six models are worse
  after surprises (`surprise_reading.md`).
- The curve is too hopeful for Qwen 3.8 27B: 90% of its mistakes are missed matches, the costlier kind (M1). It is also too hopeful for gpt-oss-20b.
- **Counting mistakes is not enough.** gpt-oss-20b and Qwen 2.5 7B make about the same number and kind of mistakes, but the gain differs
  by 1.7 points [+0.6, +2.7] (p = 0.014, exploratory). We do not know why.
- "Matches wrong" needs care: a reader that always says no gets 14% wrong.
- H8 reverses: with a real model a lone, honest NPC is *worse* off with rules alone (−13.5 points for Llama 3.1 8B).

Tables: `results/level_12/tables/hybrid.local-*.md`, `error_types.claude-manual.md`.

## 6. Limitations

- 0% error is an ideal, not a finding about an LLM. Simulated errors are independent; real errors are systematic.
- Six models with one prompt each; one more registered model is still being asked. Answers of gpt-oss-20b that were cut off were asked
  once more with a longer limit and less reasoning (fixed before any result).
- All nine predictions held because development (other seeds, other exam tiles) had already shown the pattern.
- Similar systems exist (PRECEPT, RPMS, Agentic Episodic Control, see [references](../../docs/references.md)); none was run here.

## 7. Conclusion

With six real models the hybrid gains 0–4 points over memory alone and 3–22 over following the LLM. Its strength is safety: a poor LLM
does no harm. Size does not decide how much an LLM helps; a clear gain needs a reader that gets more than 9 of 10 matches right and
accepts surprising events.

## Reproducibility

About 17 minutes on 4 cores, at most 142 LLM requests:

```bash
python -m research level 12 --provider claude-manual
```

Real models (all answers are saved in the repository, no model needed):

```bash
python -m research level 12 --provider local --model llama3.1-8b
```
