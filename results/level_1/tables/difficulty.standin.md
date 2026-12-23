# Level 1 — difficulty sweep

**PROVISIONAL.** The LLM's answers come from the hand-written, non-blind stand-in (`research/standin.py`), not from a real model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

Death rate:

| Hot tiles per room | S0 · No help | S1 · Memory of past killers | S2 · Similar-name check | S3 · AI common sense only | S4 · AI + experience (ours) | S6 · Perfect knowledge (cheat) |
|---|---|---|---|---|---|---|
| 1 | 18.2% | 18.2% | 18.2% | 0.0% | 0.0% | 0.0% |
| 2 | 32.8% | 32.8% | 32.8% | 0.0% | 0.0% | 0.0% |
| 4 | 61.5% | 61.5% | 61.5% | 0.0% | 0.0% | 0.0% |
| 6 | 87.0% | 87.0% | 87.0% | 0.0% | 0.0% | 0.0% |

```bash
python -m research level 1 --provider standin
```
