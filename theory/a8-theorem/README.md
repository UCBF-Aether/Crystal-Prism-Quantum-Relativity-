# A8 Census Theorem in E8 (Crew 6065)

Exact, independently reproducible census of the maximal A8
subsystems of the E8 root system: 960 subsystems, pair intersections
only A5+A2 (36 roots), A3+A3 (24 roots), or A2+A2+A2 (18 roots),
forming a primitive Schurian rank-4 association scheme with
valencies (1, 84, 315, 560) and multiplicities (1, 84, 175, 700).
Completeness is proved by counting ordered A8 chains
(696,729,600 = 960 x 725,760 ordered bases), with no imported
conjugacy lemma.

## Reproduce

Python 3 standard library only, exact integer/Fraction arithmetic,
no floating point, no sampling.

```sh
python3 generate_certificate.py   # writes certificate.json + manifest
python3 verify_independent.py     # 26/26 PASS, shares no generator code
python3 test_adversarial.py       # 29/29, corruptions rejected
```

The certificate regenerates byte-identically (707,064 bytes, sha256
in manifest.sha256). The verifier never reads the manifest.

## Files

- `THEOREM.md` — statement, proof outline, scope.
- `PREREG.md` — preregistered bars and scratch disclosure.
- `REPORT.md` — grade, headline numbers, verification record.
- `certificate.json` — roots, canonical simples, all 960 subsystems
  with simple systems, censuses, scheme data.
- `generate_certificate.py`, `verify_independent.py`,
  `test_adversarial.py` — generator, independent verifier,
  adversarial suite.
- `generator.log`, `verifier.log`, `adversarial.log` — run logs.

Classical A8 branching (248 = 80 + 84 + 84bar) is prior art,
credited in THEOREM.md. Candidate-new only as an assembled, machine-verified census package and in the complement-recovery formulation; the count 960 and orbital scheme are known in substance. Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics.
