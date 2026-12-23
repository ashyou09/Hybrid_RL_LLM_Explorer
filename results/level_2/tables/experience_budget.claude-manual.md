# Level 2 — how many deaths does the learner need?

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Intuitive (heat, sharp, chemical kill)

| Deaths before reflecting | AI + experience: reached goal | died | false alarms | AI common sense: reached goal |
|---|---|---|---|---|
| 1 | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 87.4% [76.6%, 93.5%] |
| 2 | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 87.4% [76.6%, 93.5%] |
| 3 | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 87.4% [76.6%, 93.5%] |
| 5 | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 87.4% [76.6%, 93.5%] |
| 10 | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 87.4% [76.6%, 93.5%] |
| 20 | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 87.4% [76.6%, 93.5%] |

### Counter-intuitive (only water kills)

| Deaths before reflecting | AI + experience: reached goal | died | false alarms | AI common sense: reached goal |
|---|---|---|---|---|
| 1 | 80.1% [76.0%, 84.4%] | 0.0% [0.0%, 0.0%] | 59.8% [53.0%, 66.1%] | 42.9% [39.4%, 46.1%] |
| 2 | 82.7% [78.4%, 86.4%] | 0.0% [0.0%, 0.0%] | 49.8% [41.7%, 58.3%] | 42.9% [39.4%, 46.1%] |
| 3 | 83.7% [80.1%, 87.2%] | 0.0% [0.0%, 0.0%] | 45.6% [36.3%, 54.8%] | 42.9% [39.4%, 46.1%] |
| 5 | 86.2% [82.6%, 89.8%] | 0.0% [0.0%, 0.0%] | 32.0% [21.8%, 43.6%] | 42.9% [39.4%, 46.1%] |
| 10 | 88.3% [84.8%, 91.5%] | 0.0% [0.0%, 0.0%] | 18.9% [8.9%, 28.2%] | 42.9% [39.4%, 46.1%] |
| 20 | 89.9% [86.8%, 92.7%] | 0.0% [0.0%, 0.0%] | 4.1% [0.0%, 12.2%] | 42.9% [39.4%, 46.1%] |

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H3 · intuitive, success of AI + experience: 20 − 1 deaths | +0.0 pts [+0.0, +0.0] | 1.000 | 1.000 |
| H3 · counter, success of AI + experience: 20 − 1 deaths | +9.8 pts [+7.5, +12.2] | 0.002 | 0.004 |

```bash
python -m research level 2 --provider claude-manual
```
