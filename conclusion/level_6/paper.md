# Level 6 — The Village

*Paper-format write-up. Every number cites the table it comes from; every table states its command.*
*Status: complete pipeline, **provisional** wherever an LLM is involved: its answers come from a hand-written,
non-blind stand-in (`research/standin.py`), not from a real model. Those numbers show what happens **if** the
model reads tiles correctly. Results marked **[no LLM]** are final measurements.*

## Abstract

We scale rule sharing from 2 to 20 agents over a board that accepts two rule packets per round. Without sharing,
an agent dies 1.6 times (N = 20) from dangers someone in the village already knew. Sharing removes these deaths,
and choosing packets by ShareScore keeps success within 1.1 points of unlimited sharing with 72% fewer bytes.
With 20% corrupted agents, success drops by 7.3 points and the Truth Filter with trust recovers 3.4. The filter's
cost per agent falls as the village grows (21.8 → 11.5 → 6.3 deaths) but at N = 20 still exceeds the 2.5 deaths of
agents that share nothing.

## 1. Introduction

The proposal's final claim is that knowledge spreads through a population ("Semantic Osmosis") at low bandwidth.
We test this with redundant trap hits, time to safety and bytes shared as functions of village size.

## 2. Method

The simulator is that of Level 5 with four regions (heat, water, sharp, chemical), N ∈ {2, 5, 10, 20}, 10 rounds,
3 exploration and 6 test episodes per agent and round. The board takes two packets per round for the *whole*
village. `ShareScore = value × novelty × trust × confidence × support`: dangers before reassurances, new topics
before repeated ones. Corrupted agents (20%) flip their rules.

**Setup.** Ten independently trained learners (30 000 episodes each; 10 000 left some runs stuck in half of
their episodes). The training run is the unit of analysis: metrics are averaged within a run, then we report
the mean over runs with a 95% bootstrap CI. Comparisons are paired by run and tested with an exact sign-flip
permutation test (smallest possible p = 0.002), Holm-corrected within each table.


## 3. Results

Table: `results/level_6/tables/village.claude-manual.md`. Figure: `results/level_6/figures/village.claude-manual.png`.

| N = 20 | Success, mean over rounds | Rounds until ≤5% deaths | Redundant deaths per agent | All deaths per agent, with testing | Bytes shared |
|---|---|---|---|---|---|
| No sharing | 71.3% | 10.6 | 1.6 | 2.5 | 0 |
| Share everything | 87.9% | 1.0 | 0.0 | 0.9 | 8 871 |
| 2 packets, random | 83.1% | 4.2 | 0.5 | 1.4 | 2 368 |
| 2 packets, ShareScore | 86.8% | 2.0 | 0.1 | 1.0 | 2 459 |
| ShareScore, 20% liars | 79.5% | 3.0 | 0.5 | 1.4 | 2 411 |
| + Truth Filter and trust | 82.9% | 3.0 | 0.6 | 6.3 | 2 367 |

ShareScore beats random slots by 3.7 points [+1.8, +5.9] (p = 0.012). Liars cost 7.3 points and the filter
recovers 3.4 [+2.7, +3.9] (both p = 0.012). Rule packets are about 230 times smaller than the step-by-step logs
of the same episodes (8.9 kB vs. 2.0 MB).

## 4. Discussion

Bandwidth is not the bottleneck, *selection* is: two well-chosen packets per round nearly match unlimited sharing,
because the village has only a handful of distinct things to learn. Even with liars, sharing (79.5%) stays better
than not sharing (71.3%). Testing is a fixed cost divided by N, so verification suits large villages; extrapolating
the trend, it would break even somewhere beyond the sizes tested here.

## 5. Limitations

- "230× smaller" compares with raw uncompressed logs, the weakest alternative. Sharing Q-tables or compressed
  logs would be a fairer baseline.
- Four regions and six or so topics; a richer world would strain two packets per round much more.
- With N = 5, the single liar shares its home region with an honest agent, unlike in Level 5.
- Agents do not differ in role beyond their region, and the proposal's 3-tier memory is not implemented.
- "Rounds until safe" is capped at 11 for runs that never get there.

## 6. Conclusion

If rules are written and read correctly, a village needs very little communication to stop repeating mistakes. The
open cost is verification, not bandwidth.

## Reproducibility

```bash
pip install -r requirements-research.txt onnxruntime "tokenizers<1"
```

```bash
python -m research level 6 --provider claude-manual
```

With a real model (needs `GROQ_API_KEY`); results get their own files and overwrite nothing:

```bash
python -m research level 6 --provider groq
```

## References

See `docs/references.md`; entries still marked ⚠ must be checked before submission.
