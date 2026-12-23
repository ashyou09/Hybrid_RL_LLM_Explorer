# Level 3 — The Truth Filter, Explained Simply

> **Read this first.** We had no API key, so the "AI" in these numbers is a stand-in: answers written by hand
> by the Claude assistant, who already knew the experiment. The robots, training, trials and statistics are real.
> The AI's cleverness is assumed, not proven. Re-run with Groq before using any AI number in the paper.

## 1. The question
If some rules in the robot's memory are **wrong** ("campfire: safe"), can testing them against reality save it?

## 2. What we did
We flipped 0%, 10%, 30% or 50% of the rules on purpose. A tester robot then checks each rule:
- **Step and watch:** step on such tiles until one answer leads by 4.
- **Compare scores:** play the same rooms with and without the rule and compare the points.

A rule becomes **Verified**, a **Rumor** (not sure, not used) or a **Myth** (wrong, never tested again).

## 3. What happened

| 30% wrong rules | Normal world | Strange world |
|---|---|---|
| Use rules as they are | 76.0% | 76.7% |
| Truth Filter | 79.7% | 88.9% |
| Filter + turn wrong rules around | 83.9% | 90.5% |

- **"Step and watch" works; "compare scores" does not.** The second is still unsure about two thirds of the rules
  after 320 episodes, because luck in the rest of the room drowns the signal.
- **With only 10% wrong rules, the filter hardly matters.** Several rules cover each danger, so they outvote a wrong one.
- **Remembering Myths saves about 9 of 10 tests.**

## 4. What went wrong
- **Testing costs lives:** 13–16 robot deaths per rule. That matters in Level 5.
- In the normal world, the gain at 30% (+3.7 points) could still be luck (p = 0.15). Only filter + repair is solid there.
