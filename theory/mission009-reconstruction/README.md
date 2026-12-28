# Mission 009: Reconstruction

Deterministic engine reconstructing the W(E8) orbit of an admissible
A8/D8/E6 triple from signature, triple type, and one separator bit.

Run:
  python3 reconstruct.py --demo-orbit 4
  python3 reconstruct.py input.json --witness
Input JSON: {"A_roots":[...72 indices...],"D_roots":[...112...],
"E_roots":[...72...]} under the fixed root ordering in reconstruct.ROOTS.

Verify:
  python3 generate_certificate.py   # regenerates table/certificate
  python3 verify_independent.py     # independent, imports no labels
  python3 test_adversarial.py       # 17 cases

Python 3 standard library only (reportlab only to rebuild PAPER.pdf).
Novelty conditional per Crew 6074 audit; no physics claim.
