# Level 14 — rivals and objections from the literature

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Forgetting with 16 slots (no LLM; 20 training runs)

| What is forgotten | Room | Deaths per life | Exam success | After the change |
|---|---|---|---|---|
| Forget the least attended | A | 17.8 [17.0, 18.6] | 70.6% [65.6%, 74.8%] | 71.2% [65.9%, 75.5%] |
| TokenWorth: forget the lowest learned worth | A | 55.6 [51.3, 60.5] | 59.2% [54.1%, 63.5%] | 58.5% [53.5%, 62.8%] |
| Forget the least attended, weights learned in the other room | A | 17.7 [16.9, 18.5] | 70.4% [65.4%, 74.7%] | 70.9% [65.3%, 75.3%] |
| Forget the least attended | B | 19.6 [18.3, 20.7] | 55.4% [46.9%, 63.0%] | 56.1% [47.8%, 63.5%] |
| TokenWorth: forget the lowest learned worth | B | 66.1 [58.9, 72.6] | 44.2% [36.6%, 51.3%] | 43.2% [35.8%, 50.1%] |
| Forget the least attended, weights learned in the other room | B | 19.6 [18.3, 20.8] | 55.4% [47.1%, 63.0%] | 56.1% [47.8%, 63.5%] |

### Systematic mistakes (ideal reader with simulated errors; 10 training runs)

| Reader | Matches wrong | Learned weight | LLM only | Hybrid | Hybrid: deaths per life |
|---|---|---|---|---|---|
| none (memory only) | | | | 71.9% [68.2%, 75.3%] | 15.6 [15.1, 16.2] |
| 10% random mistakes | 9.4% [8.6%, 10.3%] | 2.9 [2.5, 3.4] | 65.8% [62.1%, 69.2%] | 76.3% [72.4%, 79.7%] | 15.6 [15.0, 16.1] |
| 10% systematic mistakes | 10.6% [8.4%, 13.0%] | 3.2 [2.5, 3.9] | 63.9% [58.4%, 68.7%] | 77.7% [73.6%, 81.6%] | 15.2 [14.6, 15.9] |
| 20% random mistakes | 20.4% [19.2%, 21.7%] | 1.2 [0.9, 1.5] | 58.4% [54.5%, 62.3%] | 72.8% [68.8%, 76.5%] | 15.6 [15.0, 16.3] |
| 20% systematic mistakes | 20.4% [18.0%, 23.2%] | 2.4 [1.8, 2.9] | 57.6% [52.8%, 62.1%] | 74.2% [70.0%, 78.1%] | 15.5 [15.0, 16.1] |
| 30% random mistakes | 30.0% [29.2%, 31.1%] | 0.9 [0.4, 1.5] | 54.5% [50.7%, 58.2%] | 71.8% [68.0%, 75.3%] | 15.8 [15.4, 16.3] |
| 30% systematic mistakes | 28.1% [24.9%, 31.2%] | 1.1 [0.6, 1.7] | 55.3% [51.3%, 59.4%] | 73.0% [69.4%, 76.6%] | 15.9 [15.3, 16.5] |

### Registered predictions

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| N1 · world A, deaths per life: forget least attended − TokenWorth | -37.8 [-42.1, -34.0] | <0.001 | <0.001 |
| N1 · world B, deaths per life: forget least attended − TokenWorth | -46.5 [-52.2, -40.5] | <0.001 | <0.001 |
| N3 · hybrid, 10% wrong: random mistakes − systematic mistakes | -1.4 pts [-3.1, +0.5] | 0.195 | 0.195 |
| N4 · 20% systematic mistakes: hybrid − LLM only | +16.6 pts [+15.1, +17.8] | 0.002 | 0.004 |
| N2 · world A, deaths per life: weights from the other room − own weights (holds if the interval stays below +2) | -0.1 [-0.3, +0.0] | 0.212 | 0.424 |
| N2 · world B, deaths per life: weights from the other room − own weights (holds if the interval stays below +2) | +0.1 [-0.1, +0.2] | 0.638 | 0.638 |
| N5 · 30% systematic mistakes: hybrid − memory only (holds if the interval stays above −3 points) | +1.0 pts [+0.2, +2.0] | 0.072 | 0.217 |

### Exploratory comparisons

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| world A, success: forget least attended − TokenWorth | +11.4 pts [+10.4, +12.4] | <0.001 | <0.001 |
| world B, success: forget least attended − TokenWorth | +11.2 pts [+9.5, +12.8] | <0.001 | <0.001 |
| 10% systematic: hybrid − memory only | +5.7 pts [+3.7, +7.7] | 0.004 | 0.020 |
| 10% random: hybrid − memory only | +4.4 pts [+3.2, +5.7] | 0.002 | 0.012 |
| 20% systematic: hybrid − memory only | +2.2 pts [+1.0, +3.7] | 0.006 | 0.023 |
| 20% random: hybrid − memory only | +0.8 pts [+0.1, +1.5] | 0.045 | 0.135 |
| 30% systematic: hybrid − memory only | +1.0 pts [+0.2, +2.0] | 0.072 | 0.145 |
| 30% random: hybrid − memory only | -0.2 pts [-0.5, +0.3] | 0.543 | 0.543 |

```bash
python -m research level 14 --provider claude-manual
```
