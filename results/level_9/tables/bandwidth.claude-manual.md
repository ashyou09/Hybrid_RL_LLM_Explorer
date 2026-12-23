# Level 9 — how small are rule packets, compared fairly?

LLM: **Claude**. Its answers were written by hand, knowing the tiles and hypotheses (`research/standin.py`), so this is not a blind test of the model. The RL, trials and statistics are real.

10 independent training runs; intervals are 95% bootstrap CIs over runs.

8 rounds, nobody lies. Logs, counts and Q-tables are sent once, at the end, which is the cheapest case for them. Compression: zlib, level 9.

| What five agents send in total | Bytes | Relative to rule packets |
|---|---|---|
| Rule packets (ours, JSON) | 2,635 | 1.0 [1.0, 1.0]× |
| Rule packets, compressed | 303 | 0.1 [0.1, 0.1]× |
| Step-by-step logs (JSON) | 712,412 | 282.3 [213.9, 397.3]× |
| Step-by-step logs, compressed | 24,432 | 9.4 [8.5, 10.5]× |
| Table of outcome counts per tile (JSON) | 602 | 0.2 [0.2, 0.2]× |
| Table of outcome counts, compressed | 497 | 0.2 [0.2, 0.2]× |
| Q-table (JSON) | 652,627 | 249.7 [237.3, 266.2]× |
| Q-table, compressed | 100,870 | 38.6 [36.7, 41.2]× |

```bash
python -m research level 9 --provider claude-manual
```
