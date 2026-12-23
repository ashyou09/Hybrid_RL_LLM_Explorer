# Level 4 — when should the LLM be called?

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Intuitive (heat, sharp, chemical kill)

| Trigger | Remembers verdicts | Reached goal | Died | LLM calls per 100 episodes | Success points gained per call | Deaths in first 10 episodes |
|---|---|---|---|---|---|---|
| E1 never | no | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 0.0 [0.0, 0.0] | — | 4.5 [3.7, 5.4] |
| E2 every step | no | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 702.9 [613.3, 774.1] | 0.06 | 0.0 [0.0, 0.0] |
| E2 every step | yes | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 20.0 [20.0, 20.0] | 2.06 | 0.0 [0.0, 0.0] |
| E3 after a failure | yes | 80.5% [69.8%, 86.4%] | 8.0% [7.6%, 8.4%] | 13.7 [13.1, 14.3] | 2.50 | 3.7 [3.0, 4.4] |
| E4 every 5 steps | no | 51.8% [44.8%, 56.2%] | 42.1% [36.6%, 46.1%] | 82.4 [74.4, 89.5] | 0.07 | 3.9 [3.1, 4.7] |
| E4 every 5 steps | yes | 80.8% [70.5%, 86.9%] | 7.6% [6.7%, 8.5%] | 19.8 [19.5, 20.0] | 1.75 | 2.5 [1.9, 3.1] |
| E5 every 10 steps | no | 49.7% [43.0%, 54.0%] | 44.4% [38.8%, 48.3%] | 48.9 [44.6, 52.6] | 0.07 | 4.3 [3.5, 5.1] |
| E5 every 10 steps | yes | 74.1% [64.4%, 80.5%] | 15.8% [13.5%, 18.0%] | 18.9 [18.3, 19.5] | 1.47 | 3.5 [2.6, 4.4] |

### Counter-intuitive (only water kills)

| Trigger | Remembers verdicts | Reached goal | Died | LLM calls per 100 episodes | Success points gained per call | Deaths in first 10 episodes |
|---|---|---|---|---|---|---|
| E1 never | no | 49.0% [44.9%, 52.7%] | 50.2% [47.0%, 53.6%] | 0.0 [0.0, 0.0] | — | 5.0 [4.3, 5.7] |
| E2 every step | no | 86.2% [82.6%, 89.8%] | 0.0% [0.0%, 0.0%] | 880.7 [765.9, 998.3] | 0.04 | 0.0 [0.0, 0.0] |
| E2 every step | yes | 86.2% [82.6%, 89.8%] | 0.0% [0.0%, 0.0%] | 20.0 [20.0, 20.0] | 1.86 | 0.0 [0.0, 0.0] |
| E3 after a failure | yes | 87.5% [84.4%, 90.3%] | 2.7% [2.5%, 2.8%] | 4.7 [4.2, 5.2] | 8.24 | 2.5 [2.3, 2.7] |
| E4 every 5 steps | no | 54.1% [49.7%, 58.3%] | 44.9% [41.4%, 48.5%] | 88.9 [83.0, 95.5] | 0.06 | 4.5 [3.9, 5.2] |
| E4 every 5 steps | yes | 84.3% [80.8%, 87.8%] | 3.3% [2.5%, 4.2%] | 19.2 [19.0, 19.5] | 1.83 | 2.4 [1.9, 2.9] |
| E5 every 10 steps | no | 51.7% [47.3%, 55.7%] | 47.5% [43.9%, 51.4%] | 49.1 [44.1, 54.3] | 0.05 | 4.7 [4.0, 5.3] |
| E5 every 10 steps | yes | 82.7% [79.1%, 86.5%] | 5.9% [4.8%, 7.0%] | 17.3 [16.8, 17.8] | 1.94 | 3.3 [2.8, 3.8] |

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| intuitive, success: after a failure − every step (both with memory) | -7.0 pts [-7.5, -6.4] | 0.002 | 0.012 |
| intuitive, success: after a failure − never | +34.2 pts [+28.9, +37.6] | 0.002 | 0.012 |
| intuitive, success: every 5 − every step (no memory) | -35.7 pts [-38.9, -31.1] | 0.002 | 0.012 |
| counter, success: after a failure − every step (both with memory) | +1.3 pts [-0.4, +3.6] | 0.283 | 0.283 |
| counter, success: after a failure − never | +38.5 pts [+36.3, +40.5] | 0.002 | 0.012 |
| counter, success: every 5 − every step (no memory) | -32.0 pts [-34.0, -30.1] | 0.002 | 0.012 |

Accuracy of the LLM's verdicts on unseen tiles: intuitive 100.0% [100.0%, 100.0%]; counter 82.0% [74.5%, 88.0%]

```bash
python -m research level 4 --provider claude-manual
```
