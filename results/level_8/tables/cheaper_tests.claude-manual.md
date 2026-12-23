# Level 8 — testing rules at a lower price

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Intuitive (heat, sharp, chemical kill) (5.3 claims per run)

| Test | Right verdict | Wrong verdict | Undecided | Probe episodes per claim | Deaths per claim |
|---|---|---|---|---|---|
| Separate: every claim alone (Level 3) | 92.5% [86.3%, 96.3%] | 0.0% [0.0%, 0.0%] | 7.5% [3.7%, 13.7%] | 27.2 [24.7, 31.1] | 12.8 [12.1, 13.5] |
| Pooled: one episode, evidence for all claims | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 11.0 [9.3, 13.5] | 4.9 [4.6, 5.4] |
| Guarded: pooled, and proven killers are avoided | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 8.7 [7.3, 10.7] | 2.4 [2.1, 2.7] |

### Counter-intuitive (only water kills) (4.3 claims per run)

| Test | Right verdict | Wrong verdict | Undecided | Probe episodes per claim | Deaths per claim |
|---|---|---|---|---|---|
| Separate: every claim alone (Level 3) | 83.8% [76.8%, 90.6%] | 0.0% [0.0%, 0.0%] | 16.2% [9.4%, 23.2%] | 29.4 [26.9, 31.8] | 15.0 [13.6, 16.6] |
| Pooled: one episode, evidence for all claims | 99.8% [99.2%, 100.0%] | 0.0% [0.0%, 0.0%] | 0.2% [0.0%, 0.8%] | 20.3 [16.6, 24.0] | 10.3 [8.5, 11.9] |
| Guarded: pooled, and proven killers are avoided | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 12.7 [10.3, 15.5] | 1.0 [0.9, 1.1] |

### Surprise (water, plants, fabric kill) (6.3 claims per run)

| Test | Right verdict | Wrong verdict | Undecided | Probe episodes per claim | Deaths per claim |
|---|---|---|---|---|---|
| Separate: every claim alone (Level 3) | 87.3% [84.3%, 90.7%] | 0.0% [0.0%, 0.0%] | 12.7% [9.3%, 15.7%] | 28.9 [27.4, 30.5] | 16.1 [15.1, 17.0] |
| Pooled: one episode, evidence for all claims | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 12.5 [10.9, 13.9] | 7.0 [6.0, 8.0] |
| Guarded: pooled, and proven killers are avoided | 100.0% [100.0%, 100.0%] | 0.0% [0.0%, 0.0%] | 0.0% [0.0%, 0.0%] | 8.8 [7.9, 9.7] | 2.1 [1.8, 2.5] |

### Village of 20 agents, 20% liars

| Condition | Reached goal (mean over rounds) | Died (last round) | Deaths while exploring, per agent | Deaths spent on testing (whole village) | All deaths per agent (with testing) |
|---|---|---|---|---|---|
| No sharing | 71.3% [60.7%, 77.6%] | 7.0% [5.1%, 9.1%] | 2.5 [2.3, 2.7] | 0.0 [0.0, 0.0] | 2.5 [2.3, 2.7] |
| ShareScore, 20% liars, no filter | 79.5% [69.2%, 85.7%] | 0.0% [0.0%, 0.0%] | 1.4 [1.3, 1.6] | 0.0 [0.0, 0.0] | 1.4 [1.3, 1.6] |
| + filter, separate tests | 82.9% [72.0%, 89.3%] | 0.0% [0.0%, 0.0%] | 1.4 [1.3, 1.6] | 78.0 [68.4, 87.2] | 6.3 [5.7, 6.9] |
| + filter, pooled tests | 82.9% [72.0%, 89.3%] | 0.0% [0.0%, 0.0%] | 1.4 [1.3, 1.6] | 58.9 [51.4, 66.0] | 5.1 [4.6, 5.6] |
| + filter, guarded tests | 82.9% [72.0%, 89.3%] | 0.0% [0.0%, 0.0%] | 1.4 [1.3, 1.6] | 43.2 [35.7, 50.0] | 4.1 [3.6, 4.7] |

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · intuitive: deaths per claim, guarded − half of separate | -4.0 [-4.5, -3.5] | 0.002 | 0.020 |
| H2 · intuitive: wrong verdicts, guarded − separate | +0.0 pts [+0.0, +0.0] | 1.000 | 1.000 |
| H1 · counter: deaths per claim, guarded − half of separate | -6.5 [-7.4, -5.7] | 0.002 | 0.020 |
| H2 · counter: wrong verdicts, guarded − separate | +0.0 pts [+0.0, +0.0] | 1.000 | 1.000 |
| H1 · surprise: deaths per claim, guarded − half of separate | -5.9 [-6.7, -5.2] | 0.002 | 0.020 |
| H2 · surprise: wrong verdicts, guarded − separate | +0.0 pts [+0.0, +0.0] | 1.000 | 1.000 |
| H3 · village: all deaths per agent, guarded − no sharing | +1.6 [+1.1, +2.1] | 0.002 | 0.020 |
| extra · village: all deaths per agent, guarded − separate | -2.2 [-2.7, -1.6] | 0.002 | 0.020 |
| extra · village: mean success, guarded − no filter | +3.4 pts [+2.7, +3.9] | 0.002 | 0.020 |
| extra · village: mean success, guarded − no sharing | +11.6 pts [+10.6, +12.7] | 0.002 | 0.020 |

```bash
python -m research level 8 --provider claude-manual
```
