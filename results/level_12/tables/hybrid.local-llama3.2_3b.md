# Level 12 — the full hybrid

LLM: `local:llama3.2-3b`.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Village: 5 NPCs, 2 of them liars, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.9% [68.2%, 75.3%] | 72.2% [68.4%, 75.9%] | 71.6% [67.9%, 75.0%] | 15.1% [13.7%, 16.4%] | 15.6 [15.1, 16.2] | 0 |
| Memory only (nearest trusted experience) | 70.6% [67.0%, 74.1%] | 69.5% [65.5%, 73.6%] | 71.7% [68.5%, 74.7%] | 13.8% [12.4%, 15.2%] | 16.3 [15.8, 16.9] | 0 |
| LLM only (newest rule, else common sense) | 51.3% [47.8%, 54.7%] | 50.9% [47.1%, 54.6%] | 51.6% [48.3%, 55.0%] | 33.3% [31.2%, 35.6%] | 36.8 [34.9, 38.7] | 188 |
| LLM only, distrusted senders ignored | 55.2% [51.8%, 58.7%] | 55.0% [52.3%, 57.8%] | 55.4% [51.4%, 59.5%] | 30.9% [28.9%, 33.1%] | 40.4 [36.7, 44.1] | 242 |
| LLM only, trust-weighted vote of all fitting rules | 56.4% [52.7%, 59.8%] | 57.6% [53.8%, 60.9%] | 55.1% [51.0%, 59.4%] | 31.2% [27.6%, 34.8%] | 45.1 [40.7, 50.6] | 258 |
| Simple hybrid (trusted rule if one fits, else nearest) | 55.3% [51.5%, 59.3%] | 55.7% [52.1%, 59.4%] | 54.9% [50.8%, 59.1%] | 31.3% [28.3%, 34.4%] | 38.7 [35.5, 42.0] | 237 |
| Attention hybrid (LLM reads the 2 most attended per round) | 72.1% [68.5%, 75.6%] | 72.7% [68.8%, 76.5%] | 71.5% [68.0%, 74.8%] | 14.5% [13.2%, 15.6%] | 16.7 [15.9, 17.5] | 20 |
| Attention hybrid, LLM reads 2 random memories | 71.6% [68.0%, 74.9%] | 71.8% [67.9%, 75.5%] | 71.5% [68.2%, 74.5%] | 15.5% [14.0%, 17.0%] | 16.4 [15.6, 17.1] | 20 |
| Attention hybrid, LLM reads everything | 72.2% [68.4%, 75.7%] | 72.7% [68.8%, 76.5%] | 71.8% [68.0%, 75.1%] | 14.4% [12.9%, 15.7%] | 15.8 [15.2, 16.4] | 252 |
| Attention hybrid without trust in rules | 71.8% [68.2%, 75.3%] | 72.8% [68.9%, 76.6%] | 70.8% [67.4%, 74.2%] | 14.7% [13.4%, 15.8%] | 17.9 [16.6, 19.1] | 20 |
| Perfect knowledge | 87.8% [84.2%, 90.8%] | 88.0% [84.5%, 91.1%] | 87.6% [84.1%, 90.7%] | 0.0% [0.0%, 0.0%] | 9.3 [8.9, 9.6] | 0 |

### The same village, 16 memory slots per NPC

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.6% [68.0%, 74.7%] | 71.3% [67.4%, 74.8%] | 71.9% [68.4%, 74.9%] | 15.8% [14.2%, 17.5%] | 15.5 [15.0, 16.1] | 0 |
| Attention hybrid (LLM reads the 2 most attended per round) | 71.3% [67.6%, 74.7%] | 71.6% [67.7%, 75.2%] | 71.0% [67.4%, 74.2%] | 15.5% [13.9%, 16.9%] | 16.8 [16.1, 17.5] | 18 |
| Attention hybrid, LLM reads everything | 71.9% [68.1%, 75.1%] | 71.8% [68.0%, 75.5%] | 71.9% [68.0%, 75.0%] | 14.9% [13.5%, 16.3%] | 15.7 [15.2, 16.3] | 256 |

### One NPC alone, honest memory, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 72.2% [68.7%, 75.4%] | 71.1% [67.0%, 74.7%] | 73.3% [70.3%, 76.5%] | 13.9% [12.5%, 15.3%] | 17.1 [16.5, 17.7] | 0 |
| Memory only (nearest trusted experience) | 73.6% [69.8%, 77.1%] | 72.4% [68.3%, 76.3%] | 74.8% [71.3%, 78.1%] | 9.8% [8.1%, 11.6%] | 16.5 [16.0, 17.0] | 0 |
| LLM only (newest rule, else common sense) | 56.6% [53.3%, 59.7%] | 55.7% [52.7%, 58.5%] | 57.6% [53.5%, 61.5%] | 32.3% [29.8%, 35.3%] | 43.9 [39.3, 48.4] | 206 |
| LLM only, trust-weighted vote of all fitting rules | 58.2% [55.1%, 61.7%] | 58.5% [55.3%, 61.7%] | 58.0% [54.3%, 61.9%] | 29.1% [25.6%, 32.7%] | 47.8 [42.8, 53.8] | 217 |
| Simple hybrid (trusted rule if one fits, else nearest) | 56.7% [53.2%, 59.9%] | 56.2% [52.7%, 59.5%] | 57.2% [53.4%, 60.8%] | 30.5% [27.9%, 33.4%] | 40.3 [34.9, 45.6] | 193 |
| Attention hybrid (LLM reads the 2 most attended per round) | 72.0% [68.6%, 75.3%] | 70.7% [66.6%, 74.5%] | 73.3% [70.4%, 76.3%] | 14.4% [12.8%, 16.0%] | 18.4 [17.3, 19.6] | 19 |
| Attention hybrid, LLM reads everything | 72.5% [69.0%, 75.7%] | 70.8% [66.7%, 74.5%] | 74.1% [71.0%, 77.1%] | 13.8% [12.3%, 15.2%] | 17.5 [16.8, 18.1] | 212 |
| Perfect knowledge | 88.1% [84.8%, 91.2%] | 87.6% [84.4%, 90.6%] | 88.6% [85.2%, 91.8%] | 0.0% [0.0%, 0.0%] | 10.6 [10.0, 11.3] | 0 |

### How well does the LLM read?

Rules written from the 18 training tiles of a category, against the hidden categories of all 86 tiles: 25.0% wrong, 31.2% missed, 24.0% false. Learned weight of the LLM: 1.1 [0.6, 1.7].

### Registered hypotheses

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · hybrid − memory only | +0.3 pts [+0.0, +0.6] | 0.092 | 0.184 |
| H2a · hybrid − LLM only, distrusted senders ignored | +17.0 pts [+15.8, +18.2] | 0.002 | 0.014 |
| H2b · hybrid − LLM only, trust-weighted vote | +15.9 pts [+14.3, +17.3] | 0.002 | 0.014 |
| H3 · hybrid − simple hybrid | +16.9 pts [+15.5, +18.3] | 0.002 | 0.014 |
| H6 · LLM reads 2 memories per round: most attended − random | +0.5 pts [-0.2, +1.1] | 0.207 | 0.207 |
| H7 · after the change: with trust in rules − without | +0.7 pts [+0.3, +1.1] | 0.023 | 0.070 |
| H8 · one NPC, honest memory: LLM only − hybrid | -15.8 pts [-17.6, -14.0] | 0.002 | 0.014 |

### Exploratory comparisons

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| hybrid, LLM reads 2 per round − memory only | +0.2 pts [-0.0, +0.4] | 0.129 | 0.645 |
| hybrid, LLM reads 2 per round − LLM only, distrusted senders ignored | +16.9 pts [+15.9, +18.0] | 0.002 | 0.018 |
| hybrid − hybrid, LLM reads 2 per round | +0.1 pts [-0.2, +0.5] | 0.547 | 0.875 |
| after the change: hybrid − LLM only, trust-weighted vote | +16.7 pts [+14.9, +18.5] | 0.002 | 0.018 |
| deaths per life: hybrid − memory only | +0.2 [-0.2, +0.5] | 0.410 | 0.875 |
| deaths per life: hybrid, LLM reads 2 per round − memory only | +1.1 [+0.4, +1.7] | 0.018 | 0.105 |
| deaths per life: hybrid − LLM only, distrusted senders ignored | -24.6 [-27.9, -21.2] | 0.002 | 0.018 |
| 16 slots: hybrid − memory only | +0.3 pts [-0.1, +0.7] | 0.230 | 0.875 |
| one NPC: hybrid − memory only | +0.3 pts [-0.0, +0.7] | 0.219 | 0.875 |

```bash
python -m research level 12 --provider local --model llama3.2-3b
```
