# Level 12 — the full hybrid

LLM: `local:llama3.1-8b`.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Village: 5 NPCs, 2 of them liars, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.9% [68.2%, 75.3%] | 72.2% [68.4%, 75.9%] | 71.6% [67.9%, 75.0%] | 15.1% [13.7%, 16.4%] | 15.6 [15.1, 16.2] | 0 |
| Memory only (nearest trusted experience) | 70.6% [67.0%, 74.1%] | 69.5% [65.5%, 73.6%] | 71.7% [68.5%, 74.7%] | 13.8% [12.4%, 15.2%] | 16.3 [15.8, 16.9] | 0 |
| LLM only (newest rule, else common sense) | 52.2% [48.2%, 56.0%] | 52.0% [47.8%, 56.1%] | 52.3% [48.3%, 56.2%] | 35.6% [32.7%, 38.8%] | 42.9 [40.1, 45.9] | 198 |
| LLM only, distrusted senders ignored | 57.3% [53.3%, 61.1%] | 56.8% [52.9%, 60.8%] | 57.7% [53.2%, 61.8%] | 33.1% [30.5%, 36.0%] | 45.1 [42.2, 48.0] | 237 |
| LLM only, trust-weighted vote of all fitting rules | 60.4% [56.8%, 63.7%] | 60.6% [57.2%, 63.8%] | 60.2% [56.1%, 63.8%] | 30.4% [28.1%, 32.7%] | 47.4 [45.2, 50.0] | 246 |
| Simple hybrid (trusted rule if one fits, else nearest) | 58.0% [54.2%, 61.5%] | 57.7% [53.7%, 61.7%] | 58.4% [54.6%, 61.7%] | 30.3% [28.1%, 32.7%] | 38.4 [35.9, 41.4] | 233 |
| Attention hybrid (LLM reads the 2 most attended per round) | 72.2% [68.4%, 75.6%] | 72.9% [68.8%, 76.7%] | 71.6% [68.0%, 74.8%] | 14.3% [12.8%, 15.8%] | 16.9 [16.1, 17.6] | 20 |
| Attention hybrid, LLM reads 2 random memories | 71.4% [67.9%, 74.8%] | 71.7% [67.8%, 75.5%] | 71.1% [68.1%, 74.2%] | 15.7% [14.0%, 17.4%] | 16.5 [15.8, 17.2] | 20 |
| Attention hybrid, LLM reads everything | 72.6% [68.9%, 76.1%] | 72.7% [68.7%, 76.6%] | 72.5% [69.0%, 75.8%] | 14.0% [12.6%, 15.2%] | 15.8 [15.1, 16.5] | 252 |
| Attention hybrid without trust in rules | 71.5% [67.9%, 75.0%] | 72.9% [68.9%, 76.7%] | 70.1% [66.8%, 73.4%] | 15.0% [13.7%, 16.4%] | 19.7 [18.4, 21.2] | 20 |
| Perfect knowledge | 87.8% [84.2%, 90.8%] | 88.0% [84.5%, 91.1%] | 87.6% [84.1%, 90.7%] | 0.0% [0.0%, 0.0%] | 9.3 [8.9, 9.6] | 0 |

### The same village, 16 memory slots per NPC

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.6% [68.0%, 74.7%] | 71.3% [67.4%, 74.8%] | 71.9% [68.4%, 74.9%] | 15.8% [14.2%, 17.5%] | 15.5 [15.0, 16.1] | 0 |
| Attention hybrid (LLM reads the 2 most attended per round) | 71.7% [68.2%, 74.8%] | 72.0% [68.3%, 75.6%] | 71.3% [68.2%, 74.1%] | 15.1% [13.7%, 16.6%] | 17.0 [16.2, 17.8] | 18 |
| Attention hybrid, LLM reads everything | 72.7% [68.7%, 76.1%] | 72.3% [68.0%, 76.3%] | 73.0% [69.2%, 76.4%] | 14.4% [12.7%, 16.1%] | 16.0 [15.5, 16.6] | 253 |

### One NPC alone, honest memory, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 72.2% [68.7%, 75.4%] | 71.1% [67.0%, 74.7%] | 73.3% [70.3%, 76.5%] | 13.9% [12.5%, 15.3%] | 17.1 [16.5, 17.7] | 0 |
| Memory only (nearest trusted experience) | 73.6% [69.8%, 77.1%] | 72.4% [68.3%, 76.3%] | 74.8% [71.3%, 78.1%] | 9.8% [8.1%, 11.6%] | 16.5 [16.0, 17.0] | 0 |
| LLM only (newest rule, else common sense) | 59.5% [56.4%, 62.5%] | 59.5% [56.9%, 62.1%] | 59.5% [55.8%, 63.2%] | 30.6% [29.0%, 32.3%] | 53.4 [50.7, 56.3] | 193 |
| LLM only, trust-weighted vote of all fitting rules | 62.4% [59.4%, 65.1%] | 61.8% [58.9%, 64.7%] | 62.9% [59.0%, 66.5%] | 27.7% [25.7%, 29.6%] | 52.0 [47.7, 56.0] | 203 |
| Simple hybrid (trusted rule if one fits, else nearest) | 61.0% [58.0%, 63.8%] | 61.3% [58.8%, 63.5%] | 60.8% [56.9%, 64.3%] | 25.4% [23.6%, 27.1%] | 44.0 [41.5, 46.9] | 190 |
| Attention hybrid (LLM reads the 2 most attended per round) | 71.8% [68.2%, 75.3%] | 70.4% [66.7%, 74.0%] | 73.1% [69.6%, 76.6%] | 14.8% [13.0%, 16.3%] | 18.8 [17.5, 20.1] | 19 |
| Attention hybrid, LLM reads everything | 73.0% [69.3%, 76.5%] | 71.2% [67.2%, 75.0%] | 74.9% [71.4%, 78.2%] | 13.1% [11.4%, 14.8%] | 17.1 [16.4, 17.8] | 209 |
| Perfect knowledge | 88.1% [84.8%, 91.2%] | 87.6% [84.4%, 90.6%] | 88.6% [85.2%, 91.8%] | 0.0% [0.0%, 0.0%] | 10.6 [10.0, 11.3] | 0 |

### How well does the LLM read?

Rules written from the 18 training tiles of a category, against the hidden categories of all 86 tiles: 19.0% wrong, 26.9% missed, 17.8% false. Learned weight of the LLM: 2.1 [1.8, 2.4].

### Registered hypotheses

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · hybrid − memory only | +0.7 pts [+0.3, +1.1] | 0.018 | 0.035 |
| H2a · hybrid − LLM only, distrusted senders ignored | +15.3 pts [+14.0, +16.7] | 0.002 | 0.014 |
| H2b · hybrid − LLM only, trust-weighted vote | +12.2 pts [+10.9, +13.6] | 0.002 | 0.014 |
| H3 · hybrid − simple hybrid | +14.6 pts [+13.1, +16.1] | 0.002 | 0.014 |
| H6 · LLM reads 2 memories per round: most attended − random | +0.8 pts [+0.2, +1.5] | 0.043 | 0.043 |
| H7 · after the change: with trust in rules − without | +1.4 pts [+0.7, +2.1] | 0.012 | 0.035 |
| H8 · one NPC, honest memory: LLM only − hybrid | -13.5 pts [-15.2, -11.8] | 0.002 | 0.014 |

### Exploratory comparisons

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| hybrid, LLM reads 2 per round − memory only | +0.3 pts [+0.1, +0.6] | 0.057 | 0.203 |
| hybrid, LLM reads 2 per round − LLM only, distrusted senders ignored | +15.0 pts [+13.6, +16.6] | 0.002 | 0.018 |
| hybrid − hybrid, LLM reads 2 per round | +0.4 pts [+0.0, +0.7] | 0.076 | 0.203 |
| after the change: hybrid − LLM only, trust-weighted vote | +12.3 pts [+11.0, +13.7] | 0.002 | 0.018 |
| deaths per life: hybrid − memory only | +0.1 [-0.1, +0.3] | 0.305 | 0.305 |
| deaths per life: hybrid, LLM reads 2 per round − memory only | +1.2 [+0.8, +1.7] | 0.002 | 0.018 |
| deaths per life: hybrid − LLM only, distrusted senders ignored | -29.3 [-31.8, -26.8] | 0.002 | 0.018 |
| 16 slots: hybrid − memory only | +1.1 pts [+0.7, +1.4] | 0.004 | 0.020 |
| one NPC: hybrid − memory only | +0.9 pts [+0.1, +1.4] | 0.051 | 0.203 |

```bash
python -m research level 12 --provider local --model llama3.1-8b
```
