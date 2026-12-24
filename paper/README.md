# Paper

`main.pdf` is the current draft. The source is `main.tex` and `body_method.tex`.

No result number in the tables or in the text's comparisons is typed by hand: `build_tables.py` reads
`results/level_*/tables/*.json` and writes `generated/`. The document fails to compile if a number is missing.

```bash
python paper/build_tables.py --provider claude-manual
```

```bash
cd paper && latexmk -pdf main.tex
```

## After the run with a real LLM

1. Run Levels 1–10 and 12 with `--provider groq` ([docs/setup.md](../docs/setup.md)), then `build_tables.py --provider groq`.
2. **Re-read every sentence marked †.** Numbers update by themselves; words such as "fails", "holds", "about ten
   deaths", "13–16 deaths" and the scoreboard (Table 10) do not.
3. Rewrite *The language model* (Section 3) and the first limitation: the "written by hand" warning no longer applies.
4. Level 11 needs no LLM and does not change.

## Before submitting

- Confirm the author list and the venue's rules on AI assistance (the draft has a disclosure section).
- Read PRECEPT 2026 and RPMS 2026 (closest to the hybrid), Chen & Cheng 2026, Zhang et al. 2025 and Chua et al. 2025 in full; check Bhardwaj 2026 (SuperLocalMemory)
  on arXiv.
