# Level 6 — The Village, Explained Simply

> **Read this first.** We had no API key, so the "AI" in these numbers is Claude with answers written by hand
> by the Claude assistant, who already knew the experiment. The robots, training, trials and statistics are real.
> The AI's cleverness is assumed, not proven. Re-run with Groq before using any AI number in the paper.

## 1. The question
Does sharing still work with **20 robots** when the notice board has room for only **2 messages per round**?

## 2. What happened (20 robots)

| | Average success | Deaths from dangers already known (per robot) | Bytes |
|---|---|---|---|
| No sharing | 71.3% | 1.6 | 0 |
| Share everything | 87.9% | 0.0 | 8 871 |
| 2 random messages | 83.1% | 0.5 | 2 368 |
| **2 best messages (ShareScore)** | **86.8%** | 0.1 | 2 459 |
| 20% liars | 79.5% | 0.5 | 2 411 |
| 20% liars + filter + trust | 82.9% | 0.6 | 2 367 |

- **Choosing well beats sending more.** Two good messages do almost as well as sending everything.
- **Rules are about 230 times smaller than full diaries.** But full diaries are an easy opponent; compare with
  something smarter before boasting.
- **Sharing with liars still beats not sharing.**
- **Testing gets cheaper per robot in a bigger village** (22 → 12 → 6 deaths), but it is still more than it saves.

## 3. The big picture
If the AI writes and reads rules correctly, very little communication is needed. Two open problems for the paper:
prove it with a real AI, and make testing cheaper.
