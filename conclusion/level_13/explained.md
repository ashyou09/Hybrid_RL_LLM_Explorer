# Level 13 — Does It Hold Up? Explained Simply

## Why
Our best results came from the same ten training runs in the same room. Maybe we were lucky. So: 20 new runs, a second,
larger room, and new rivals that a critical reader would ask for. The predictions were written down first.

## What held
- **Forget what you pay least attention to, not what is oldest.** Deaths per life again fall by more than half:
  39.0 → 17.8 in the old room, 45.2 → 19.6 in the larger one.
- **LRU, the standard computer trick** ("throw away what was not used lately"), is as bad as forgetting the oldest.
- **The hybrid** beats memory only by 12.1 and 11.3 points, if the AI reads perfectly (here: answers by hand).

## What did not hold
- "Copy the nearest memory beats attention": again a little ahead (0.7 points), but too little to be sure.
- We said attention would be less than 2 deaths behind the simple rule "never forget a death". It is 1.8 and 1.9 behind on average,
  and the uncertainty reaches just past 2. So this prediction fails, narrowly.

## The nice surprise
The simple rule "never forget a death" dies *least*, but it cannot learn that a danger is over. After the world changes it reaches
the goal in only 62% of the exams, against 71% with attention. It survives by being afraid.

## Limits
World B is a larger room, not another game. The hybrid part uses hand-written answers.

**With a real AI (Llama 3.1 8B):** the hybrid was again a little better than memory alone, by 1.7 and 1.0 points, and 13–15 points
better than following the AI. It died slightly more often (+0.4 deaths per life). A much larger AI (gpt-oss-120b) gained about the same: 1.4 and 0.9 points.
