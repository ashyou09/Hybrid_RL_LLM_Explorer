# Level 6 — a village with limited bandwidth

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### 2 agents

| Condition | Reached goal (mean over rounds) | Died (last round) | Rounds until ≤5% deaths | Redundant deaths per agent | All deaths per agent (with testing) | Bytes shared |
|---|---|---|---|---|---|---|
| No sharing | 65.5% [54.3%, 74.5%] | 16.7% [7.5%, 26.7%] | 9.7 [8.3, 11.0] | 0.8 [0.5, 1.1] | 2.2 [1.9, 2.5] | 0.0 [0.0, 0.0] |
| Share everything | 82.8% [70.8%, 90.0%] | 0.0% [0.0%, 0.0%] | 3.3 [2.3, 4.3] | 0.0 [0.0, 0.0] | 1.6 [1.5, 1.8] | 1067.2 [1030.2, 1105.8] |
| 2 packets/round, random | 79.4% [68.4%, 85.9%] | 0.0% [0.0%, 0.0%] | 4.3 [3.5, 5.0] | 0.3 [0.1, 0.5] | 1.9 [1.6, 2.1] | 1130.9 [1065.5, 1206.4] |
| 2 packets/round, ShareScore | 82.7% [70.8%, 89.9%] | 0.0% [0.0%, 0.0%] | 3.2 [2.3, 4.1] | 0.0 [0.0, 0.0] | 1.6 [1.5, 1.6] | 1054.6 [1018.8, 1092.0] |

### 5 agents

| Condition | Reached goal (mean over rounds) | Died (last round) | Rounds until ≤5% deaths | Redundant deaths per agent | All deaths per agent (with testing) | Bytes shared |
|---|---|---|---|---|---|---|
| No sharing | 70.5% [58.6%, 78.3%] | 10.3% [6.3%, 14.7%] | 9.4 [8.2, 10.6] | 1.4 [1.2, 1.6] | 2.4 [2.1, 2.6] | 0.0 [0.0, 0.0] |
| Share everything | 87.1% [74.5%, 94.4%] | 0.0% [0.0%, 0.0%] | 1.4 [1.0, 2.0] | 0.0 [0.0, 0.0] | 1.0 [0.8, 1.1] | 2259.3 [2158.9, 2369.6] |
| 2 packets/round, random | 82.1% [70.2%, 89.5%] | 0.0% [0.0%, 0.0%] | 4.0 [3.4, 4.7] | 0.6 [0.4, 0.9] | 1.6 [1.3, 1.9] | 2302.3 [2220.1, 2362.0] |
| 2 packets/round, ShareScore | 86.0% [73.6%, 93.2%] | 0.0% [0.0%, 0.0%] | 2.2 [2.0, 2.6] | 0.2 [0.1, 0.3] | 1.1 [0.9, 1.3] | 2262.2 [2156.4, 2343.0] |
| ShareScore, 20% liars | 83.9% [71.6%, 91.5%] | 0.0% [0.0%, 0.0%] | 2.8 [2.4, 3.2] | 0.3 [0.1, 0.5] | 1.4 [1.2, 1.6] | 2244.8 [2132.0, 2336.8] |
| ShareScore, 20% liars, Truth Filter + trust | 84.6% [71.8%, 92.4%] | 0.4% [0.0%, 1.2%] | 2.7 [2.3, 3.1] | 0.3 [0.2, 0.5] | 21.8 [19.5, 23.6] | 2329.5 [2296.2, 2349.7] |

### 10 agents

| Condition | Reached goal (mean over rounds) | Died (last round) | Rounds until ≤5% deaths | Redundant deaths per agent | All deaths per agent (with testing) | Bytes shared |
|---|---|---|---|---|---|---|
| No sharing | 72.0% [61.1%, 78.5%] | 7.7% [4.8%, 10.5%] | 9.9 [8.7, 10.8] | 1.7 [1.5, 1.9] | 2.6 [2.4, 2.7] | 0.0 [0.0, 0.0] |
| Share everything | 87.7% [76.0%, 94.5%] | 0.0% [0.0%, 0.0%] | 1.0 [1.0, 1.0] | 0.0 [0.0, 0.0] | 0.8 [0.7, 1.0] | 4406.9 [4248.1, 4568.8] |
| 2 packets/round, random | 81.5% [69.8%, 89.0%] | 0.0% [0.0%, 0.0%] | 4.3 [3.4, 5.2] | 0.8 [0.6, 0.9] | 1.6 [1.4, 1.8] | 2357.1 [2345.5, 2369.1] |
| 2 packets/round, ShareScore | 86.5% [74.9%, 93.2%] | 0.0% [0.0%, 0.0%] | 1.9 [1.7, 2.0] | 0.2 [0.1, 0.3] | 1.1 [0.9, 1.2] | 2401.0 [2379.4, 2418.8] |
| ShareScore, 20% liars | 81.1% [70.1%, 88.1%] | 0.0% [0.0%, 0.0%] | 2.7 [2.3, 3.0] | 0.5 [0.4, 0.7] | 1.4 [1.1, 1.6] | 2400.7 [2381.9, 2413.7] |
| ShareScore, 20% liars, Truth Filter + trust | 83.2% [70.4%, 90.9%] | 0.4% [0.0%, 1.2%] | 3.4 [2.7, 4.5] | 0.7 [0.5, 0.8] | 11.5 [10.9, 12.3] | 2371.5 [2365.9, 2376.9] |

### 20 agents

| Condition | Reached goal (mean over rounds) | Died (last round) | Rounds until ≤5% deaths | Redundant deaths per agent | All deaths per agent (with testing) | Bytes shared |
|---|---|---|---|---|---|---|
| No sharing | 71.3% [60.7%, 77.6%] | 7.0% [5.1%, 9.1%] | 10.6 [10.2, 11.0] | 1.6 [1.5, 1.8] | 2.5 [2.3, 2.7] | 0.0 [0.0, 0.0] |
| Share everything | 87.9% [76.6%, 94.4%] | 0.0% [0.0%, 0.0%] | 1.0 [1.0, 1.0] | 0.0 [0.0, 0.0] | 0.9 [0.8, 1.0] | 8871.1 [8552.5, 9135.8] |
| 2 packets/round, random | 83.1% [72.3%, 90.0%] | 0.0% [0.0%, 0.0%] | 4.2 [3.4, 5.0] | 0.5 [0.3, 0.7] | 1.4 [1.2, 1.6] | 2367.5 [2350.7, 2385.5] |
| 2 packets/round, ShareScore | 86.8% [75.6%, 93.3%] | 0.0% [0.0%, 0.0%] | 2.0 [2.0, 2.0] | 0.1 [0.1, 0.1] | 1.0 [0.9, 1.1] | 2458.6 [2452.4, 2463.8] |
| ShareScore, 20% liars | 79.5% [69.2%, 85.7%] | 0.0% [0.0%, 0.0%] | 3.0 [3.0, 3.0] | 0.5 [0.5, 0.6] | 1.4 [1.3, 1.6] | 2411.0 [2402.6, 2419.5] |
| ShareScore, 20% liars, Truth Filter + trust | 82.9% [72.0%, 89.3%] | 0.0% [0.0%, 0.0%] | 3.0 [3.0, 3.0] | 0.6 [0.5, 0.7] | 6.3 [5.7, 6.9] | 2367.3 [2363.5, 2371.2] |

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| N=20, redundant deaths per agent: share everything − no sharing | -1.6 [-1.8, -1.5] | 0.002 | 0.012 |
| redundant deaths per agent, share everything: N=20 − N=2 | +0.0 [+0.0, +0.0] | 1.000 | 1.000 |
| N=20, mean success: ShareScore − random slots | +3.7 pts [+1.8, +5.9] | 0.004 | 0.012 |
| N=20, mean success: ShareScore − share everything | -1.1 pts [-1.3, -1.0] | 0.002 | 0.012 |
| N=20, mean success: 20% liars − all honest | -7.3 pts [-8.4, -6.1] | 0.002 | 0.012 |
| N=20, mean success: filter + trust − no filter (20% liars) | +3.4 pts [+2.7, +3.9] | 0.002 | 0.012 |

Rule packets vs. raw logs (N=20, share everything): 8,871 bytes of packets instead of about 2,041,739 bytes of step-by-step logs (230× smaller).

```bash
python -m research level 6 --provider claude-manual
```
