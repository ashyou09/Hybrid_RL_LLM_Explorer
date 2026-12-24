# Which mistakes of the LLM hurt?

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

The ideal reader with simulated errors of one kind.

| Reader | Matches wrong | Learned weight | Hybrid, LLM reads everything: success | LLM only, newest trusted rule: success | Hybrid: deaths per life |
|---|---|---|---|---|---|
| only misses matches | 4.9% [4.6%, 5.3%] | 6.9 [5.7, 8.0] | 75.9% [72.7%, 79.0%] | 66.7% [61.9%, 71.5%] | 15.1 [14.7, 15.6] |
| only claims false matches | 5.1% [4.6%, 5.7%] | 3.9 [3.6, 4.2] | 79.1% [75.1%, 82.7%] | 70.8% [67.0%, 73.8%] | 15.0 [14.5, 15.6] |
| only misses matches | 10.1% [10.0%, 10.3%] | 5.0 [2.4, 7.7] | 72.4% [68.9%, 75.6%] | 58.5% [54.7%, 62.0%] | 15.6 [14.9, 16.2] |
| only claims false matches | 9.6% [9.1%, 10.0%] | 3.2 [2.8, 3.6] | 76.7% [72.7%, 80.2%] | 66.0% [62.2%, 69.9%] | 15.4 [15.0, 15.9] |

### Registered

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| M1 · 10% wrong, hybrid: missed − false | -4.3 pts [-5.5, -3.2] | 0.002 | 0.004 |
| M2 · 10% wrong, LLM only: false − missed | +7.5 pts [+5.2, +9.9] | 0.002 | 0.004 |

### Exploratory

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| 5% wrong, hybrid: missed − false | -3.1 pts [-4.1, -2.1] | 0.002 | 0.006 |
| 5% wrong, LLM only: false − missed | +4.0 pts [+1.1, +7.3] | 0.031 | 0.062 |
| 10% wrong, deaths per life, hybrid: missed − false | +0.1 [-0.1, +0.4] | 0.352 | 0.352 |

```bash
python -m research.levels.error_types
```
