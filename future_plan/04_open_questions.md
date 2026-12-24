# 04 — Open Questions and Decision Log

## Decision log (agreed)

| Date | Decision |
|---|---|
| 2026-10-30 | Goal: paper / workshop submission. No fixed deadline yet. |
| 2026-10-30 | Core claim: zero-shot transfer to unseen hazards. |
| 2026-10-30 | Worlds: mix intuitive and counter-intuitive danger rules. |
| 2026-10-30 | Test-time decision: compare embedding retrieval vs. LLM judge. |
| 2026-10-30 | RL body: tabular Q-learning with action masking (shield). |
| 2026-10-30 | Environment: MiniGrid + natural-language text layer. |
| 2026-10-30 | Danger design: hidden categories, held-out tiles, decoys. |
| 2026-10-30 | LLM providers supported: Groq (free), OpenRouter (free), Claude API, Ollama. |
| 2026-10-30 | Keep the old demo; build research code separately. |
| 2026-10-30 | Work in 6 levels, smallest first; Level 1 in full detail, later levels expanded at handover. |
| 2026-10-30 | Each level is written up in `conclusion/level_N/` as paper.md + explained.md. |
| 2026-10-30 | E1–E5 will be re-run in the new code (Level 4). |
| 2026-10-30 | Workflow: discuss each step before building it. |
| 2026-10-30 | Level 1 tile set (heat category) accepted. |
| 2026-10-30 | Add a visual Lab: knob config, episode replays, sweeps, Streamlit panel. |
| 2026-10-30 | Build order: foundations first (L1.1 → L1.15). |
| 2026-10-30 | ~~LLM: open-weight Llama via Groq as main~~ (superseded below: the cloud session cannot reach Groq). |
| 2026-10-30 | Run in the cloud (cloud session / Colab / HF Space); laptop needs only a browser. |

| 2026-10-30 | ~~Level 1 LLM runs use Claude Haiku 5.5~~ (superseded: the API needs credits, which a Claude Pro subscription does not include). |
| 2026-10-30 | **Level 1 LLM runs use Groq, Llama 3.3 70B** (free, open-source), run from the Hugging Face Space or a laptop/Colab. Claude stays supported. |
| 2026-12-23 | Build Levels 2–6 now with a hand-written stand-in for the LLM; re-run with Groq or another API later. Stand-in numbers are always labelled provisional. |
| 2026-12-23 | The training run is the unit of analysis: 10 runs, bootstrap CIs, exact paired tests, Holm correction. |
| 2026-12-23 | Level 2 liquids are harmless-looking tiles, so the counter-intuitive world is a real surprise. |
| 2026-12-23 | Verification (question 3 below): a claim is settled when one outcome leads by 4 observations (95% posterior), at most 60 probe episodes. |
| 2026-12-23 | Results name Claude as the LLM; a note says its answers were hand-written and not blind. |
| 2026-12-23 | Levels 7–11 are judged only against hypotheses committed before the final run; failures stay in the paper. |
| 2026-12-23 | **Paper framing: NPC memory as attention** (save, recall, share). Level 11 is the main result because it needs no LLM. |
| 2026-12-24 | **The LLM stays: the paper is about the hybrid.** Level 12 joins RL outcomes, attention memory and LLM rules and is the main result; Level 11 is its LLM-free core. |

## Open questions

1. **Team split.** Who owns which milestone? (Doc colour code lists Sanchit.)
2. **Target venue.** Which workshop? This sets page limit and deadline.
3. ~~**Verification definition.**~~ Decided 2026-12-23, see the log.
4. **Delayed-effect hazards** (poison that kills a few steps later) — stretch goal
   for doc RQ8, or out of scope?
