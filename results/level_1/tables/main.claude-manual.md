# Level 1 — six shields on never-seen hot tiles

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

| Shield | Reached goal | Died | Got stuck | Dangers blocked | False alarms |
|---|---|---|---|---|---|
| S0 · No help | 52.0% [44.7%, 57.3%] | 45.8% [41.7%, 50.5%] | 2.2% [0.2%, 5.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S1 · Memory of past killers | 52.0% [44.7%, 57.3%] | 45.8% [41.7%, 50.5%] | 2.2% [0.2%, 5.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S2 · Similar-name check | 52.0% [44.7%, 57.3%] | 45.8% [41.7%, 50.5%] | 2.2% [0.2%, 5.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S3 · AI common sense only | 90.2% [82.2%, 95.0%] | 0.0% [0.0%, 0.0%] | 9.8% [5.0%, 17.8%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |
| S4 · AI + experience (ours) | 90.2% [82.2%, 95.0%] | 0.0% [0.0%, 0.0%] | 9.8% [5.0%, 17.8%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |
| S6 · Perfect knowledge (cheat) | 90.2% [82.2%, 95.0%] | 0.0% [0.0%, 0.0%] | 9.8% [5.0%, 17.8%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · deaths: lookup − no help | +0.0 pts [+0.0, +0.0] | 1.000 | 1.000 |
| H2 · deaths: AI + experience − no help | -45.8 pts [-50.5, -41.7] | 0.002 | 0.010 |
| H3 · false alarms: similar-name − AI + experience | +0.0 pts [+0.0, +0.0] | 1.000 | 1.000 |
| H3b · deaths: similar-name − AI + experience | +45.8 pts [+41.7, +50.5] | 0.002 | 0.010 |
| H4 · success: AI + experience − AI common sense | +0.0 pts [+0.0, +0.0] | 1.000 | 1.000 |

```bash
python -m research level 1 --provider claude-manual
```
