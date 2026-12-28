# Paper 11 — BERPC Signature Census Theorem: reproduction package

Dependency: Python 3.10+ standard library only (paper PDF rebuild
additionally uses matplotlib). No network, no floats, no RNG.

## Files
- `Paper-11-BERPC-Signature-Census-Theorem.pdf` / `.txt` — the paper
  (9 pages, every page stamped "Paper 11 — Page N of 9").
- `certificate.json` — proof certificate, explicit witnesses for all
  1,120 E6 centralizers and 7,560 D5 subsystems (2.4 MB).
- `manifest.sha256` — SHA-256 of the certificate:
  `01c106a8dc780e264cf957b0fd515b4c106850b327434e0153e9052f52ad6d18`
- `generate_certificate.py` — generator (~15 s, byte-identical rerun).
- `verify_independent.py` — independent verifier, no shared code (~4 s).
- `test_adversarial.py` — 8 manifest-refreshed corruptions + control.
- `THEOREM.md` — theorem statement. `build_paper.py` — PDF renderer.
- `SHA256SUMS` — hashes of all package files above.

## Run
    python3 verify_independent.py
    # expect: 11 PASS lines, ending ALL INDEPENDENT VERIFIER CHECKS PASS
    python3 test_adversarial.py
    # expect: 9/9 adversarial tests pass
    python3 generate_certificate.py && sha256sum -c manifest.sha256
    # expect: certificate.json: OK
    sha256sum -c SHA256SUMS

Published copy: https://github.com/UCBF-Aether/Crystal-Prism-Quantum-Relativity-
under `theory/berpc-theorem`. Status: preprint, not peer reviewed.
Novelty conditional; known Lie counts credited in the paper. The
projection is the coordinate-pair golden-ratio projection pi
(octahedral symmetry), distinct from the classical E8 to H4
icosahedral projection of Elser-Sloane and Moody-Patera.
Mathematics only; no physical claim is made by the theorem.
