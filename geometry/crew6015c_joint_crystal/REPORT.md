# Crew 6015C — FCC cuboctahedron / icosahedron joint census, exact

**Grade: EXACT joint census (known mathematics, script-verified) in CPQR
conventions. Ledger untouched (84). No novelty/first claim.**
PREREG.md before run (one post-run refinement disclosed below);
crew6015c.py stdlib only, exact Q(phi) arithmetic (Fraction pairs,
phi^2 = phi+1), floats display-only, ALL EXACT CHECKS PASS, rerun
identical (run.log = run2.log). Conventions: Crew 6013A phi-projection,
Crew 6013C FCC, Crew 6014C shell identifications.

## Headline

The E8 phi-projection does not merely contain cuboctahedron-shaped and
icosahedron-shaped shells — in projection coordinates they are the
canonical sets, literally, by exact set equality:

- **Shell 5 = canonical FCC cuboctahedron** {(±1,±1,0) permutations},
  the FCC nearest-neighbour shell.
- **Shell 10 = phi × cuboctahedron** (same 6 direction lines, phi radius).
- **Shell 8 = ico ∪ ico-alt**, the union of the two canonical
  icosahedron orientations (0,±1,±phi) and (0,±phi,±1) cyclic — 24
  positions, 12 lines, partitioning into exactly those two disjoint
  icosahedral-axes subsets (each 6 lines, all pair cos^2 = 1/5).

## Individual census (asserted known values, all exact)

| solid | V | E | degree | F | tri faces | lines | vertex cos^2 spectrum | line cos^2 |
|---|---:|---:|---:|---:|---:|---:|---|---|
| cuboctahedron (FCC NN) | 12 | 24 | 4 | 14 (8 tri + 6 sq) | 8 | 6 | 0:12, 1/4:48, 1:6 | 0:3, 1/4:12 |
| icosahedron (0,1,phi) | 12 | 30 | 5 | 20 | 20 | 6 | 1/5:60, 1:6 | 1/5:15 |
| icosahedron alt (0,phi,1) | 12 | 30 | 5 | 20 | 20 | 6 | 1/5:60, 1:6 | 1/5:15 |

Norms^2: cuboctahedron 2, icosahedra 2+phi. Min chord^2: 2 and 4.
Antipodal closure exact for all three.

## Joint census (exact)

- **No shared direction lines** in any pairing (cuboct×ico,
  cuboct×ico-alt, ico×ico-alt, E8 shell5×shell8): shared = 0.
  Canonical union: 24 vertices, 12 lines.
- **Cuboctahedron × either icosahedron** (identical census for both
  orientations, and identical again for E8 shell5 × each shell-8
  subset): 144 vertex pairs, 36 line pairs, line cos^2 spectrum
  {7/10−2phi/5: 6, 3/10−phi/10: 12, 1/5+phi/10: 12, 3/10+2phi/5: 6}.
  Closest approach max cos^2 = 3/10+2phi/5 ≈ 0.9472, min angle
  13.2825°. Every vertex on both sides has nearest cross-neighbour
  dot exactly 1+phi — the joint census is vertex-transitive on both
  sides, no vertex is special.
- **Ico × ico-alt**: 36 line pairs, cos^2 {0:6, 2/5−phi/5:12,
  1/5+phi/5:12, 4/5:6}; closest max cos^2 = 4/5, min angle 26.5651°;
  nearest dot 2phi for every vertex.
- **E8 shell5 × shell8 (both icosahedra)**: exactly double the
  single-icosahedron line census (72 line pairs), same closest
  approach 13.2825°, nearest dot 1+phi for all 12 + 24 vertices.

## Common symmetry (signed permutations, full octahedral group of 48)

| set | stabilizer | rotations |
|---|---:|---:|
| cuboctahedron alone | 48 | 24 |
| single icosahedron (signed-perm part) | 24 | 12 |
| cuboctahedron + single icosahedron | 24 | 12 |
| E8 shell 8 alone (both icosahedra) | 48 | 24 |
| E8 shell5 + shell8 | 48 | 24 |

One icosahedron breaks cubic symmetry to a 24-element subgroup; the
pair of orientations together restores the full 48. That is why the
E8 projection can house both crystals at once: it carries both
icosahedral orientations, not one.

## Prior art (credited; no first/only claim)

- Cuboctahedron as FCC NN shell, icosahedron coordinates/spectra:
  standard (Conway & Sloane; Coxeter, Regular Polytopes).
- E8 → H4/icosahedral projection structure, Elser–Sloane
  cut-and-project: known (see Crew 6014C report references).
- Crystallographic restriction: icosahedral symmetry is not a
  periodic-lattice symmetry — the joint census above is a direction-set
  census, not a lattice claim.
- CPQR content is only the joint exact census and the literal
  set-equality identifications in CPQR projection conventions.

## Honest boundaries / disclosures

- Post-run refinement (not preregistered): the literal set-equality
  asserts (shell5 = canonical cuboctahedron, shell10 = phi×cuboct,
  shell8 = ico ∪ ico-alt) were added after the first run showed
  identical cross spectra; then re-run twice, identical. Disclosed
  here and in script comment.
- Symmetry census is over signed permutations only (the cubic frame);
  full icosahedral rotation group (60) is not enumerated — only its
  signed-permutation part (24/12) is counted, as labelled.
- No coefficient derived, no setting removed, 137 remains a position
  count not an alpha derivation, WALLABY loss unchanged, ledger 84.

## Files
- PREREG.md, crew6015c.py, run.log, run2.log, summary.json
