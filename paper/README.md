# Paper

`main.pdf` is the full version (source: `main.tex`, `body_method.tex`). `short/main.pdf` is the workshop version in simple English: 7 pages in ACM format,
anonymous for double-blind review. Both share `generated/`, `scoreboard.tex` and `refs.bib`.

No result number in the tables or in the text's comparisons is typed by hand: `build_tables.py` reads
`results/level_*/tables/*.json` and writes `generated/`. The document fails to compile if a number is missing.

```bash
python paper/build_tables.py --provider claude-manual
```

```bash
cd paper && latexmk -pdf main.tex && cd short && latexmk -pdf main.tex
```

The short version needs the TeX packages `texlive-publishers`, `texlive-fonts-extra` and `texlive-plain-generic`.

## Which numbers come from where

- **Real models** (Section 8, Table 3): `results/level_12/tables/hybrid.local-*.json`, `results/level_13/tables/robustness.local-*.json`.
- **Ideal reader**, marked †: the `*.claude-manual.json` files.
- To add a model: run Level 12 with it, add its name to `REAL` in `build_tables.py`, and re-read Section 8. Numbers update by
  themselves; words such as "holds" and the scoreboard (`\NREG`, `\NHOLD`) do not.

## Before submitting

- Fill in the affiliations in `short/main.tex` (marked TODO, invisible while the paper is anonymous).
- Confirm the venue's rules on AI assistance (the draft has a disclosure section).
- Read PRECEPT 2026 and RPMS 2026 (closest to the hybrid), Chen & Cheng 2026, Zhang et al. 2025 and Chua et al. 2025 in full; check Bhardwaj 2026 (SuperLocalMemory)
  on arXiv.
