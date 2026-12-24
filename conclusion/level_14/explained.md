# Level 14 — Rivals and Hard Questions, Explained Simply

## Why
We read the closest papers in full. A critical reader would now ask: Is your forgetting really better than the best similar method?
Does it only work in one room? Real LLMs repeat the same mistakes: is that worse? And why not simply fix how much the NPC trusts the LLM?
We wrote down our predictions first.

## What we found
- **Learning the trust is worth it.** We gave NPCs weights that were tuned with a perfect LLM, and then a real one. They trusted it too much
  and did *worse* than NPCs without an LLM: 64–69% instead of 72%. NPCs that had learned with their real LLM reached 72–74%.
- **The memory weights travel.** Learned in one room, used in the other: no difference. (The rooms are quite similar, so this is an easy test.)
- **Repeating the same mistakes is not worse** than random mistakes. We had expected the opposite.
- **Our forgetting beats the closest rival here.** With 16 memories the rival TokenWorth dies 35 times per life, ours 18. Forgetting the oldest: 39.
  Why? The rival keeps what was useful often. But you avoid what killed you, so that memory is rarely "useful" again.
  This is our guess, not a tested fact.

## A mistake of ours
Our first copy of the rival method (TokenWorth) was unfair. We had left out one part, the "gate" that keeps copies out of a full memory.
Without it the rival did worse than chance. We added the gate, made a new prediction and ran everything again. Only that second run counts.

## Limits
We rebuilt the rival from its paper; it is not the authors' program, and it was made for other tasks. The repeated mistakes are simulated.
