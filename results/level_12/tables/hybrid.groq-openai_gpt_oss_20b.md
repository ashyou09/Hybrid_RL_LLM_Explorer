# Level 12 — the full hybrid

LLM: `groq:openai/gpt-oss-20b`.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Village: 5 NPCs, 2 of them liars, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.9% [68.2%, 75.3%] | 72.2% [68.4%, 75.9%] | 71.6% [67.9%, 75.0%] | 15.1% [13.7%, 16.4%] | 15.6 [15.1, 16.2] | 0 |
| Memory only (nearest trusted experience) | 70.6% [67.0%, 74.1%] | 69.5% [65.5%, 73.6%] | 71.7% [68.5%, 74.7%] | 13.8% [12.4%, 15.2%] | 16.3 [15.8, 16.9] | 0 |
| LLM only (newest rule, else common sense) | 53.5% [49.4%, 57.7%] | 53.7% [49.3%, 58.3%] | 53.3% [49.3%, 57.0%] | 32.3% [29.2%, 35.2%] | 30.5 [28.2, 32.7] | 176 |
| LLM only, distrusted senders ignored | 59.7% [55.7%, 63.4%] | 60.5% [56.2%, 64.8%] | 58.9% [55.1%, 62.1%] | 31.9% [29.4%, 34.7%] | 32.1 [29.1, 34.9] | 231 |
| LLM only, trust-weighted vote of all fitting rules | 60.3% [55.7%, 64.5%] | 62.8% [57.9%, 67.7%] | 57.8% [53.3%, 61.8%] | 31.9% [28.4%, 36.2%] | 37.5 [32.9, 42.1] | 241 |
| Simple hybrid (trusted rule if one fits, else nearest) | 62.8% [59.0%, 66.3%] | 63.6% [60.0%, 67.0%] | 62.1% [57.7%, 65.7%] | 27.4% [25.3%, 30.2%] | 31.8 [28.6, 34.8] | 237 |
| Attention hybrid (LLM reads the 2 most attended per round) | 72.1% [68.4%, 75.6%] | 72.4% [68.3%, 76.4%] | 71.9% [68.4%, 75.0%] | 14.8% [13.4%, 16.4%] | 15.9 [15.3, 16.5] | 20 |
| Attention hybrid, LLM reads 2 random memories | 71.8% [68.1%, 75.2%] | 71.9% [67.8%, 75.8%] | 71.6% [68.4%, 74.7%] | 15.4% [13.8%, 17.0%] | 15.9 [15.4, 16.3] | 20 |
| Attention hybrid, LLM reads everything | 72.4% [68.7%, 75.9%] | 72.5% [68.5%, 76.4%] | 72.3% [68.9%, 75.6%] | 14.7% [13.1%, 16.3%] | 15.5 [15.0, 16.1] | 252 |
| Attention hybrid without trust in rules | 72.0% [68.2%, 75.6%] | 72.4% [68.3%, 76.4%] | 71.6% [68.0%, 74.9%] | 15.0% [13.5%, 16.6%] | 16.1 [15.5, 16.8] | 20 |
| Perfect knowledge | 87.8% [84.2%, 90.8%] | 88.0% [84.5%, 91.1%] | 87.6% [84.1%, 90.7%] | 0.0% [0.0%, 0.0%] | 9.3 [8.9, 9.6] | 0 |

### The same village, 16 memory slots per NPC

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.6% [68.0%, 74.7%] | 71.3% [67.4%, 74.8%] | 71.9% [68.4%, 74.9%] | 15.8% [14.2%, 17.5%] | 15.5 [15.0, 16.1] | 0 |
| Attention hybrid (LLM reads the 2 most attended per round) | 71.7% [67.8%, 75.3%] | 71.6% [67.6%, 75.5%] | 71.8% [68.0%, 75.2%] | 15.7% [14.0%, 17.5%] | 16.2 [15.4, 16.9] | 19 |
| Attention hybrid, LLM reads everything | 71.7% [67.9%, 75.1%] | 71.6% [67.6%, 75.5%] | 71.8% [68.2%, 75.1%] | 15.8% [14.1%, 17.6%] | 15.6 [15.0, 16.2] | 254 |

### One NPC alone, honest memory, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 72.2% [68.7%, 75.4%] | 71.1% [67.0%, 74.7%] | 73.3% [70.3%, 76.5%] | 13.9% [12.5%, 15.3%] | 17.1 [16.5, 17.7] | 0 |
| Memory only (nearest trusted experience) | 73.6% [69.8%, 77.1%] | 72.4% [68.3%, 76.3%] | 74.8% [71.3%, 78.1%] | 9.8% [8.1%, 11.6%] | 16.5 [16.0, 17.0] | 0 |
| LLM only (newest rule, else common sense) | 63.9% [60.5%, 67.3%] | 65.0% [61.6%, 68.7%] | 62.8% [59.0%, 66.4%] | 28.7% [26.3%, 31.2%] | 38.0 [33.0, 42.5] | 204 |
| LLM only, trust-weighted vote of all fitting rules | 62.6% [58.7%, 66.1%] | 64.9% [60.9%, 68.9%] | 60.3% [56.1%, 63.8%] | 30.3% [27.4%, 33.9%] | 49.6 [45.2, 54.3] | 215 |
| Simple hybrid (trusted rule if one fits, else nearest) | 66.8% [62.9%, 70.3%] | 68.1% [64.3%, 71.6%] | 65.5% [61.2%, 69.3%] | 22.2% [19.8%, 25.1%] | 39.4 [34.2, 44.7] | 194 |
| Attention hybrid (LLM reads the 2 most attended per round) | 72.2% [68.4%, 75.5%] | 71.0% [66.9%, 74.8%] | 73.3% [70.0%, 76.5%] | 14.0% [12.5%, 15.6%] | 17.7 [16.9, 18.5] | 19 |
| Attention hybrid, LLM reads everything | 72.5% [68.7%, 75.9%] | 71.2% [66.9%, 75.2%] | 73.7% [70.4%, 76.9%] | 13.7% [12.0%, 15.5%] | 17.3 [16.7, 17.8] | 211 |
| Perfect knowledge | 88.1% [84.8%, 91.2%] | 87.6% [84.4%, 90.6%] | 88.6% [85.2%, 91.8%] | 0.0% [0.0%, 0.0%] | 10.6 [10.0, 11.3] | 0 |

### How well does the LLM read?

Rules written from the 18 training tiles of a category, against the hidden categories of all 86 tiles: 12.7% wrong, 58.1% missed, 5.3% false. Learned weight of the LLM: 0.6 [0.3, 1.0].

### Registered hypotheses

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · hybrid − memory only | +0.5 pts [-0.1, +1.0] | 0.096 | 0.287 |
| H2a · hybrid − LLM only, distrusted senders ignored | +12.7 pts [+11.4, +14.1] | 0.002 | 0.014 |
| H2b · hybrid − LLM only, trust-weighted vote | +12.1 pts [+9.9, +14.5] | 0.002 | 0.014 |
| H3 · hybrid − simple hybrid | +9.6 pts [+7.8, +11.2] | 0.002 | 0.014 |
| H6 · LLM reads 2 memories per round: most attended − random | +0.4 pts [+0.0, +0.7] | 0.102 | 0.287 |
| H7 · after the change: with trust in rules − without | +0.2 pts [-0.0, +0.6] | 0.438 | 0.438 |
| H8 · one NPC, honest memory: LLM only − hybrid | -8.6 pts [-9.6, -7.6] | 0.002 | 0.014 |

### Exploratory comparisons

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| hybrid, LLM reads 2 per round − memory only | +0.2 pts [-0.3, +0.6] | 0.416 | 1.000 |
| hybrid, LLM reads 2 per round − LLM only, distrusted senders ignored | +12.4 pts [+11.0, +13.9] | 0.002 | 0.018 |
| hybrid − hybrid, LLM reads 2 per round | +0.3 pts [+0.0, +0.6] | 0.125 | 0.750 |
| after the change: hybrid − LLM only, trust-weighted vote | +14.5 pts [+12.0, +17.1] | 0.002 | 0.018 |
| deaths per life: hybrid − memory only | -0.1 [-0.3, +0.0] | 0.230 | 1.000 |
| deaths per life: hybrid, LLM reads 2 per round − memory only | +0.3 [-0.1, +0.7] | 0.266 | 1.000 |
| deaths per life: hybrid − LLM only, distrusted senders ignored | -16.6 [-19.2, -13.8] | 0.002 | 0.018 |
| 16 slots: hybrid − memory only | +0.1 pts [-0.4, +0.6] | 0.711 | 1.000 |
| one NPC: hybrid − memory only | +0.3 pts [-0.1, +0.8] | 0.342 | 1.000 |

```bash
python -m research level 12 --provider groq --model openai/gpt-oss-20b
```
