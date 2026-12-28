# The A8×E6 Cross-Incidence Census in E8: Three Intersection Types and One Incidence Operator

Cory Brent — Crystal Prism Quantum Relativity research programme, E8 Structural Atlas, Mission 002

*Computational package:* `theory/a8e6-cross-census/` in https://github.com/UCBF-Aether/Crystal-Prism-Quantum-Relativity- (generator, independent verifier, adversarial suite, certificate; Python standard library only, exact arithmetic throughout). This paper has not been peer reviewed. It makes no priority claim and no physical claim.

## Abstract

The E8 root system contains exactly 960 subsystems of type A8 and exactly 1,120 centralizers of type E6, each family holding 72 roots per member. We determine exactly how every A8 meets every E6. Of the 1,075,200 cross pairs, 80,640 intersect in a root system of type A5 with 30 roots, 725,760 intersect in type A4+A1 with 22 roots, and 268,800 intersect in type A2+A2+A2 with 18 roots, and no other intersection occurs. The degrees are perfectly regular: each A8 has 84, 756, and 280 partners of the three kinds, and each E6 has 72, 648, and 240. The distinct intersection sets number 40,320, 241,920, and 44,800, arising from exactly 2, 3, and 6 pairs each. Each relation is a single orbit of the Weyl group W(E8) on cross pairs. The A5-incidence operator between the two families has rank 785, Gram eigenvalues 6048, 588, and 36 with multiplicities 1, 84, and 700, and singular values 12√42, 14√3, and 6, intertwining the association schemes of the two families and annihilating exactly the eigenspaces the other family cannot see. Every claim is certified by an exact certificate, an independent verifier sharing no code with the generator, and an adversarial suite.

## 1. Introduction

Mission 001 of the E8 Structural Atlas connected the 960 A8 subsystems to the 135 D8 subsystems and found two intersection types. Mission 002 connects the A8 family to the 1,120 E6 centralizers, the chambers of Paper 11. The question is the same and the discipline is the same: do not assume a beautiful pattern, classify every pair by its actual root geometry, and let the computation reveal the structure. The answer is again clean. Three intersection types exhaust all 1,075,200 pairs, the degrees never vary, and the incidence operator between the families has a spectrum built from three singular values.

## 2. The two families

Roots are taken in the standard construction scaled by two, so every root has squared norm 8 and all arithmetic is exact integer arithmetic. The A8 family is the Weyl orbit of a canonical A8 subsystem; its completeness, that 960 is all of them, is the chain identity proved in the A8 census (Crew 6065) and imported here as a named lemma. The E6 family consists of the centralizers of A2 subsystems, the sets of roots orthogonal to an A2; enumerating every A2 subsystem gives 1,120 distinct centralizers of 72 roots each, matching Paper 11. Each root of E8 lies in exactly 288 A8 subsystems and exactly 336 E6 centralizers. The verifier rebuilds both families by different routes, rebuilding the A8 family by orbit under all 240 root reflections and the E6 family by enumerating every A2 subsystem independently. Completeness rests on the chain-counting identity (for A8) and the imported A2-centralizer census (for E6); the orbit computation proves transitivity.

## 3. The cross census

Intersecting every A8 root set with every E6 root set gives sizes 30, 22, and 18 only, with frequencies 80,640, 725,760, and 268,800. Size alone does not name a root system, so every distinct intersection set, all 327,040 of them, was classified by its connected components under the non-orthogonality graph. The component patterns are exactly (30), (20, 2), and (6, 6, 6), with no exceptions. Representatives have ranks 5, 5, and 6, are closed under their own reflections, and have pair-dot censuses matching A5, A4+A1, and A2+A2+A2 respectively. A connected root system with 30 roots and rank 5 is A5; the components of sizes 20, 6, and 2 with the measured ranks are A4, A2, and A1. The classification is therefore geometric, not numerical.

The degrees are regular on both sides. Every A8 meets 84 E6 centralizers in an A5, 756 in an A4+A1, and 280 in an A2+A2+A2. Every E6 meets 72, 648, and 240 A8 subsystems of the three kinds. The distinct intersection sets are fewer than the pairs: 40,320 distinct A5 sets each arise from exactly 2 pairs, 241,920 distinct A4+A1 sets from exactly 3 pairs, and 44,800 distinct A2+A2+A2 sets from exactly 6 pairs. An intersection set therefore remembers its pair up to a small exact multiplicity.

## 4. Orbits and the incidence operator

Each of the three relations is a single orbit of W(E8) acting on cross pairs, verified by orbit computation under simple reflections in the generator and by breadth-first search under a simple system found by backtracking in the verifier. The cross structure is thus Schurian with three relations, the natural two-family analogue of the association schemes inside each family.

Let B be the A5-incidence matrix, with rows indexed by E6 centralizers, columns by A8 subsystems, and entry 1 exactly when the pair intersects in A5. Common A5-neighbour counts depend only on the within-family relation of the pair: on the A8 side they are 84 on the diagonal and 21, 8, 3 for pair intersections of sizes 36, 24, 18; on the E6 side they are 72 on the diagonal and 16, 0, 5, 12 for pair intersections of sizes 40, 24, 20, 12. The zero is worth pausing on: two E6 centralizers meeting in D4 share no A5 partner at all. These counts give the Gram identities BᵀB = 84I + 21A₃₆ + 8A₂₄ + 3A₁₈ and BBᵀ = 72I + 16A₄₀ + 0A₂₄ + 5A₂₀ + 12A₁₂ in the Bose–Mesner algebras of the two families. Feeding in the within-family eigenmatrices, the Gram eigenvalues are 6048 with multiplicity 1, 588 with multiplicity 84, and 36 with multiplicity 700, with nullity 175 on the A8 side and 335 on the E6 side. The operator B has rank 785 and singular values 12√42, 14√3, and 6. It maps each family's scheme into the other's and annihilates exactly the eigenspaces, of dimensions 175 and 335, that have no counterpart across the bridge.

## 5. Verification

The certificate records the roots, simple systems for all 960 A8 subsystems, A2 simple pairs for all 1,120 E6 centralizers, the census, degrees, distinct counts, component patterns, representatives with ranks and pair censuses, orbit sizes, common-neighbour counts, and Gram data. It regenerates byte-identically. The independent verifier shares no code with the generator and passes 35 of 35 checks, recounting all 1,075,200 pairs and reclassifying every distinct intersection. The adversarial suite corrupts the certificate in 25 ways, from dropped subsystems to altered eigenvalues, and every corruption is rejected mathematically; the verifier never reads the manifest hash, so no corruption can hide behind a refreshed checksum.

## 6. Scope

Family completeness and the within-family eigenmatrices are imported as named lemmas from the A8 census, Paper 11, and the E6 association scheme package. Classical A8 and E6 subsystem theory is credited throughout. Whether this explicit cross table has appeared in print is a literature question we leave open; no priority is claimed. Nothing here derives a physical constant or proves any physical theory. The atlas is mathematics first: rooms, roads, and receipts that any researcher can rerun.

## References

- C. Brent, Paper 11: The BERPC Signature Census Theorem, Global Form, 2026. Academia and GitHub package `theory/berpc-paper/`.
- C. Brent, The A8 Census Theorem, 2026. GitHub package `theory/a8-theorem/`; Academia 185026305.
- C. Brent, The Five-Class Association Scheme of E6 Centralizers in the E8 Root System, 2026. GitHub package `theory/e8-e6-association-scheme/`; Academia 185015357.
- C. Brent, The A8×D8 Cross-Incidence Census in E8 (Mission 001), 2026. GitHub package `theory/a8d8-cross-census/`; Academia 185026645.
- J. E. Humphreys, Reflection Groups and Coxeter Groups, Cambridge University Press, 1990.
- N. Bourbaki, Lie Groups and Lie Algebras, Chapters 4–6, Springer, 2002.
- A. Borel and J. de Siebenthal, Les sous-groupes fermés de rang maximum des groupes de Lie clos, Comment. Math. Helv. 23 (1949), 200–221. Maximal-rank subsystems of E8, including A8 and E6xA2.
- Dynkin (1952), classification of regular/maximal semisimple subalgebras; the E8 list (including D8, A8, A7+A1, A5+A2+A1, 2A4, D5+A3, E6+A2, E7+A1) as reproduced in arXiv:1003.5823, appendix; see also de Graaf, arXiv:1004.1972, on Dynkin's classification and its corrections.
- R. W. Carter, Conjugacy classes in the Weyl group, Compositio Math. 25 (1972), 1–59. Conjugacy classes and character table of W(E8) (Frame).
- J. M. Douglass, G. Pfeiffer, and G. Röhrle, On reflection subgroups of finite Coxeter groups, Communications in Algebra 41(7) (2013), 2574–2592, doi:10.1080/00927872.2012.661005; arXiv:1101.5893. Table 5 (W(E8)) already contains the family counts (A8 960, E6 1,120) and the distinct-intersection class sizes (A5 40,320, A1A4 241,920, A2³ 44,800), credited here, not claimed.
- R. Lawther, M. W. Liebeck, and G. M. Seitz, Fixed point spaces in actions of exceptional algebraic groups, Pacific J. Math. 205(2) (2002). Maximal subsystem subgroups of E8 (Prop. 1.1), order-3 centralizers A8 and A2E6 (Prop. 1.2), and double-coset framing for relative position (Prop. 1.3).
- M. W. Liebeck and G. M. Seitz, The maximal subgroups of positive dimension in exceptional algebraic groups, Mem. Amer. Math. Soc. 169, no. 802 (2004). Maximal maximal-rank subgroups of E8, including A8 and A2E6.
