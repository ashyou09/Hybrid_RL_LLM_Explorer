# Reading expected and surprising events (exploratory)

Written by `python -m research.levels.surprise_reading` from cached answers. Not registered.

| LLM | Missed, expected event | Missed, surprising event | False, expected | False, surprising | Rules (exp. / surpr.) |
|---|---|---|---|---|---|
| Llama 3.2 3B | 27.8% | 34.7% | 26.2% | 21.8% | 18 / 18 |
| Llama 3.1 8B | 22.7% | 31.0% | 15.7% | 19.8% | 18 / 18 |
| Qwen 2.5 7B | 50.9% | 70.4% | 1.1% | 8.4% | 18 / 18 |
| Qwen 3.8 27B | 36.6% | 46.3% | 1.2% | 0.4% | 18 / 18 |
| gpt-oss-20b | 48.6% | 67.6% | 3.0% | 7.6% | 18 / 18 |
| gpt-oss-120b | 46.3% | 79.2% | 1.3% | 12.2% | 18 / 18 |
| Ideal reader (written by hand) | 0.0% | 0.0% | 0.0% | 0.0% | 18 / 18 |
