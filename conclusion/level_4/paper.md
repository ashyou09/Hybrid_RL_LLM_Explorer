# Level 4 — When to Think

*Paper-format write-up. Every number cites the table it comes from; every table states its command.*
*Status: complete pipeline, **provisional** wherever an LLM is involved: its answers come from a hand-written,
non-blind stand-in (`research/standin.py`), not from a real model. Those numbers show what happens **if** the
model reads tiles correctly. Results marked **[no LLM]** are final measurements.*

## Abstract

Calling a language model at every step is expensive. We compare five triggers (experiments E1–E5) and find that
*remembering verdicts* matters more than *when* to ask: judging each new tile once needs 20 calls per 100
episodes instead of 703–881 and performs identically. Waking the model only after a death needs 4.7–13.7 calls
but pays in early deaths. Replacing the model by an oracle with a known error rate **[no LLM]** shows how
accurate a cheaper model must be: 10% wrong verdicts cost about 8 points of success.

## 1. Introduction

Research questions RQ1 (when to verify or consult?) and RQ6 (can small models do it?). The second needs real
models, which were not available; we therefore measure the accuracy that *any* judge would need.

## 2. Method

**Triggers.** E1 never; E2 every step; E3 after a failure (review the tiles met in the fatal episode); E4 every 5
steps; E5 every 10 steps. A call happens only with a special tile directly ahead. *With memory*, a verdict is
kept for the novice's life of 100 episodes. The judge is S4 from Level 2 with five deaths of experience.

**Judge accuracy.** An oracle's verdict on each test tile is flipped with probability ε, for both error kinds,
only for deadly tiles (missed dangers) or only for harmless ones (false alarms); 10 draws per run.

**Setup.** Ten independently trained learners (30 000 episodes each; 10 000 left some runs stuck in half of
their episodes). The training run is the unit of analysis: metrics are averaged within a run, then we report
the mean over runs with a 95% bootstrap CI. Comparisons are paired by run and tested with an exact sign-flip
permutation test (smallest possible p = 0.002), Holm-corrected within each table.


## 3. Results

**Triggers** (`results/level_4/tables/triggers.claude-manual.md`):

| Trigger | Memory | Intuitive: success | calls / 100 episodes | Counter: success | calls / 100 episodes |
|---|---|---|---|---|---|
| E1 never | – | 46.2% | 0 | 49.0% | 0 |
| E2 every step | no | 87.4% | 703 | 86.2% | 881 |
| E2 every step | yes | 87.4% | 20.0 | 86.2% | 20.0 |
| E3 after a failure | yes | 80.5% | 13.7 | 87.5% | 4.7 |
| E4 every 5 steps | no | 51.8% | 82 | 54.1% | 89 |
| E4 every 5 steps | yes | 80.8% | 19.8 | 84.3% | 19.2 |
| E5 every 10 steps | no | 49.7% | 49 | 51.7% | 49 |
| E5 every 10 steps | yes | 74.1% | 18.9 | 82.7% | 17.3 |

Failure-triggered calls cost 7.0 points against every-step calls in intuitive worlds (p = 0.012) and nothing
measurable in counter-intuitive ones (+1.3 [−0.4, +3.6]), where the judge itself over-blocks (82% accurate).

**Required accuracy [no LLM]** (`judge_accuracy.md`, `figures/judge_accuracy.png`), success rate:

| Wrong verdicts | Intuitive: both kinds | missed only | false alarms only | Counter: both kinds | missed only | false alarms only |
|---|---|---|---|---|---|---|
| 0% | 87.4% | 87.4% | 87.4% | 90.5% | 90.5% | 90.5% |
| 10% | 79.6% | 82.9% | 83.9% | 82.4% | 84.3% | 88.3% |
| 30% | 68.1% | 74.0% | 79.5% | 68.9% | 73.8% | 84.3% |
| 50% | 56.0% | 63.4% | 75.0% | 61.1% | 69.8% | 77.8% |

## 4. Discussion

With a finite set of tiles, "always verify" with a cache is already cheap, and it is the only trigger without
deaths. The proposal's sparse reflection (H5) wins only if calls are costlier than a few early deaths, or if new
tiles keep appearing. Periodic calls without memory are close to useless: the tile ahead is rarely met on
exactly the right step. False alarms are the cheaper mistake, so an uncertain small model should block.

The accuracy curve turns model comparison into a cheap benchmark: measure a model's tile accuracy with
`python -m research classify`, then read its expected success off the curve.

## 5. Limitations

- Trigger results use the stand-in; the comparison between triggers depends on the judge's accuracy.
- Small vs. large models (H7) and latency are **not measured**: they need API access.
- Random errors only. Real models fail on *particular* tiles, consistently.

## 6. Conclusion

Ask once per new tile and remember the answer. A cheaper model is acceptable if it is at least about 95%
accurate, or if its mistakes are false alarms.

## Reproducibility

```bash
pip install -r requirements-research.txt onnxruntime "tokenizers<1"
```

```bash
python -m research level 4 --provider claude-manual
```

With a real model (needs `GROQ_API_KEY`); results get their own files and overwrite nothing:

```bash
python -m research level 4 --provider groq
```

## References

See `docs/references.md`; entries still marked ⚠ must be checked before submission.

To compare models, run the same level once per model:

```bash
python -m research level 4 --provider groq --model llama-3.1-8b-instant
```
