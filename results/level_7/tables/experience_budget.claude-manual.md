# Level 7 — learning from few deaths, with and without an LLM

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Intuitive (heat, sharp, chemical kill)

| Deaths before learning | S7 · Nearest experience (no LLM): reached goal | died | S8 · Linear classifier (no LLM): reached goal | died | S4 · AI + experience (ours): reached goal | died |
|---|---|---|---|---|---|---|
| 1 | 66.3% [56.2%, 73.6%] | 10.9% | 60.8% [51.8%, 67.7%] | 17.7% | 87.4% [76.6%, 93.5%] | 0.0% |
| 2 | 67.1% [56.5%, 74.9%] | 15.8% | 65.1% [53.6%, 74.6%] | 15.1% | 87.4% [76.6%, 93.5%] | 0.0% |
| 5 | 70.4% [61.1%, 76.9%] | 13.6% | 70.2% [61.4%, 77.2%] | 8.8% | 87.4% [76.6%, 93.5%] | 0.0% |
| 10 | 71.7% [62.9%, 77.8%] | 14.0% | 72.5% [62.7%, 79.5%] | 4.6% | 87.4% [76.6%, 93.5%] | 0.0% |
| 20 | 68.7% [59.1%, 74.9%] | 18.6% | 75.8% [66.2%, 81.7%] | 3.5% | 87.4% [76.6%, 93.5%] | 0.0% |

### Counter-intuitive (only water kills)

| Deaths before learning | S7 · Nearest experience (no LLM): reached goal | died | S8 · Linear classifier (no LLM): reached goal | died | S4 · AI + experience (ours): reached goal | died |
|---|---|---|---|---|---|---|
| 1 | 75.0% [66.6%, 83.3%] | 0.0% | 69.5% [62.1%, 78.1%] | 7.4% | 80.1% [76.0%, 84.4%] | 0.0% |
| 2 | 78.8% [71.2%, 84.9%] | 0.0% | 74.0% [62.8%, 84.6%] | 9.0% | 82.7% [78.4%, 86.4%] | 0.0% |
| 5 | 82.4% [76.3%, 87.3%] | 0.0% | 83.8% [77.3%, 89.4%] | 2.1% | 86.2% [82.6%, 89.8%] | 0.0% |
| 10 | 85.6% [82.2%, 88.5%] | 0.0% | 87.4% [83.9%, 90.5%] | 1.9% | 88.3% [84.8%, 91.5%] | 0.0% |
| 20 | 86.3% [83.2%, 89.1%] | 0.0% | 90.3% [87.0%, 93.0%] | 0.0% | 89.9% [86.8%, 92.7%] | 0.0% |

### Surprise (water, plants, fabric kill)

| Deaths before learning | S7 · Nearest experience (no LLM): reached goal | died | S8 · Linear classifier (no LLM): reached goal | died | S4 · AI + experience (ours): reached goal | died |
|---|---|---|---|---|---|---|
| 1 | 61.4% [55.4%, 66.7%] | 12.1% | 57.1% [51.0%, 62.7%] | 19.4% | 45.9% [41.9%, 49.8%] | 45.8% |
| 2 | 63.2% [58.2%, 68.1%] | 15.9% | 59.6% [53.7%, 64.9%] | 18.5% | 53.6% [48.5%, 58.7%] | 35.6% |
| 5 | 71.3% [65.1%, 77.2%] | 7.4% | 67.9% [62.1%, 73.6%] | 14.5% | 68.9% [63.8%, 74.2%] | 14.7% |
| 10 | 74.6% [69.8%, 79.5%] | 5.8% | 76.2% [71.6%, 80.8%] | 6.3% | 81.4% [76.7%, 86.1%] | 2.1% |
| 20 | 75.6% [71.3%, 80.1%] | 3.2% | 76.6% [71.8%, 81.1%] | 9.8% | 86.3% [81.3%, 90.4%] | 0.0% |

```bash
python -m research level 7 --provider claude-manual
```
