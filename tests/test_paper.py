"""The paper's numbers must come from the result files, and the documents must not link to missing files."""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent


def test_every_number_in_the_paper_has_a_source():
    subprocess.run([sys.executable, str(ROOT / "paper" / "build_tables.py")], check=True)
    defined = set(re.findall(r"@namedef\{v@([^}]+)\}", (ROOT / "paper" / "generated" / "values.tex").read_text()))
    text = "".join((ROOT / "paper" / f).read_text() for f in ("main.tex", "body_method.tex"))
    used = set(re.findall(r"\\V\{([^}]+)\}", text))
    assert used and used <= defined, used - defined


def test_citations_exist():
    text = "".join((ROOT / "paper" / f).read_text() for f in ("main.tex", "body_method.tex"))
    cited = {k.strip() for group in re.findall(r"\\cite[pt]?\{([^}]+)\}", text) for k in group.split(",")}
    assert cited <= set(re.findall(r"@\w+\{([^,]+),", (ROOT / "paper" / "refs.bib").read_text()))


def test_relative_links_in_documents_work():
    broken = []
    for doc in ROOT.rglob("*.md"):
        if any(part.startswith(".") or part == "runs" for part in doc.relative_to(ROOT).parts):
            continue
        for target in re.findall(r"\]\(([^)#\s]+)", doc.read_text()):
            if "://" not in target and not target.startswith("mailto:") and not (doc.parent / unquote(target)).exists():
                broken.append(f"{doc.relative_to(ROOT)} -> {target}")
    assert not broken, broken
