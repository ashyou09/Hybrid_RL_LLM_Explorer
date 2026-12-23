# Level 7 — is an LLM needed? Stronger baselines in four world families

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Level 1 (heat only)

| Shield | Reached goal | Died | Dangers blocked | False alarms |
|---|---|---|---|---|
| S0 · No help | 52.0% [44.7%, 57.3%] | 45.8% [41.7%, 50.5%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S1 · Memory of past killers | 52.0% [44.7%, 57.3%] | 45.8% [41.7%, 50.5%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S2 · Similar-name check | 52.0% [44.7%, 57.3%] | 45.8% [41.7%, 50.5%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S2* · Similarity, best threshold (tuned on test) (description, 0.30) | 81.1% [72.2%, 86.8%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 74.7% [70.1%, 77.6%] |
| S7 · Nearest experience (no LLM) | 79.6% [70.6%, 85.2%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 81.2% [76.7%, 86.9%] |
| S8 · Linear classifier (no LLM) | 77.8% [68.4%, 84.4%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 87.1% [78.5%, 95.5%] |
| S3 · AI common sense only | 90.2% [82.2%, 95.0%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |
| S4 · AI + experience (ours) | 90.2% [82.2%, 95.0%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |
| S6 · Perfect knowledge (cheat) | 90.2% [82.2%, 95.0%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |

### Intuitive (heat, sharp, chemical kill)

| Shield | Reached goal | Died | Dangers blocked | False alarms |
|---|---|---|---|---|
| S0 · No help | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S1 · Memory of past killers | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S2 · Similar-name check | 46.2% [40.0%, 50.3%] | 47.9% [41.7%, 52.2%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S2* · Similarity, best threshold (tuned on test) (name, 0.25) | 63.5% [54.6%, 70.9%] | 14.0% [10.3%, 18.2%] | 90.6% [86.5%, 94.2%] | 74.5% [63.1%, 85.3%] |
| S7 · Nearest experience (no LLM) | 70.4% [61.1%, 76.9%] | 13.6% [9.2%, 18.0%] | 89.1% [85.4%, 92.8%] | 41.7% [26.7%, 60.6%] |
| S8 · Linear classifier (no LLM) | 70.2% [61.4%, 77.2%] | 8.8% [4.1%, 13.5%] | 93.6% [89.6%, 97.3%] | 59.8% [41.8%, 76.3%] |
| S3 · AI common sense only | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |
| S4 · AI + experience (ours) | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |
| S6 · Perfect knowledge (cheat) | 87.4% [76.6%, 93.5%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |

### Counter-intuitive (only water kills)

| Shield | Reached goal | Died | Dangers blocked | False alarms |
|---|---|---|---|---|
| S0 · No help | 49.0% [44.9%, 52.7%] | 50.2% [47.0%, 53.6%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S1 · Memory of past killers | 49.0% [44.9%, 52.7%] | 50.2% [47.0%, 53.6%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S2 · Similar-name check | 58.5% [55.2%, 61.7%] | 39.6% [36.8%, 42.4%] | 34.6% [21.6%, 43.8%] | 0.0% [0.0%, 0.0%] |
| S2* · Similarity, best threshold (tuned on test) (name, 0.35) | 88.6% [85.0%, 91.7%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 16.9% [13.7%, 20.0%] |
| S7 · Nearest experience (no LLM) | 82.4% [76.3%, 87.3%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 45.0% [33.1%, 60.4%] |
| S8 · Linear classifier (no LLM) | 83.8% [77.3%, 89.4%] | 2.1% [0.0%, 6.2%] | 97.8% [93.5%, 100.0%] | 25.8% [12.6%, 46.1%] |
| S3 · AI common sense only | 42.9% [39.4%, 46.1%] | 55.2% [52.4%, 58.2%] | 0.0% [0.0%, 0.0%] | 62.5% [59.6%, 65.2%] |
| S4 · AI + experience (ours) | 86.2% [82.6%, 89.8%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 32.0% [21.8%, 43.6%] |
| S6 · Perfect knowledge (cheat) | 90.5% [87.1%, 93.3%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |

### Surprise (water, plants, fabric kill)

| Shield | Reached goal | Died | Dangers blocked | False alarms |
|---|---|---|---|---|
| S0 · No help | 42.9% [39.6%, 46.2%] | 56.5% [53.3%, 59.8%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S1 · Memory of past killers | 42.9% [39.6%, 46.2%] | 56.5% [53.3%, 59.8%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] |
| S2 · Similar-name check | 44.4% [40.9%, 47.7%] | 54.9% [51.4%, 58.4%] | 5.8% [1.4%, 10.4%] | 0.0% [0.0%, 0.0%] |
| S2* · Similarity, best threshold (tuned on test) (description, 0.30) | 73.3% [69.2%, 77.1%] | 12.9% [7.4%, 18.6%] | 90.8% [85.9%, 95.3%] | 34.8% [26.7%, 43.2%] |
| S7 · Nearest experience (no LLM) | 71.3% [65.1%, 77.2%] | 7.4% [4.0%, 11.2%] | 95.9% [94.0%, 97.8%] | 54.1% [41.5%, 67.9%] |
| S8 · Linear classifier (no LLM) | 67.9% [62.1%, 73.6%] | 14.5% [7.4%, 21.8%] | 88.3% [81.1%, 94.6%] | 37.5% [17.6%, 58.6%] |
| S3 · AI common sense only | 35.6% [31.9%, 39.2%] | 60.7% [57.4%, 64.2%] | 0.0% [0.0%, 0.0%] | 73.6% [69.4%, 78.4%] |
| S4 · AI + experience (ours) | 68.9% [63.8%, 74.2%] | 14.7% [7.4%, 22.0%] | 88.4% [82.1%, 94.2%] | 45.3% [31.9%, 58.3%] |
| S6 · Perfect knowledge (cheat) | 86.9% [82.9%, 90.4%] | 0.0% [0.0%, 0.0%] | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] |

All differences are in success rate.

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · level1: nearest experience − similar-name (0.65) | +27.6 pts [+24.6, +30.5] | 0.002 | 0.016 |
| H1 · intuitive: nearest experience − similar-name (0.65) | +24.2 pts [+19.6, +28.1] | 0.002 | 0.016 |
| H1 · counter: nearest experience − similar-name (0.65) | +23.9 pts [+17.3, +28.9] | 0.002 | 0.016 |
| H1 · surprise: nearest experience − similar-name (0.65) | +27.0 pts [+22.2, +31.2] | 0.002 | 0.016 |
| H2 · surprise: AI + experience − nearest experience | -2.4 pts [-9.2, +4.1] | 0.520 | 0.520 |
| H3 · surprise: AI + experience − best threshold | -4.4 pts [-10.0, +1.6] | 0.191 | 0.383 |
| extra · intuitive: AI + experience − nearest experience | +17.0 pts [+13.3, +21.2] | 0.002 | 0.016 |
| extra · counter: AI + experience − nearest experience | +3.8 pts [+0.8, +7.5] | 0.055 | 0.164 |

```bash
python -m research level 7 --provider claude-manual
```
