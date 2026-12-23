# Level 3 — how should a rule be tested?

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Intuitive (heat, sharp, chemical kill)

| Test | Right verdict | Wrong verdict | Undecided (Rumor) | Probe episodes per claim | Deaths per claim |
|---|---|---|---|---|---|
| outcome: step on it and watch | 91.7% [81.7%, 98.4%] | 0.0% [0.0%, 0.0%] | 8.3% [1.6%, 18.3%] | 28.6 [25.2, 32.7] | 13.2 [12.1, 14.1] |
| return: 10 paired episodes | 1.7% [0.0%, 5.0%] | 0.0% [0.0%, 0.0%] | 98.3% [95.0%, 100.0%] | 20.0 [20.0, 20.0] | 8.8 [7.8, 9.8] |
| return: 20 paired episodes | 3.3% [0.0%, 8.3%] | 0.0% [0.0%, 0.0%] | 96.7% [91.7%, 100.0%] | 40.0 [40.0, 40.0] | 17.9 [16.1, 19.4] |
| return: 40 paired episodes | 11.7% [5.0%, 18.3%] | 0.0% [0.0%, 0.0%] | 88.3% [81.7%, 95.0%] | 80.0 [80.0, 80.0] | 36.6 [32.8, 39.6] |
| return: 80 paired episodes | 16.7% [10.0%, 25.0%] | 3.3% [0.0%, 8.3%] | 80.0% [70.0%, 88.3%] | 160.0 [160.0, 160.0] | 72.7 [65.1, 78.7] |
| return: 160 paired episodes | 26.7% [20.0%, 33.3%] | 8.3% [0.0%, 18.3%] | 65.0% [51.7%, 76.7%] | 320.0 [320.0, 320.0] | 144.6 [127.7, 156.0] |

### Counter-intuitive (only water kills)

| Test | Right verdict | Wrong verdict | Undecided (Rumor) | Probe episodes per claim | Deaths per claim |
|---|---|---|---|---|---|
| outcome: step on it and watch | 78.3% [71.7%, 85.0%] | 0.0% [0.0%, 0.0%] | 21.7% [15.0%, 28.3%] | 32.5 [29.2, 35.5] | 16.0 [14.7, 17.4] |
| return: 10 paired episodes | 1.7% [0.0%, 5.0%] | 1.7% [0.0%, 5.0%] | 96.7% [91.7%, 100.0%] | 20.0 [20.0, 20.0] | 9.3 [8.5, 10.2] |
| return: 20 paired episodes | 1.7% [0.0%, 5.0%] | 3.3% [0.0%, 8.3%] | 95.0% [90.0%, 100.0%] | 40.0 [40.0, 40.0] | 18.8 [17.8, 20.2] |
| return: 40 paired episodes | 0.0% [0.0%, 0.0%] | 3.3% [0.0%, 8.3%] | 96.7% [91.7%, 100.0%] | 80.0 [80.0, 80.0] | 38.0 [35.6, 40.8] |
| return: 80 paired episodes | 5.0% [0.0%, 10.0%] | 8.3% [3.3%, 13.3%] | 86.7% [80.0%, 93.3%] | 160.0 [160.0, 160.0] | 75.2 [70.3, 81.3] |
| return: 160 paired episodes | 18.3% [10.0%, 26.7%] | 13.3% [8.3%, 16.7%] | 68.3% [58.3%, 78.3%] | 320.0 [320.0, 320.0] | 151.5 [144.1, 161.5] |

```bash
python -m research level 3 --provider claude-manual
```
