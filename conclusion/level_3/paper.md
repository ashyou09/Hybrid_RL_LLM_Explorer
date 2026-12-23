# Level 3 — The Truth Filter

*Paper-format write-up. Every number cites the table it comes from; every table states its command.*
*Status: complete pipeline, **provisional** wherever an LLM is involved: its answers come from a hand-written,
non-blind stand-in (`research/standin.py`), not from a real model. Those numbers show what happens **if** the
model reads tiles correctly. Results marked **[no LLM]** are final measurements.*

## Abstract

Rules written by a language model can be wrong. We test whether checking rules against real outcomes stops
wrong ones from being used. Flipping 30% of the rules in memory cuts success in counter-intuitive worlds from
90.5% to 76.7%; the Truth Filter restores it to 88.9% (+12.3 points, p = 0.016), and adopting the opposite of
each disproven rule restores it fully. *How* a rule is tested matters more than expected: stepping on a tile
and watching settles 78–92% of claims with no wrong verdict, while the obvious test (is the return higher when
the rule is obeyed?) leaves 65–68% undecided after 320 episodes and is sometimes wrong.

## 1. Introduction

The research proposal requires every rule to be verified against reward, and sorts rules into Verified, Rumor
(undecided) and Myth (disproven, archived). Two questions: what test should decide (RQ2, minimal effective
verification), and does filtering help an agent whose memory is noisy (experiments E6 = 10%, E7 = 30%)?

## 2. Method

**Memory.** One rule per tile the learner met during its first 10 deaths, `{if: property, then: avoid | safe}`.
Noise flips each verdict independently with probability p. The novice blocks a tile if "avoid" rules that apply
to it have at least as many votes as "safe" rules.

**Tests.** The tester is a *blind* novice: trained navigation, no knowledge of tiles. *Outcome test*: play probe
episodes, step on covered tiles, and stop once one outcome leads by four (95% posterior under a flat prior;
at most 60 episodes). *Return test* (as in the proposal): play K layouts twice, obeying and ignoring the rule,
and decide when the 95% CI of the return difference excludes zero.

**Setup.** Ten independently trained learners (30 000 episodes each; 10 000 left some runs stuck in half of
their episodes). The training run is the unit of analysis: metrics are averaged within a run, then we report
the mean over runs with a 95% bootstrap CI. Comparisons are paired by run and tested with an exact sign-flip
permutation test (smallest possible p = 0.002), Holm-corrected within each table.

Ten noisy memories per run and noise level; 300 test episodes per condition.

## 3. Results

**How to test** (`results/level_3/tables/verification_methods.claude-manual.md`). The LLM only words the rules here.

| Test | Right (intuitive / counter) | Wrong | Undecided | Episodes per claim | Deaths per claim |
|---|---|---|---|---|---|
| Outcome | 91.7% / 78.3% | 0% / 0% | 8.3% / 21.7% | 29 / 33 | 13 / 16 |
| Return, 80 episodes | 11.7% / 0.0% | 0% / 3.3% | 88.3% / 96.7% | 80 | 37 / 38 |
| Return, 320 episodes | 26.7% / 18.3% | 8.3% / 13.3% | 65.0% / 68.3% | 320 | 145 / 152 |

**Noisy memory** (`noisy_memory.claude-manual.md`), success rate:

| Wrong rules | Intuitive: as received | filter | filter + repair | Counter: as received | filter | filter + repair |
|---|---|---|---|---|---|---|
| 0% | 85.3% | 83.9% | 83.9% | 90.5% | 90.5% | 90.5% |
| 10% | 83.5% | 83.0% | 83.9% | 87.9% | 90.5% | 90.5% |
| 30% | 76.0% | 79.7% | 83.9% | 76.7% | 88.9% | 90.5% |
| 50% | 66.7% | 73.1% | 83.9% | 68.5% | 86.3% | 90.5% |

After Holm correction, the gain at 30% noise is significant in counter-intuitive worlds (+12.3 points,
p = 0.016) but not in intuitive ones (+3.7, p = 0.146); with repair it is significant in both. At 10% the
filter helps only in counter-intuitive worlds (+2.6, p = 0.023). No wrong rule survived the filter.

**Myth archive.** When each rule is reported ten times, remembering verdicts saves 89–95% of the tests.

## 4. Discussion

*The return test fails for a reason.* A rule changes the return only when its tile is met, and other dangers in
the room add variance. Its wrong verdicts exceed the ~2.5% expected by chance on one side; a likely cause is
that blocking a harmless tile changes the route, and a different route can happen to be better. We did not test
this explanation. The practical lesson is to verify the *claim* (does this tile kill?) and not the *policy*.

*Redundancy already filters.* With several rules per property, majority voting absorbs 10% noise, which is why
the filter adds little there. *Filtering alone cannot recover lost knowledge*: a flipped "avoid" rule is thrown
out, but the danger stays unknown unless its opposite is adopted.

## 5. Limitations

- Testing costs lives: 13–16 probe deaths per claim, most of them on *other* dangers in the room. Level 5 asks
  whether that is worth it.
- Dangers are deterministic. Stochastic or delayed effects (RQ8) would need more evidence per claim.
- Noise is independent per rule. Systematic errors, where all rules on a topic are wrong, defeat voting and make
  the filter more valuable; Level 5's corrupted agent is such a case.
- When a claim stays a Rumor, the filter discards correct rules too (intuitive, 0% noise: −1.4 points).

## 6. Conclusion

Checking outcomes directly is an efficient truth test; comparing returns is not. Filtering pays off once about a
third of the memory is wrong, and works best when disproven rules are turned around rather than just deleted.

## Reproducibility

```bash
pip install -r requirements-research.txt onnxruntime "tokenizers<1"
```

```bash
python -m research level 3 --provider claude-manual
```

With a real model (needs `GROQ_API_KEY`); results get their own files and overwrite nothing:

```bash
python -m research level 3 --provider groq
```

## References

See `docs/references.md`; entries still marked ⚠ must be checked before submission.
