# Crew 6014C — FCC/E8 joint geometry: projection crystal alignment, exact search

**Grade: EXACT joint census/alignment search (known mathematics, script-verified)
in CPQR conventions. Ledger untouched (84).** PREREG.md before run (one
correction + one post-run refinement disclosed below); crew6014c.py stdlib
only, ALL EXACT CHECKS PASS, rerun identical (run.log = run2.log).
Conventions: Crew 6013A phi-projection, Crew 6013C FCC. Every equality,
count, and coincidence is exact in Q(phi); floats only as alignment
candidate prefilter (max noncandidate cos^2 = 0.996173, gap to 1 is
~0.004, far above float error), every claimed coincidence exact-verified,
best frames fully exact-rescored with no float prefilter.

## The headline, exact

The CPQR phi-projection direction set contains **both** crystals at once:

- **FCC nearest-neighbour cuboctahedron, exactly** — shells 5 and 10
  (12 positions each) have exact cos^2 spectrum {0, 1/4, 1}, identical to
  the FCC NN cuboctahedron reference. Same 6 direction lines at two
  phi-related radii (6013A ladder 5→10).
- **Icosahedral axes, exactly** — shell 8 (24 positions, 12 lines)
  partitions into **two disjoint icosahedron-axes subsets** (6 lines
  each, all pair cos^2 = 1/5). No other icosa-axes subset exists in the
  full direction set.
- **Cube + octahedron, exactly** — shells 1/9 are cubes (8 positions),
  shells 2/3/6/11 are octahedra (6 positions, the coordinate axes at
  four radii).
- Unique-direction census: 68 antipodal lines collapse to **49 unique
  directions** = 3 axes (shells 2,3,6,11) + 4 cube diagonals (1,9) +
  6 cuboctahedron NN (5,10) + 12 + 12 + 12 irrational directions
  (shells 4, 7, 8). The 13 rational directions are exactly FCC
  axes + NN + body diagonals; the other 36 are irrational.

## Alignment search (cubic frames with axes on E8 directions, exhaustive)

- Weighted by radial multiplicity: 258 orthogonal line pairs, 136 cubic
  frames, scores {8: 24, 16: 48, 32: 64} of 37 FCC primitive direction
  lines (types norm^2<=6).
- Unique directions: **10 cubic frames total. Exactly one is optimal:
  the identity coordinate frame**, scoring **13/37** — all 3 axes, all
  6 NN, all 4 body diagonals, zero (2,1,0), zero (2,1,1). The other
  9 frames score 5 each. Across all frames, (2,1,1) coincidences = 0;
  (2,1,0) max = 2 (in a non-optimal frame).
- Identity frame rationality: 64/136 positions, 32/68 lines, 13/49
  unique directions are rational (FCC-lattice directions), precisely
  shells 1,2,3,5,6,9,10,11; shells 4,7,8 directions are all irrational.
- Scope: exhaustive over cubic frames whose axes lie on projected E8
  direction lines; not a continuous SO(3) optimization. Within that
  scope the CPQR projection coordinates are already optimally aligned
  to the FCC crystal, and the alignment captures exactly the rational
  13 directions — the icosahedral/irrational 36 do not align.

## Polyhedral subset search (exact cos^2 patterns, backtracking)

| direction set | lines | cuboctahedron subsets | icosa-axes subsets | cube-diagonal subsets |
|---|---:|---:|---:|---:|
| E8 projection, unique | 49 | **1** | **2** | **1** |
| E8 projection, weighted lines | 68 | 64 (=2^6 shell 5/10 swaps) | 2 | 16 (=2^4 shell 1/9 swaps) |
| FCC primitive dirs, norm^2<=6 | 37 | 1 | 0 | 1 |
| FCC primitive dirs, norm^2<=10 | 61 | 1 | 0 | 1 |

FCC side is a bounded search (stated as bounded): within primitive
directions of norm^2<=10 the FCC direction set contains its cuboctahedron
and cube diagonals but no icosahedral-axes subset. The E8 projection
contains all three, each essentially uniquely.

## Section and coordinate projection (before phi-projection)

- **Section:** each of the 56 coordinate triples contains exactly 12 E8
  roots, one dot spectrum cos^2 {0:12, 1/4:48, 1:6} — the D3=A3=FCC
  cuboctahedron root system inside E8. Incidence: 112 D8-type roots lie
  in 6 triples each (56x12=672), 128 spinor roots in none.
- **Coordinate projection** onto any coordinate 3-plane (all 56 verified
  identical census): 240 roots -> **27 image points** = origin (mult 40)
  + 6 axis points (mult 10) + 12 edge points (mult 1) + 8 body points
  (mult 16). Parity split exact: 19 even-sum points carrying the 112
  D8 roots (FCC sublattice points in the box), 8 odd-sum points carrying
  the 128 spinor roots (body-centre coset). Coordinate projection alone
  gives FCC + coset (BCC-type bounded set); the phi-projection is what
  separates cuboctahedron and icosahedron into distinct shells.

## Shell spectra (exact cos^2, identification only on exact match)

| shell | positions | exact identification |
|---:|---:|---|
| 1, 9 | 8 | cube |
| 2, 3, 6, 11 | 6 | octahedron (axes) |
| 5, 10 | 12 | cuboctahedron = FCC NN |
| 8 | 24 | no single reference match; two icosahedra (subset search) |
| 4, 7 | 24 | no reference match; 6 distinct cos^2, no orthogonal pairs |

Shell 8 cos^2 values {0, 0.076393, 0.2, 0.523607, 0.8, 1} (rounded
display; exact Q(phi) in script). Shells 4/7 values are irrational with
near-zero minima (0.002514 / 0.000735) — close to orthogonal, never exact.

## Prior art (credited; no first/only claim)

- D3 = A3 = FCC lattice, cuboctahedron minimal shell: standard
  (Conway & Sloane; https://errorcorrectionzoo.org/c/dthree).
- A3 embeds in E8 with orthogonal complement D5: embedding classification
  (http://gaetan.chenevier.perso.math.cnrs.fr/articles/weyl_orbits_of_embeddings.pdf).
- E8 folds/projects to two phi-scaled H4 600-cells, icosahedral
  structure in projection: known (https://arxiv.org/html/2311.01486v1);
  Elser–Sloane cut-and-project quasicrystals likewise.
- Crystallographic restriction: 5-fold/icosahedral symmetry cannot be a
  periodic-lattice symmetry — the exact sense in which the 36 irrational
  directions cannot join the FCC alignment.
- CPQR content here is only the joint exact census/alignment search in
  CPQR projection conventions and the counts it produces. Absence of
  these exact counts in the searched prior art is not proof of first.

## Honest boundaries / disclosures

- Preregistration correction: cube-diagonal pair cos^2 is 1/9 (cos=1/3);
  PREREG.md originally said cos^2=1/3. Corrected in script, disclosed in
  PREREG amendment. First script run also had an icosa/dodeca reference
  construction bug (all permutations vs cyclic: 24/32 vertices), caught
  by the count assert and fixed before any result was recorded.
- Post-run refinement (not preregistered): unique-direction dedupe
  (Leg 7) added after first run showed duplicate directions across
  shells inflating weighted counts. Both versions reported; exact either
  way.
- Alignment scope is axis-on-E8-direction cubic frames, not continuous
  SO(3); FCC subset search bounded at norm^2<=10. Projection drops the
  fourth coordinate pair by CPQR convention (6013A), stated as such.
- 137 remains a position count, not an alpha derivation. No coefficient
  derived, no setting removed, WALLABY loss unchanged, ledger 84.

## Files

- `crew6014c.py` — standalone exact script (stdlib only, ~31 s)
- `PREREG.md` — preregistration + disclosed amendment
- `alignment.json` — machine-readable results of all legs
- `run.log`, `run2.log` — identical reruns, ALL EXACT CHECKS PASS
