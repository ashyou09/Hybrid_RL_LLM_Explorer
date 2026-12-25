# Level 12 — The Full Hybrid, Explained Simply

> Sections 1–4 use Claude with answers written by hand, so it never misreads a tile. Section 5 uses real AIs.

## 1. The question
We had three pieces: an NPC that learns by dying (RL), a memory that knows what matters (attention), and an AI that
understands words (LLM). Are they better together?

## 2. How they work together
1. The NPC dies in a *garden pond*. **RL** says: that was bad.
2. The **LLM** reads this memory and writes: "it was covered in water".
3. The NPC sees a *tidal pool* for the first time. The rule fits, so that memory gets **more attention**: "avoid!"
4. If the rule turns out wrong later, the NPC trusts it less.

The NPC also *learns* how much to listen to the LLM.

## 3. What happened
A village of five, two of them liars, and the dangers change halfway:

| NPC | Reached the goal |
|---|---|
| Memory only | 71.9% |
| LLM only | 77.0% |
| **Hybrid** | **82.8%** |
| Knows everything (cheat) | 87.8% |

**And if the LLM is bad?** With half of its answers wrong, the LLM-only NPC drops to 52.7%. The hybrid notices, stops
listening and stays at 71.5%, about the same as memory only.

**What should the LLM read?** Two memories at a time are enough for most of the gain, if they are the ones the NPC pays most
attention to. Two random ones do not help at all.

## 4. Where the hybrid is not better
- **Alone, with nobody lying:** the LLM alone wins (86.0% against 83.4%).
- **Deaths while living:** only a little better than memory (14.2 against 15.6), and worse if the LLM reads only two
  memories per round (17.8).

## 5. And with real AIs?
Six open AIs that had never seen our game, from small (3B) to large (120B):

| AI | Follow the AI blindly | **Hybrid** | Memory only |
|---|---|---|---|
| Qwen 3.8 27B | 72.3% | **75.6%** | 71.9% |
| gpt-oss-120b | 65.1% | **73.2%** | 71.9% |
| Qwen 2.5 7B | 52.3% | **74.1%** | 71.9% |
| Llama 3.1 8B | 57.3% | **72.6%** | 71.9% |
| gpt-oss-20b | 59.7% | **72.4%** | 71.9% |
| Llama 3.2 3B | 55.2% | **72.2%** | 71.9% |

Small AIs read carelessly: one learned "water is deadly" and then thought an acid pool was water too. An NPC that follows them does
badly. The hybrid notices how good its AI is and takes only as much advice as it deserves. The gain is small, but it came back
in 20 new training runs (Level 13). It hardly changes how often the NPC dies.

**Bigger is not better by itself.** The largest AI helped less than a much smaller one. When it walks safely over broken glass, it
writes "the tile has a protective coating". It explains the surprise away instead of learning from it.

**A guess that was wrong:** we thought an AI that stays silent when unsure is better for the hybrid. We tested it: at the same
number of mistakes, staying silent is worse.

## 6. What is missing
An AI that believes what happened, even when it is strange. We want to test a question that tells it to.
