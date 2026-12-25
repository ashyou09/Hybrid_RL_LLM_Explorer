# Level 12 — the full hybrid

LLM: `groq:openai/gpt-oss-120b`.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Village: 5 NPCs, 2 of them liars, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.9% [68.2%, 75.3%] | 72.2% [68.4%, 75.9%] | 71.6% [67.9%, 75.0%] | 15.1% [13.7%, 16.4%] | 15.6 [15.1, 16.2] | 0 |
| Memory only (nearest trusted experience) | 70.6% [67.0%, 74.1%] | 69.5% [65.5%, 73.6%] | 71.7% [68.5%, 74.7%] | 13.8% [12.4%, 15.2%] | 16.3 [15.8, 16.9] | 0 |
| LLM only (newest rule, else common sense) | 55.2% [51.2%, 59.2%] | 55.9% [51.7%, 60.1%] | 54.6% [50.4%, 58.7%] | 26.8% [25.1%, 28.6%] | 25.4 [23.6, 27.5] | 162 |
| LLM only, distrusted senders ignored | 65.1% [60.9%, 69.3%] | 64.5% [59.3%, 69.6%] | 65.6% [62.2%, 69.0%] | 14.8% [13.4%, 16.3%] | 20.7 [19.0, 22.7] | 209 |
| LLM only, trust-weighted vote of all fitting rules | 65.8% [61.8%, 69.7%] | 67.4% [62.4%, 72.3%] | 64.1% [61.1%, 67.3%] | 14.9% [12.6%, 17.3%] | 28.5 [25.4, 31.9] | 226 |
| Simple hybrid (trusted rule if one fits, else nearest) | 66.6% [62.5%, 70.4%] | 65.8% [61.3%, 70.3%] | 67.4% [63.7%, 70.7%] | 18.0% [16.4%, 19.6%] | 26.8 [24.3, 29.7] | 241 |
| Attention hybrid (LLM reads the 2 most attended per round) | 72.8% [68.9%, 76.3%] | 73.4% [69.4%, 77.2%] | 72.2% [68.5%, 75.6%] | 13.5% [11.8%, 15.4%] | 16.4 [15.5, 17.5] | 20 |
| Attention hybrid, LLM reads 2 random memories | 72.0% [68.0%, 75.6%] | 72.3% [68.2%, 76.1%] | 71.6% [67.8%, 75.2%] | 14.8% [12.9%, 17.1%] | 16.1 [15.3, 17.1] | 20 |
| Attention hybrid, LLM reads everything | 73.2% [69.3%, 76.7%] | 73.4% [69.3%, 77.2%] | 73.0% [69.4%, 76.2%] | 13.2% [11.6%, 15.0%] | 15.5 [15.0, 16.1] | 251 |
| Attention hybrid without trust in rules | 72.4% [68.5%, 76.0%] | 73.2% [69.3%, 77.1%] | 71.6% [67.7%, 74.9%] | 14.2% [12.4%, 16.2%] | 17.6 [16.3, 19.2] | 20 |
| Perfect knowledge | 87.8% [84.2%, 90.8%] | 88.0% [84.5%, 91.1%] | 87.6% [84.1%, 90.7%] | 0.0% [0.0%, 0.0%] | 9.3 [8.9, 9.6] | 0 |

### The same village, 16 memory slots per NPC

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.6% [68.0%, 74.7%] | 71.3% [67.4%, 74.8%] | 71.9% [68.4%, 74.9%] | 15.8% [14.2%, 17.5%] | 15.5 [15.0, 16.1] | 0 |
| Attention hybrid (LLM reads the 2 most attended per round) | 71.9% [68.1%, 75.3%] | 72.2% [68.3%, 75.8%] | 71.6% [67.8%, 74.9%] | 14.6% [12.8%, 16.4%] | 16.2 [15.5, 17.1] | 18 |
| Attention hybrid, LLM reads everything | 72.2% [68.4%, 75.6%] | 72.3% [68.0%, 76.2%] | 72.2% [68.8%, 75.3%] | 14.3% [12.7%, 16.0%] | 15.3 [14.8, 15.9] | 252 |

### One NPC alone, honest memory, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 72.2% [68.7%, 75.4%] | 71.1% [67.0%, 74.7%] | 73.3% [70.3%, 76.5%] | 13.9% [12.5%, 15.3%] | 17.1 [16.5, 17.7] | 0 |
| Memory only (nearest trusted experience) | 73.6% [69.8%, 77.1%] | 72.4% [68.3%, 76.3%] | 74.8% [71.3%, 78.1%] | 9.8% [8.1%, 11.6%] | 16.5 [16.0, 17.0] | 0 |
| LLM only (newest rule, else common sense) | 68.4% [64.5%, 72.2%] | 68.4% [63.6%, 73.1%] | 68.3% [65.1%, 71.6%] | 11.6% [10.5%, 12.5%] | 24.1 [22.0, 26.6] | 171 |
| LLM only, trust-weighted vote of all fitting rules | 67.9% [64.0%, 71.9%] | 69.5% [64.9%, 74.2%] | 66.3% [62.9%, 69.6%] | 13.6% [11.5%, 15.3%] | 40.6 [35.4, 45.1] | 183 |
| Simple hybrid (trusted rule if one fits, else nearest) | 70.0% [66.0%, 73.8%] | 69.3% [64.6%, 73.7%] | 70.6% [67.3%, 74.0%] | 13.0% [10.6%, 15.6%] | 33.9 [30.0, 38.0] | 199 |
| Attention hybrid (LLM reads the 2 most attended per round) | 72.7% [68.9%, 76.2%] | 71.1% [66.8%, 75.2%] | 74.4% [71.1%, 77.4%] | 13.5% [11.8%, 15.2%] | 17.5 [16.9, 18.2] | 19 |
| Attention hybrid, LLM reads everything | 73.2% [69.3%, 76.6%] | 71.0% [66.7%, 75.0%] | 75.4% [72.0%, 78.5%] | 12.8% [11.2%, 14.5%] | 17.1 [16.5, 17.6] | 211 |
| Perfect knowledge | 88.1% [84.8%, 91.2%] | 87.6% [84.4%, 90.6%] | 88.6% [85.2%, 91.8%] | 0.0% [0.0%, 0.0%] | 10.6 [10.0, 11.3] | 0 |

### How well does the LLM read?

Rules written from the 18 training tiles of a category, against the hidden categories of all 86 tiles: 14.5% wrong, 62.7% missed, 6.7% false. Learned weight of the LLM: 1.8 [1.3, 2.1].

### Registered hypotheses

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · hybrid − memory only | +1.3 pts [+0.6, +1.9] | 0.012 | 0.016 |
| H2a · hybrid − LLM only, distrusted senders ignored | +8.1 pts [+6.6, +9.8] | 0.002 | 0.014 |
| H2b · hybrid − LLM only, trust-weighted vote | +7.4 pts [+6.2, +8.7] | 0.002 | 0.014 |
| H3 · hybrid − simple hybrid | +6.6 pts [+5.6, +7.9] | 0.002 | 0.014 |
| H6 · LLM reads 2 memories per round: most attended − random | +0.9 pts [+0.5, +1.3] | 0.004 | 0.014 |
| H7 · after the change: with trust in rules − without | +0.7 pts [+0.4, +1.0] | 0.008 | 0.016 |
| H8 · one NPC, honest memory: LLM only − hybrid | -4.8 pts [-7.2, -2.6] | 0.002 | 0.014 |

### Exploratory comparisons

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| hybrid, LLM reads 2 per round − memory only | +0.9 pts [+0.3, +1.5] | 0.027 | 0.137 |
| hybrid, LLM reads 2 per round − LLM only, distrusted senders ignored | +7.8 pts [+6.1, +9.5] | 0.002 | 0.018 |
| hybrid − hybrid, LLM reads 2 per round | +0.4 pts [+0.1, +0.7] | 0.086 | 0.172 |
| after the change: hybrid − LLM only, trust-weighted vote | +8.9 pts [+7.5, +10.0] | 0.002 | 0.018 |
| deaths per life: hybrid − memory only | -0.1 [-0.3, +0.1] | 0.273 | 0.273 |
| deaths per life: hybrid, LLM reads 2 per round − memory only | +0.7 [+0.1, +1.4] | 0.049 | 0.148 |
| deaths per life: hybrid − LLM only, distrusted senders ignored | -5.2 [-7.0, -3.6] | 0.002 | 0.018 |
| 16 slots: hybrid − memory only | +0.7 pts [+0.2, +1.2] | 0.037 | 0.148 |
| one NPC: hybrid − memory only | +1.0 pts [+0.3, +1.9] | 0.021 | 0.129 |

```bash
python -m research level 12 --provider groq --model openai/gpt-oss-120b
```
