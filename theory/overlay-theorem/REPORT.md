# Crew 6037 — Staircase overlay chord theorem

Date: 2026-12-27. Preregistration frozen before compute (PREREG.md;
Crew 6014B/6013B census values are prior inputs, re-derived here).

**Grade: SOLVED as scoped** — finite exact theorem (staircase
overlay entry-layer chord census + E7/E6 translate intersection
classification) with proof certificate, independent verifier, and
adversarial suite. All 9 preregistered bars pass. Novelty
conditional; known staircase/subsystem mathematics credited; no
physics claim; ledger untouched (parent grades).

## What is new beyond Crew 6014B's census

- **T2 entry mechanism:** entry layer = smallest step whose node
  set contains the root's simple-root coefficient support, all 240
  roots, two independent routes. Antipodal map preserves layer,
  which proves the +1/-1 symmetry of every chord cell.
- **T6 four relative positions:** two A2 subsystems in E8 have
  exactly four relative positions (shared roots, span dimension,
  6x6 cross-dot census), each determining the E6-translate
  intersection: A3->D5 (40), A4->A4 (20), D4->D4 (24),
  A2xA2->A2xA2 (12), with pair counts 45,360 / 362,880 / 151,200 /
  67,200. Generated-subsystem counts certified on representatives.
- Theorem-standard package: certificate with explicit witnesses
  (step root sets, entry layers, chord cells, 1,120 A2 witness
  pairs, translate tables), byte-identical regeneration,
  independent verifier (lattice-definition roots, support entry,
  bitmask intersections, Schur span dimension) 20/20 PASS,
  adversarial 13/13.

## Headline numbers (all exact, in certificate)

Entry layers 2,2,4,12,20,32,54,114; chords by smallest algebra
step 28/162/590/1,776/5,319/20,805 (sum 28,680); chords with
overlay multiplicity 40,109; E7 translates 120, intersections
60 (D6) x3,780 / 72 (E6) x3,360 by defining-root |dot|;
E6 translates 1,120, intersections 40/24/20/12 as above;
canonical-vs-translate distributions for E3..E8.

## Files

PREREG.md, THEOREM.md, REPORT.md, README.md, certificate.json
(81,935 bytes), manifest.sha256, generate_certificate.py,
verify_independent.py, test_adversarial.py, generator.log,
verifier.log, adversarial.log. Python 3 stdlib only.
Reproduce: `python3 generate_certificate.py` (byte-identical),
`python3 verify_independent.py`, `python3 test_adversarial.py`.

## Honest boundary

Exact geometry of known root systems overlaid in one ambient E8.
CPQR content is the staircase identification/convention (incl.
CPQR-convention abelian steps E1/E2 (not Seiberg E1/E2):
E1=U1, E2=U1xU1 span-vs-algebra distinction). The E_n staircase
is already mapped in del Pezzo, M-theory, and GUT contexts. The 19,033 overlay
chord ledger of Crew 6013B is a different count and is not
asserted here. No step coupling, no physical claim.
