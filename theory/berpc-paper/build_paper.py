#!/usr/bin/env python3
"""Render Paper 11 TXT to a stamped PDF. Dependency: matplotlib only.
Every page footer: 'Paper 11 — Page N of M' bold navy, bottom centre."""
import textwrap
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
SRC = HERE / "Paper-11-BERPC-Signature-Census-Theorem.txt"
OUT = HERE / "Paper-11-BERPC-Signature-Census-Theorem.pdf"
NAVY = "#0b2a5b"

lines = []
for raw in SRC.read_text().splitlines():
    s = raw.rstrip()
    if s.startswith("PAPER 11"):
        lines.append(("title", s)); continue
    if s.isupper() and len(s) > 3 and not s.startswith(" "):
        lines.append(("head", s)); continue
    if s.startswith("    "):
        lines.append(("mono", s)); continue
    if not s:
        lines.append(("blank", "")); continue
    lines.append(("body", s))

# join body paragraphs already wrapped in source; keep as-is
PER_PAGE = 44
pages = [lines[i:i+PER_PAGE] for i in range(0, len(lines), PER_PAGE)]
total = len(pages)
with PdfPages(OUT) as pdf:
    for n, page in enumerate(pages, 1):
        fig = plt.figure(figsize=(8.27, 11.69))
        y = 0.94
        for kind, s in page:
            if kind == "blank":
                y -= 0.012; continue
            if kind == "title":
                fig.text(0.5, y, s, ha="center", fontsize=13, weight="bold",
                         color=NAVY, family="serif"); y -= 0.030
            elif kind == "head":
                y -= 0.008
                fig.text(0.08, y, s, fontsize=11.5, weight="bold",
                         color=NAVY, family="serif"); y -= 0.026
            elif kind == "mono":
                fig.text(0.10, y, s, fontsize=9.5, family="monospace"); y -= 0.020
            else:
                fig.text(0.08, y, s, fontsize=10.5, family="serif"); y -= 0.0205
        fig.text(0.5, 0.035, f"Paper 11 — Page {n} of {total}",
                 ha="center", fontsize=11, weight="bold", color=NAVY,
                 family="serif")
        pdf.savefig(fig); plt.close(fig)
print(f"wrote {OUT.name}: {total} pages")
