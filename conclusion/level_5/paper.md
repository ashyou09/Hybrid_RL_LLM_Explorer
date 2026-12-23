# Level 5 — Agents Share

*Paper-format write-up. Every number cites the table it comes from; every table states its command.*
*Status: complete pipeline, **provisional** wherever an LLM is involved: its answers come from a hand-written,
non-blind stand-in (`research/standin.py`), not from a real model. Those numbers show what happens **if** the
model reads tiles correctly. Results marked **[no LLM]** are final measurements.*

## Abstract

Three agents each learn in a region with a different danger and share rules through a common board. Sharing makes
them safe in 1.1 rounds instead of 6.8 and removes 1.5 redundant deaths per agent (both p = 0.018). A corrupted
agent that flips its rules cancels the benefit in final success. A trust score learned from the agents' own
experience separates honest from corrupted sources (0.77 vs. 0.17) at no extra cost. Actively testing every rule
protects about equally well but costs about 84 deaths, far more than it prevents in a group this small.

## 1. Introduction

Does verified rule-sharing beat learning alone, and does a trust score stop a corrupted agent? This is Gap 1,
Layer 3 of the proposal.

## 2. Method

**Agents.** All share one trained navigation policy and start with no knowledge of tiles. Home regions are heat,
sharp and chemical; 70% of exploration happens at home and 30% in mixed rooms. In each of 8 rounds, an agent
explores 5 episodes, posts one rule packet per new finding, and is tested on 40 episodes in a mixed world of
unseen tiles. An agent's own experience always overrides what it hears.

**Conditions.** Alone; share and believe everything; + trust score; + Truth Filter (each topic is tested once, by
the outcome test of Level 3); + both. Trust is `0.5·past accuracy + 0.25·accuracy on the topic + 0.15·experience
depth + 0.10·recency`; packets from sources below 0.5 are ignored. With the filter, trust only changes how much
evidence a test needs: it never skips the test. The corrupted agent posts every rule flipped.

**Setup.** Ten independently trained learners (30 000 episodes each; 10 000 left some runs stuck in half of
their episodes). The training run is the unit of analysis: metrics are averaged within a run, then we report
the mean over runs with a 95% bootstrap CI. Comparisons are paired by run and tested with an exact sign-flip
permutation test (smallest possible p = 0.002), Holm-corrected within each table.

A pilot used 10 test episodes per agent and round; we raised this to 40 to reduce measurement noise. We also added
two metrics from the original plan (rounds until safe, redundant deaths) to the tests after seeing the pilot.

## 3. Results

Table: `results/level_5/tables/sharing.claude-manual.md`. Figure: `results/level_5/figures/sharing.claude-manual.png`.

| Condition | All honest: success, last round | rounds until ≤5% deaths | One liar: success, last round | rounds | Probe deaths (all agents) |
|---|---|---|---|---|---|
| Alone | 84.2% | 6.8 | 84.1% | 6.0 | 0 |
| Share, believe everything | 86.8% | 1.1 | 83.4% | 2.0 | 0 |
| Share + trust | 86.8% | 1.1 | 86.4% | 2.0 | 0 |
| Share + filter | 86.3% | 1.5 | 85.8% | 2.1 | 83.9 |
| Share + filter + trust | 86.3% | 1.5 | 85.8% | 2.1 | 88.1 |

Speed gains are significant (rounds −5.7 [−6.8, −4.7]; redundant deaths −1.5 [−1.7, −1.3]). Differences in
*final* success are not, after correction: sharing vs. alone +2.6 points (p = 0.31); with one liar, trust vs.
believing everything +3.0 [+1.5, +4.5] (p = 0.08).

## 4. Discussion

Sharing buys *time*, not a better end point: alone, every agent eventually meets every danger. The liar does harm
through false alarms and not through deaths, because an agent that is told "fire is safe" soon finds out by itself.
Trust works for the same reason: claims are checked for free against what agents experience anyway. Deliberate
testing is the wrong tool here: it spends about 84 deaths to protect agents that together lose about 4 while
exploring. Level 6 asks whether a larger village can spread that cost.

## 5. Limitations

- Intuitive worlds only; the counter-intuitive family has a single danger, so regions would not differ.
- Verification is run by an honest central service. A corrupted verifier is not modelled.
- Trust weights were set by hand and not tuned; no ablation of the four terms yet.
- The liar flips everything. A liar that is honest at first to earn trust would be harder to catch.

## 6. Conclusion

Share early, and track who was right. Passive trust gives small groups most of the protection of verification for
free.

## Reproducibility

```bash
pip install -r requirements-research.txt onnxruntime "tokenizers<1"
```

```bash
python -m research level 5 --provider claude-manual
```

With a real model (needs `GROQ_API_KEY`); results get their own files and overwrite nothing:

```bash
python -m research level 5 --provider groq
```

## References

See `docs/references.md`; entries still marked ⚠ must be checked before submission.
