# Level 7 — do the embedding results depend on the tile list?

No LLM is involved in these numbers.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

1000 random splits per row of a doubled tile list (67 tiles); brackets hold the middle 95% of splits (not a confidence interval). 0.5 is a coin flip.

| Deadly categories | Similarity to a killer, AUROC: names | descriptions | Nearest experience, balanced accuracy: names | descriptions |
|---|---|---|---|---|
| 1 | 0.87 [0.68, 0.98] | 0.91 [0.72, 0.99] | 0.78 [0.58, 0.93] | 0.85 [0.67, 0.97] |
| 2 | 0.81 [0.67, 0.94] | 0.86 [0.69, 0.96] | 0.77 [0.64, 0.90] | 0.82 [0.70, 0.91] |
| 3 | 0.77 [0.62, 0.91] | 0.82 [0.69, 0.96] | 0.74 [0.61, 0.85] | 0.80 [0.69, 0.90] |

```bash
python -m research level 7 --provider claude-manual
```
