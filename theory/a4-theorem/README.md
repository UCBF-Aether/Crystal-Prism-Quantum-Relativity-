# A4 20 Census Theorem — Crew 6045

Finite exact theorem: A4xA4 decomposition of E8 (240 = 20 + 20 +
200), mixed roots as weight pairs (5, 5bar, 10, 10bar per side),
four 50-root sectors, joint-projection bijection, weight censuses,
Petersen graph srg(10,3,0,1) in each 10-orbit, and the global
census of 24,192 A4 subsystems of E8 (2,016 through each root).
Certificate + independent verifier + adversarial tests. No physics
claim; novelty conditional; classical theory credited in
THEOREM.md. The 12,096-decompositions corollary imports classical
A4 conjugacy as a named lemma.

Standing rule (Cory, 2026-12-27): push to GitHub every time we
solve, same session, with certificate/verifier package; then make
a post for the solve.

## Reproduce (Python 3, stdlib only)
```bash
python3 generate_certificate.py   # byte-identical certificate.json
python3 verify_independent.py     # 31/31 PASS, no shared code
python3 test_adversarial.py       # 18/18, corruptions rejected
sha256sum -c manifest.sha256
```
