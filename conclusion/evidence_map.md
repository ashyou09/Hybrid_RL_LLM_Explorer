# Evidence Map: What the Paper Can Claim Today

Sorted by how safe each claim is. Ten training runs everywhere; the run is the unit of analysis.

## 1. Safe now: no LLM involved

| Claim | Number | Source |
|---|---|---|
| **With 16 memory slots, forgetting the least attended memory halves deaths** compared with forgetting the oldest | 37.4 → 16.9 deaths per life, p = 0.018 | [L11](level_11/paper.md) |
| **With 2 liars in 5, attention + trust beats copying the nearest memory** | +9.0 points, p = 0.018; +2.4 if the baseline also ignores liars | L11 |
| Learned memory weights beat equal weights | +3.9 points, p = 0.018 | L11 |
| For plain recall, copying the nearest memory beats attention | 2.6 points, p = 0.018 | L11 |
| Exact memory gives no protection on unseen hazards | 45.8% deaths, same as no shield | [L1](level_1/paper.md) |
| Learning from deaths *and* safe crossings beats a similarity threshold on names | +24 to +28 points, p = 0.016 | [L7](level_7/paper.md) |
| Similarity gets worse with more unrelated dangers | AUROC 0.91 → 0.82 | L7 |
| Practising with a shield makes the body get stuck more | up to +15.9 points | [L10](level_10/paper.md) |
| A judge with 10% wrong verdicts loses about 8 points | accuracy curve | [L4](level_4/paper.md) |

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
| Small models can replace large ones; latency | Not run |
| A given LLM reads well enough for the hybrid to pay off | It needs about 9 of 10 rule–tile matches right (L12); not measured for any model |

## 4. Predictions that failed (all are in the paper)

1. Attention beats nearest experience at plain recall (L11-H1).
2. Time matters more than surprise after a change (L11-H3).
3. AI + experience wins at five deaths in surprising worlds (L7-H2, H3).
4. Cheaper tests make a village with liars safer than not sharing (L8-H3).
5. Packets are 10× smaller than compressed logs (9.4×); a table of outcome counts is even smaller (L9-H4).
6. Trust against open liars, and sleepers against trust: right direction, not significant (L9-H1, H2).
7. Shield-aware training halves getting stuck; it increases it (L10-H1).

## 5. Before submission

See N1–N6 in [`../future_plan/future.md`](../future_plan/future.md). Learned memory weights are **not new**
(see [`../docs/references.md`](../docs/references.md)): claim the measurements, not the idea.
