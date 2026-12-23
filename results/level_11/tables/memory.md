# Level 11 — memory as attention

No LLM is involved in these numbers.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Recall (unlimited memory), original exam tiles

| Condition | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| No memory | 44.7% [41.1%, 48.1%] | 45.0% [41.9%, 48.1%] | 44.3% [40.2%, 48.3%] | 54.7% [51.5%, 58.2%] | 110.6 [104.5, 117.1] |
| Exact lookup | 44.7% [41.1%, 48.1%] | 45.0% [41.9%, 48.1%] | 44.3% [40.2%, 48.3%] | 54.7% [51.5%, 58.2%] | 21.7 [21.2, 22.1] |
| Equal weights (Generative-Agents style) | 64.5% [61.4%, 67.5%] | 64.2% [60.3%, 67.7%] | 64.7% [62.1%, 67.8%] | 8.8% [7.4%, 10.2%] | 20.8 [19.6, 22.1] |
| Nearest experience | 71.0% [67.0%, 74.4%] | 70.8% [66.3%, 74.7%] | 71.1% [67.6%, 74.2%] | 11.7% [9.7%, 14.2%] | 16.5 [16.0, 17.0] |
| Learned attention | 68.3% [64.4%, 71.9%] | 69.1% [65.0%, 72.7%] | 67.6% [63.7%, 70.9%] | 19.7% [17.7%, 21.9%] | 18.7 [17.7, 19.7] |
| Learned attention + merging | 70.4% [66.4%, 73.8%] | 70.5% [66.0%, 74.1%] | 70.4% [66.6%, 73.5%] | 15.8% [13.8%, 18.2%] | 17.1 [16.5, 17.7] |
| Attention without similarity | 55.5% [51.9%, 59.0%] | 55.5% [52.0%, 58.9%] | 55.5% [51.6%, 59.1%] | 5.7% [4.5%, 6.8%] | 21.5 [19.6, 23.4] |
| Attention without time | 68.2% [64.2%, 71.9%] | 70.3% [66.0%, 73.9%] | 66.2% [62.1%, 69.9%] | 19.2% [16.6%, 21.7%] | 23.3 [21.5, 24.7] |
| Attention without surprise | 65.8% [61.4%, 69.8%] | 67.2% [62.7%, 71.3%] | 64.4% [60.0%, 68.4%] | 23.8% [20.9%, 27.2%] | 22.6 [21.1, 24.3] |
| Perfect knowledge | 88.1% [84.8%, 91.2%] | 87.6% [84.4%, 90.6%] | 88.6% [85.2%, 91.8%] | 0.0% [0.0%, 0.0%] | 10.6 [10.0, 11.3] |

### Save (16 slots), original exam tiles

| Condition | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| Forget the oldest | 66.5% [62.6%, 69.9%] | 65.9% [61.5%, 69.4%] | 67.1% [63.4%, 70.8%] | 20.1% [18.6%, 21.6%] | 37.4 [34.2, 40.5] |
| Forget at random | 66.5% [62.8%, 69.9%] | 66.3% [62.3%, 69.6%] | 66.8% [62.3%, 70.7%] | 20.3% [18.2%, 22.6%] | 37.8 [34.7, 41.0] |
| Forget the least surprising | 71.1% [67.4%, 74.5%] | 71.2% [67.2%, 74.5%] | 71.0% [67.2%, 74.6%] | 11.5% [9.8%, 13.4%] | 16.8 [16.4, 17.3] |
| Forget the least attended | 71.0% [67.1%, 74.4%] | 71.4% [67.0%, 74.9%] | 70.7% [66.9%, 74.0%] | 13.7% [11.8%, 15.9%] | 16.9 [16.4, 17.3] |
| Forget the least attended + merging | 70.4% [66.1%, 74.0%] | 70.6% [66.1%, 74.4%] | 70.2% [66.1%, 73.8%] | 15.8% [13.5%, 18.2%] | 17.9 [17.2, 18.5] |
| Nearest experience, forget the oldest | 66.6% [62.5%, 70.0%] | 65.8% [61.2%, 69.5%] | 67.4% [63.8%, 70.7%] | 20.4% [19.1%, 21.8%] | 38.0 [34.8, 41.4] |
| Nearest experience, forget the least attended | 71.0% [66.9%, 74.4%] | 70.9% [66.5%, 74.8%] | 71.0% [67.3%, 74.1%] | 12.5% [10.3%, 15.2%] | 16.6 [16.1, 17.1] |

### Share (5 NPCs, 2 of them liars), original exam tiles

| Condition | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| Attention, no sharing | 66.4% [62.7%, 69.7%] | 67.6% [63.9%, 71.1%] | 65.2% [61.6%, 68.4%] | 23.4% [21.5%, 25.8%] | 17.5 [16.7, 18.3] |
| Attention, share random memories | 66.5% [62.5%, 69.9%] | 67.6% [63.5%, 71.1%] | 65.4% [61.3%, 69.0%] | 23.6% [21.3%, 26.4%] | 17.3 [16.5, 18.3] |
| Attention, share the newest | 66.7% [62.8%, 70.1%] | 67.8% [63.6%, 71.5%] | 65.7% [62.0%, 68.9%] | 23.7% [21.7%, 26.1%] | 17.4 [16.6, 18.4] |
| Attention, share the most surprising | 68.5% [64.4%, 72.0%] | 68.9% [64.7%, 72.7%] | 68.1% [64.2%, 71.5%] | 20.2% [17.9%, 22.9%] | 15.8 [15.1, 16.5] |
| Attention, share the most attended | 67.9% [64.0%, 71.4%] | 68.6% [64.4%, 72.4%] | 67.1% [63.5%, 70.4%] | 20.4% [18.1%, 22.8%] | 16.4 [15.7, 17.2] |
| Attention without trust, share random | 64.9% [61.1%, 68.3%] | 65.5% [61.4%, 69.3%] | 64.3% [60.7%, 67.5%] | 23.9% [21.7%, 26.4%] | 17.5 [16.6, 18.5] |
| Attention + merging, no sharing | 67.8% [64.3%, 71.0%] | 68.6% [64.8%, 72.0%] | 67.1% [63.8%, 70.2%] | 19.5% [17.6%, 21.7%] | 15.6 [15.1, 16.2] |
| Attention + merging, share random | 68.9% [64.9%, 72.4%] | 70.3% [66.0%, 74.1%] | 67.6% [63.8%, 71.0%] | 18.2% [15.6%, 21.4%] | 15.6 [15.1, 16.2] |
| Nearest experience, no sharing | 68.5% [65.0%, 71.7%] | 68.9% [65.1%, 72.5%] | 68.1% [65.0%, 71.0%] | 16.1% [14.2%, 18.5%] | 15.0 [14.6, 15.5] |
| Nearest experience, share random | 61.9% [58.1%, 65.4%] | 62.2% [58.2%, 66.2%] | 61.5% [58.1%, 64.7%] | 13.7% [12.6%, 14.6%] | 16.8 [16.1, 17.3] |
| Nearest experience, distrusted senders ignored, share random | 67.5% [63.9%, 70.9%] | 67.8% [63.9%, 71.7%] | 67.2% [63.5%, 70.4%] | 16.4% [14.2%, 19.2%] | 16.2 [15.7, 16.8] |
| Attention + merging, share the most attended | 68.8% [65.2%, 72.1%] | 69.5% [65.5%, 73.1%] | 68.0% [64.8%, 71.1%] | 18.6% [16.4%, 21.0%] | 15.9 [15.5, 16.5] |

### Recall (unlimited memory), fresh exam tiles

| Condition | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| No memory | 44.7% [41.1%, 48.1%] | 45.0% [41.9%, 48.1%] | 44.3% [40.2%, 48.3%] | 54.7% [51.5%, 58.2%] | 110.6 [104.5, 117.1] |
| Exact lookup | 44.7% [41.1%, 48.1%] | 45.0% [41.9%, 48.1%] | 44.3% [40.2%, 48.3%] | 54.7% [51.5%, 58.2%] | 21.7 [21.2, 22.1] |
| Equal weights (Generative-Agents style) | 64.9% [61.0%, 68.4%] | 65.1% [61.3%, 68.7%] | 64.7% [60.7%, 68.3%] | 8.2% [7.1%, 9.3%] | 20.8 [19.6, 22.1] |
| Nearest experience | 73.6% [69.8%, 77.1%] | 72.4% [68.3%, 76.3%] | 74.8% [71.3%, 78.1%] | 9.8% [8.1%, 11.6%] | 16.5 [16.0, 17.0] |
| Learned attention | 70.1% [66.9%, 73.3%] | 69.2% [65.6%, 72.5%] | 71.0% [68.1%, 74.1%] | 17.9% [16.0%, 19.5%] | 18.7 [17.7, 19.7] |
| Learned attention + merging | 72.2% [68.7%, 75.4%] | 71.1% [67.0%, 74.7%] | 73.3% [70.3%, 76.5%] | 13.9% [12.5%, 15.3%] | 17.1 [16.5, 17.7] |
| Attention without similarity | 55.5% [51.9%, 59.0%] | 55.5% [52.0%, 58.9%] | 55.5% [51.6%, 59.1%] | 5.7% [4.5%, 6.8%] | 21.5 [19.6, 23.4] |
| Attention without time | 70.0% [66.3%, 73.9%] | 70.5% [66.6%, 74.4%] | 69.5% [65.7%, 73.6%] | 17.3% [14.3%, 19.9%] | 23.3 [21.5, 24.7] |
| Attention without surprise | 67.7% [64.1%, 71.2%] | 67.5% [63.8%, 71.0%] | 67.9% [64.3%, 71.5%] | 22.0% [19.2%, 24.5%] | 22.6 [21.1, 24.3] |
| Perfect knowledge | 88.1% [84.8%, 91.2%] | 87.6% [84.4%, 90.6%] | 88.6% [85.2%, 91.8%] | 0.0% [0.0%, 0.0%] | 10.6 [10.0, 11.3] |

### Save (16 slots), fresh exam tiles

| Condition | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| Forget the oldest | 68.0% [64.5%, 71.4%] | 67.1% [63.7%, 70.4%] | 68.9% [65.1%, 72.5%] | 19.1% [17.0%, 21.2%] | 37.4 [34.2, 40.5] |
| Forget at random | 67.9% [64.1%, 71.5%] | 67.7% [63.7%, 71.3%] | 68.1% [64.3%, 72.0%] | 19.4% [17.1%, 21.6%] | 37.8 [34.7, 41.0] |
| Forget the least surprising | 72.6% [69.2%, 75.7%] | 71.6% [68.3%, 75.1%] | 73.5% [70.0%, 76.7%] | 10.1% [8.8%, 11.6%] | 16.8 [16.4, 17.3] |
| Forget the least attended | 73.2% [69.6%, 76.5%] | 72.3% [68.8%, 75.7%] | 74.2% [70.4%, 77.4%] | 11.3% [10.1%, 12.6%] | 16.9 [16.4, 17.3] |
| Forget the least attended + merging | 72.0% [68.4%, 75.2%] | 71.1% [67.1%, 74.8%] | 72.9% [69.6%, 76.0%] | 14.0% [12.6%, 15.6%] | 17.9 [17.2, 18.5] |
| Nearest experience, forget the oldest | 67.5% [63.7%, 71.1%] | 67.1% [63.1%, 71.1%] | 67.9% [64.2%, 71.2%] | 20.0% [17.7%, 22.3%] | 38.0 [34.8, 41.4] |
| Nearest experience, forget the least attended | 73.5% [69.8%, 76.9%] | 72.6% [68.5%, 76.5%] | 74.3% [71.0%, 77.4%] | 10.3% [8.7%, 12.0%] | 16.6 [16.1, 17.1] |

### Share (5 NPCs, 2 of them liars), fresh exam tiles

| Condition | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life |
|---|---|---|---|---|---|
| Attention, no sharing | 67.4% [64.0%, 70.7%] | 67.5% [64.1%, 71.0%] | 67.3% [63.9%, 70.5%] | 21.7% [19.7%, 23.6%] | 17.5 [16.7, 18.3] |
| Attention, share random memories | 68.4% [64.9%, 71.9%] | 68.7% [65.0%, 72.6%] | 68.2% [64.8%, 71.5%] | 20.9% [18.5%, 22.9%] | 17.3 [16.5, 18.3] |
| Attention, share the newest | 68.3% [64.7%, 71.9%] | 68.2% [64.3%, 72.2%] | 68.4% [65.0%, 71.7%] | 21.4% [19.3%, 23.2%] | 17.4 [16.6, 18.4] |
| Attention, share the most surprising | 71.1% [67.3%, 74.7%] | 70.5% [66.8%, 74.1%] | 71.7% [67.8%, 75.3%] | 16.9% [14.9%, 18.8%] | 15.8 [15.1, 16.5] |
| Attention, share the most attended | 71.2% [67.3%, 75.0%] | 70.9% [66.9%, 74.8%] | 71.5% [67.7%, 75.1%] | 16.1% [14.1%, 18.1%] | 16.4 [15.7, 17.2] |
| Attention without trust, share random | 67.3% [63.6%, 70.9%] | 67.2% [63.2%, 71.2%] | 67.4% [64.1%, 70.6%] | 20.2% [17.5%, 22.7%] | 17.5 [16.6, 18.5] |
| Attention + merging, no sharing | 69.7% [66.3%, 72.7%] | 69.3% [65.5%, 72.8%] | 70.1% [67.0%, 72.9%] | 17.5% [16.0%, 19.0%] | 15.6 [15.1, 16.2] |
| Attention + merging, share random | 71.9% [68.2%, 75.3%] | 72.2% [68.4%, 75.9%] | 71.6% [67.9%, 75.0%] | 15.1% [13.7%, 16.4%] | 15.6 [15.1, 16.2] |
| Nearest experience, no sharing | 70.5% [67.1%, 73.7%] | 70.1% [66.4%, 74.0%] | 70.9% [67.6%, 73.9%] | 14.5% [13.1%, 15.9%] | 15.0 [14.6, 15.5] |
| Nearest experience, share random | 62.9% [59.1%, 66.6%] | 62.9% [59.2%, 66.8%] | 62.9% [58.8%, 66.6%] | 14.2% [12.6%, 15.7%] | 16.8 [16.1, 17.3] |
| Nearest experience, distrusted senders ignored, share random | 69.5% [65.9%, 72.8%] | 69.1% [65.3%, 72.8%] | 69.9% [66.4%, 73.1%] | 14.9% [13.6%, 16.1%] | 16.2 [15.7, 16.8] |
| Attention + merging, share the most attended | 71.8% [68.3%, 75.0%] | 72.0% [68.3%, 75.7%] | 71.5% [68.3%, 74.5%] | 14.9% [13.4%, 16.5%] | 15.9 [15.5, 16.5] |

### Registered hypotheses

H1–H5 on the original exam tiles, H6–H8 on the fresh ones.

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · learned attention − nearest experience | -2.6 pts [-3.4, -1.8] | 0.002 | 0.018 |
| H2 · learned attention − equal weights | +3.9 pts [+2.2, +5.5] | 0.004 | 0.018 |
| H3 · after the change: attention without time − without surprise | +1.8 pts [-0.1, +3.7] | 0.117 | 0.117 |
| H4 · 16 slots: forget least attended − forget oldest | +4.5 pts [+3.4, +5.8] | 0.002 | 0.018 |
| H5a · 2 of 5 lie: trust term − no trust term | +1.6 pts [+1.0, +2.1] | 0.004 | 0.018 |
| H5b · 2 of 5 lie: share most attended − share random | +1.4 pts [+0.6, +2.1] | 0.012 | 0.023 |
| H6 · 2 of 5 lie: merged attention with trust − nearest experience | +9.0 pts [+8.1, +10.0] | 0.002 | 0.018 |
| H7 · 16 slots, deaths per life: forget least attended − forget oldest | -20.5 [-23.3, -17.6] | 0.002 | 0.018 |
| H8 · merged attention − plain attention | +2.1 pts [+1.6, +2.6] | 0.002 | 0.018 |

### Exploratory comparisons

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · learned attention − nearest experience [fresh tiles] | -3.5 pts [-4.6, -2.5] | 0.002 | 0.029 |
| H2 · learned attention − equal weights [fresh tiles] | +5.2 pts [+4.2, +6.4] | 0.002 | 0.029 |
| H3 · after the change: attention without time − without surprise [fresh tiles] | +1.6 pts [-0.1, +3.3] | 0.137 | 0.273 |
| H4 · 16 slots: forget least attended − forget oldest [fresh tiles] | +5.2 pts [+4.2, +6.3] | 0.002 | 0.029 |
| H5a · 2 of 5 lie: trust term − no trust term [fresh tiles] | +1.1 pts [+0.5, +1.6] | 0.006 | 0.029 |
| H5b · 2 of 5 lie: share most attended − share random [fresh tiles] | +2.8 pts [+2.0, +3.5] | 0.002 | 0.029 |
| H6 · 2 of 5 lie: merged attention with trust − nearest experience [original tiles] | +7.1 pts [+5.4, +8.7] | 0.002 | 0.029 |
| H7 · 16 slots, deaths per life: forget least attended − forget oldest [original tiles] | -20.5 [-23.3, -17.6] | 0.002 | 0.029 |
| H8 · merged attention − plain attention [original tiles] | +2.1 pts [+1.2, +3.0] | 0.002 | 0.029 |
| merged attention − nearest experience [fresh tiles] | -1.4 pts [-2.0, -0.8] | 0.004 | 0.029 |
| 2 of 5 lie: merged attention − nearest without distrusted senders [fresh tiles] | +2.4 pts [+2.0, +3.0] | 0.002 | 0.029 |
| 2 of 5 lie: nearest, share random − no sharing [fresh tiles] | -7.6 pts [-8.8, -6.3] | 0.002 | 0.029 |
| 2 of 5 lie: merged attention, share random − no sharing [fresh tiles] | +2.2 pts [+1.4, +3.1] | 0.004 | 0.029 |
| nearest, 16 slots: forget least attended − forget oldest [fresh tiles] | +6.0 pts [+5.1, +7.0] | 0.002 | 0.029 |
| merged attention, 16 slots − unlimited [fresh tiles] | -0.2 pts [-0.6, +0.3] | 0.457 | 0.457 |

### What the NPCs learned to attend to

Mean over training runs.

| Memories | sim | time | surprise | trust | gain | bias |
|---|---|---|---|---|---|---|
| copies | 33.2 [31.9, 34.5] | 2.0 [1.7, 2.4] | 2.0 [1.7, 2.3] | 2.8 [2.5, 3.0] | 1.5 [1.5, 1.6] | 0.1 [0.1, 0.2] |
| merged | 29.9 [27.1, 32.9] | 2.5 [2.1, 2.9] | 0.8 [0.6, 1.1] | 3.1 [2.9, 3.4] | 1.6 [1.5, 1.7] | 0.1 [0.0, 0.1] |

```bash
python -m research level 11 --provider claude-manual
```
