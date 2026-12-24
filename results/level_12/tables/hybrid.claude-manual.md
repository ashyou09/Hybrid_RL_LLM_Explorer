# Level 12 — the full hybrid

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

### Village: 5 NPCs, 2 of them liars, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.9% [68.2%, 75.3%] | 72.2% [68.4%, 75.9%] | 71.6% [67.9%, 75.0%] | 15.1% [13.7%, 16.4%] | 15.6 [15.1, 16.2] | 0 |
| Memory only (nearest trusted experience) | 70.6% [67.0%, 74.1%] | 69.5% [65.5%, 73.6%] | 71.7% [68.5%, 74.7%] | 13.8% [12.4%, 15.2%] | 16.3 [15.8, 16.9] | 0 |
| LLM only (newest rule, else common sense) | 57.6% [53.6%, 61.3%] | 57.4% [53.4%, 61.1%] | 57.7% [53.4%, 61.7%] | 26.8% [24.9%, 28.8%] | 18.8 [18.2, 19.4] | 183 |
| LLM only, distrusted senders ignored | 77.0% [73.4%, 80.2%] | 75.7% [71.7%, 79.3%] | 78.3% [75.0%, 81.3%] | 9.4% [8.4%, 10.2%] | 14.2 [13.8, 14.5] | 254 |
| LLM only, trust-weighted vote of all fitting rules | 75.8% [72.3%, 79.0%] | 84.4% [80.9%, 87.6%] | 67.2% [63.8%, 70.4%] | 11.8% [11.3%, 12.2%] | 26.0 [24.9, 27.0] | 259 |
| Simple hybrid (trusted rule if one fits, else nearest) | 74.1% [70.5%, 77.1%] | 71.7% [67.6%, 75.1%] | 76.5% [73.3%, 79.5%] | 10.5% [9.7%, 11.2%] | 14.6 [14.2, 15.1] | 245 |
| Attention hybrid (LLM reads the 2 most attended per round) | 79.5% [76.1%, 82.5%] | 79.4% [75.9%, 82.7%] | 79.7% [76.4%, 82.5%] | 6.4% [5.5%, 7.2%] | 17.8 [17.0, 18.6] | 20 |
| Attention hybrid, LLM reads 2 random memories | 72.4% [68.6%, 75.8%] | 72.2% [67.9%, 75.8%] | 72.5% [68.9%, 75.8%] | 15.9% [13.9%, 17.9%] | 18.5 [17.7, 19.3] | 20 |
| Attention hybrid, LLM reads everything | 82.8% [79.2%, 85.9%] | 82.7% [79.3%, 85.8%] | 83.0% [79.1%, 86.3%] | 3.0% [2.1%, 4.1%] | 14.2 [13.7, 14.7] | 259 |
| Attention hybrid without trust in rules | 78.2% [75.0%, 81.1%] | 79.3% [75.7%, 82.5%] | 77.1% [74.1%, 80.1%] | 8.1% [7.1%, 9.0%] | 22.7 [21.5, 24.0] | 20 |
| Perfect knowledge | 87.8% [84.2%, 90.8%] | 88.0% [84.5%, 91.1%] | 87.6% [84.1%, 90.7%] | 0.0% [0.0%, 0.0%] | 9.3 [8.9, 9.6] | 0 |

### The same village, 16 memory slots per NPC

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 71.6% [68.0%, 74.7%] | 71.3% [67.4%, 74.8%] | 71.9% [68.4%, 74.9%] | 15.8% [14.2%, 17.5%] | 15.5 [15.0, 16.1] | 0 |
| Attention hybrid (LLM reads the 2 most attended per round) | 78.0% [74.4%, 81.4%] | 77.8% [74.0%, 81.3%] | 78.3% [74.7%, 81.7%] | 7.6% [6.7%, 8.7%] | 18.5 [17.4, 19.6] | 14 |
| Attention hybrid, LLM reads everything | 82.3% [78.6%, 85.5%] | 81.8% [78.4%, 84.9%] | 82.9% [78.8%, 86.2%] | 3.5% [2.6%, 4.5%] | 14.2 [13.7, 14.7] | 262 |

### One NPC alone, honest memory, the world changes

| NPC | Exam success, whole life | Before the change | After the change | Died in exams | Deaths per life | Memories read by the LLM |
|---|---|---|---|---|---|---|
| Memory only (attention + trust) | 72.2% [68.7%, 75.4%] | 71.1% [67.0%, 74.7%] | 73.3% [70.3%, 76.5%] | 13.9% [12.5%, 15.3%] | 17.1 [16.5, 17.7] | 0 |
| Memory only (nearest trusted experience) | 73.6% [69.8%, 77.1%] | 72.4% [68.3%, 76.3%] | 74.8% [71.3%, 78.1%] | 9.8% [8.1%, 11.6%] | 16.5 [16.0, 17.0] | 0 |
| LLM only (newest rule, else common sense) | 86.0% [82.6%, 89.0%] | 86.4% [83.2%, 89.5%] | 85.5% [82.0%, 88.5%] | 0.3% [0.1%, 0.6%] | 13.6 [12.8, 14.3] | 241 |
| LLM only, trust-weighted vote of all fitting rules | 79.9% [76.1%, 83.1%] | 86.4% [83.2%, 89.5%] | 73.3% [69.1%, 77.1%] | 7.2% [5.4%, 8.7%] | 27.7 [25.1, 30.2] | 233 |
| Simple hybrid (trusted rule if one fits, else nearest) | 82.8% [79.4%, 85.6%] | 81.8% [78.3%, 85.0%] | 83.8% [80.4%, 86.6%] | 0.4% [0.2%, 0.5%] | 13.8 [13.2, 14.3] | 221 |
| Attention hybrid (LLM reads the 2 most attended per round) | 79.9% [76.7%, 82.6%] | 77.7% [74.4%, 80.7%] | 82.1% [79.0%, 84.7%] | 5.1% [4.3%, 6.0%] | 19.8 [18.9, 20.8] | 19 |
| Attention hybrid, LLM reads everything | 83.4% [79.8%, 86.3%] | 82.4% [78.7%, 85.7%] | 84.3% [80.8%, 87.0%] | 1.1% [0.6%, 1.8%] | 15.8 [15.3, 16.4] | 223 |
| Perfect knowledge | 88.1% [84.8%, 91.2%] | 87.6% [84.4%, 90.6%] | 88.6% [85.2%, 91.8%] | 0.0% [0.0%, 0.0%] | 10.6 [10.0, 11.3] | 0 |

### What if the LLM reads badly?

The errors are simulated: each "does this rule cover this tile?" is flipped with the given probability.
The NPC meets the same errors in its practice lives.

| Rule–tile matches the LLM gets wrong | LLM only, distrusted senders ignored | LLM only, trust-weighted vote of all fitting rules | Simple hybrid (trusted rule if one fits, else nearest) | Attention hybrid (LLM reads the 2 most attended per round) | Attention hybrid, LLM reads everything | Learned weight of the LLM |
|---|---|---|---|---|---|---|
| 0% | 77.0% [73.4%, 80.2%] | 75.8% [72.3%, 79.0%] | 74.1% [70.5%, 77.1%] | 79.5% [76.1%, 82.5%] | 82.8% [79.2%, 85.9%] | 5.1 [4.8, 5.3] |
| 10% | 65.8% [62.1%, 69.2%] | 67.5% [64.0%, 70.7%] | 66.1% [62.3%, 69.5%] | 74.3% [70.4%, 77.7%] | 76.3% [72.4%, 79.7%] | 2.9 [2.5, 3.4] |
| 20% | 58.4% [54.5%, 62.3%] | 61.2% [56.9%, 65.6%] | 58.9% [54.9%, 62.9%] | 72.3% [68.3%, 76.1%] | 72.8% [68.8%, 76.5%] | 1.2 [0.9, 1.5] |
| 30% | 54.5% [50.7%, 58.2%] | 55.9% [52.7%, 59.2%] | 54.5% [51.2%, 58.0%] | 71.7% [67.9%, 75.2%] | 71.8% [68.0%, 75.3%] | 0.9 [0.4, 1.5] |
| 50% | 52.7% [49.4%, 56.2%] | 52.4% [48.9%, 55.7%] | 52.9% [49.6%, 56.2%] | 71.6% [67.9%, 75.1%] | 71.5% [67.7%, 75.1%] | 0.1 [0.0, 0.2] |

Memory only, for comparison: 71.9% [68.2%, 75.3%].

### Registered hypotheses

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| H1 · hybrid − memory only | +10.9 pts [+10.1, +11.9] | 0.002 | 0.016 |
| H2a · hybrid − LLM only, distrusted senders ignored | +5.9 pts [+4.6, +6.8] | 0.002 | 0.016 |
| H2b · hybrid − LLM only, trust-weighted vote | +7.0 pts [+6.1, +7.9] | 0.002 | 0.016 |
| H3 · hybrid − simple hybrid | +8.8 pts [+7.9, +9.7] | 0.002 | 0.016 |
| H4 · LLM misreads 20%: hybrid − LLM only, distrusted senders ignored | +14.3 pts [+13.1, +15.7] | 0.002 | 0.016 |
| H6 · LLM reads 2 memories per round: most attended − random | +7.2 pts [+6.3, +8.0] | 0.002 | 0.016 |
| H7 · after the change: with trust in rules − without | +2.5 pts [+1.8, +3.3] | 0.002 | 0.016 |
| H8 · one NPC, honest memory: LLM only − hybrid | +2.6 pts [+1.4, +3.8] | 0.006 | 0.016 |
| H5 · LLM misreads 50%: hybrid − memory only (holds if the interval stays above −3 points) | -0.4 pts [-0.7, -0.1] | 0.059 | 0.059 |

### Exploratory comparisons

| Comparison (paired by training run) | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|
| LLM misreads 10%: hybrid − memory only | +4.4 pts [+3.2, +5.7] | 0.002 | 0.025 |
| LLM misreads 20%: hybrid − memory only | +0.8 pts [+0.1, +1.5] | 0.045 | 0.180 |
| LLM misreads 30%: hybrid − memory only | -0.2 pts [-0.5, +0.3] | 0.543 | 1.000 |
| LLM misreads 50%: hybrid − memory only | -0.4 pts [-0.7, -0.1] | 0.059 | 0.180 |
| hybrid, LLM reads 2 per round − memory only | +7.6 pts [+6.9, +8.5] | 0.002 | 0.025 |
| hybrid, LLM reads 2 per round − LLM only, distrusted senders ignored | +2.6 pts [+1.6, +3.3] | 0.004 | 0.025 |
| hybrid − hybrid, LLM reads 2 per round | +3.3 pts [+2.7, +3.9] | 0.002 | 0.025 |
| after the change: hybrid − LLM only, trust-weighted vote | +15.8 pts [+14.6, +16.8] | 0.002 | 0.025 |
| deaths per life: hybrid − memory only | -1.5 [-1.8, -1.2] | 0.002 | 0.025 |
| deaths per life: hybrid, LLM reads 2 per round − memory only | +2.1 [+1.7, +2.6] | 0.002 | 0.025 |
| deaths per life: hybrid − LLM only, distrusted senders ignored | +0.0 [-0.4, +0.4] | 0.922 | 1.000 |
| 16 slots: hybrid − memory only | +10.8 pts [+10.3, +11.2] | 0.002 | 0.025 |
| one NPC: hybrid − memory only | +11.2 pts [+10.2, +12.0] | 0.002 | 0.025 |

```bash
python -m research level 12 --provider claude-manual
```
