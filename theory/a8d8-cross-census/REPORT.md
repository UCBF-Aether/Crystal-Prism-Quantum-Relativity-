# Report — Mission 001 A8×D8 cross-incidence census (Crew 6066)

## Result

SOLVED as scoped: exact cross-incidence census of the 960 A8 and 135
D8 subsystems of E8. All 129,600 cross pairs intersect in exactly one
of two types — A7'' (56 roots, 8,640 pairs; 8,640 of the 12,960
A7 subsystems of E8, the other class A7' having 4,320) or A4+A3 (32 roots,
120,960 pairs) — both of rank 7. Degrees are perfectly regular
(9/126 per A8, 64/896 per D8), every intersection set is distinct,
each type is a single W(E8) pair-orbit, common A7-neighbour counts
are 3/1/0 (A8 pairs) and 8/0 (D8 pairs), and the A7 incidence
operator has rank 85 with Gram eigenvalues 576¹ and 96⁸⁴, intertwining
the A8 and D8 association schemes of Crews 6065/6064.

## Method and honesty notes

- A short exploratory scratch computation preceded preregistration and
  is disclosed in PREREG.md (sha256 73320716…). All ten bars were then
  re-derived from scratch; no bar changed.
- Generator: integer+spinor roots, canonical closures, Weyl-orbit BFS
  under 8 E8 simple reflections, bitmask intersections, component
  classification of every intersection, union-find pair orbits.
  Certificate 341,329 bytes, sha256 b16c333b…, regeneration
  byte-identical (verified by cmp).
- Independent verifier: lattice-enumerated roots, families rebuilt
  under all 240 root reflections, simples re-closed for all 1,095
  subsystems, set-BFS components, Fraction ranks, pair orbits by BFS
  under all 240 reflections. 27/27 PASS in ~22 s. Never reads the
  manifest.
- Adversarial: 24 corruptions + positive control (see
  adversarial.log).
- Imported, named: family completeness chain identities and
  within-family eigenmatrices from Crews 6064/6065. Classical A8/D8
  theory credited; novelty conditional; no physics claim; ledger
  untouched at 84 for the parent to grade.

## Why it matters for the Atlas

The A8 and D8 censuses were separate room lists. This is a proved
connection between two room families, first computed in this
programme; not located in the searched literature, novelty
conditional: a two-relation Schurian
cross-structure whose incidence operator maps one family's scheme
into the other's and kills exactly the eigenspaces the other family
cannot see (175+700 on the A8 side, 50 on the D8 side). The same
template now applies to A8×E6 and D8×E6 (Missions 002/003), then
triple intersections.
