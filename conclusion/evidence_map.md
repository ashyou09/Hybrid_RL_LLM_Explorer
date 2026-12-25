# Evidence Map: What the Paper Can Claim Today

Sorted by how safe each claim is. Ten training runs (20 in Level 13); the run is the unit of analysis.

## 1. Safe now: no LLM involved

| Claim | Number | Source |
|---|---|---|
| **With 16 memory slots, forgetting the least attended memory halves deaths** compared with forgetting the oldest | 37.4 → 16.9 deaths per life, p = 0.018 | [L11](level_11/paper.md) |
| **The same in 20 new runs and in a larger room; LRU does not help either** | 39.0 → 17.8 and 45.2 → 19.6 deaths, p < 0.001 | [L13](level_13/paper.md) |
| **Forgetting the least attended beats TokenWorth's rule** (rebuilt from the paper, with its gate) | 17.8 against 35.1 and 19.6 against 39.7 deaths per life, p < 0.001 | [L14](level_14/paper.md) |
| Attention weights learned in one room work in the other (similar rooms) | −0.1 and +0.1 deaths per life | [L14](level_14/paper.md) |
| **With 2 liars in 5, attention + trust beats copying the nearest memory** | +9.0 points, p = 0.018; +2.4 if the baseline also ignores liars | L11 |
| Learned memory weights beat equal weights | +3.9 points, p = 0.018 | L11 |
| For plain recall, copying the nearest memory beats attention | 2.6 points, p = 0.018 (L11, original tiles); +0.7, not significant in L13 | L11, L13 |
| Exact memory gives no protection on unseen hazards | 45.8% deaths, same as no shield | [L1](level_1/paper.md) |
| Learning from deaths *and* safe crossings beats a similarity threshold on names | +24 to +28 points, p = 0.016 | [L7](level_7/paper.md) |
| Similarity gets worse with more unrelated dangers | AUROC 0.91 → 0.82 | L7 |
| Practising with a shield makes the body get stuck more | up to +15.9 points | [L10](level_10/paper.md) |
| A judge with 10% wrong verdicts loses about 8 points | accuracy curve | [L4](level_4/paper.md) |

## 1b. Safe now: real, blind models (Llama 3.1 8B, Qwen 2.5 7B, Llama 3.2 3B, Qwen 3.8 27B, gpt-oss-20b, gpt-oss-120b)

| Claim | Number | Source |
|---|---|---|
| **The hybrid is not dragged down by a poor LLM** | hybrid 72.2–75.6%, memory 71.9%, LLM only 52.3–72.3% | [L12](level_12/paper.md) |
| **It gains a little over memory alone** with Llama 3.1 8B, also in new runs | +0.7 (p = 0.018); +1.7 and +1.0 (p ≤ 0.003) | L12, L13 |
| **It beats memory alone with two of three larger models** | Qwen 3.8 27B +3.6 (p = 0.014), gpt-oss-120b +1.3 (p = 0.023), gpt-oss-20b +0.5 (n.s.); gpt-oss-120b in 20 new runs +1.4 and +0.9 (p ≤ 0.002) | L12, L13 |
| The NPC gives the better reader more weight; true for the three small models, **not** for all six | 4.1 / 2.1 / 1.1 for 13 / 19 / 25% errors (three models) | L12 |
| **Learning how far to trust the LLM matters**: weights learned with the real LLM against weights tuned on a perfect reader | +4.9, +5.5 and +8.4 points, p = 0.006 | [L14](level_14/paper.md) |
| It hardly changes the deaths | −0.4 to +2.2 deaths per life | L12, L13 |

## 2. Holds if the LLM writes and reads rules correctly

Claude's answers were written by hand, not blind. The mechanism around them is measured.

| Claim | Number | Source |
|---|---|---|
| **The full hybrid beats memory alone and rules alone** (liars, changing world) | 82.8% vs. 71.9% and 77.0%, p = 0.016 | [L12](level_12/paper.md) |
| With an unreliable LLM the hybrid falls back to memory; rules alone collapse (simulated errors) | 50% wrong: 71.5% vs. 52.7% | L12 |
| Let the LLM read the most attended memories, not random ones | +7.2 points, p = 0.016 | L12 |
| Test a rule by its outcome, not by the return | 78–92% vs. 18–27% settled | [L3](level_3/paper.md) |
| Pooled and guarded tests are 5–15× cheaper | 13–16 → 1–2.4 deaths per rule, p = 0.020 | [L8](level_8/paper.md) |
| Testing resists all four attacks; trust does not | 87.7% under each | [L9](level_9/paper.md) |
| Past accuracy is the trust term that matters | −4.3 points without it, p = 0.027 | L9 |
| Remembering verdicts matters more than when the LLM is called | 20 vs. 703–881 calls | L4 |
| Sharing makes agents safe about 6× sooner | 6.8 → 1.1 rounds, p = 0.018 | [L5](level_5/paper.md) |
| Two well-chosen packets per round nearly match unlimited sharing | −1.1 points | [L6](level_6/paper.md) |

## 3. Not evidence yet: needs a real LLM

| Claim | Why not yet |
|---|---|
| An LLM shield avoids unseen hazards; experience overrides a wrong prior | The hand-written answers know the tiles and do this by design |
| LLM + experience beats simple baselines in surprising worlds with ≥ 10 deaths | +6.9 and +10.7 points, exploratory, same reason |
| LLMs explain surprises away (all six miss more after surprising events) | Exploratory: found after seeing the results |
| Latency | Not measured |
| A large LLM makes the hybrid *clearly* better | gpt-oss-120b adds only 1.3 points; the best reader (94% right) adds 3.6, half of what the curve promises |

## 4. Predictions that failed (all are in the paper)

1. Attention beats nearest experience at plain recall (L11-H1).
2. Time matters more than surprise after a change (L11-H3).
3. AI + experience wins at five deaths in surprising worlds (L7-H2, H3).
4. Cheaper tests make a village with liars safer than not sharing (L8-H3).
5. Packets are 10× smaller than compressed logs (9.4×); a table of outcome counts is even smaller (L9-H4).
6. Trust against open liars, and sleepers against trust: right direction, not significant (L9-H1, H2).
7. Shield-aware training halves getting stuck; it increases it (L10-H1).
8. Attention stays within 2 deaths of the hand-made rule "safe events first" (L13-R3, missed narrowly).
9. Copying beats attention for recall in new runs (L13-R4, not significant).
10. Systematic mistakes of an LLM hurt more than random ones (L14-N3).
11. A cautious LLM is better for the hybrid than one that claims too much (M1, reversed).
12. The largest LLM brings a larger gain than the best small one (G-H3).
13. The error curve predicts the gain of larger LLMs within 2 points (G-H4; too hopeful for Qwen 3.8 27B and gpt-oss-20b).

## 5. Before submission

See N1–N6 in [`../future_plan/future.md`](../future_plan/future.md). Learned memory weights are **not new**
(see [`../docs/references.md`](../docs/references.md)): claim the measurements, not the idea.
