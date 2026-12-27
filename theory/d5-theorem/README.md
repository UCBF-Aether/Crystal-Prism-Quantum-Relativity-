# D5 / 27-Lines Census Theorem — Crew 6042

Finite exact theorem: the 27 minuscule E6 weights (27 lines on a
cubic surface) realized inside E8 as projections of the 162 mixed
roots of E6xA2 — bijection to the 27 D5 subsystems of E6 (completeness
by independent backtracking enumeration), Schlaefli graph
srg(27,16,10,8), 45 tritangent triples, 72 sixes, 36 double sixes,
branching 27 = 1+16+10. Certificate + independent verifier +
adversarial tests. No physics claim; novelty conditional; classical
theory credited in THEOREM.md.

Standing rule (Cory, 2026-12-27): push to GitHub every time we
solve, same session, with certificate/verifier package.

## Reproduce (Python 3, stdlib only)
```bash
python3 generate_certificate.py   # byte-identical certificate.json
python3 verify_independent.py     # 38/38 PASS, no shared code
python3 test_adversarial.py       # 15/15, corruptions rejected
sha256sum -c manifest.sha256
```
