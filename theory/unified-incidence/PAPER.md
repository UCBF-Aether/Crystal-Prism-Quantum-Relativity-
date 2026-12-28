# The Unified Incidence Algebra of the A8, D8, and E6 Families in E8

Cory Brent — Crystal Prism Quantum Relativity research programme

*Computational package:* `theory/unified-incidence/` in
https://github.com/UCBF-Aether/Crystal-Prism-Quantum-Relativity-
(generator, independent verifier, adversarial suite, certificate;
exact integer arithmetic throughout). This paper has not been peer
reviewed. It makes no priority claim and no physical claim.

## Abstract

We place the 960 A8 subsystems, 135 D8 subsystems, and 1,120 E6
centralizers of the E8 root system on one set of 2,215 points and
colour every ordered pair by the families of its endpoints and the
size of their intersection. Exactly 26 colours occur, they partition
all 2,215² ordered pairs, and each colour class is a single orbit of
the Weyl group W(E8), verified exhaustively relation by relation.
The 26 relations therefore form a Schurian coherent configuration of
rank 26 whose diagonal blocks are the three family association
schemes and whose off-diagonal blocks are the three cross-incidence
bridges. The family eigenspace multiplicities — A8 (1, 84, 175, 700),
D8 (1, 84, 50), E6 (1, 35, 84, 700, 300). Each family permutation module contains a common irreducible constituent of dimension 84 (label to be supplied) plus the trivial constituent; commonality is proved by the nonzero equivariant bridge operators, not by dimension lists. Isomorphic
700-dimensional constituents occur in the A8 and E6 modules. Bridge ranks are at most 85/85/785 once constituents are identified by label; the computed operators attain the bounds.
The cycle-operator rank is 85 with eigenvalues 145,152 once and
4,032 with multiplicity 84, all verified exactly by Gram annihilation
and trace moments. The centralizer-algebra dimension computed from
constituent multiplicities, 3² + 3² + 2² + 1 + 1 + 1 + 1 = 26, agrees
with the relation count. The ten triple-intersection types are not
determined by the pairwise configuration: six pairwise signatures
admit multiple triple geometries, so the triple census is genuine
three-point information beyond the two-point algebra.

## 1. Introduction

Three subsystem families inside E8 have been censused separately, and
their three pairwise bridges and triple intersections have been
classified. This paper asks whether those separate systems are
shadows of one algebraic object. The answer is yes, and the object
has a classical name: a coherent configuration, specifically the
orbital configuration of the Weyl group action on the disjoint union
of the three families. The content of the paper is the exact
verification that the intersection-size relations are precisely those
orbitals, the exact spectra of the bridge and cycle operators, and
the representation-theoretic explanation of the recurring rank 85.

## 2. The 26 relations

Within A8, two subsystems meet in 72, 36, 24, or 18 roots; within D8
in 112, 56, or 48; within E6 in 72, 40, 24, 20, or 12. Across
families, A8 meets D8 in 56 or 32 roots, A8 meets E6 in 30, 22, or
18, and D8 meets E6 in 40 or 32. Counting each cross relation in
both directions gives 4 + 3 + 5 + 2·(2 + 3 + 2) = 26 directed
relations, and the certificate verifies that their sizes sum to
2,215², so they partition all ordered pairs with nothing left over.

## 3. Orbitals and the coherent configuration

For each of the 26 relations we verify two facts exactly: invariance
under the eight simple reflections of E8, and transitivity of the
generated group on the relation, by breadth-first search over its
ordered pairs. A relation that is invariant and transitive is an
orbital, and the orbitals of any group action form a coherent
configuration — this is standard theory, credited as such. Because
the three families are not interchangeable, there are three diagonal
relations rather than one, so the structure is a coherent
configuration and not an association scheme in the homogeneous sense.
Its diagonal blocks are the family schemes; its off-diagonal blocks
are the bridges.

## 4. Why the rank is 85

An incidence operator between two families commutes with the Weyl
group action, so it can only carry a constituent of one permutation
representation to an isomorphic constituent of the other. The
Each family permutation module contains a common irreducible constituent of dimension 84 (label to be supplied) plus the trivial constituent; commonality is proved by the nonzero equivariant bridge operators, not by dimension lists. Isomorphic 700-dimensional constituents occur in the A8 and E6
modules. Bridge ranks are at most 85/85/785 once constituents are identified by label; the computed operators attain the bounds. The deep incidence operators attain all three bounds: their Gram eigenvalues are 576 and 96 (multiplicities 1 and
84), 6048 and 288 (1 and 84), and 6048, 588, 36 (1, 84, 700). Going
around the full triangle A8 to D8 to E6 to A8, only isomorphic trivial
and 84-dimensional constituents survive, with eigenvalues 145,152 and
4,032, each the product of the three bridge singular values on that
constituent. The number 85 is not a coincidence repeated three times;
it is isomorphic 84-dimensional constituents plus the trivial
constituent, seen across families.

## 5. The dimension count

The coherent algebra is the centralizer algebra of the permutation
representation on 2,215 points, whose dimension is the sum of the
squares of the constituent multiplicities. With constituents identified
by label (label to be supplied), the trivial and 84-dimensional
constituents each occur three times, the 700 occurs twice, and 35, 50,
175, and 300 occur once, giving
9 + 9 + 4 + 4 = 26. That this equals the number of relations is a
consistency check that no relation has been missed and none is a
linear combination of the others.

## 6. What the algebra does not contain

Pairwise relations do not determine triple type (Mission 004); the rank-26 algebra is by construction the full algebra of W-invariant pair operators. Six of the eleven pairwise signatures are compatible with two
to four different triple sizes. Triples carry additional information
beyond the pairwise relations.

## 7. Verification and scope

The generator reconstructs the families from the 240 roots, builds
all 26 relations, checks invariance and orbital transitivity, and
certifies spectra by exact annihilation identities and trace moments;
the certificate regenerates byte-identically. The independent
verifier shares no code: roots by bounded lattice enumeration,
families from different seed embeddings under root reflections,
relation sizes, Gram traces, annihilation on the D8 side, cycle
spectrum, and the dimension count all recomputed. Adversarial
corruptions of the certificate are rejected mathematically.
Family completeness and within-family eigenmatrices are imported as
named lemmas from the earlier censuses. Classical orbital and
coherent-configuration theory is credited; novelty of the explicit
tables is conditional on literature search; no physical claim is
made.

## 8. Conclusion

One rank-26 Schurian coherent configuration governs the A8, D8, and
E6 families and all three bridges between them. The isomorphic
84-dimensional constituents across families are the reason every cycle
operator has rank 85. The atlas of rooms and roads is, algebraically, a single
object — and the triple census marks exactly where two-point algebra
ends and three-point geometry begins.

## References

- E. Bannai and T. Ito, *Algebraic Combinatorics I: Association
  Schemes*, Benjamin/Cummings, 1984.
- H. Wielandt, *Finite Permutation Groups*, Academic Press, 1964
  (orbital / centralizer algebra theory).
- A. Borel and J. de Siebenthal, *Les sous-groupes fermés de rang
  maximum des groupes de Lie clos*, Comment. Math. Helv. 23 (1949),
  200-221.
- Dynkin (1952), regular/maximal semisimple subalgebras (E8 list as
  attributed in arXiv:1003.5823, appendix).
- R. W. Carter, *Conjugacy classes in the Weyl group*, Compositio
  Math. 25 (1972), 1-59.
- J. M. Douglass, G. Pfeiffer, and G. Röhrle, *On reflection subgroups
  of finite Coxeter groups*, Communications in Algebra 41(7) (2013),
  2574-2592, doi:10.1080/00927872.2012.661005; arXiv:1101.5893.
- R. Lawther, M. W. Liebeck, and G. M. Seitz, *Fixed point spaces in
  actions of exceptional algebraic groups*, Pacific J. Math. 205(2)
  (2002).
- M. W. Liebeck and G. M. Seitz, *The maximal subgroups of positive
  dimension in exceptional algebraic groups*, Mem. Amer. Math. Soc.
  169, no. 802 (2004).
- Earlier packages in this repository: A8 census, D8 census, E6
  scheme, A8×D8, A8×E6, D8×E6 cross censuses, triple census.
