# THEOREM — Mission 005: unified incidence algebra (Crew 6070)

Let X be the disjoint union of the 960 A8 subsystems, 135 D8 subsystems
and 1,120 E6 centralizers of E8 (2,215 points). Family completeness and
within-family eigenmatrices are imported as named lemmas (Crew 6065 A8,
Crew 6064 D8, Paper 11/Crew 6023 + E6 scheme package); everything below
is recomputed exactly in the certificate.

**Theorem 1 (one coherent configuration).** Colour each ordered pair
(x,y) in X by the pair of families and |x ∩ y|. Exactly 26 colours
occur: within-family 4 (A8: 72/36/24/18) + 3 (D8: 112/56/48) + 5
(E6: 72/40/24/20/12), and cross-family, in each direction, 2 (A8-D8:
56/32) + 3 (A8-E6: 30/22/18) + 2 (D8-E6: 40/32). They partition all
2,215² ordered pairs. Each colour class is invariant under the eight
simple reflections and is a single W(E8) orbit on ordered pairs
(verified by exhaustive BFS per relation). Hence the 26 relations are
exactly the orbitals of W(E8) on X and form a Schurian coherent
configuration of rank 26 (standard orbital theorem). It is not an
association scheme on one homogeneous set — the three diagonal
relations are distinct — it is precisely a coherent configuration,
whose three diagonal blocks are the family association schemes and
whose off-diagonal blocks are the Mission 001–003 bridges.

**Theorem 2 (why 85).** The family permutation representations have
eigenspace multiplicities A8 (1,84,175,700), D8 (1,84,50), E6
(1,35,84,700,300) (named lemmas). Each family permutation module contains a common irreducible constituent of dimension 84 (label to be supplied) plus the trivial constituent; commonality is proved by the nonzero equivariant bridge operators, not by dimension lists. Isomorphic 700-dimensional
constituents occur in the A8 and E6 modules; 35, 50, 175, 300 occur in
one family each. A W-equivariant incidence operator can only map a
constituent to an isomorphic one. Bridge ranks are at most 85/85/785 once constituents are identified by label; the computed operators attain the bounds. The deep
incidence operators attain these bounds exactly (Gram eigenvalues
A8-D8: 576¹, 96⁸⁴; D8-E6: 6048¹, 288⁸⁴; A8-E6: 6048¹, 588⁸⁴, 36⁷⁰⁰;
singular values 24, 4√6 / 12√42, 12√2 / 12√42, 14√3, 6). The full
cycle therefore carries isomorphic trivial and 84-dimensional
constituents: cycle eigenvalues 145,152 (= 24 · 12√42 · 12√42) once,
4,032 (= 4√6 · 14√3 · 12√2) with multiplicity 84, 0 otherwise; rank 85
on every family. The isomorphic 84-dimensional constituents across the
three families are the common architecture.

**Theorem 3 (dimension count).** The coherent (centralizer) algebra
has dimension 26, and independently: constituent multiplicities in
the total representation are 3 (dim 1), 3 (dim 84), 2 (dim 700), 1
(dim 35, 50, 175, 300), giving 3²+3²+2²+1+1+1+1 = 26. The relation
count and the representation count agree — no relation is missing
and none is redundant.

**Theorem 4 (triple layer is extra).** Pairwise relations do not determine triple type (Mission 004); the rank-26 algebra is by construction the full algebra of W-invariant pair operators. In particular,
6 of the 11 pairwise signatures admit 2–4 different triple sizes
(recomputed in a fixed A8 block; e.g. signature (32,22,32) gives triple
sizes 8, 10, 14, 22). The triple census is genuine three-point
information beyond the pairwise relations.

Answer: yes — one algebraic architecture (a rank-26 Schurian coherent
configuration, equivalently the W(E8) centralizer algebra on
960+135+1,120 points) governs all three families and all three
bridges; the isomorphic trivial and 84-dimensional constituents give the cycle rank 85, with the computed operators attaining the bound.

Scope: classical orbital/coherent-configuration theory credited;
novelty of explicit tables conditional; no physics claim; ledger
untouched (parent grades).
