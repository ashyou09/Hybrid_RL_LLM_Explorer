# Level 9 — which part of the trust score matters?

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

Share of episodes that reach the goal, averaged over rounds. Removed terms have weight zero; the others are rescaled.

| Trust score | Flip | Sleeper | Hide | Scare | Mean of attacks |
|---|---|---|---|---|---|
| full | 86.7% [74.9%, 93.5%] | 84.8% [73.2%, 91.7%] | 85.0% [73.7%, 91.7%] | 86.8% [74.5%, 93.8%] | 85.8% [74.1%, 92.6%] |
| without past accuracy | 80.4% [68.7%, 87.8%] | 81.5% [69.4%, 89.2%] | 81.7% [70.6%, 88.8%] | 82.4% [71.0%, 89.7%] | 81.5% [70.0%, 88.7%] |
| without accuracy on this topic | 86.7% [74.9%, 93.5%] | 84.8% [73.2%, 91.7%] | 85.0% [73.7%, 91.7%] | 86.8% [74.5%, 93.8%] | 85.8% [74.1%, 92.6%] |
| without experience depth | 86.7% [75.1%, 93.5%] | 84.8% [73.6%, 91.6%] | 85.1% [74.2%, 91.7%] | 87.1% [75.4%, 93.8%] | 85.9% [74.6%, 92.5%] |
| without recency | 84.3% [72.4%, 91.1%] | 83.6% [72.1%, 90.3%] | 82.6% [71.4%, 89.4%] | 84.2% [72.3%, 91.1%] | 83.7% [72.1%, 90.4%] |

```bash
python -m research level 9 --provider claude-manual
```
