# A1xE7 Global Census Theorem — Crew 6054

Finite exact theorem: all 120 A1xE7 decompositions inside E8 —
one Weyl orbit, pair intersections 60 (D6) / 72 (E6) decided by
the defining roots' inner product, incidence design (each root in
63 blocks, co-incidence 63/36/30), triple census 26/30/40/72, and
unique completion of an E6-sharing pair to a forced third E7.
Certificate + independent verifier + adversarial tests. No physics
claim; novelty conditional; classical A1xE7 theory credited in
THEOREM.md.

Standing rule (Cory, 2026-12-27): push to GitHub every time we
solve, same session, with certificate/verifier package.

## Reproduce (Python 3, stdlib only)
```bash
python3 generate_certificate.py   # byte-identical certificate.json
python3 verify_independent.py     # 21/21 PASS, no shared code
python3 test_adversarial.py       # 22/22, corruptions rejected
sha256sum -c manifest.sha256
```
