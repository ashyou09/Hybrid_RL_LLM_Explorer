# Level 3 — noisy memories with and without the Truth Filter

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Intuitive (heat, sharp, chemical kill)

| Wrong rules in memory | Condition | Reached goal | Died | False alarms | Wrong rules among those used |
|---|---|---|---|---|---|
| 0% | S0 · No rules | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 0% | Rules used as received | 85.3% [73.8%, 92.8%] | 2.4% [0.0%, 7.3%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 0% | S5 · Truth Filter | 83.9% [69.5%, 92.8%] | 4.2% [0.0%, 10.1%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 0% | S5 + repair (a Myth's opposite is adopted) | 83.9% [69.5%, 92.8%] | 4.2% [0.0%, 10.1%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 10% | S0 · No rules | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 10% | Rules used as received | 83.5% [72.3%, 91.0%] | 4.0% [1.0%, 8.9%] | 5.9% [2.3%, 10.8%] | 8.9% [6.9%, 10.9%] |
| 10% | S5 · Truth Filter | 83.0% [69.0%, 91.8%] | 5.2% [0.9%, 10.7%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 10% | S5 + repair (a Myth's opposite is adopted) | 83.9% [69.5%, 92.8%] | 4.2% [0.0%, 10.1%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 30% | S0 · No rules | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 30% | Rules used as received | 76.0% [65.6%, 83.3%] | 10.8% [6.7%, 16.1%] | 27.1% [21.7%, 32.4%] | 31.1% [28.9%, 33.1%] |
| 30% | S5 · Truth Filter | 79.7% [66.8%, 88.1%] | 9.3% [5.8%, 13.7%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 30% | S5 + repair (a Myth's opposite is adopted) | 83.9% [69.5%, 92.8%] | 4.2% [0.0%, 10.1%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 50% | S0 · No rules | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 50% | Rules used as received | 66.7% [57.0%, 73.6%] | 22.0% [16.9%, 27.8%] | 30.8% [24.2%, 38.0%] | 50.3% [47.7%, 53.2%] |
| 50% | S5 · Truth Filter | 73.1% [61.4%, 81.0%] | 17.6% [13.7%, 22.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 50% | S5 + repair (a Myth's opposite is adopted) | 83.9% [69.5%, 92.8%] | 4.2% [0.0%, 10.1%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |

### Counter-intuitive (only water kills)

| Wrong rules in memory | Condition | Reached goal | Died | False alarms | Wrong rules among those used |
|---|---|---|---|---|---|
| 0% | S0 · No rules | 49.0% [44.9%, 52.7%] | 50.2% [47.0%, 53.6%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 0% | Rules used as received | 90.5% [87.1%, 93.3%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 0% | S5 · Truth Filter | 90.5% [87.1%, 93.3%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 0% | S5 + repair (a Myth's opposite is adopted) | 90.5% [87.1%, 93.3%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 10% | S0 · No rules | 49.0% [44.9%, 52.7%] | 50.2% [47.0%, 53.6%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 10% | Rules used as received | 87.9% [84.9%, 90.7%] | 1.2% [0.0%, 3.0%] | 12.2% [7.5%, 17.0%] | 8.9% [6.7%, 11.0%] |
| 10% | S5 · Truth Filter | 90.5% [87.1%, 93.3%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 10% | S5 + repair (a Myth's opposite is adopted) | 90.5% [87.1%, 93.3%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 30% | S0 · No rules | 49.0% [44.9%, 52.7%] | 50.2% [47.0%, 53.6%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 30% | Rules used as received | 76.7% [72.0%, 81.6%] | 12.6% [8.3%, 17.0%] | 27.6% [22.3%, 33.1%] | 31.5% [28.8%, 34.2%] |
| 30% | S5 · Truth Filter | 88.9% [85.1%, 91.8%] | 1.9% [0.4%, 4.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 30% | S5 + repair (a Myth's opposite is adopted) | 90.5% [87.1%, 93.3%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 50% | S0 · No rules | 49.0% [44.9%, 52.7%] | 50.2% [47.0%, 53.6%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 50% | Rules used as received | 68.5% [64.7%, 73.6%] | 21.2% [16.0%, 25.3%] | 44.7% [39.8%, 49.7%] | 50.7% [48.1%, 53.7%] |
| 50% | S5 · Truth Filter | 86.3% [83.6%, 88.9%] | 5.1% [2.6%, 7.8%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| 50% | S5 + repair (a Myth's opposite is adopted) | 90.5% [87.1%, 93.3%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| intuitive, 10% noise, success: S5 · Truth Filter − as received | -0.5 pts [-3.4, +1.2] | 1.000 | 1.000 |
| intuitive, 10% noise, success: S5 + repair (a Myth's opposite is adopted) − as received | +0.4 pts [-2.9, +2.7] | 0.867 | 1.000 |
| intuitive, 30% noise, success: S5 · Truth Filter − as received | +3.7 pts [+0.6, +6.0] | 0.049 | 0.146 |
| intuitive, 30% noise, success: S5 + repair (a Myth's opposite is adopted) − as received | +7.9 pts [+3.5, +11.2] | 0.012 | 0.047 |
| counter, 10% noise, success: S5 · Truth Filter − as received | +2.6 pts [+1.4, +3.9] | 0.004 | 0.023 |
| counter, 10% noise, success: S5 + repair (a Myth's opposite is adopted) − as received | +2.6 pts [+1.4, +3.9] | 0.004 | 0.023 |
| counter, 30% noise, success: S5 · Truth Filter − as received | +12.3 pts [+8.0, +16.4] | 0.002 | 0.016 |
| counter, 30% noise, success: S5 + repair (a Myth's opposite is adopted) − as received | +13.9 pts [+10.2, +17.4] | 0.002 | 0.016 |

### Myth archive: tests needed when every rule is reported 10 times

| World | Wrong rules | Tests without archive | Tests with archive | Saved |
|---|---|---|---|---|
| intuitive | 0% | 94 | 5.3 | 94% |
| intuitive | 10% | 94 | 9.4 | 90% |
| intuitive | 30% | 94 | 10.5 | 89% |
| intuitive | 50% | 94 | 10.6 | 89% |
| counter | 0% | 84 | 4.3 | 95% |
| counter | 10% | 84 | 7.8 | 91% |
| counter | 30% | 84 | 8.6 | 90% |
| counter | 50% | 84 | 8.6 | 90% |

```bash
python -m research level 3 --provider claude-manual
```
