# Evidence Map: What the Paper Can Claim Today

One page to read before writing the paper. Sorted by how safe each claim is.

## 1. Safe now: no LLM involved, 10 training runs

| Claim | Number | Source |
|---|---|---|
| Remembering exact killers gives no protection on unseen hazards | 45.8% deaths, same as no shield | [L1](level_1/paper.md) |
| The v0 embedding method (names, 0.65) blocks no unseen hot tile | 0% blocked; AUROC 0.53 | [L1](level_1/paper.md) |
| Embeddings work when one coherent category kills, and struggle when several do | AUROC 0.94–0.98 vs. 0.65–0.70 | [L2](level_2/paper.md) |
| A correct shield is worth about 40 points of success | 52→90%, 46→87%, 49→91% | L1, L2 |
| A judge with 10% wrong verdicts loses about 8 points; missed dangers cost more than false alarms | accuracy curve | [L4](level_4/paper.md) |

## 2. Holds if the LLM writes and reads rules correctly: system results

The LLM's part is assumed (stand-in); the mechanism around it is measured.

| Claim | Number | Source |
|---|---|---|
| Testing a rule by its outcome works, by the return it does not | 78–92% vs. 18–27% settled correctly | [L3](level_3/paper.md) |
| The Truth Filter recovers most of the damage of 30% wrong rules in counter-intuitive worlds | +12.3 points, p = 0.016 | L3 |
| Remembering verdicts matters more than when the LLM is called | 20 vs. 703–881 calls, same success | L4 |
| Sharing makes agents safe about 6× sooner | 6.8 → 1.1 rounds, p = 0.018 | [L5](level_5/paper.md) |
| Two well-chosen packets per round nearly match unlimited sharing | −1.1 points, 72% fewer bytes | [L6](level_6/paper.md) |

## 3. Not evidence yet: needs a real LLM

| Claim | Why not yet |
|---|---|
| The LLM shield avoids unseen hazards (L1-H2) | The stand-in knows the answers |
| Experience overrides a wrong prior (L2-H2), **the core claim** | The stand-in overrides it by design |
| LLM + experience beats a tuned embedding | Even the stand-in only ties in counter-intuitive worlds (86.2% vs. 88.6%) |
| Small models can replace large ones (H7); latency | Not run |

## 4. Results against the project's own expectations

Report these; reviewers trust papers that do.

1. A tuned embedding matches AI + experience in the counter-intuitive family.
2. The Truth Filter costs more lives than it saves at every group size tested (84 probe deaths for 3 agents).
3. Return-based verification, as written in the proposal, mostly cannot decide.
4. The failure-only trigger (sparse reflection) loses 7 points to "ask once per new tile" in intuitive worlds.
5. The benefit of trust against a liar (+3.0 points) is not significant after correction (p = 0.08).

## 5. Before submission

1. Run all levels with a real model, then a second one: `python -m research level N --provider groq`.
2. Add a world family with *several* counter-intuitive dangers. It is the case where the LLM should beat embeddings.
3. Have someone else write a second tile catalog without seeing the results, to rule out tuning to this one.
4. Make verification cheaper: let the tester use rules that are already verified while it probes.
5. Check every reference (all are ⚠ in `docs/references.md`).
6. Check the venue's rules on AI assistance and disclose it: code, stand-in answers and drafts here were made with an
   AI coding assistant.
