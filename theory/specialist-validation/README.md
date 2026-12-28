# Specialist validation package — Mission 006 (Crew 6073)
Formal completeness theorem (THEOREM.md, hypotheses H1-H4),
assumptions ledger (ASSUMPTIONS.md A1-A7), external scrutiny guide
(SCRUTINY.md: 30-min / 2-hour / full paths, falsifiable predictions
P1-P4, invited questions Q1-Q4), arithmetic validator cross-checking
the Mission 006 and hostile-audit certificates (validate.py, bars
V1-V5), adversarial suite (test_adversarial.py, V6).
Run: python3 validate.py && python3 test_adversarial.py
     python3 build_paper_pdf.py   (needs reportlab; PAPER.pdf)
Stdlib only otherwise. Novelty conditional; no physics claim;
ledger untouched at 84.
