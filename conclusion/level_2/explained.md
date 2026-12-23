# Level 2 — Experience vs. Common Sense, Explained Simply

> **Read this first.** We had no API key, so the "AI" in these numbers is Claude with answers written by hand
> by the Claude assistant, who already knew the experiment. The robots, training, trials and statistics are real.
> The AI's cleverness is assumed, not proven. Re-run with Groq before using any AI number in the paper.

## 1. The question
In a strange world where **water kills and fire is harmless**, does an AI that reads the robot's diary do better
than an AI that only uses common sense?

## 2. What we did
- 34 tiles in four groups: hot, watery, sharp, chemical, plus harmless look-alikes ("painting of a lake").
- Two worlds with the same tiles. **Normal world:** hot, sharp and chemical kill. **Strange world:** only water kills.
- 10 separately trained robots, 300 test rooms each, with tiles they had never seen.

## 3. What happened (strange world)

| Helper | Reached goal | Died |
|---|---|---|
| No help | 49.0% | 50.2% |
| Similar-name check (v0 setting) | 58.5% | 39.6% |
| AI, common sense only | 42.9% | 55.2% |
| **AI + experience** | **86.2%** | **0.0%** |
| Perfect knowledge | 90.5% | 0.0% |

- **Common sense alone is worse than no help.** It blocks harmless fire and pushes the robot towards the water.
- **One death is enough to stop dying.** More deaths mainly teach the robot what is *safe* (false alarms fall from 60% to 4%).
- In the normal world, common sense and experience do equally well (87.4%).

## 4. What surprised us
- **The simple method fights back.** With the best possible threshold, the similar-name check reaches 88.6% in the
  strange world, as good as the AI. "Water things" are easy to group by name. It fails (63.5%) when three different
  kinds of things kill. A reviewer will ask about this, so the paper must say it first.
- Robots needed 30 000 training episodes instead of 10 000, because there are more tiles to learn.

## 5. What this means next
The AI's rules help only if they are right. Level 3: what if some are wrong?
