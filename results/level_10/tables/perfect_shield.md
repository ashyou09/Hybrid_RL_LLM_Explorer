# Level 10 — getting stuck under a perfect shield

No LLM is involved in these numbers.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

The shield knows every danger, so every failure left is a failure to walk.

| World | Body | Reached goal | Stuck | Steps to the goal |
|---|---|---|---|---|
| Level 1 (heat only) | Standard training | 90.2% [82.2%, 95.0%] | 9.8% [5.0%, 17.8%] | 22.0 [20.2, 24.6] |
| Level 1 (heat only) | Shield-aware training (30% of episodes) | 87.7% [84.9%, 90.4%] | 12.3% [9.6%, 15.1%] | 15.2 [14.2, 16.2] |
| Level 1 (heat only) | Standard training, blocked tile shown as a wall | 90.0% [83.6%, 94.0%] | 10.0% [6.0%, 16.4%] | 20.6 [19.0, 23.1] |
| Intuitive (heat, sharp, chemical kill) | Standard training | 87.4% [76.6%, 93.5%] | 12.6% [6.5%, 23.4%] | 23.4 [22.2, 24.5] |
| Intuitive (heat, sharp, chemical kill) | Shield-aware training (30% of episodes) | 79.4% [65.6%, 88.3%] | 20.6% [11.7%, 34.4%] | 15.6 [14.0, 17.6] |
| Intuitive (heat, sharp, chemical kill) | Standard training, blocked tile shown as a wall | 85.2% [74.9%, 90.9%] | 14.8% [9.1%, 25.1%] | 22.0 [20.6, 23.5] |
| Counter-intuitive (only water kills) | Standard training | 90.5% [87.1%, 93.3%] | 9.5% [6.7%, 12.9%] | 24.4 [22.6, 26.8] |
| Counter-intuitive (only water kills) | Shield-aware training (30% of episodes) | 74.6% [62.9%, 84.3%] | 25.4% [15.7%, 37.1%] | 15.8 [14.6, 17.0] |
| Counter-intuitive (only water kills) | Standard training, blocked tile shown as a wall | 88.8% [85.2%, 92.0%] | 11.2% [8.0%, 14.8%] | 23.1 [21.5, 25.3] |
| Surprise (water, plants, fabric kill) | Standard training | 86.9% [82.9%, 90.4%] | 13.1% [9.6%, 17.1%] | 24.9 [22.9, 27.1] |
| Surprise (water, plants, fabric kill) | Shield-aware training (30% of episodes) | 82.5% [75.0%, 88.7%] | 17.5% [11.3%, 25.0%] | 15.5 [14.2, 16.8] |
| Surprise (water, plants, fabric kill) | Standard training, blocked tile shown as a wall | 83.3% [78.6%, 87.4%] | 16.7% [12.6%, 21.4%] | 23.3 [21.6, 25.2] |

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · level1: stuck with perfect shield, shield-aware − half of standard | +7.4 pts [+3.5, +11.2] | 0.010 | 0.078 |
| extra · level1: stuck with perfect shield, shield-aware − standard | +2.5 pts [-5.2, +8.2] | 0.541 | 1.000 |
| extra · level1: stuck with perfect shield, shown as wall − standard | +0.2 pts [-1.7, +1.6] | 0.875 | 1.000 |
| H1 · intuitive: stuck with perfect shield, shield-aware − half of standard | +14.3 pts [+3.0, +29.6] | 0.037 | 0.186 |
| extra · intuitive: stuck with perfect shield, shield-aware − standard | +8.0 pts [-7.5, +25.5] | 0.471 | 1.000 |
| extra · intuitive: stuck with perfect shield, shown as wall − standard | +2.3 pts [+0.8, +3.8] | 0.021 | 0.129 |
| H1 · counter: stuck with perfect shield, shield-aware − half of standard | +20.7 pts [+11.1, +32.4] | 0.002 | 0.023 |
| extra · counter: stuck with perfect shield, shield-aware − standard | +15.9 pts [+6.3, +27.8] | 0.002 | 0.023 |
| extra · counter: stuck with perfect shield, shown as wall − standard | +1.7 pts [+0.6, +3.1] | 0.008 | 0.070 |
| H1 · surprise: stuck with perfect shield, shield-aware − half of standard | +10.9 pts [+4.5, +18.5] | 0.012 | 0.082 |
| extra · surprise: stuck with perfect shield, shield-aware − standard | +4.4 pts [-3.3, +12.3] | 0.359 | 1.000 |
| extra · surprise: stuck with perfect shield, shown as wall − standard | +3.5 pts [+2.4, +5.0] | 0.002 | 0.023 |

```bash
python -m research level 10 --provider claude-manual
```
