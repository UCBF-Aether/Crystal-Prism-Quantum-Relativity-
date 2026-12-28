# Staircase Overlay Chord Theorem — Crew 6037

Finite exact theorem: the E_n staircase (E0..E8; E1/E2 are
CPQR-convention abelian steps, not Seiberg E1/E2; the staircase
is already mapped in del Pezzo, M-theory, and GUT contexts)
overlaid in one
ambient E8 — entry layers determined by simple-root coefficient
support, full 28,680-chord census by entry layer and inner
product, and the intersection classification of all 120 E7 and
1,120 E6 translates, including the four relative positions of two
A2 subsystems. Certificate + independent verifier + adversarial
tests. No physics claim; novelty conditional; known mathematics
credited in THEOREM.md.

Standing rule (Cory, 2026-12-27): push to GitHub every time we
solve, same session, with certificate/verifier package.

## Reproduce (Python 3, stdlib only)

```bash
python3 generate_certificate.py   # byte-identical certificate.json
python3 verify_independent.py     # 20/20 PASS, no shared code
python3 test_adversarial.py       # 13/13, corruptions rejected
sha256sum -c manifest.sha256
```

Files: THEOREM.md (statement), REPORT.md, PREREG.md,
certificate.json, manifest.sha256, generate_certificate.py,
verify_independent.py, test_adversarial.py, logs.
