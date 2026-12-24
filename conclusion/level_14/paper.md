# Level 14 — Rivals and Objections from the Literature

*Predictions committed before each run: [follow_up_preregistration.md](../../future_plan/follow_up_preregistration.md).
Tables: `results/level_14/tables/`. Systematic mistakes (N3–N5) are simulated on hand-written answers; W1–W3 use real models.*

**Design.** After reading the closest papers in full we asked four questions a critical reader would ask.
(1) Is forgetting by attention better than the learned worth of [TokenWorth](https://arxiv.org/abs/2610.26453), the closest method?
(2) Do attention weights learned in one room work in the other? (3) What if an LLM is wrong with a system and not at random?
(4) Is it worth *learning* how far to trust the LLM? Forgetting: 16 slots, runs 10–29, both rooms of Level 13. LLM parts: village of Level 12, runs 0–9.

![Systematic mistakes](../../results/level_14/figures/systematic.claude-manual.png)

| Prediction | Result | Verdict |
|---|---|---|
| N1 deaths: least attended − TokenWorth **without its gate** | A −37.8 [−42.1, −34.0], B −46.5 [−52.2, −40.5], p < .001 | holds, but **unfair**: see below |
| P1 deaths: least attended − TokenWorth **with its gate** | A −17.3 [−19.3, −15.4], B −20.1 [−22.3, −17.6], p < .001 | **holds** |
| N2 deaths: weights from the other room − own, below +2 | A −0.1 [−0.3, +0.0], B +0.1 [−0.1, +0.2] | **holds** |
| N3 10% mistakes: random − systematic | −1.4 points [−3.1, +0.5], p = .195 | **fails** |
| N4 20% systematic: hybrid − LLM only | +16.6 points [+15.1, +17.8], p = .004 | **holds** |
| N5 30% systematic: hybrid − memory only, above −3 | +1.0 points [+0.2, +2.0] | **holds** |
| W1 Llama 3.1 8B: learned − fixed weights | +4.9 points [+4.3, +5.4], p = .006 | **holds** |
| W2 Qwen 2.5 7B: the same | +5.5 points [+4.6, +6.4], p = .006 | **holds** |
| W3 Llama 3.2 3B: the same | +8.4 points [+7.3, +9.4], p = .006 | **holds** |

**The unfair rival.** Our first rebuild of TokenWorth died more often than random forgetting (55.6 against 39.7 in room A). We had left out
its admission gate, so repeats of harmless tiles filled the memory and pushed the deaths out. We added the gate, wrote down a new
prediction (P1) and ran it again. Claims about TokenWorth rest on P1 only.

**Reading.** Learning how far to trust the LLM matters. With weights tuned on a perfect reader, NPCs with real LLMs fall to 63.8–68.6%, below
memory alone (71.9%); with weights learned on the real LLM they reach 72.2–74.1% and die 0.8–1.5 times less often per life. All attention
weights differ between the two conditions, not only the weight of the rules. Systematic mistakes are not worse than random ones, against
our prediction. Weights learned in one room work in the other.

**Limitations.** TokenWorth is rebuilt, not the authors' code: it was made for tool-using LLM agents, stores only successes (ours must store
deaths) and has a kernel correction that we left out. The two rooms share their kinds of tiles, so N2 is a mild test. Three models, one prompt each.

```bash
python -m research level 14 --provider claude-manual
```

```bash
python -m research.levels.rival_gate
```

```bash
python -m research.levels.fixed_weight
```
