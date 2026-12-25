# Tracker

Legend: ⬜ not started · 💬 discussing · 🟨 building · ✅ done

## Levels

| Level | Name | Status | Started | Finished | Conclusion |
|---|---|---|---|---|---|
| 1 | First Transfer | 🟨 built and run; real-LLM run pending | 2026-10-30 | — | [conclusion/level_1](../conclusion/level_1/) |
| 2 | Experience vs. Common Sense | 🟨 built and run; real-LLM run pending | 2026-12-23 | — | [conclusion/level_2](../conclusion/level_2/) |
| 3 | The Truth Filter | 🟨 built and run; real-LLM run pending | 2026-12-23 | — | [conclusion/level_3](../conclusion/level_3/) |
| 4 | When to Think | 🟨 built and run; real-LLM run pending | 2026-12-23 | — | [conclusion/level_4](../conclusion/level_4/) |
| 5 | Agents Share | 🟨 built and run; real-LLM run pending | 2026-12-23 | — | [conclusion/level_5](../conclusion/level_5/) |
| 6 | The Village | 🟨 built and run; real-LLM run pending | 2026-12-23 | — | [conclusion/level_6](../conclusion/level_6/) |
| 7 | Is an LLM Needed? | 🟨 built and run; real-LLM run pending | 2026-12-23 | — | [conclusion/level_7](../conclusion/level_7/) |
| 8 | Cheaper Verification | 🟨 built and run; real-LLM run pending | 2026-12-23 | — | [conclusion/level_8](../conclusion/level_8/) |
| 9 | Smarter Liars | 🟨 built and run; real-LLM run pending | 2026-12-23 | — | [conclusion/level_9](../conclusion/level_9/) |
| 10 | A Better Body | ✅ (its main hypothesis needs no LLM; it failed) | 2026-12-23 | 2026-12-23 | [conclusion/level_10](../conclusion/level_10/) |
| 11 | **Memory as Attention** | ✅ no LLM, final | 2026-12-23 | 2026-12-23 | [conclusion/level_11](../conclusion/level_11/) |
| 12 | **The Full Hybrid** | ✅ run with five real models | 2026-12-24 | 2026-12-24 | [conclusion/level_12](../conclusion/level_12/) |
| 13 | **Does It Hold Up?** | ✅ 20 new runs, two rooms, two real models | 2026-12-24 | 2026-12-24 | [conclusion/level_13](../conclusion/level_13/) |

A level turns ✅ only when it has been run with a real LLM. In Levels 1–9 the LLM answers were written by hand by Claude
(`research/standin.py`). What can be claimed already: [evidence_map.md](../conclusion/evidence_map.md).

## Level 1 steps

| Step | What | Status | Commit / notes |
|---|---|---|---|
| L1.1 | `research/` package, seeds, tests, knob config | ✅ | 72b7e04 |
| L1.2 | Tile catalog | ✅ | 1c98460 |
| L1.3 | Text-layer env + layouts + local perception | ✅ | 2a693fb |
| L1.4 | Episode replay (GIF) | ✅ | d007414 |
| L1.5 | Agent A: tabular Q-learning | ✅ | 398aa33 — baseline: 39.9% deaths on unseen hot tiles |
| L1.6 | Experience log | ✅ | 9ead037 |
| L1.7 | LLM adapter + cache | ✅ | 863bbc8 |
| L1.8 | Reflection → rules | ✅ | 2707f91 |
| L1.9 | Shields (+ decisions in replay) | ✅ | 7e7ab93 |
| L1.10 | Tile-classification benchmark (first result) | 🟨 | S2 measured (catches 0 unseen hot tiles at 0.65); S3/S4 with Claude's hand-written answers only |
| L1.11 | Novice evaluation | 🟨 | S0/S1/S2/S6 measured over 10 training runs; S3/S4 with Claude's hand-written answers only |
| L1.12 | Sweeps: difficulty, strictness, experience | 🟨 | difficulty and strictness done; experience sweep moved to Level 2 |
| L1.13 | Lab panel (Streamlit) | ✅ | tested headless and in a browser |
| L1.14 | Write conclusion (paper + explained) | 🟨 | written; S3/S4 provisional |
| L1.15 | Handover to Level 2 | ✅ | Levels 2–6 built |

## Handover notes

**Larger LLMs (2026-12-25).** Learned: (1) the hybrid beats memory with two of three (gpt-oss-20b: +0.5, n.s.), but a larger LLM is not a better reader; (2) LLMs explain
surprising events away; (3) the error curve is too hopeful for two of three, and counting mistakes does not predict the gain. Open: Nemotron 3.5 Super.

**Level 14 (2026-12-24).** Learned: (1) learning the trust in the LLM is worth 5–8 points against weights tuned on a perfect reader;
(2) systematic mistakes are no worse than random ones; (3) rebuild a rival completely: without its gate TokenWorth looked worse than chance.
With its gate it has 35 deaths per life, forgetting by attention 18.

**Real models and Level 13 (2026-12-24).** Learned: (1) small real LLMs read too carelessly to be followed, but do no harm as one
learned voice in memory; (2) the simulated error curve predicted their gain well; (3) forgetting by attention holds in new runs
and a larger room; (4) our explanation of Qwen's advantage failed its own test (M1).

**Level 12 (2026-12-24).** Learned: (1) rules work best as one weighted voice in memory, not as the boss; (2) the learned
weight measures how good the LLM is; (3) open: why few LLM reads cost extra deaths in life although exams improve.

**Levels 7–11 and the paper draft (2026-12-23).** Learned: (1) copying the nearest experience is a strong baseline;
(2) what an NPC forgets matters more than how it recalls; (3) test claims, do not only rate senders; (4) learned
projections and extra training looked good in practice and failed in the exam. What is left: N1–N6 in `future.md`.

*(Written at the end of each level: what was learned, what changes for the next level.)*

**All levels built (2026-12-23).** Learned: (1) one training run misleads: oracle success 97.8% in the first run,
90.2% over ten; (2) four categories need 30 000 training episodes; (3) embeddings fail on names but are a serious
baseline on descriptions or for a single danger; (4) verify outcomes, not returns; (5) testing is expensive, passive
trust is free.

**Level 1 to Level 2 (partial handover, 2026-10-30; superseded by the note above).** Everything is built and tested.
Measured (stuck sense on, 10 000 episodes): learner 94.1% success in training worlds; on
never-seen hot tiles, no shield and exact lookup both give 42.4% deaths; oracle 0% deaths,
97.8% success, 2.2% stuck. Older numbers below are kept as history.
**Still open:** run S3/S4 (LLM) with Groq (Llama 3.3 70B). Groq is reachable from the
Hugging Face Space (add `GROQ_API_KEY` as a Space secret, run *Compare shields* with
6000/10/100 and download the JSON) or from a laptop/Colab (`python -m research evaluate`).
The Claude cloud session cannot reach Groq. S2 (embedding) also needs `sentence-transformers` and access to
huggingface.co (blocked in the cloud session; run it on a laptop or Colab). Then fill the [PENDING] parts of `conclusion/level_1/`. Level 2 is expanded in
`future.md` and starts after those runs.

## Notes along the way

- **L1.5:** with state = (front tile, side kinds, goal compass) the learner got stuck
  turning back and forth (39% time-outs). Adding the previous action to the state
  fixed it (90.7% success in training worlds). Random actions at evaluation also
  break loops but cause deaths, so they were not used.
- **L1.5 baseline (no shield):** 0.4% deaths in training worlds vs. 39.9% deaths on
  never-seen hot tiles — the gap the LLM rules must close.
  See `results/level_1/tables/baseline_no_shield.md`.
- **L1.7:** this cloud session cannot reach api.groq.com, openrouter.ai or huggingface.co
  (network policy); api.anthropic.com is reachable. LLM runs need a key plus network access.
- **L1.11:** evaluation resets the agent's tie-breaking RNG, so shields are compared on
  identical draws; no-shield deaths are 41.1% (39.9% in the train command's own
  evaluation, which used the training RNG; the intervals overlap).
- **Anti-stuck experiment (2026-10-30).** The learner can get stuck turning in place or
  walking back and forth. Four knobs were added (all off by default): `turn_back_action`,
  `stuck_signal`, `trail_memory`, `revisit_penalty` (the v0 idea: walking over its own
  trail costs extra). One training run per setting, 10 seeds × 100 test episodes:

  | Fix | Train success (6k / 15k episodes) | Perfect-knowledge shield: got stuck (6k / 15k) |
  |---|---|---|
  | current | 90.7% / 92.3% | 7.4% / 4.9% |
  | stuck sense | 83.6% / 60.7% | 3.6% / 28.9% |
  | revisit penalty | 87.9% / 91.8% | 9.2% / 4.5% |
  | trail memory + revisit penalty | 84.4% / 87.4% | 13.1% / 17.2% |
  | all three | 71.9% / 92.8% | 17.2% / 6.2% |

  **Conclusion:** results flip between runs, so one training run per setting cannot pick a
  winner. Next: 5 training seeds per setting before changing the defaults. Longer training
  alone already reduces getting stuck (7.4% → 4.9%).
- **Fix:** Hugging Face Space repaired (Gradio header, current pipeline in `app.py`,
  snapshot deploy). Needs the `HF_TOKEN` GitHub secret to deploy.
