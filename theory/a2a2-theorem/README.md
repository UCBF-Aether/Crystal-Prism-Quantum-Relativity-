# A2xA2 Census Theorem — Crew 6051

Finite exact theorem: mutually orthogonal A2 pairs inside E8,
realized as an (A2xA2) x (A2xA2) quadruple, 240 = 6+6+6+6+216,
the mixed roots in 8 sectors of 27 projecting bijectively onto
3x3x3 weight triples (root shadow of 248 = 4x8 + 8x27);
weight-triangle, sector and incidence censuses; global census
1,120 A2 subsystems, 67,200 orthogonal A2xA2 pairs, every pair
completing uniquely to one of 11,200 mutually orthogonal A2
quadruples. Certificate + independent verifier + adversarial
tests. No physics claim; novelty conditional; classical A2/SU(3)
branching theory credited in THEOREM.md.

Standing rule (Cory, 2026-12-27): push to GitHub every time we
solve, same session, with certificate/verifier package.

## Reproduce (Python 3, stdlib only)
```bash
python3 generate_certificate.py   # byte-identical certificate.json
python3 verify_independent.py     # 25/25 PASS, no shared code
python3 test_adversarial.py       # 24/24, corruptions rejected
sha256sum -c manifest.sha256
```
