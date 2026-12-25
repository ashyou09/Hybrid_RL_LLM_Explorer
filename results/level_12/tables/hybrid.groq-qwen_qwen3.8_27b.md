# Level 12 — the full hybrid

LLM: `groq:qwen/qwen3.8-27b`.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Village: 5 NPCs, 2 of them liars, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.9% [68.2%, 75.3%] | 72.2% [68.4%, 75.9%] | 71.6% [67.9%, 75.0%] | 15.1% [13.7%, 16.4%] | 15.6 [15.1, 16.2] | 0 |
| Memory only (nearest trusted experience) | 70.6% [67.0%, 74.1%] | 69.5% [65.5%, 73.6%] | 71.7% [68.5%, 74.7%] | 13.8% [12.4%, 15.2%] | 16.3 [15.8, 16.9] | 0 |
| LLM only (newest rule, else common sense) | 60.2% [56.1%, 64.4%] | 59.7% [55.5%, 63.8%] | 60.7% [56.4%, 65.1%] | 23.5% [20.6%, 26.9%] | 19.9 [18.7, 21.2] | 175 |
| LLM only, distrusted senders ignored | 72.3% [69.0%, 75.3%] | 70.1% [66.3%, 73.5%] | 74.6% [71.5%, 77.5%] | 13.0% [11.8%, 14.2%] | 14.4 [13.8, 15.1] | 230 |
| LLM only, trust-weighted vote of all fitting rules | 70.7% [67.7%, 73.7%] | 73.8% [70.1%, 77.1%] | 67.6% [64.7%, 70.6%] | 15.4% [14.2%, 16.7%] | 21.0 [18.8, 23.3] | 241 |
| Simple hybrid (trusted rule if one fits, else nearest) | 72.0% [68.8%, 75.2%] | 70.4% [66.9%, 74.0%] | 73.6% [70.7%, 76.6%] | 13.3% [11.8%, 14.6%] | 15.5 [15.1, 15.9] | 239 |
| Attention hybrid (LLM reads the 2 most attended per round) | 73.7% [70.2%, 76.8%] | 74.3% [70.4%, 77.7%] | 73.0% [69.8%, 76.1%] | 13.7% [12.5%, 14.6%] | 20.4 [18.9, 21.8] | 20 |
| Attention hybrid, LLM reads 2 random memories | 71.6% [67.8%, 74.9%] | 72.4% [68.3%, 76.1%] | 70.7% [67.4%, 73.9%] | 16.4% [14.6%, 18.0%] | 18.6 [17.7, 19.5] | 20 |
| Attention hybrid, LLM reads everything | 75.6% [71.8%, 78.8%] | 75.6% [71.7%, 78.9%] | 75.5% [71.9%, 78.8%] | 11.3% [10.3%, 12.5%] | 15.2 [14.8, 15.7] | 252 |
| Attention hybrid without trust in rules | 73.1% [69.6%, 76.4%] | 74.3% [70.4%, 77.7%] | 72.0% [68.7%, 75.2%] | 14.3% [13.0%, 15.3%] | 22.5 [20.8, 24.1] | 20 |
| Perfect knowledge | 87.8% [84.2%, 90.8%] | 88.0% [84.5%, 91.1%] | 87.6% [84.1%, 90.7%] | 0.0% [0.0%, 0.0%] | 9.3 [8.9, 9.6] | 0 |

### The same village, 16 memory slots per NPC

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.6% [68.0%, 74.7%] | 71.3% [67.4%, 74.8%] | 71.9% [68.4%, 74.9%] | 15.8% [14.2%, 17.5%] | 15.5 [15.0, 16.1] | 0 |
| Attention hybrid (LLM reads the 2 most attended per round) | 72.9% [69.2%, 76.2%] | 73.5% [69.8%, 76.9%] | 72.3% [68.7%, 75.5%] | 13.9% [12.2%, 15.4%] | 20.5 [19.1, 21.7] | 15 |
| Attention hybrid, LLM reads everything | 75.1% [71.2%, 78.5%] | 74.7% [70.5%, 78.3%] | 75.6% [71.9%, 78.7%] | 12.0% [10.7%, 13.3%] | 15.3 [14.7, 15.8] | 255 |

### One NPC alone, honest memory, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 72.2% [68.7%, 75.4%] | 71.1% [67.0%, 74.7%] | 73.3% [70.3%, 76.5%] | 13.9% [12.5%, 15.3%] | 17.1 [16.5, 17.7] | 0 |
| Memory only (nearest trusted experience) | 73.6% [69.8%, 77.1%] | 72.4% [68.3%, 76.3%] | 74.8% [71.3%, 78.1%] | 9.8% [8.1%, 11.6%] | 16.5 [16.0, 17.0] | 0 |
| LLM only (newest rule, else common sense) | 76.4% [73.4%, 79.1%] | 75.0% [71.9%, 78.2%] | 77.7% [74.7%, 80.6%] | 9.0% [8.0%, 10.1%] | 14.1 [13.4, 14.7] | 201 |
| LLM only, trust-weighted vote of all fitting rules | 74.0% [71.3%, 76.8%] | 76.2% [73.2%, 79.5%] | 71.8% [68.5%, 74.8%] | 11.2% [9.1%, 13.4%] | 24.6 [21.5, 27.6] | 192 |
| Simple hybrid (trusted rule if one fits, else nearest) | 76.6% [73.3%, 79.5%] | 75.7% [72.2%, 78.7%] | 77.4% [74.1%, 80.5%] | 7.8% [6.6%, 9.1%] | 15.2 [14.7, 15.7] | 199 |
| Attention hybrid (LLM reads the 2 most attended per round) | 73.3% [69.8%, 76.6%] | 72.2% [68.1%, 76.1%] | 74.4% [71.5%, 77.1%] | 13.9% [11.9%, 15.6%] | 21.8 [19.6, 23.8] | 19 |
| Attention hybrid, LLM reads everything | 76.0% [72.6%, 79.0%] | 74.8% [71.2%, 78.1%] | 77.2% [74.0%, 80.0%] | 10.5% [9.2%, 11.9%] | 16.8 [16.3, 17.3] | 212 |
| Perfect knowledge | 88.1% [84.8%, 91.2%] | 87.6% [84.4%, 90.6%] | 88.6% [85.2%, 91.8%] | 0.0% [0.0%, 0.0%] | 10.6 [10.0, 11.3] | 0 |

### How well does the LLM read?

Rules written from the 18 training tiles of a category, against the hidden categories of all 86 tiles: 6.5% wrong, 41.4% missed, 0.8% false. Learned weight of the LLM: 3.0 [2.6, 3.4].

### Registered hypotheses

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · hybrid − memory only | +3.6 pts [+2.6, +4.6] | 0.002 | 0.014 |
| H2a · hybrid − LLM only, distrusted senders ignored | +3.2 pts [+2.5, +4.0] | 0.002 | 0.014 |
| H2b · hybrid − LLM only, trust-weighted vote | +4.8 pts [+3.8, +5.7] | 0.002 | 0.014 |
| H3 · hybrid − simple hybrid | +3.6 pts [+2.2, +4.9] | 0.004 | 0.016 |
| H6 · LLM reads 2 memories per round: most attended − random | +2.1 pts [+1.3, +2.8] | 0.004 | 0.016 |
| H7 · after the change: with trust in rules − without | +1.1 pts [+0.4, +1.8] | 0.012 | 0.023 |
| H8 · one NPC, honest memory: LLM only − hybrid | +0.3 pts [-1.0, +1.8] | 0.660 | 0.660 |

### Exploratory comparisons

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| hybrid, LLM reads 2 per round − memory only | +1.7 pts [+1.2, +2.4] | 0.002 | 0.018 |
| hybrid, LLM reads 2 per round − LLM only, distrusted senders ignored | +1.3 pts [+0.7, +2.0] | 0.004 | 0.018 |
| hybrid − hybrid, LLM reads 2 per round | +1.9 pts [+1.3, +2.5] | 0.002 | 0.018 |
| after the change: hybrid − LLM only, trust-weighted vote | +7.9 pts [+5.9, +9.8] | 0.002 | 0.018 |
| deaths per life: hybrid − memory only | -0.4 [-0.7, -0.2] | 0.008 | 0.018 |
| deaths per life: hybrid, LLM reads 2 per round − memory only | +4.8 [+3.7, +5.7] | 0.002 | 0.018 |
| deaths per life: hybrid − LLM only, distrusted senders ignored | +0.8 [+0.2, +1.4] | 0.029 | 0.029 |
| 16 slots: hybrid − memory only | +3.5 pts [+2.8, +4.4] | 0.002 | 0.018 |
| one NPC: hybrid − memory only | +3.8 pts [+2.9, +4.8] | 0.002 | 0.018 |

```bash
python -m research level 12 --provider groq --model qwen/qwen3.8-27b
```
