# Level 13 — Does It Hold Up?

*Predictions committed before the first run: [follow_up_preregistration.md](../../future_plan/follow_up_preregistration.md).
Tables: `results/level_13/tables/`. The village part (R5–R7) uses hand-written Claude answers, a perfect reader by construction; R8 uses a real model.*

**Design.** 20 new training runs (10–29) per world, 5 lives each, exams on 42 fresh tiles. World A: the 7×7 room. World B: an 8×8
room with 4 dangers and 4 harmless tiles. New competitors: LRU, "safe events first", majority of five, rules dropped after two failures.

![Level 13](../../results/level_13/figures/robustness.claude-manual.png)

| Prediction | World A | World B | Verdict |
|---|---|---|---|
| R1 deaths: least attended − oldest | −21.1 [−23.3, −19.1] | −25.6 [−28.7, −22.3] | **holds** |
| R2 deaths: least attended − LRU | −23.6 [−26.0, −21.5] | −29.3 [−32.5, −25.8] | **holds** |
| R3 deaths: least attended − safe events first, below +2 | +1.76 [+1.48, +2.05] | +1.86 [+1.60, +2.15] | **fails**, narrowly |
| R4 nearest − attention (recall) | +0.7 [+0.2, +1.4], p = .059 | +0.7 [+0.1, +1.3], p = .059 | **not significant** |
| R5 hybrid − memory only | +12.1 [+11.5, +12.7] | +11.3 [+9.7, +12.8] | **holds** |
| R6 hybrid − rules with two strikes | +6.5 [+5.9, +7.1] | +5.7 [+4.8, +6.5] | **holds** |
| R7 hybrid − rules first, else nearest | +8.4 [+8.1, +8.8] | +7.9 [+6.9, +8.8] | **holds** |
| R8 Llama 3.1 8B: hybrid − memory only, above −3 | +1.7 [+1.2, +2.1] | +1.0 [+0.5, +1.5], p = .003 | **holds** |
| G-H5 gpt-oss-120b: hybrid − memory only | +1.4 [+1.0, +1.8] | +0.9 [+0.4, +1.4], p = .002 | **holds** |

p (Holm) < 0.001 where nothing else is given. The table in `results/` prints sampled p-values below 0.0005 as 0.000.

**Reading.** "Safe events first" has the fewest deaths but cannot unlearn: after the change it reaches 62.1% (A) and 45.4% (B)
success, attention 71.2% and 56.1%. Surprise alone is nearly as good as attention (0.5 and 0.7 points of success apart).

**With the real models** the hybrid does not die less often: +0.4 deaths per life in both worlds with Llama 3.1 8B, +0.3 and +0.2 (not
significant) with gpt-oss-120b.

**Limitations.** World B is a larger room, not a different game: the body cannot navigate harder rooms. Success in world B
varies strongly between bodies (perfect knowledge: 70%, interval 60–78%); the comparisons are paired and unaffected.

```bash
python -m research level 13 --provider claude-manual
```

```bash
python -m research level 13 --provider local --model llama3.1-8b
```
