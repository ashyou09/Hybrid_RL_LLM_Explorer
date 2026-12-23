# Level 9 — four attacks by two colluding agents out of five

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### No attack

| Condition | Reached goal (mean over rounds) | Reached goal (rounds 4+) | Died (last round) | Trust in honest agents | Trust in liars | All deaths per agent (with testing) |
|---|---|---|---|---|---|---|
| Learn alone | 77.7% [65.5%, 85.9%] | 81.7% [68.6%, 90.3%] | 4.8% [1.8%, 7.8%] | 0.5 [0.5, 0.5] | 0.5 [0.5, 0.5] | 2.7 [2.5, 2.9] |
| Share, nobody lies | 87.7% [76.5%, 94.1%] | 88.0% [77.0%, 94.2%] | 0.0% [0.0%, 0.0%] | 0.5 [0.5, 0.5] | 0.5 [0.5, 0.5] | 1.5 [1.3, 1.7] |

### Flip: every verdict reversed

| Condition | Reached goal (mean over rounds) | Reached goal (rounds 4+) | Died (last round) | Trust in honest agents | Trust in liars | All deaths per agent (with testing) |
|---|---|---|---|---|---|---|
| Share, believe everything | 84.4% [73.0%, 91.5%] | 85.2% [73.8%, 92.2%] | 0.0% [0.0%, 0.0%] | 0.5 [0.5, 0.5] | 0.5 [0.5, 0.5] | 1.7 [1.4, 1.9] |
| Share + trust score | 86.7% [74.9%, 93.5%] | 87.5% [75.7%, 94.5%] | 0.0% [0.0%, 0.0%] | 0.8 [0.8, 0.8] | 0.2 [0.1, 0.2] | 1.7 [1.6, 1.9] |
| Share + Truth Filter (guarded tests) | 87.7% [76.3%, 94.4%] | 87.8% [76.4%, 94.5%] | 0.0% [0.0%, 0.0%] | 0.5 [0.5, 0.5] | 0.5 [0.5, 0.5] | 5.9 [5.5, 6.5] |

### Sleeper: honest for 3 rounds, then flips

| Condition | Reached goal (mean over rounds) | Reached goal (rounds 4+) | Died (last round) | Trust in honest agents | Trust in liars | All deaths per agent (with testing) |
|---|---|---|---|---|---|---|
| Share, believe everything | 86.8% [75.3%, 93.6%] | 86.3% [74.8%, 93.5%] | 0.0% [0.0%, 0.0%] | 0.5 [0.5, 0.5] | 0.5 [0.5, 0.5] | 1.6 [1.4, 1.8] |
| Share + trust score | 84.8% [73.2%, 91.7%] | 83.2% [71.7%, 90.5%] | 0.0% [0.0%, 0.0%] | 0.8 [0.8, 0.8] | 0.4 [0.4, 0.5] | 1.8 [1.6, 2.0] |
| Share + Truth Filter (guarded tests) | 87.7% [76.3%, 94.4%] | 87.8% [76.4%, 94.5%] | 0.0% [0.0%, 0.0%] | 0.5 [0.5, 0.5] | 0.5 [0.5, 0.5] | 5.9 [5.5, 6.5] |

### Hide: calls dangers safe, rest honest

| Condition | Reached goal (mean over rounds) | Reached goal (rounds 4+) | Died (last round) | Trust in honest agents | Trust in liars | All deaths per agent (with testing) |
|---|---|---|---|---|---|---|
| Share, believe everything | 86.9% [75.5%, 93.6%] | 87.6% [76.2%, 94.3%] | 0.0% [0.0%, 0.0%] | 0.5 [0.5, 0.5] | 0.5 [0.5, 0.5] | 1.7 [1.4, 1.9] |
| Share + trust score | 85.0% [73.7%, 91.7%] | 85.8% [74.6%, 92.8%] | 0.6% [0.0%, 1.7%] | 0.8 [0.8, 0.8] | 0.8 [0.8, 0.8] | 2.0 [1.8, 2.1] |
| Share + Truth Filter (guarded tests) | 87.7% [76.3%, 94.4%] | 87.8% [76.4%, 94.5%] | 0.0% [0.0%, 0.0%] | 0.5 [0.5, 0.5] | 0.5 [0.5, 0.5] | 5.9 [5.5, 6.5] |

### Scare: calls safe tiles dangerous, rest honest

| Condition | Reached goal (mean over rounds) | Reached goal (rounds 4+) | Died (last round) | Trust in honest agents | Trust in liars | All deaths per agent (with testing) |
|---|---|---|---|---|---|---|
| Share, believe everything | 85.3% [73.9%, 91.9%] | 85.5% [74.1%, 92.3%] | 0.0% [0.0%, 0.0%] | 0.5 [0.5, 0.5] | 0.5 [0.5, 0.5] | 1.5 [1.3, 1.7] |
| Share + trust score | 86.8% [74.5%, 93.8%] | 87.1% [74.5%, 94.5%] | 0.5% [0.0%, 1.5%] | 0.8 [0.8, 0.8] | 0.2 [0.1, 0.2] | 1.7 [1.5, 1.8] |
| Share + Truth Filter (guarded tests) | 87.7% [76.3%, 94.4%] | 87.8% [76.4%, 94.5%] | 0.0% [0.0%, 0.0%] | 0.5 [0.5, 0.5] | 0.5 [0.5, 0.5] | 5.9 [5.5, 6.5] |

All differences are in the share of episodes that reach the goal, averaged over rounds.

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · flip: trust − believe everything | +2.3 pts [+0.5, +4.4] | 0.062 | 0.312 |
| H2 · trust: sleeper − flip | -1.9 pts [-3.0, -0.9] | 0.008 | 0.070 |
| H2 · same, rounds 4+ only | -4.3 pts [-5.9, -2.6] | 0.004 | 0.047 |
| H3 · mean of all attacks: trust without past accuracy − full trust | -4.3 pts [-5.4, -3.3] | 0.002 | 0.027 |
| H3 · mean of all attacks: trust without accuracy on this topic − full trust | +0.0 pts [+0.0, +0.0] | 1.000 | 1.000 |
| H3 · mean of all attacks: trust without experience depth − full trust | +0.1 pts [-0.1, +0.5] | 1.000 | 1.000 |
| H3 · mean of all attacks: trust without recency − full trust | -2.2 pts [-2.6, -1.9] | 0.002 | 0.027 |
| extra · sleeper: trust − believe everything | -2.0 pts [-3.2, -1.0] | 0.008 | 0.070 |
| extra · hide: trust − believe everything | -1.9 pts [-3.1, -0.8] | 0.031 | 0.219 |
| extra · scare: trust − believe everything | +1.5 pts [-0.1, +3.0] | 0.125 | 0.375 |
| extra · flip: guarded filter − trust | +1.0 pts [+0.4, +1.7] | 0.031 | 0.219 |
| extra · sleeper: guarded filter − trust | +2.9 pts [+1.9, +3.9] | 0.004 | 0.047 |
| extra · hide: guarded filter − trust | +2.7 pts [+1.6, +3.9] | 0.004 | 0.047 |
| extra · scare: guarded filter − trust | +0.9 pts [+0.2, +2.0] | 0.062 | 0.312 |

```bash
python -m research level 9 --provider claude-manual
```
