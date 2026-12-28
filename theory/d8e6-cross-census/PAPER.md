# The D8×E6 Cross-Incidence Census in E8: Two Intersection Types and One Incidence Operator

Cory Brent — Crystal Prism Quantum Relativity research programme

*Computational package:* `theory/d8e6-cross-census/` in
https://github.com/UCBF-Aether/Crystal-Prism-Quantum-Relativity-
(generator, independent verifier, adversarial suite, certificate;
Python standard library only, exact arithmetic throughout).
This paper has not been peer reviewed. It makes no priority claim
and no physical claim. It is Mission 003 of the E8 Structural
Atlas, completing the three cross-family bridges between the A8,
D8, and E6 subsystem families.

## Abstract

We classify every intersection between the 135 D8 root subsystems
of E8 and the 1,120 E6 centralizers. Of the 151,200 cross pairs,
exactly 30,240 meet in a D5 root system with 40 roots and exactly
120,960 meet in an A5+A1' root system with 32 roots (the
40,320-member A5+A1 class: 40,320 of the 161,280 A5+A1 subsystems
of E8, the other class A5+A1'' having 120,960;
Douglass–Pfeiffer–Röhrle 2013, Table 5), and no other
intersection occurs. The classification is by connected-component
geometry, exact rank, reflection closure, and pair-dot census,
never by cardinality alone. Degrees are perfectly regular: each
D8 meets 224 E6 centralizers in a D5 and 896 in an A5+A1, while
each E6 meets 27 D8 subsystems in a D5 and 108 in an A5+A1. The
D5 intersections realise all 7,560 D5 subsystems, each from
exactly four pairs, and the A5+A1' intersections take 40,320
distinct root sets, each from exactly three pairs. Each relation
is a single orbit of the Weyl group W(E8) on cross pairs. The
D5-incidence operator has rank 85, Gram eigenvalues 6048 and 288
with multiplicities 1 and 84, and singular values 12√42 and 12√2.
All values are certified by an exact certificate and an
independent verifier sharing no code with the generator.

## 1. Introduction

The E8 root system contains several large families of maximal
root subsystems, and the E8 Structural Atlas programme maps how
these families meet one another. The first bridge classified the
intersections of the 960 A8 subsystems with the 135 D8 subsystems,
and the second bridge classified the intersections of the A8
family with the 1,120 E6 centralizers. This paper completes the
triangle by classifying the intersections of the D8 family with
the E6 family. The result is again strikingly rigid: two
intersection types exhaust all 151,200 pairs, the incidence is
perfectly regular on both sides, and the whole cross-family
network compresses into an incidence operator of rank 85.

## 2. The two families

We work with the 240 roots of E8 scaled by two, so every root has
squared norm 8 and all inner products are integers. A D8
subsystem is a root subsystem of type D8, with 112 roots; there
are exactly 135 of them, a completeness fact imported here as a
named lemma from the ordered-chain census of Crew 6064, where
1,393,459,200 ordered D8 simple chains factor as 135 subsystems
times 10,321,920 ordered bases each. An E6 centralizer is the set
of roots orthogonal to an A2 subsystem; it has type E6 with 72
roots and orthogonal complement A2, and there are exactly 1,120
of them by the census of Paper 11. Each root of E8 lies in
exactly 63 D8 subsystems and exactly 336 E6 centralizers. Both
families are rebuilt from scratch in the computational package,
the D8 family as a Weyl orbit of a canonical subsystem and the
E6 family by enumerating every A2 subsystem, and the independent
verifier rebuilds them by different routes again.

## 3. The intersection census

Intersecting every D8 subsystem with every E6 centralizer gives
151,200 root sets, and their sizes take only two values. Exactly
30,240 intersections have 40 roots and exactly 120,960 have 32
roots. Size alone does not determine type, so every one of the
47,880 distinct intersection sets was decomposed into connected
components under the non-orthogonality graph. Every 40-root
intersection is connected, and a representative has rank 5, is
closed under its own reflections, and has the pair-dot census of
D5. Every 32-root intersection splits into components of 30 and
2 roots, and a representative has rank 6 with the pair-dot census
of A5+A1. The classification is therefore geometric, not
numerical: a D8 room and an E6 room always meet either in a whole
D5 chamber or in an A5 chamber with a single orthogonal root pair
beside it.

The degrees are perfectly regular. Each of the 135 D8 subsystems
meets exactly 224 E6 centralizers in a D5 and the remaining 896
in an A5+A1, while each of the 1,120 E6 centralizers meets
exactly 27 D8 subsystems in a D5 and 108 in an A5+A1. The number
27 is the number of D5 subsystems inside an E6, so every D5
inside an E6 lies in some D8 subsystem, and in fact the 30,240
D5 intersections realise exactly 7,560 distinct root sets, which
is the complete D5 census, each arising from exactly four
D8–E6 pairs. The A5+A1 intersections realise 40,320 distinct
root sets, each arising from exactly three pairs. Each of the two
relations is a single orbit of the Weyl group W(E8) acting on
cross pairs, verified by union-find under simple reflections in
the generator and by breadth-first search under a
backtracking-found simple system in the verifier, so the cross
structure is Schurian with two relations.

## 4. The incidence operator

Let B be the 135 by 1,120 incidence matrix of the D5 relation, so
B records which D8 and E6 rooms share a whole D5 chamber. Two D8
subsystems that meet in 56 roots share exactly 56 common D5
neighbours, and two that meet in 48 roots share exactly 32, while
two E6 centralizers meeting in 40, 24, 20, or 12 roots share
exactly 11, 3, 5, or 9 common D5 neighbours respectively. These
counts are constant on each within-family relation, which gives
the Gram formulas BB^T = 224I + 56A56 + 32A48 on the D8 side and
B^T B = 27I + 11A40 + 3A24 + 5A20 + 9A12 on the E6 side, where
each A_s is the adjacency matrix of the within-family relation of
intersection size s. Reading these formulas against the imported
within-family eigenmatrices, the Gram eigenvalues are 6048 with
multiplicity 1 and 288 with multiplicity 84, with nullity 50 on
the D8 side and 1,035 on the E6 side. The incidence operator
therefore has rank 85 and singular values 12√42 and 12√2. It is a
pleasing echo of the earlier bridges that the rank 85 matches the
A8×D8 bridge exactly, while the top singular value 12√42 matches
the A8×E6 bridge. The operator intertwines the D8 and E6
association schemes and annihilates precisely those eigenspaces
that the other family cannot see, so the 151,200 individual
relationships carry only 85 dimensions of independent
information.

## 5. Verification

The preregistration was frozen before the generator was written,
with an exploratory scratch computation disclosed in it, and all
ten bars passed without modification. The certificate records
the roots, explicit simple systems for all 135 D8 subsystems and
all 1,120 E6 centralizers, the histogram, degrees, distinct
intersection counts, component patterns, representatives with
ranks and pair-dot censuses, orbit sizes, common-neighbour
counts, and the Gram data. It regenerates byte-identically. The
independent verifier shares no code with the generator: it
enumerates the roots from the lattice definition, rebuilds the
D8 family from the certificate simples by orbit under all 240
root reflections (completeness rests on the chain-counting
identity; the orbit computation proves transitivity), rebuilds
the E6 family
by enumerating every A2 subsystem, recounts all 151,200 pairs,
reclassifies every distinct intersection by adjacency breadth
first search, and passes 35 of 35 checks. An adversarial suite
confirms that 25 deliberate corruptions of the certificate are
all rejected mathematically, since the verifier never reads the
manifest hash.

## 6. Scope and conclusion

The D8 and E6 subsystem families themselves are classical, and
their completeness and within-family eigenmatrices are imported
here as named lemmas from the earlier censuses in this programme.
Whether the explicit cross-incidence table, the common-neighbour
counts, and the rank 85 operator have appeared in prior
literature is left conditional; no priority is claimed, and no
physical interpretation is attached to the mathematics. With
this third bridge the three families of the atlas are pairwise
connected by exact, independently verifiable incidence censuses,
and the natural next step is the triple intersections
A8∩D8∩E6, where the three bridges meet. The rooms of E8 are
counted, and now every pairwise bridge among the A8, D8, and E6 families in this programme
in this programme is drawn, measured, and locked down with
receipts anyone can rerun. Cross-incidence tables for the A8,
D8, and E6 families, first computed in this programme; not
located in the searched literature, novelty conditional. (The
E7xA1 and A4xA4 families lie outside this three-family
programme.)

## References

1. C. Brent, Paper 11: The BERPC Signature Census Theorem, Global
   Form, Academia.edu, 2026. The 1,120 E6 centralizers and 7,560
   D5 subsystems.
2. C. Brent, The D8 Census Theorem: All 135 Maximal D8 Subsystems
   of E8, Academia.edu, 2026.
3. C. Brent, The Five-Class Association Scheme of E6 Centralizers
   in the E8 Root System, Academia.edu, 2026.
4. C. Brent, The A8×D8 Cross-Incidence Census in E8, Academia.edu,
   2026. Mission 001.
5. C. Brent, The A8×E6 Cross-Incidence Census in E8, Academia.edu,
   2026. Mission 002.
6. N. Bourbaki, Lie Groups and Lie Algebras, Chapters 4–6,
   Springer. Root systems and subsystems.
7. E. Bannai and T. Ito, Algebraic Combinatorics I, Benjamin/
   Cummings, 1984. Association schemes.
8. A. Borel and J. de Siebenthal, Les sous-groupes fermés de rang
   maximum des groupes de Lie clos, Comment. Math. Helv. 23
   (1949), 200–221. Maximal-rank subsystems of E8, including D8
   and E6xA2.
9. Dynkin (1952), classification of regular/maximal semisimple
   subalgebras; the E8 list (including D8, A8, A7+A1, A5+A2+A1,
   2A4, D5+A3, E6+A2, E7+A1) as reproduced in arXiv:1003.5823,
   appendix; see also de Graaf, arXiv:1004.1972, on Dynkin's
   classification and its corrections.
10. R. W. Carter, Conjugacy classes in the Weyl group,
    Compositio Math. 25 (1972), 1–59. Conjugacy classes and
    character table of W(E8) (Frame).
11. J. M. Douglass, G. Pfeiffer, and G. Röhrle, On reflection
    subgroups of finite Coxeter groups, Communications in
    Algebra 41(7) (2013), 2574–2592,
    doi:10.1080/00927872.2012.661005; arXiv:1101.5893. Table 5
    (W(E8)) already contains the family counts (D8 135, E6
    1,120) and the distinct-intersection class sizes (D5 7,560,
    A5+A1' 40,320), credited here, not claimed.
12. R. Lawther, M. W. Liebeck, and G. M. Seitz, Fixed point
    spaces in actions of exceptional algebraic groups, Pacific
    J. Math. 205(2) (2002). Maximal subsystem subgroups of E8
    (Prop. 1.1), order-3 centralizers A8 and A2E6 (Prop. 1.2),
    and double-coset framing for relative position (Prop. 1.3).
13. M. W. Liebeck and G. M. Seitz, The maximal subgroups of
    positive dimension in exceptional algebraic groups, Mem.
    Amer. Math. Soc. 169, no. 802 (2004). Maximal maximal-rank
    subgroups of E8, including D8 and A2E6.
