# Theorem — D8 x E6 cross-incidence census in E8 (Mission 003, Crew 6068)

Let D be the set of all 135 D8 root subsystems of E8 (112 roots
each) and E the set of all 1,120 E6 centralizers (72 roots each;
the orthogonal complement of an A2 subsystem). Family completeness
is imported as named lemmas: the Crew 6064 ordered-chain identity
135 x 10,321,920 = 1,393,459,200 for D8, and the Paper 11 / Crew
6023 A2-centralizer census for E6. Everything below is then proved
by exact finite computation with certificate and independent
verifier; types are determined by connected-component geometry,
exact rank, reflection closure, and pair-dot census, never by
cardinality alone.

1. **Two intersection types.** For every one of the
   135 x 1,120 = 151,200 cross pairs, the intersection D ∩ E is
   either a D5 root system (40 roots, rank 5, one component) for
   exactly 30,240 pairs, or an A5+A1' root system (32 roots,
   components 30+2, rank 6; the 40,320-member A5+A1 class,
   40,320 of the 161,280 A5+A1 subsystems of E8, the other class
   A5+A1'' having 120,960; Douglass–Pfeiffer–Röhrle 2013,
   Table 5) for exactly 120,960 pairs. No other
   intersection occurs.

2. **Regular degrees.** Every D8 meets exactly 224 E6 centralizers
   in a D5 and 896 in an A5+A1. Every E6 meets exactly 27 D8
   subsystems in a D5 (its 27 D5 subsystems, each lying in a D8)
   and 108 in an A5+A1. Root incidence is 63 per root on the D8
   side and 336 on the E6 side.

3. **Distinct intersections.** The 30,240 D5 intersections take
   exactly 7,560 distinct root sets — the full D5 census of Paper
   11 — each arising from exactly 4 pairs. The 120,960 A5+A1'
   intersections take exactly 40,320 distinct root sets, each
   arising from exactly 3 pairs.

4. **Schurian.** Each of the two cross relations is a single
   W(E8) orbit on cross pairs, of sizes 30,240 and 120,960.

5. **Incidence operator.** Let B be the 135 x 1,120 incidence
   matrix of the D5 relation. Common D5-neighbour counts are
   constant on within-family relations: on the D8 side 224
   (diagonal), 56 for pairs meeting in 56 roots, 32 for pairs
   meeting in 48; on the E6 side 27 (diagonal), 11 / 3 / 5 / 9
   for pairs meeting in 40 / 24 / 20 / 12 roots. Hence, with A_s
   the within-family relation matrices,
   BB^T = 224I + 56A56 + 32A48 and
   B^T B = 27I + 11A40 + 3A24 + 5A20 + 9A12.
   Via the imported within-family eigenmatrices (Crew 6064 D8
   scheme; E6 association scheme package), the Gram eigenvalues
   are 6048 (multiplicity 1) and 288 (multiplicity 84), with
   nullity 50 on the D8 side and 1,035 on the E6 side. The
   incidence operator has rank 85 and singular values 12√42 and
   12√2; it intertwines the D8 and E6 schemes and annihilates
   exactly the eigenspaces the other family cannot see.

Scope: classical D8/E6 subsystem theory is credited; novelty of
the explicit cross table is conditional (no prior table located is
not proof of first); no physical claim is made. This completes
the three bridges of the E8 Structural Atlas (A8xD8, A8xE6,
D8xE6).
