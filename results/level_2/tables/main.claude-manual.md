# Level 2 — common sense vs. experience

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Intuitive (heat, sharp, chemical kill)

| Shield | Reached goal | Died | Got stuck | Dangers blocked | False alarms: harmless categories | False alarms: look-alikes |
|---|---|---|---|---|---|---|
| S0 · No help | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 5.9% [0.2%, 17.1%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S1 · Memory of past killers | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 5.9% [0.2%, 17.1%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S2 · Similar-name check | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 5.9% [0.2%, 17.1%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S3 · AI common sense only | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 12.6% [6.5%, 23.4%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S4 · AI + experience (ours) | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 12.6% [6.5%, 23.4%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S6 · Perfect knowledge (cheat) | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 12.6% [6.5%, 23.4%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |

### Counter-intuitive (only water kills)

| Shield | Reached goal | Died | Got stuck | Dangers blocked | False alarms: harmless categories | False alarms: look-alikes |
|---|---|---|---|---|---|---|
| S0 · No help | 49.0% [44.9%, 52.7%] | 50.2% [47.0%, 53.6%] | 0.8% [0.2%, 1.6%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S1 · Memory of past killers | 49.0% [44.9%, 52.7%] | 50.2% [47.0%, 53.6%] | 0.8% [0.2%, 1.6%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S2 · Similar-name check | 58.5% [55.2%, 61.7%] | 39.6% [36.8%, 42.4%] | 2.0% [0.9%, 3.1%] | 34.6% [21.6%, 43.8%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S3 · AI common sense only | 42.9% [39.4%, 46.1%] | 55.2% [52.4%, 58.2%] | 1.9% [1.2%, 2.8%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |
| S4 · AI + experience (ours) | 86.2% [82.6%, 89.8%] | 0.0% [0.0%, 0.0%] | 13.8% [10.2%, 17.4%] | 100.0% [100.0%, 100.0%] | 51.0% [36.4%, 65.9%] | 0.0% [0.0%, 0.0%] |
| S6 · Perfect knowledge (cheat) | 90.5% [87.1%, 93.3%] | 0.0% [0.0%, 0.0%] | 9.5% [6.7%, 12.9%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · intuitive, success: experience − common sense | +0.0 pts [+0.0, +0.0] | 1.000 | 1.000 |
| H2 · counter, deaths: experience − common sense | -55.2 pts [-58.2, -52.4] | 0.002 | 0.012 |
| H2 · counter, false alarms on scary tiles: experience − common sense | -49.0 pts [-63.6, -34.1] | 0.004 | 0.016 |
| H2 · counter, deaths: common sense − no help | +5.0 pts [+4.0, +5.9] | 0.002 | 0.012 |
| H4 · intuitive, deaths: similar-name − no help | +0.0 pts [+0.0, +0.0] | 1.000 | 1.000 |
| H4 · counter, deaths: similar-name − no help | -10.6 pts [-13.7, -6.7] | 0.008 | 0.023 |

H1 is an equality claim: the CI is inside ±5%.

```bash
python -m research level 2 --provider claude-manual
```
