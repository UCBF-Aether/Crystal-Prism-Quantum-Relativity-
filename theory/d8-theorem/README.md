# D8 Census Theorem in E8 (Crew 6064)

Exact, independently reproducible census of the maximal D8
subsystems of the E8 root system: 135 subsystems, pair intersections
only A7 (56 roots) or D4xD4 (48 roots), forming a primitive Schurian
rank-3 association scheme whose A7 graph is SRG(135,64,28,32).
Completeness is proved by counting ordered D8 simple chains
(1,393,459,200 = 135 x 10,321,920 ordered bases), with no imported
conjugacy lemma.

## Reproduce

Python 3 standard library only, exact integer/Fraction arithmetic,
no floating point, no sampling.

```sh
python3 generate_certificate.py   # writes certificate.json + manifest
python3 verify_independent.py     # 37/37 PASS, shares no generator code
python3 test_adversarial.py       # 25/25, corruptions rejected
```

The certificate regenerates byte-identically (157,910 bytes, sha256
in manifest.sha256). The verifier never reads the manifest.

## Files

- `THEOREM.md` — statement, proof outline, scope.
- `PREREG.md` — preregistered bars and scratch disclosure.
- `REPORT.md` — grade, headline numbers, verification record.
- `certificate.json` — explicit simples, all 135 subsystems with
  simple systems, censuses, scheme data.
- `generate_certificate.py`, `verify_independent.py`,
  `test_adversarial.py` — generator, independent verifier,
  adversarial suite.
- `generator.log`, `verifier.log`, `adversarial.log` — run logs.

Classical D8/spinor branching (248 = 120 + 128) is prior art,
credited in THEOREM.md. Candidate-new only as an assembled, machine-verified census package and in the spinor-recovery/triple-census formulations; the count 135, the scheme and SRG(135,64,28,32) are known. Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics.
