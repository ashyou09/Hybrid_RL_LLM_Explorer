# Level 4 — When to Think, Explained Simply

> **Read this first.** We had no API key, so the "AI" in these numbers is Claude with answers written by hand
> by the Claude assistant, who already knew the experiment. The robots, training, trials and statistics are real.
> The AI's cleverness is assumed, not proven. Re-run with Groq before using any AI number in the paper.

## 1. The question
Asking an AI costs time and money. **How often must we ask, and how good must it be?**

## 2. What happened: how often

| When do we ask? | Reached goal (normal / strange) | Questions per 100 episodes |
|---|---|---|
| Never | 46% / 49% | 0 |
| Every step, forget the answer | 87% / 86% | 703 / 881 |
| **Every new tile, remember the answer** | **87% / 86%** | **20 / 20** |
| Only after a death | 81% / 88% | 14 / 5 |
| Every 5 steps, forget | 52% / 54% | 82 / 89 |

**Remembering beats timing.** Ask once per new tile and write the answer down. Asking only after a death is cheaper,
but the robot must die first.

## 3. What happened: how good (no AI needed, so these numbers are final)
We took perfect answers and made some wrong on purpose:
- 5% wrong: about 3 points lost. 10% wrong: about 8. 30% wrong: about 20.
- **Missing a danger hurts more than a false alarm.** If a small model is unsure, it should say "dangerous".

So a small, cheap model is fine **if** it is right about 95% of the time. We can now measure that with a quick quiz.

## 4. What is missing
Comparing real small and large models, and their speed. That needs an API key.
