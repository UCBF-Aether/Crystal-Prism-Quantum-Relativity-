# Mission 002 — A8 × E6 cross-incidence census in E8

Exact census of how every one of the 960 A8 subsystems of E8 meets
every one of the 1,120 E6 centralizers: 1,075,200 pairs, three
intersection types only (A5 / A4+A1 / A2+A2+A2), regular degrees,
single W(E8) orbits, and the A5-incidence operator with rank 785.

## Reproduce

Python 3 standard library only, exact integer arithmetic.

```sh
python3 generate_certificate.py   # writes certificate.json, ~45 s
python3 verify_independent.py     # independent verifier, 35 checks, ~13 s
python3 test_adversarial.py       # 25 corruptions + positive control
sha256sum -c manifest.sha256
```

The generator rebuilds both families (A8 as a Weyl orbit, E6 as
centralizers of all A2 subsystems), recounts all 1,075,200 pairs,
component-classifies every distinct intersection set, and checks
degrees, distinct counts, pair orbits, common-neighbour counts, and
Gram eigenvalues. The verifier shares no code with the generator:
roots by bounded lattice enumeration, the A8 family rebuilt by orbit
under all 240 root reflections, the E6 family by enumerating every
A2 (completeness rests on the chain-counting identity and the
imported A2-centralizer census; the orbit computation proves
transitivity),
components by adjacency-bitmask BFS, ranks by Fraction elimination,
pair orbits by BFS under a simple system found by backtracking
search. It never reads the manifest, so adversarial corruptions must
be rejected mathematically.

## Files

- `PREREG.md` — frozen bars B1–B10, exploratory scratch disclosed.
- `THEOREM.md` — statement, scope, honesty notes.
- `PAPER.md` / `PAPER.pdf` — standalone paper (PDF rebuilt by
  `build_paper_pdf.py`; binary not pushed to GitHub).
- `REPORT.md` — result and method summary.
- `certificate.json`, `manifest.sha256`, generator/verifier/
  adversarial scripts and logs.

Family completeness and within-family eigenmatrices are imported as
named lemmas from Crew 6065 (A8), Paper 11 / Crew 6023 (E6), and the
E6 scheme package. Classical theory credited; novelty conditional;
no physics claim.
