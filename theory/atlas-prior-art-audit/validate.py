#!/usr/bin/env python3
"""Check audit package completeness and count consistency."""
from pathlib import Path
import re, sys
H=Path(__file__).resolve().parent
need=["PREREG.md","REPORT.md","CLAIM_TABLE.md","SEARCH_LOG.md","CITATIONS.md",
"RECOMMENDED_WORDING.md","PAPER.md","README.md","build_paper_pdf.py"]
ok=True
for n in need:
    e=(H/n).exists() and (H/n).stat().st_size>200
    print(("PASS" if e else "FAIL"),n); ok&=e
parts=list((H/"parts").glob("*.md")); print("PASS parts=5" if len(parts)==5 else "FAIL parts"); ok&=len(parts)==5
exp={"CLASSICAL/KNOWN":40,"KNOWN IN SUBSTANCE":57,"CANDIDATE-NEW AS STATED":33,
"CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED":35,"UNRESOLVED":11,"OVERCLAIMED/NEEDS CORRECTION":18}
assert sum(exp.values())==194
for doc in ["REPORT.md","PAPER.md","CLAIM_TABLE.md"]:
    t=(H/doc).read_text()
    for k,v in exp.items():
        # PAPER uses prose numbers; check table docs numerically, paper by total
        if doc!="PAPER.md":
            good=bool(re.search(rf"{re.escape(k)} \| {v}\b",t))
            print(("PASS" if good else "FAIL"),doc,k,v); ok&=good
    print(("PASS" if "194" in t else "FAIL"),doc,"total 194"); ok&="194" in t
ct=(H/"CLAIM_TABLE.md").read_text()
for token in ["10.1080/00927872.2012.661005","TFPT","negative"]:
    good=token.lower() in ct.lower(); print(("PASS" if good else "FAIL"),"claim table token",token); ok&=good
print("ALL PASS" if ok else "FAILURES PRESENT"); sys.exit(0 if ok else 1)
