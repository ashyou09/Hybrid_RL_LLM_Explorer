# Level 12 — the full hybrid

LLM: `local:qwen2.5-7b`.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Village: 5 NPCs, 2 of them liars, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.9% [68.2%, 75.3%] | 72.2% [68.4%, 75.9%] | 71.6% [67.9%, 75.0%] | 15.1% [13.7%, 16.4%] | 15.6 [15.1, 16.2] | 0 |
| Memory only (nearest trusted experience) | 70.6% [67.0%, 74.1%] | 69.5% [65.5%, 73.6%] | 71.7% [68.5%, 74.7%] | 13.8% [12.4%, 15.2%] | 16.3 [15.8, 16.9] | 0 |
| LLM only (newest rule, else common sense) | 52.2% [48.3%, 56.2%] | 52.8% [49.0%, 56.7%] | 51.6% [47.6%, 55.7%] | 36.0% [32.5%, 39.7%] | 33.6 [30.4, 37.0] | 198 |
| LLM only, distrusted senders ignored | 52.3% [48.4%, 55.9%] | 53.0% [49.2%, 56.8%] | 51.5% [47.5%, 55.4%] | 43.6% [40.3%, 46.8%] | 36.6 [32.4, 41.3] | 249 |
| LLM only, trust-weighted vote of all fitting rules | 54.6% [51.3%, 57.7%] | 54.6% [51.2%, 57.9%] | 54.6% [51.3%, 57.8%] | 40.7% [38.1%, 43.4%] | 41.5 [38.2, 45.3] | 252 |
| Simple hybrid (trusted rule if one fits, else nearest) | 52.5% [48.8%, 56.2%] | 53.8% [50.0%, 57.7%] | 51.2% [47.4%, 54.8%] | 42.4% [39.5%, 45.6%] | 40.4 [36.6, 45.0] | 253 |
| Attention hybrid (LLM reads the 2 most attended per round) | 73.3% [69.8%, 76.6%] | 74.1% [70.4%, 77.7%] | 72.6% [69.1%, 75.6%] | 12.6% [11.1%, 14.2%] | 21.3 [20.0, 22.7] | 20 |
| Attention hybrid, LLM reads 2 random memories | 72.1% [68.4%, 75.5%] | 72.4% [68.4%, 76.3%] | 71.8% [68.2%, 74.9%] | 14.4% [12.9%, 16.0%] | 19.5 [18.5, 20.7] | 20 |
| Attention hybrid, LLM reads everything | 74.1% [70.3%, 77.5%] | 74.8% [70.7%, 78.8%] | 73.3% [69.6%, 76.6%] | 12.1% [10.4%, 13.8%] | 17.9 [17.0, 18.8] | 252 |
| Attention hybrid without trust in rules | 72.8% [69.2%, 76.1%] | 73.9% [70.1%, 77.6%] | 71.8% [68.1%, 75.0%] | 13.7% [11.8%, 15.6%] | 23.0 [21.6, 24.5] | 20 |
| Perfect knowledge | 87.8% [84.2%, 90.8%] | 88.0% [84.5%, 91.1%] | 87.6% [84.1%, 90.7%] | 0.0% [0.0%, 0.0%] | 9.3 [8.9, 9.6] | 0 |

### The same village, 16 memory slots per NPC

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.6% [68.0%, 74.7%] | 71.3% [67.4%, 74.8%] | 71.9% [68.4%, 74.9%] | 15.8% [14.2%, 17.5%] | 15.5 [15.0, 16.1] | 0 |
| Attention hybrid (LLM reads the 2 most attended per round) | 70.7% [66.8%, 74.4%] | 72.2% [68.2%, 76.1%] | 69.1% [65.2%, 72.9%] | 16.6% [14.3%, 19.1%] | 20.9 [19.8, 22.1] | 15 |
| Attention hybrid, LLM reads everything | 72.7% [68.8%, 76.4%] | 74.0% [69.8%, 78.0%] | 71.4% [67.5%, 75.0%] | 14.7% [12.5%, 17.1%] | 17.7 [16.7, 18.8] | 254 |

### One NPC alone, honest memory, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 72.2% [68.7%, 75.4%] | 71.1% [67.0%, 74.7%] | 73.3% [70.3%, 76.5%] | 13.9% [12.5%, 15.3%] | 17.1 [16.5, 17.7] | 0 |
| Memory only (nearest trusted experience) | 73.6% [69.8%, 77.1%] | 72.4% [68.3%, 76.3%] | 74.8% [71.3%, 78.1%] | 9.8% [8.1%, 11.6%] | 16.5 [16.0, 17.0] | 0 |
| LLM only (newest rule, else common sense) | 54.3% [50.4%, 57.9%] | 54.1% [50.5%, 57.7%] | 54.4% [50.0%, 58.7%] | 42.3% [38.9%, 45.9%] | 44.6 [40.4, 49.9] | 221 |
| LLM only, trust-weighted vote of all fitting rules | 60.4% [57.0%, 63.7%] | 61.5% [58.4%, 64.8%] | 59.3% [55.4%, 63.1%] | 33.9% [31.5%, 36.6%] | 54.1 [48.7, 60.0] | 216 |
| Simple hybrid (trusted rule if one fits, else nearest) | 56.0% [52.2%, 59.7%] | 56.2% [52.5%, 60.0%] | 55.7% [51.4%, 59.8%] | 37.7% [34.1%, 41.4%] | 49.6 [42.4, 58.1] | 225 |
| Attention hybrid (LLM reads the 2 most attended per round) | 72.3% [68.4%, 75.8%] | 71.4% [67.5%, 75.3%] | 73.1% [69.4%, 76.3%] | 13.8% [11.8%, 15.9%] | 22.8 [21.1, 24.3] | 19 |
| Attention hybrid, LLM reads everything | 74.6% [71.1%, 77.6%] | 73.7% [70.0%, 77.4%] | 75.4% [72.1%, 78.2%] | 11.1% [9.8%, 12.4%] | 20.5 [19.0, 22.2] | 215 |
| Perfect knowledge | 88.1% [84.8%, 91.2%] | 87.6% [84.4%, 90.6%] | 88.6% [85.2%, 91.8%] | 0.0% [0.0%, 0.0%] | 10.6 [10.0, 11.3] | 0 |

### How well does the LLM read?

Rules written from the 18 training tiles of a category, against the hidden categories of all 86 tiles: 12.6% wrong, 60.6% missed, 4.8% false. Learned weight of the LLM: 4.1 [3.6, 4.6].

### Registered hypotheses

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · hybrid − memory only | +2.2 pts [+1.1, +3.2] | 0.004 | 0.014 |
| H2a · hybrid − LLM only, distrusted senders ignored | +21.8 pts [+19.7, +23.8] | 0.002 | 0.014 |
| H2b · hybrid − LLM only, trust-weighted vote | +19.5 pts [+17.1, +21.7] | 0.002 | 0.014 |
| H3 · hybrid − simple hybrid | +21.6 pts [+19.6, +23.4] | 0.002 | 0.014 |
| H6 · LLM reads 2 memories per round: most attended − random | +1.2 pts [+0.8, +1.7] | 0.002 | 0.014 |
| H7 · after the change: with trust in rules − without | +0.8 pts [+0.3, +1.4] | 0.027 | 0.027 |
| H8 · one NPC, honest memory: LLM only − hybrid | -20.3 pts [-22.9, -17.6] | 0.002 | 0.014 |

### Exploratory comparisons

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| hybrid, LLM reads 2 per round − memory only | +1.4 pts [+0.7, +2.2] | 0.008 | 0.023 |
| hybrid, LLM reads 2 per round − LLM only, distrusted senders ignored | +21.1 pts [+19.1, +23.0] | 0.002 | 0.018 |
| hybrid − hybrid, LLM reads 2 per round | +0.7 pts [+0.2, +1.3] | 0.031 | 0.062 |
| after the change: hybrid − LLM only, trust-weighted vote | +18.7 pts [+16.4, +20.7] | 0.002 | 0.018 |
| deaths per life: hybrid − memory only | +2.2 [+1.4, +3.1] | 0.002 | 0.018 |
| deaths per life: hybrid, LLM reads 2 per round − memory only | +5.6 [+4.6, +6.7] | 0.002 | 0.018 |
| deaths per life: hybrid − LLM only, distrusted senders ignored | -18.8 [-23.0, -14.9] | 0.002 | 0.018 |
| 16 slots: hybrid − memory only | +1.1 pts [+0.0, +2.1] | 0.090 | 0.090 |
| one NPC: hybrid − memory only | +2.4 pts [+1.7, +3.2] | 0.002 | 0.018 |

```bash
python -m research level 12 --provider local --model qwen2.5-7b
```
