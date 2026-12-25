# The larger LLMs against their predictions

Written by `python -m research.levels.large_models` from the saved results of Levels 12 and 13. A missing row is still waiting for answers.

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) | Verdict |
|---|---|---|---|---|
| G-H1 · gpt-oss-120b: hybrid − memory only | +1.3 pts [+0.6, +1.9] | 0.012 | 0.023 | holds |
| G-H2 · gpt-oss-120b: hybrid − LLM only | +8.1 pts [+6.6, +9.8] | 0.002 | 0.006 | holds |
| G-H3 · gain with gpt-oss-120b − gain with Qwen 2.5 7B | -0.9 pts [-1.9, +0.3] | 0.182 | 0.182 | **fails** |
| G-H5 · room A: hybrid − memory only | +1.4 pts [+1.0, +1.8] | <0.001 | <0.001 | holds |
| G-H5 · room B: hybrid − memory only | +0.9 pts [+0.4, +1.4] | 0.002 | 0.002 | holds |

**G-H4** (the error curve predicts the gain of all three Groq models within 2 points): **fails**.  
**O-H3** (the same for Nemotron 3.5 Super): waiting.

| Model | Matches it gets wrong | Gain the curve predicts | Gain measured | Distance | Within 2 points |
|---|---|---|---|---|---|
| gpt-oss-120b | 14.5% | +2.8 | +1.3 | 1.5 | yes |
| Qwen 3.8 27B | 6.5% | +6.7 | +3.6 | 3.1 | no |
| gpt-oss-20b | 12.7% | +3.4 | +0.5 | 3.0 | no |

Exploratory: gain with Qwen 2.5 7B − gain with gpt-oss-20b: +1.7 points [+0.6, +2.7], p = 0.014.
