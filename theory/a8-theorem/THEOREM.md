# The A8 Census Theorem in E8 (Crew 6065, 2026-12-27)

Exact finite theorem, proved by certificate with an independent
verifier. Classical A8 branching theory is credited. Candidate-new only as an assembled, machine-verified census package and in the complement-recovery formulation; the count 960 and orbital scheme are known in substance.
Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics. The ledger
is untouched; the parent grades.

Roots are x2-scaled: norm^2 = 8, unscaled inner product = scaled/4.
An A8 subsystem is the reflection closure of eight roots whose Gram
matrix is the A8 Cartan pattern (diagonal 8, adjacent -4, else 0);
it has 72 roots. An ordered A8 chain is an ordered 8-tuple of E8
roots with that Gram pattern.

## Statement

1. **Canonical decomposition.** For the explicit simples in the
   certificate, the 240 E8 roots split as 72 (A8) + 168 (complement).
   The complement splits under the A8 reflection action into two
   84-root sectors swapped by the antipodal map — the root-level
   shadow of the classical branching 248 = 80 + 84 + 84bar. The
   orthogonal complement of the A8 is empty. Ordered differences of
   complement roots recover each A8 root with multiplicity exactly
   42.

2. **Global census.** There are exactly **960 A8 subsystems** in E8.
   Proof of completeness with no imported conjugacy lemma: ordered
   A8 chains in E8 number 696,729,600 (counted exactly by state
   aggregation; totals by length 240, 13,440, 362,880, 5,806,080,
   58,060,800, 348,364,800, 1,045,094,400, 696,729,600); one A8
   subsystem owns exactly 725,760 ordered bases; the Weyl orbit of
   the canonical subsystem has 960 elements; and
   960 x 725,760 = 696,729,600, so the orbit already accounts for
   every chain and there is no 961st subsystem. Every root lies in
   exactly 288 subsystems; co-incidence of two roots depends only on
   their inner product: 288 (dot ±8), 72 (dot ±4), 96 (dot 0).

3. **Pair intersections.** Two distinct A8 subsystems intersect in
   exactly one of three types, typed by component sizes and exact
   rank of representatives and transported to all pairs by the
   single-pair-orbit result below, never by size alone:
   - A5 + A2 (36 roots, rank 7): 40,320 unordered pairs;
   - A3 + A3 (24 roots, rank 6): 151,200 unordered pairs;
   - A2 + A2 + A2 (18 roots, rank 6): 268,800 unordered pairs.
   Distinct intersection sets number 40,320 / 151,200 / 44,800
   respectively, so each A2+A2+A2 intersection lies in exactly 6
   subsystem pairs while the other two types determine their pair
   uniquely. Triple intersection censuses against representative
   pairs are in the certificate.

4. **Association scheme.** The 960 subsystems with relations
   (identity, A5+A2, A3+A3, A2+A2+A2 intersection) form a primitive
   Schurian symmetric association scheme of rank 4 (3-class in the
   Bannai–Ito convention), valencies (1, 84, 315, 560). Each
   relation is a single orbit of W(E8) on ordered pairs, of sizes
   960 / 80,640 / 302,400 / 537,600, which forces the intersection
   numbers to be constant. Intersection matrices (rows a, columns b,
   for relation c) are in the certificate; for example the A5+A2
   relation has
   [[0,1,0,0],[1,18,45,20],[0,45,90,180],[0,20,180,360]].
   The first eigenmatrix is
   [[1,84,315,560],[1,24,15,-40],[1,-12,27,-16],[1,0,-9,8]]
   with multiplicities (1, 84, 175, 700), verified exactly against
   the Bose–Mesner algebra equations and orthogonality. Every
   relation graph is connected, so the scheme is primitive.

## Scope

- [KNOWN] A8 maximal subsystem of E8 and the branching
  248 = 80 + 84 + 84bar are classical.
- [CERTIFIED] The counts 960, 696,729,600, 725,760, the intersection
  classification, distinct-set counts, scheme data, eigenmatrix, and
  multiplicities are recomputed from scratch by the generator and
  independently by the verifier (lattice-enumerated roots, different
  chain-count state, union-find pair orbits).
- [CONDITIONAL] Candidate-new only as an assembled, machine-verified census package and in the complement-recovery formulation; the count 960 and orbital scheme are known in substance. Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics. No priority claim.
- No claim about Crystal Prism physics, constants, or cosmology.
