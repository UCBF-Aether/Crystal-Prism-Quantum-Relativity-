# Crew 6052 — sharper gate + MC likelihood stack (frozen blind design)
CONSTRUCTED frozen packet, bar PASS, NOT SOLVED (no new blind scored).
Sharper gate SGD (D fade 1->2e14 Msun vs old 1->3e14), MC log-q
likelihood stack estimator, simulation-priced n=90 blind design.
Reproduce: `python3 crew6052.py` (stdlib only; reads seen-sample
tables from ../crew6043_hsc and ../crew6038_groups in this repo
layout — in the GitHub snapshot those inputs are not included, so
the seen diagnostic needs the full theory tree; simulations and
design are as frozen in PREREG.md/design.json). ~70 s runtime.
Files: PREREG.md (frozen + addenda), REPORT.md, design.json,
summary.json, run.log. WALLABY loss stands; ledger untouched.
