# Fiber Classification + Shell Incidence + Coherent-Configuration Theorem (Crew 6031)

SOLVED as scoped: exact finite theorem with proof certificate, independent
verifier, and adversarial suite. Novelty conditional, known theory credited,
no physics claim.

- Fibers: 60 D8 singletons + 64 spinor doublets (within-fiber inner product
  exactly +1) + 13 D8 quartets; dropped-pair proof, no mixed fibers.
- Octahedral 48-action orbits are exactly the 12 shells; shell incidence
  tensor 77x12x12, reciprocity, reconstructs 9,316 unweighted / 28,538
  weighted pairs.
- The 77 squared-distance relations are NOT an association scheme
  (70 of 77 have nonconstant intersection numbers; explicit counterexample
  with counts 0 vs 4).
- Correct structure: the 587 ordered pair orbitals form a coherent
  configuration, intersection numbers constant, verified exhaustively.

## Reproduce (Python 3.10+ standard library only)

```bash
python3 generate_certificate.py
python3 verify_independent.py
python3 test_adversarial.py
sha256sum -c manifest.sha256
```

Expected: verifier ALL CHECKS PASS; adversarial 12/12.

## Push rule

Cory, 2026-12-27: push to GitHub every time we solve. Every graded
SOLVED/DERIVED/VERIFIED/CONSTRUCTED result is pushed in the same session it
is graded, with its certificate/verifier package, and the SOLVED index row
updated.
