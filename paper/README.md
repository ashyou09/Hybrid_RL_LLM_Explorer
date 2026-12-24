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

## Which numbers come from where

- **Real models** (Section 8, Table 3): `results/level_12/tables/hybrid.local-*.json`, `results/level_13/tables/robustness.local-*.json`.
- **Ideal reader**, marked †: the `*.claude-manual.json` files.
- To add a model: run Level 12 with it, add its name to `REAL` in `build_tables.py`, and re-read Section 8. Numbers update by
  themselves; words such as "holds" and the scoreboard (`\NREG`, `\NHOLD`) do not.

## Before submitting

- Confirm the author list and the venue's rules on AI assistance (the draft has a disclosure section).
- Read PRECEPT 2026 and RPMS 2026 (closest to the hybrid), Chen & Cheng 2026, Zhang et al. 2025 and Chua et al. 2025 in full; check Bhardwaj 2026 (SuperLocalMemory)
  on arXiv.
