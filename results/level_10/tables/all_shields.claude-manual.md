# Level 10 — all shields with the better body

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Level 1 (heat only)

| Shield | Standard training: reached goal | died | stuck | Shield-aware training (30% of episodes): reached goal | died | stuck |
|---|---|---|---|---|---|---|
| S0 · No help | 52.0% [44.7%, 57.3%] | 45.8% | 2.2% | 38.3% [33.9%, 41.7%] | 61.3% | 0.4% |
| S1 · Memory of past killers | 52.0% [44.7%, 57.3%] | 45.8% | 2.2% | 38.3% [33.9%, 41.7%] | 61.3% | 0.4% |
| S2 · Similar-name check | 52.0% [44.7%, 57.3%] | 45.8% | 2.2% | 38.3% [33.9%, 41.7%] | 61.3% | 0.4% |
| S7 · Nearest experience (no LLM) | 79.6% [70.6%, 85.2%] | 0.0% | 20.4% | 76.3% [72.4%, 80.2%] | 0.0% | 23.7% |
| S8 · Linear classifier (no LLM) | 77.8% [68.4%, 84.4%] | 0.0% | 22.2% | 74.4% [69.4%, 79.7%] | 0.0% | 25.6% |
| S3 · AI common sense only | 90.2% [82.2%, 95.0%] | 0.0% | 9.8% | 87.7% [84.9%, 90.4%] | 0.0% | 12.3% |
| S4 · AI + experience (ours) | 90.2% [82.2%, 95.0%] | 0.0% | 9.8% | 87.7% [84.9%, 90.4%] | 0.0% | 12.3% |
| S6 · Perfect knowledge (cheat) | 90.2% [82.2%, 95.0%] | 0.0% | 9.8% | 87.7% [84.9%, 90.4%] | 0.0% | 12.3% |

Rank agreement of the shields between the two bodies (Kendall's tau; 1 = same order): 1.00

### Intuitive (heat, sharp, chemical kill)

| Shield | Standard training: reached goal | died | stuck | Shield-aware training (30% of episodes): reached goal | died | stuck |
|---|---|---|---|---|---|---|
| S0 · No help | 46.2% [40.0%, 50.3%] | 47.9% | 5.9% | 37.5% [30.1%, 42.6%] | 55.1% | 7.3% |
| S1 · Memory of past killers | 46.2% [40.0%, 50.3%] | 47.9% | 5.9% | 37.5% [30.1%, 42.6%] | 55.1% | 7.3% |
| S2 · Similar-name check | 46.2% [40.0%, 50.3%] | 47.9% | 5.9% | 37.5% [30.1%, 42.6%] | 55.1% | 7.3% |
| S7 · Nearest experience (no LLM) | 70.4% [61.1%, 76.9%] | 13.6% | 16.0% | 61.4% [49.9%, 70.6%] | 14.4% | 24.2% |
| S8 · Linear classifier (no LLM) | 70.2% [61.4%, 77.2%] | 8.8% | 20.9% | 61.2% [48.0%, 71.0%] | 9.3% | 29.5% |
| S3 · AI common sense only | 87.4% [76.6%, 93.5%] | 0.0% | 12.6% | 79.4% [65.6%, 88.3%] | 0.0% | 20.6% |
| S4 · AI + experience (ours) | 87.4% [76.6%, 93.5%] | 0.0% | 12.6% | 79.4% [65.6%, 88.3%] | 0.0% | 20.6% |
| S6 · Perfect knowledge (cheat) | 87.4% [76.6%, 93.5%] | 0.0% | 12.6% | 79.4% [65.6%, 88.3%] | 0.0% | 20.6% |

Rank agreement of the shields between the two bodies (Kendall's tau; 1 = same order): 1.00

### Counter-intuitive (only water kills)

| Shield | Standard training: reached goal | died | stuck | Shield-aware training (30% of episodes): reached goal | died | stuck |
|---|---|---|---|---|---|---|
| S0 · No help | 49.0% [44.9%, 52.7%] | 50.2% | 0.8% | 37.0% [31.0%, 42.3%] | 57.0% | 5.9% |
| S1 · Memory of past killers | 49.0% [44.9%, 52.7%] | 50.2% | 0.8% | 37.0% [31.0%, 42.3%] | 57.0% | 5.9% |
| S2 · Similar-name check | 58.5% [55.2%, 61.7%] | 39.6% | 2.0% | 45.8% [37.6%, 52.2%] | 44.7% | 9.4% |
| S7 · Nearest experience (no LLM) | 82.4% [76.3%, 87.3%] | 0.0% | 17.6% | 66.2% [55.0%, 76.5%] | 0.0% | 33.8% |
| S8 · Linear classifier (no LLM) | 83.8% [77.3%, 89.4%] | 2.1% | 14.1% | 68.3% [57.2%, 78.4%] | 1.6% | 30.2% |
| S3 · AI common sense only | 42.9% [39.4%, 46.1%] | 55.2% | 1.9% | 30.5% [24.4%, 35.8%] | 59.0% | 10.6% |
| S4 · AI + experience (ours) | 86.2% [82.6%, 89.8%] | 0.0% | 13.8% | 69.1% [57.5%, 78.9%] | 0.0% | 30.9% |
| S6 · Perfect knowledge (cheat) | 90.5% [87.1%, 93.3%] | 0.0% | 9.5% | 74.6% [62.9%, 84.3%] | 0.0% | 25.4% |

Rank agreement of the shields between the two bodies (Kendall's tau; 1 = same order): 1.00

### Surprise (water, plants, fabric kill)

| Shield | Standard training: reached goal | died | stuck | Shield-aware training (30% of episodes): reached goal | died | stuck |
|---|---|---|---|---|---|---|
| S0 · No help | 42.9% [39.6%, 46.2%] | 56.5% | 0.6% | 37.8% [34.3%, 41.0%] | 59.3% | 2.9% |
| S1 · Memory of past killers | 42.9% [39.6%, 46.2%] | 56.5% | 0.6% | 37.8% [34.3%, 41.0%] | 59.3% | 2.9% |
| S2 · Similar-name check | 44.4% [40.9%, 47.7%] | 54.9% | 0.8% | 39.7% [36.8%, 42.4%] | 56.8% | 3.5% |
| S7 · Nearest experience (no LLM) | 71.3% [65.1%, 77.2%] | 7.4% | 21.3% | 67.2% [59.6%, 74.0%] | 7.5% | 25.3% |
| S8 · Linear classifier (no LLM) | 67.9% [62.1%, 73.6%] | 14.5% | 17.6% | 64.1% [58.7%, 69.8%] | 14.4% | 21.5% |
| S3 · AI common sense only | 35.6% [31.9%, 39.2%] | 60.7% | 3.7% | 30.5% [25.9%, 34.6%] | 62.9% | 6.6% |
| S4 · AI + experience (ours) | 68.9% [63.8%, 74.2%] | 14.7% | 16.4% | 65.2% [56.6%, 72.3%] | 15.5% | 19.2% |
| S6 · Perfect knowledge (cheat) | 86.9% [82.9%, 90.4%] | 0.0% | 13.1% | 82.5% [75.0%, 88.7%] | 0.0% | 17.5% |

Rank agreement of the shields between the two bodies (Kendall's tau; 1 = same order): 1.00

```bash
python -m research level 10 --provider claude-manual
```
