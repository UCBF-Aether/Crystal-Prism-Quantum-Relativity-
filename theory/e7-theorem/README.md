# E7 56 Representation Census Theorem — Crew 6040

Finite exact theorem: the 56 minuscule E7 weights realized inside
E8 as projections of the 112 mixed roots — full censuses, Weyl
transitivity, 28 orthogonal E6 sets pairwise meeting in D5,
branching 1+27+27+1 and 12+32+12, Gosset graph parameters.
Certificate + independent verifier + adversarial tests. No physics
claim; novelty conditional; classical theory credited in THEOREM.md.

Standing rule (Cory, 2026-12-27): push to GitHub every time we
solve, same session, with certificate/verifier package.

## Reproduce (Python 3, stdlib only)
```bash
python3 generate_certificate.py   # byte-identical certificate.json
python3 verify_independent.py     # 31/31 PASS, no shared code
python3 test_adversarial.py       # 12/12, corruptions rejected
sha256sum -c manifest.sha256
```
