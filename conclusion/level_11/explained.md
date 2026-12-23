# Level 11 — Memory as Attention, Explained Simply

> No AI model is used here. Every number is a real measurement and final.

## 1. The question
Can a game character remember like a person: keep what matters, forget the rest, and listen to friends more than to liars?

## 2. The idea
A transformer decides which *words* deserve attention. Our NPC decides which *memories* do. Each memory gets a score:

**similar to now?  +  recent?  +  was it a surprise?  +  do I trust who told me?**

The NPC learned how important each part is from practice lives. Then the world changes halfway, to be mean.

## 3. What happened

| Situation | Simple way | Attention way |
|---|---|---|
| **Forget** (only 16 memories) | forget the oldest: **37 deaths** per life | forget the least attended: **17 deaths** |
| **Share**, 2 of 5 friends lie | copy the most similar memory: 63% | **72%** |
| **Recall**, big honest memory | copy the most similar memory: **74%** | 72% |

- **Forgetting well matters most.** Walking on safe floor happens all the time and pushes out the one memory of being
  burned. Then the NPC burns itself again. Keeping what is surprising or often needed fixes this, and 16 memories become
  as good as unlimited ones.
- **The best small brain mixes both:** recall by "what is most similar?", forget by attention. With only 16 memories it
  scores 73.5%, the same as with unlimited memory (73.6%).
- **Trust turns gossip from harmful to useful.** Without it, sharing with liars makes the NPC *worse* than being alone.
  Honest note: an NPC that listens to nobody gets 70–71%, so careful listening adds only a little in this small world.
- **For plain remembering, simple wins.** We predicted attention would win everywhere. It didn't, and we say so.

## 4. The recipe for an NPC
Remember by similarity. Forget what never surprised you and is never needed. Note who told you, and stop listening to
people who were wrong.
