# Level 11 — Memory as Attention

*Hypotheses and the addendum were committed before the final run:
[follow_up_preregistration.md](../../future_plan/follow_up_preregistration.md). **No LLM: these numbers are final.***

## Abstract

An NPC stores events and weighs them like a transformer weighs words: by similarity, plus age, surprise and trust in the
sender. The same six learned numbers decide what to recall, forget and share. Seven of nine registered tests hold.
With 16 slots, forgetting the least attended memory halves deaths per life (37.4 → 16.9) and equals unlimited memory.
With two liars among five NPCs, attention with trust beats copying the nearest experience by 9.0 points. For plain recall
from a single honest memory, attention *loses* to nearest experience by 2.6 points.

## 1. Introduction

The aim of the project is NPC memory that works like human memory, with weights that decide what matters. Levels 1–10
examined pieces of it. This level tests the idea itself.

## 2. Method

`weight = softmax(w_sim · similarity − w_time · age + w_surprise · surprise + w_trust · log trust)`; the NPC avoids a tile
if the weighted outcome is above a threshold. Weights are learned on separate lives with training tiles only. A life has
200 episodes; halfway one deadly category becomes safe and one safe category deadly. Every 20 episodes there is an exam
on unseen tiles. Ten training runs × five lives. H1–H5 use the original exam tiles; H6–H8, added after development on
other seeds, use 42 fresh tiles. Paired exact sign-flip tests, Holm over all nine.

## 3. Results

Table: `results/level_11/tables/memory.md`. Figure: `results/level_11/figures/memory.png`.

| Hypothesis | Difference [95% CI] | p (Holm) | Verdict |
|---|---|---|---|
| H1 attention beats nearest experience | −2.6 [−3.4, −1.8] | 0.018 | **fails**: it loses |
| H2 attention beats equal weights (Generative-Agents style) | +3.9 [+2.2, +5.5] | 0.018 | **holds** |
| H3 after the change, time matters more than surprise | +1.8 [−0.1, +3.7], wrong direction | 0.117 | **fails** |
| H4 16 slots: forget least attended, not oldest | +4.5 [+3.4, +5.8] | 0.018 | **holds** |
| H5a the trust term helps with liars | +1.6 [+1.0, +2.1] | 0.018 | **holds** |
| H5b share most attended, not random | +1.4 [+0.6, +2.1] | 0.023 | **holds** |
| H6 with liars, merged attention + trust beats nearest experience | **+9.0** [+8.1, +10.0] | 0.018 | **holds** |
| H7 16 slots: deaths per life, least attended − oldest | **−20.5** [−23.3, −17.6] | 0.018 | **holds** |
| H8 merging repeated memories helps attention | +2.1 [+1.6, +2.6] | 0.018 | **holds** |

H1–H5 have the same direction and conclusion on the fresh tiles.

## 4. Discussion

- **Forgetting is where attention pays.** Safe events are frequent, so an NPC that forgets by age loses its rare fears
  and dies again. Forgetting the *least surprising* memory works as well: surprise is the simplest good rule.
- **Best 16-slot NPC (exploratory): nearest-experience recall + forgetting the least attended.** 73.5% success, against
  67.5% when it forgets the oldest and 73.6% with unlimited memory.
- **H5b has a limit (exploratory).** With merging, sharing the most attended memories (71.8%) is no better than random
  ones (71.9%).
- **Most of H6 is trust.** Nearest experience that ignores proven liars closes the gap to 2.4 points, and
  nearest experience that listens to *nobody* to 1.4 points. Good listening is safe; it is not a big win here.
- **Copies distort attention.** Fifty safe walks outvote one death. Merging repeats fixes part of it.

## 5. Limitations

- Development looked at the original exam tiles (seeds 100–103); hence the fresh tiles for the addendum.
- "Equal weights" follows the Generative Agents formula, with surprise in place of LLM-rated importance. It is an
  adaptation, not a reproduction. Recent learned-memory systems were not run.
- Liars always flip; the subtler attacks of Level 9 were not repeated here.
- A learned query/key projection was tried and dropped (worse in development).

## 6. Conclusion

Use the nearest experience to recall, attention or surprise to forget, and trust to listen.

## Reproducibility

About 20 minutes on 4 cores:

```bash
python -m research level 11
```
