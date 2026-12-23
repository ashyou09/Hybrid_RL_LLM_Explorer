# Level 5 — Agents Share, Explained Simply

> **Read this first.** We had no API key, so the "AI" in these numbers is Claude with answers written by hand
> by the Claude assistant, who already knew the experiment. The robots, training, trials and statistics are real.
> The AI's cleverness is assumed, not proven. Re-run with Groq before using any AI number in the paper.

## 1. The question
Three robots live in different places: one near fire, one near spikes, one near chemicals. **Does sharing rules help,
and what if one robot lies?**

## 2. What happened

| | Rounds until safe | Reached goal at the end | With one liar |
|---|---|---|---|
| Learn alone | 6.8 | 84.2% | 84.1% |
| Share, believe everything | 1.1 | 86.8% | 83.4% |
| Share + trust score | 1.1 | 86.8% | 86.4% |
| Share + Truth Filter | 1.5 | 86.3% | 85.8% |

- **Sharing makes robots safe about 6 times faster.** By the end, lonely robots catch up: they have met every danger.
- **The trust score finds the liar:** 0.17 against 0.77 for honest robots, without extra testing.
- **The Truth Filter is too expensive here:** 84 tester deaths to protect robots that lose about 4 together.

## 3. How sure are we?
Speed: very sure. Final score: **not proven**. Trust against a liar gains 3 points, but after correcting for many
comparisons p = 0.08. More training runs would settle it.
