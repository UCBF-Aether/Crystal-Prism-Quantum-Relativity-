# Report — Mission 002 A8×E6 cross-incidence census (Crew 6067)

## Result

SOLVED as scoped: exact cross-incidence census of the 960 A8
subsystems and 1,120 E6 centralizers of E8. All 1,075,200 cross
pairs intersect in exactly one of three types — A5 (30 roots,
80,640 pairs), A4+A1 (22 roots, 725,760 pairs), or A2+A2+A2
(18 roots, 268,800 pairs) — typed by component classification of
every distinct intersection set, never size alone. Degrees are
regular (84/756/280 per A8; 72/648/240 per E6), distinct
intersection sets number 40,320 / 241,920 / 44,800 arising from
exactly 2 / 3 / 6 pairs, each type is a single W(E8) pair-orbit,
common A5-neighbour counts are constant by within-family relation
(including an exact zero for D4-meeting E6 pairs), and the
A5-incidence operator has rank 785 with Gram eigenvalues
6048¹ / 588⁸⁴ / 36⁷⁰⁰ and singular values 12√42, 14√3, 6.

## Method and honesty notes

- A short exploratory scratch computation preceded preregistration
  and is disclosed in PREREG.md (sha256 7d2ee4bc…). All ten bars
  were then re-derived from scratch; no bar changed.
- Generator: integer+spinor roots, A8 Weyl-orbit BFS, E6 by
  enumerating all A2 centralizers, bitmask intersections, component
  classification of all 327,040 distinct intersection sets,
  union-find pair orbits. Certificate 46,014 bytes, sha256
  5bf38dbc…, regeneration byte-identical (verified by cmp).
- Independent verifier: lattice-enumerated roots, A8 family rebuilt
  by orbit under all 240 root reflections, E6 family by enumerating
  every A2 (completeness rests on the chain-counting identity and
  the imported A2-centralizer census; the orbit computation proves
  transitivity), adjacency-bitmask component BFS, Fraction
  ranks, pair orbits by BFS under a backtracking-found simple
  system. 35/35 PASS in ~13 s. Never reads the manifest. (First
  verifier draft was too slow for the adversarial suite; it was
  rewritten with bitmask/encoded routes before any result was
  recorded, same checks.)
- Adversarial: 25 corruptions + positive control, 26/26, every
  corruption rejected mathematically.
- Imported, named: A8 completeness chain identity (Crew 6065),
  E6 census (Paper 11 / Crew 6023), within-family eigenmatrices
  (Crew 6065, E6 scheme package). Classical theory credited;
  novelty conditional; no physics claim; ledger untouched at 84
  for the parent to grade.

## Why it matters for the Atlas

Mission 001 drew the A8–D8 roads; Mission 002 draws the A8–E6
roads, and they are richer: three relations instead of two, and an
incidence operator of rank 785 that intertwines the A8 and E6
schemes while annihilating exactly the 175- and 335-dimensional
eigenspaces with no counterpart across the bridge. Two of the three
pairwise bridges between the A8, D8, and E6 families now stand;
D8×E6 (Mission 003) and then triple intersections remain.
