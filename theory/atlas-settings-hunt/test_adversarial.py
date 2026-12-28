#!/usr/bin/env python3
"""Adversarial tests: claim language, circularity, scope honesty."""
import re, sys

paper = open("PAPER.md").read()
post = open("POST.txt").read()
report = open("REPORT.md").read()
prereg = open("PREREG.md").read()
fails = []
def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

check("post <= 4000 chars", len(post) <= 4000)
for nm, txt in [("paper", paper), ("post", post), ("report", report)]:
    low = txt.lower()
    check(f"{nm}: no alpha derivation claim",
          "derive alpha" not in low and "derived alpha" not in low
          and "alpha is derived" not in low)
    check(f"{nm}: no first claim",
          "first ever" not in low and "we are first" not in low)
    check(f"{nm}: rhyme/fit verdict present",
          "rhyme" in low and "fit" in low)
check("paper: circularity flagged", "136/240" in paper
      and "definition" in paper)
check("paper: null controls stated", "null" in paper.lower()
      and "random" in paper.lower())
check("paper: DOI frozen Atlas", "10.5281/zenodo.25718183" in paper)
check("prereg: amendment disclosed", "Amendment" in prereg)
check("report: ledger 84", "Ledger remains 84" in report)
check("report: no discovery verdict", "No discovery" in report)
# No expression in paper may use a non-Atlas integer as a bare atom claim:
# spot-check the seductive 137+1/28 is labelled rhyme in report.
check("137+1/28 labelled rhyme", "137 + 1/28" in report
      and "Rhyme, not derivation" in report)
print("\nALL PASS" if not fails else f"FAILURES {fails}")
sys.exit(1 if fails else 0)
