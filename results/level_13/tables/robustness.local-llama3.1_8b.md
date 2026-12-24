# Level 13 — does it hold up?

LLM: `local:llama3.1-8b`.

20 independent training runs; intervals are 95% bootstrap CIs over runs.

Training runs 10–29, never used before. Only the village table uses the LLM.

### World A (the 7×7 room of all other levels): what to forget (one NPC, 16 slots)

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| Forget the oldest | 65.2% [59.9%, 69.6%] | 64.6% [59.3%, 69.2%] | 65.8% [60.5%, 70.3%] | 20.3% [18.9%, 21.9%] | 39.0 [36.5, 41.7] |
| Forget at random | 65.6% [60.4%, 69.9%] | 65.0% [59.8%, 69.3%] | 66.2% [60.8%, 70.6%] | 20.1% [18.6%, 21.7%] | 39.7 [37.0, 42.9] |
| Forget the least recently used (LRU) | 64.4% [59.3%, 68.6%] | 63.7% [58.5%, 68.2%] | 65.1% [60.0%, 69.4%] | 21.6% [20.2%, 23.1%] | 41.4 [38.8, 44.2] |
| Hand-made rule: forget safe events first | 65.3% [59.7%, 70.0%] | 68.5% [63.4%, 73.0%] | 62.1% [55.9%, 67.3%] | 6.7% [5.9%, 7.5%] | 16.0 [15.4, 16.7] |
| Forget the least surprising | 70.0% [65.0%, 74.3%] | 70.0% [65.3%, 74.1%] | 70.0% [64.5%, 74.6%] | 10.5% [9.7%, 11.4%] | 17.5 [16.8, 18.2] |
| Forget the least attended | 70.6% [65.6%, 74.8%] | 70.0% [65.1%, 74.2%] | 71.2% [65.9%, 75.5%] | 11.6% [10.8%, 12.5%] | 17.8 [17.0, 18.6] |
| Forget nothing (unlimited memory) | 67.6% [62.4%, 72.0%] | 67.9% [63.1%, 72.2%] | 67.3% [61.7%, 71.9%] | 18.7% [17.2%, 20.3%] | 19.1 [18.2, 20.0] |

### World A (the 7×7 room of all other levels): how to recall (one NPC, unlimited memory)

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| Nearest experience | 70.1% [65.0%, 74.5%] | 69.7% [64.8%, 74.0%] | 70.5% [64.9%, 75.2%] | 11.5% [10.3%, 12.8%] | 17.3 [16.5, 18.1] |
| Majority of the 5 nearest experiences | 63.4% [58.4%, 67.8%] | 61.9% [57.0%, 66.2%] | 64.9% [59.8%, 69.4%] | 16.2% [15.0%, 17.4%] | 37.3 [34.3, 40.8] |
| Learned attention | 69.4% [64.4%, 73.6%] | 68.9% [64.0%, 73.1%] | 69.8% [64.6%, 74.2%] | 14.7% [13.9%, 15.7%] | 17.8 [17.1, 18.5] |

### World A (the 7×7 room of all other levels): the hybrid (5 NPCs, 2 of them liars)

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| Memory only (attention + trust) | 69.0% [64.0%, 73.2%] | 68.6% [63.9%, 72.6%] | 69.4% [64.4%, 73.9%] | 16.1% [15.1%, 17.1%] | 15.6 [14.9, 16.4] |
| Memory only (nearest trusted experience) | 67.7% [62.5%, 72.1%] | 66.9% [61.9%, 71.0%] | 68.5% [63.1%, 73.1%] | 15.8% [14.8%, 16.8%] | 16.6 [15.9, 17.5] |
| LLM only (newest trusted rule, else common sense) | 55.6% [50.4%, 59.8%] | 55.3% [50.2%, 59.6%] | 55.9% [50.7%, 60.2%] | 33.3% [31.2%, 35.7%] | 46.2 [43.2, 49.4] |
| LLM only, a rule is dropped after two failures | 56.6% [51.3%, 61.0%] | 55.5% [50.4%, 59.8%] | 57.7% [52.3%, 62.3%] | 31.6% [29.5%, 34.1%] | 35.6 [33.3, 38.3] |
| Rules first, else nearest experience | 56.8% [51.5%, 61.4%] | 56.7% [51.4%, 61.2%] | 56.9% [51.3%, 61.6%] | 30.3% [28.1%, 32.8%] | 39.1 [36.4, 42.1] |
| Attention hybrid, LLM reads the 2 most attended per round | 69.8% [64.8%, 74.0%] | 69.6% [64.7%, 73.7%] | 70.0% [64.9%, 74.3%] | 15.1% [14.2%, 16.2%] | 16.7 [16.0, 17.5] |
| Attention hybrid, LLM reads everything | 70.7% [65.7%, 74.9%] | 70.1% [65.2%, 74.3%] | 71.3% [66.2%, 75.7%] | 14.1% [13.1%, 15.2%] | 16.0 [15.2, 16.8] |
| Perfect knowledge | 85.8% [80.9%, 89.9%] | 85.7% [80.8%, 89.9%] | 85.9% [81.0%, 90.0%] | 0.0% [0.0%, 0.0%] | 9.3 [8.6, 10.1] |

### World B (a larger 8×8 room with 4 dangers and 4 harmless tiles): what to forget (one NPC, 16 slots)

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| Forget the oldest | 50.2% [42.0%, 57.5%] | 49.9% [41.5%, 57.6%] | 50.4% [42.6%, 57.4%] | 23.5% [21.2%, 25.5%] | 45.2 [41.0, 49.0] |
| Forget at random | 49.9% [41.8%, 57.2%] | 49.7% [41.4%, 57.2%] | 50.1% [42.2%, 57.3%] | 23.7% [21.5%, 25.8%] | 46.4 [41.6, 50.7] |
| Forget the least recently used (LRU) | 49.3% [41.2%, 56.6%] | 48.9% [40.6%, 56.0%] | 49.8% [41.7%, 57.2%] | 24.9% [22.6%, 27.1%] | 48.9 [44.3, 52.9] |
| Hand-made rule: forget safe events first | 48.8% [39.8%, 56.9%] | 52.2% [43.2%, 60.2%] | 45.4% [36.1%, 53.7%] | 6.0% [5.2%, 6.7%] | 17.7 [16.6, 18.7] |
| Forget the least surprising | 54.7% [46.2%, 62.3%] | 54.7% [46.1%, 62.4%] | 54.7% [46.3%, 62.2%] | 12.2% [10.9%, 13.4%] | 19.4 [18.2, 20.4] |
| Forget the least attended | 55.4% [46.9%, 63.0%] | 54.8% [46.2%, 62.6%] | 56.1% [47.8%, 63.5%] | 13.4% [11.9%, 14.9%] | 19.6 [18.3, 20.7] |
| Forget nothing (unlimited memory) | 52.1% [43.8%, 59.7%] | 52.6% [44.2%, 60.2%] | 51.7% [43.2%, 59.3%] | 23.2% [20.4%, 26.0%] | 21.9 [20.1, 23.7] |

### World B (a larger 8×8 room with 4 dangers and 4 harmless tiles): how to recall (one NPC, unlimited memory)

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| Nearest experience | 55.2% [46.6%, 62.9%] | 54.7% [46.1%, 62.5%] | 55.8% [47.2%, 63.4%] | 13.4% [11.6%, 15.2%] | 19.3 [18.0, 20.5] |
| Majority of the 5 nearest experiences | 49.1% [40.8%, 56.2%] | 48.3% [39.8%, 55.4%] | 49.9% [41.7%, 57.1%] | 17.2% [15.2%, 19.3%] | 43.2 [38.9, 47.3] |
| Learned attention | 54.5% [46.2%, 62.0%] | 54.1% [45.6%, 61.7%] | 55.0% [46.8%, 62.4%] | 17.1% [15.3%, 18.9%] | 19.8 [18.5, 20.9] |

### World B (a larger 8×8 room with 4 dangers and 4 harmless tiles): the hybrid (5 NPCs, 2 of them liars)

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| Memory only (attention + trust) | 53.9% [45.8%, 61.3%] | 53.7% [45.7%, 60.9%] | 54.1% [45.8%, 61.6%] | 18.6% [16.4%, 20.7%] | 17.8 [16.7, 18.8] |
| Memory only (nearest trusted experience) | 52.5% [44.3%, 59.8%] | 51.7% [43.4%, 59.0%] | 53.3% [45.1%, 60.6%] | 17.8% [16.0%, 19.7%] | 18.6 [17.4, 19.7] |
| LLM only (newest trusted rule, else common sense) | 40.6% [33.7%, 46.9%] | 40.3% [33.5%, 46.8%] | 40.9% [33.9%, 47.2%] | 38.5% [35.5%, 41.3%] | 52.5 [48.3, 56.3] |
| LLM only, a rule is dropped after two failures | 41.7% [34.6%, 48.2%] | 41.3% [34.4%, 47.8%] | 42.1% [35.0%, 48.6%] | 36.1% [33.1%, 38.9%] | 40.4 [36.8, 43.5] |
| Rules first, else nearest experience | 41.8% [34.8%, 48.1%] | 42.0% [34.9%, 48.6%] | 41.6% [34.6%, 47.7%] | 34.9% [32.3%, 37.4%] | 44.7 [41.1, 47.8] |
| Attention hybrid, LLM reads the 2 most attended per round | 54.6% [46.4%, 61.8%] | 54.5% [46.4%, 61.7%] | 54.6% [46.5%, 62.0%] | 17.1% [15.3%, 18.9%] | 18.9 [17.6, 20.0] |
| Attention hybrid, LLM reads everything | 54.9% [46.7%, 62.2%] | 54.8% [46.8%, 62.1%] | 55.0% [46.5%, 62.5%] | 16.6% [15.0%, 18.0%] | 18.1 [17.0, 19.2] |
| Perfect knowledge | 70.2% [60.5%, 78.4%] | 70.2% [60.4%, 78.5%] | 70.1% [60.7%, 78.3%] | 0.0% [0.0%, 0.0%] | 11.1 [10.1, 11.9] |

### Registered predictions

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| R1 · world A, deaths per life: forget least attended − forget oldest | -21.1 [-23.3, -19.1] | <0.001 | <0.001 |
| R1 · world B, deaths per life: forget least attended − forget oldest | -25.6 [-28.7, -22.3] | <0.001 | <0.001 |
| R2 · world A, deaths per life: forget least attended − least recently used | -23.6 [-26.0, -21.5] | <0.001 | <0.001 |
| R2 · world B, deaths per life: forget least attended − least recently used | -29.3 [-32.5, -25.8] | <0.001 | <0.001 |
| R4 · world A: nearest experience − learned attention | +0.7 pts [+0.2, +1.4] | 0.032 | 0.059 |
| R4 · world B: nearest experience − learned attention | +0.7 pts [+0.1, +1.3] | 0.030 | 0.059 |
| R5 · world A: hybrid − memory only | +1.7 pts [+1.2, +2.1] | <0.001 | <0.001 |
| R5 · world B: hybrid − memory only | +1.0 pts [+0.5, +1.5] | <0.001 | 0.003 |
| R6 · world A: hybrid − LLM only, two strikes | +14.1 pts [+13.2, +14.9] | <0.001 | <0.001 |
| R6 · world B: hybrid − LLM only, two strikes | +13.2 pts [+11.4, +14.7] | <0.001 | <0.001 |
| R7 · world A: hybrid − rules first, else nearest | +13.9 pts [+13.1, +14.7] | <0.001 | <0.001 |
| R7 · world B: hybrid − rules first, else nearest | +13.1 pts [+11.5, +14.6] | <0.001 | <0.001 |
| R3 · world A, deaths per life: forget least attended − safe events first (holds if the interval stays below +2) | +1.8 [+1.5, +2.0] | <0.001 | <0.001 |
| R3 · world B, deaths per life: forget least attended − safe events first (holds if the interval stays below +2) | +1.9 [+1.6, +2.2] | <0.001 | <0.001 |

### Exploratory comparisons

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| world A, 16 slots, success: forget least attended − forget oldest | +5.4 pts [+4.7, +6.1] | <0.001 | <0.001 |
| world A, 16 slots, success: forget least attended − safe events first | +5.3 pts [+4.6, +6.1] | <0.001 | <0.001 |
| world A, 16 slots, success: forget least attended − least surprising | +0.5 pts [+0.3, +0.8] | 0.003 | 0.018 |
| world A, deaths per life: forget least attended − least surprising | +0.3 [+0.0, +0.5] | 0.052 | 0.104 |
| world A, deaths per life: 16 slots, least attended − unlimited | -1.3 [-1.6, -0.9] | <0.001 | <0.001 |
| world A: nearest experience − majority of 5 | +6.7 pts [+5.7, +7.7] | <0.001 | <0.001 |
| world A: hybrid − LLM only, trusted | +15.1 pts [+14.3, +15.9] | <0.001 | <0.001 |
| world A: hybrid, 2 reads per round − memory only | +0.7 pts [+0.4, +1.1] | <0.001 | 0.006 |
| world A, deaths per life: hybrid − memory only | +0.4 [+0.2, +0.6] | <0.001 | 0.005 |
| world A, deaths per life: hybrid, 2 reads per round − memory only | +1.1 [+0.9, +1.4] | <0.001 | <0.001 |
| world B, 16 slots, success: forget least attended − forget oldest | +5.3 pts [+4.4, +6.1] | <0.001 | <0.001 |
| world B, 16 slots, success: forget least attended − safe events first | +6.6 pts [+5.2, +8.1] | <0.001 | <0.001 |
| world B, 16 slots, success: forget least attended − least surprising | +0.7 pts [+0.2, +1.2] | 0.012 | 0.049 |
| world B, deaths per life: forget least attended − least surprising | +0.2 [-0.1, +0.4] | 0.261 | 0.261 |
| world B, deaths per life: 16 slots, least attended − unlimited | -2.4 [-3.3, -1.5] | <0.001 | <0.001 |
| world B: nearest experience − majority of 5 | +6.2 pts [+4.6, +7.7] | <0.001 | <0.001 |
| world B: hybrid − LLM only, trusted | +14.3 pts [+12.5, +15.9] | <0.001 | <0.001 |
| world B: hybrid, 2 reads per round − memory only | +0.7 pts [+0.2, +1.0] | 0.006 | 0.032 |
| world B, deaths per life: hybrid − memory only | +0.4 [+0.1, +0.6] | 0.016 | 0.049 |
| world B, deaths per life: hybrid, 2 reads per round − memory only | +1.1 [+0.7, +1.5] | <0.001 | 0.001 |

```bash
python -m research level 13 --provider local --model llama3.1-8b
```
