# TokenWorth's forgetting rule, with and without its gate

No LLM is involved in these numbers.

20 independent training runs; intervals are 95% bootstrap CIs over runs.

| What is forgotten | Room | Deaths per life | Exam success | After the change |
|---|---|---|---|---|
| Forget the least attended | A | 17.8 [17.0, 18.6] | 70.6% [65.6%, 74.8%] | 71.2% [65.9%, 75.5%] |
| TokenWorth without its gate (as in Level 14) | A | 55.6 [51.3, 60.5] | 59.2% [54.1%, 63.5%] | 58.5% [53.5%, 62.8%] |
| TokenWorth with its gate | A | 35.1 [32.7, 37.6] | 66.2% [61.0%, 70.6%] | 65.2% [60.0%, 69.7%] |
| Forget the least attended | B | 19.6 [18.3, 20.7] | 55.4% [46.9%, 63.0%] | 56.1% [47.8%, 63.5%] |
| TokenWorth without its gate (as in Level 14) | B | 66.1 [58.9, 72.6] | 44.2% [36.6%, 51.3%] | 43.2% [35.8%, 50.1%] |
| TokenWorth with its gate | B | 39.7 [36.3, 42.7] | 52.1% [43.7%, 59.5%] | 51.2% [43.0%, 58.6%] |

### Registered

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| P1 · world A, deaths per life: forget least attended − TokenWorth with its gate | -17.3 [-19.3, -15.4] | <0.001 | <0.001 |
| P1 · world B, deaths per life: forget least attended − TokenWorth with its gate | -20.1 [-22.3, -17.6] | <0.001 | <0.001 |

### Exploratory

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| world A, success: forget least attended − TokenWorth with its gate | +4.4 pts [+3.7, +5.1] | <0.001 | <0.001 |
| world B, success: forget least attended − TokenWorth with its gate | +3.4 pts [+2.8, +4.0] | <0.001 | <0.001 |
| world A, deaths per life: TokenWorth with − without its gate | -20.5 [-23.6, -17.9] | <0.001 | <0.001 |
| world B, deaths per life: TokenWorth with − without its gate | -26.4 [-30.1, -22.5] | <0.001 | <0.001 |

```bash
python -m research.levels.rival_gate
```
