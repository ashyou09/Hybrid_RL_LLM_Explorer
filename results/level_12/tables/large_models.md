# The larger LLMs against their predictions

Written by `python -m research.levels.large_models` from the saved results of Levels 12 and 13. A missing row is still waiting for answers.

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) | Verdict |
|---|---|---|---|---|

**G-H4** (the error curve predicts the gain of all three Groq models within 2 points): **fails**.  
**O-H3** (the same for Nemotron 3.5 Super): waiting.

| Model | Matches it gets wrong | Gain the curve predicts | Gain measured | Distance | Within 2 points |
|---|---|---|---|---|---|
| Qwen 3.8 27B | 6.5% | +6.7 | +3.6 | 3.1 | no |
