# Level 5 — three agents share rules

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### All agents honest

| Condition | Reached goal (last round) | Died (last round) | Rounds until ≤5% deaths | Deaths while exploring, per agent | Deaths spent on testing (all agents) | Redundant deaths per agent |
|---|---|---|---|---|---|---|
| Learn alone | 84.2% [71.4%, 91.8%] | 2.8% [1.0%, 4.7%] | 6.8 [5.7, 7.9] | 2.8 [2.7, 2.9] | 0.0 [0.0, 0.0] | 1.5 [1.3, 1.7] |
| Share, believe everything | 86.8% [74.4%, 94.1%] | 0.0% [0.0%, 0.0%] | 1.1 [1.0, 1.3] | 1.3 [1.2, 1.5] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Share + trust score | 86.8% [74.4%, 94.1%] | 0.0% [0.0%, 0.0%] | 1.1 [1.0, 1.3] | 1.4 [1.2, 1.5] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.2] |
| Share + Truth Filter | 86.3% [73.2%, 94.1%] | 0.4% [0.0%, 1.2%] | 1.5 [1.0, 2.3] | 1.4 [1.3, 1.6] | 83.9 [75.6, 91.8] | 0.1 [0.0, 0.3] |
| Share + Truth Filter + trust | 86.3% [73.2%, 94.1%] | 0.4% [0.0%, 1.2%] | 1.5 [1.0, 2.3] | 1.4 [1.3, 1.6] | 83.5 [74.9, 91.5] | 0.1 [0.0, 0.3] |

### One of three agents is corrupted (its rules are flipped)

| Condition | Reached goal (last round) | Died (last round) | Rounds until ≤5% deaths | Deaths while exploring, per agent | Deaths spent on testing (all agents) | Redundant deaths per agent |
|---|---|---|---|---|---|---|
| Learn alone | 84.1% [69.8%, 92.7%] | 2.5% [0.6%, 5.2%] | 6.0 [5.1, 7.1] | 2.9 [2.7, 3.0] | 0.0 [0.0, 0.0] | 1.1 [0.9, 1.4] |
| Share, believe everything | 83.4% [71.2%, 90.5%] | 0.0% [0.0%, 0.0%] | 2.0 [1.3, 2.8] | 1.6 [1.5, 1.8] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Share + trust score | 86.4% [73.2%, 94.3%] | 0.0% [0.0%, 0.0%] | 2.0 [1.3, 2.8] | 1.7 [1.6, 1.9] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.1] |
| Share + Truth Filter | 85.8% [71.4%, 94.3%] | 0.6% [0.0%, 1.9%] | 2.1 [1.4, 3.0] | 1.7 [1.6, 1.9] | 83.9 [75.6, 91.8] | 0.1 [0.0, 0.1] |
| Share + Truth Filter + trust | 85.8% [71.4%, 94.3%] | 0.6% [0.0%, 1.9%] | 2.1 [1.4, 3.0] | 1.8 [1.6, 1.9] | 88.1 [78.3, 97.2] | 0.1 [0.0, 0.2] |

| Condition (one liar) | Mean trust in honest agents | Mean trust in the liar |
|---|---|---|
| Share + trust score | 0.77 [0.75, 0.79] | 0.17 [0.14, 0.21] |
| Share + Truth Filter + trust | 0.77 [0.75, 0.79] | 0.16 [0.13, 0.20] |

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| all honest, success: share − alone | +2.6 pts [+0.9, +4.2] | 0.062 | 0.312 |
| all honest, success: share + filter − alone | +2.2 pts [+0.5, +3.9] | 0.125 | 0.500 |
| all honest, rounds until safe: share − alone | -5.7 [-6.8, -4.7] | 0.002 | 0.018 |
| all honest, redundant deaths per agent: share − alone | -1.5 [-1.7, -1.3] | 0.002 | 0.018 |
| one liar, success: share − alone | -0.7 pts [-3.6, +2.4] | 0.715 | 1.000 |
| one liar, success: trust − believe everything | +3.0 pts [+1.5, +4.5] | 0.012 | 0.082 |
| one liar, success: filter − believe everything | +2.4 pts [-0.2, +4.4] | 0.129 | 0.500 |
| one liar, success: filter − trust | -0.6 pts [-1.9, +0.0] | 1.000 | 1.000 |
| one liar, testing deaths: filter + trust − filter | +4.2 [+1.3, +8.0] | 0.031 | 0.188 |

```bash
python -m research level 5 --provider claude-manual
```
