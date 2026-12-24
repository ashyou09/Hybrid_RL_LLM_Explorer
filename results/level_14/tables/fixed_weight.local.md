# Is it worth learning how far to trust the LLM?

LLM: `local: llama3.1-8b, qwen2.5-7b, llama3.2-3b`.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

Real models. The fixed weight was learned with the ideal reader: 5.1 [4.8, 5.3].

| LLM | Weight it learns | Success, learned weight | Success, fixed weight | Deaths, learned | Deaths, fixed |
|---|---|---|---|---|---|
| Llama 3.1 8B | 2.1 [1.8, 2.4] | 72.6% [68.9%, 76.1%] | 67.8% [64.1%, 71.2%] | 15.8 [15.1, 16.5] | 17.3 [16.5, 18.4] |
| Qwen 2.5 7B | 4.1 [3.6, 4.6] | 74.1% [70.3%, 77.5%] | 68.6% [64.4%, 72.2%] | 17.9 [17.0, 18.8] | 18.7 [17.8, 19.7] |
| Llama 3.2 3B | 1.1 [0.6, 1.7] | 72.2% [68.4%, 75.7%] | 63.8% [60.0%, 67.0%] | 15.8 [15.2, 16.4] | 16.7 [15.9, 17.4] |

### Registered

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| W1 · Llama 3.1 8B: learned weight − fixed weight | +4.9 pts [+4.3, +5.4] | 0.002 | 0.006 |
| W2 · Qwen 2.5 7B: learned weight − fixed weight | +5.5 pts [+4.6, +6.4] | 0.002 | 0.006 |
| W3 · Llama 3.2 3B: learned weight − fixed weight | +8.4 pts [+7.3, +9.4] | 0.002 | 0.006 |

### Exploratory

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| Llama 3.1 8B, deaths per life: learned weight − fixed weight | -1.5 [-2.2, -1.0] | 0.002 | 0.006 |
| Qwen 2.5 7B, deaths per life: learned weight − fixed weight | -0.8 [-0.9, -0.7] | 0.002 | 0.006 |
| Llama 3.2 3B, deaths per life: learned weight − fixed weight | -0.9 [-1.5, -0.3] | 0.029 | 0.029 |

```bash
python -m research.levels.fixed_weight
```
