# D4 Triality Census Theorem (Crew 6048)

**Scope.** A finite exact theorem: the D4xD4 decomposition of E8
with its three triality sectors, realized in one ambient E8 as
240 = 24 + 24 + 64 + 64 + 64, with explicit triality matrix of
order 3 cycling the vector/spinor/conjugate-spinor 8-dimensional
weight sets and the three mixed sectors, the full S3 outer action,
weight/incidence/sector censuses, and the global count of 3,150
D4 subsystems of E8. Certificate + independent verifier +
adversarial suite included. No physics claim. D4 triality / 8v,8s,8c
/ D4xD4 branching theory is classical and credited; novelty of the
assembled census package is conditional (absence in searched
sources is not proof of first).

## Setting
240 E8 roots, x2 integer coordinates (norm^2 = 8; unscaled inner
product = scaled/4). Canonical split R^8 = R^4 + R^4. Left D4 roots
+-2e_i+-2e_j (i<j<=4), right D4 roots in coordinates 5..8, simples
(2,-2,0,0), (0,2,-2,0) central, (0,0,2,-2), (0,0,2,2) on each side.
Weights x2-scaled: 8v = {+-2e_i}, 8s = {(+-1)^4, even # minus},
8c = {(+-1)^4, odd # minus}, each of norm^2 = 4 scaled (1 unscaled).
Mixed roots: vv = integer crossing roots; ss/cc = spinor roots with
even/odd minus-parity in each half (total parity even forces the
halves to agree). This is the root-level shadow of the classical
branching 248 = (28,1) + (1,28) + (8v,8v) + (8s,8s) + (8c,8c).

## Theorem
**T1 (decomposition).** 240 = 24 (D4L) + 24 (D4R) + 64 (vv) +
64 (ss) + 64 (cc). The right D4 is exactly the orthogonal
complement of the left. Each mixed sector projects bijectively
onto the 8x8 weight pairs of its type: vv onto 8v x 8v, ss onto
8s x 8s, cc onto 8c x 8c, every pair exactly once.

**T2 (weight census).** Each of 8v/8s/8c: 8 weights, norm^2 = 4
scaled, pair dots {-4: 4, 0: 24} (the -4 pairs are the 4 antipodal
pairs). The dot-0 graph is srg(8,6,4,6), the complete 4-partite
graph K_{2,2,2,2}. Ordered differences: 33 distinct,
multiplicities {8: 1 (zero), 2: 24, 1: 8}; the 24 multiplicity-2
differences are exactly the D4 roots. Unordered sums: 25 distinct,
multiplicities {4: 1 (zero), 1: 24}; the 24 nonzero sums are
exactly the D4 roots. Each 8-dimensional representation remembers
the whole D4 root system in both its differences and its sums.

**T3 (incidence).** Per weight, the 24 D4 roots split
{-4: 6, 0: 12, 4: 6} by dot; per root, the 8 weights of each type
split {-4: 2, 0: 4, 4: 2}. The 12 roots orthogonal to a weight
form a connected rank-3 A3 (pair census {-8:6, -4:24, 0:12,
4:24}); antipodal weights give the same set, so there are 4
distinct such A3 sets per sector and 12 across all 24 weights.

**T4 (sector censuses).** Internal pair dots of each 64-sector:
{-8: 32, -4: 384, 0: 1216, 4: 384}. Cross-sector dots between
any two distinct mixed sectors: {-4: 1024, 0: 2048, 4: 1024}.
D4L-to-sector dots: {-4: 384, 0: 768, 4: 384}. The three sectors
are census-identical in every pairing.

**T5 (triality).** The explicit rational matrix T in the
certificate (entries +-1/2) is orthogonal, T^3 = I, trace 1. It
permutes the D4 simples as the leaf 3-cycle
alpha_1 -> alpha_3 -> alpha_4 -> alpha_1 fixing the central
alpha_2, preserves the 24 D4 roots, and cycles the weight sets
8v -> 8c -> 8s -> 8v with no fixed weights. Exactly 6 D4 roots are
fixed, forming an A2 (pair census {-8:3, -4:6, 4:6}); root orbits
are 6 fixed + 6 triples.

**T6 (diagonal triality).** TxT preserves all 240 E8 roots,
preserves D4L and D4R setwise, and cycles the mixed sectors
vv -> cc -> ss -> vv. Exactly 12 roots are fixed (6 + 6 in the two
D4s, none mixed); orbits are 12 fixed + 76 triples = 88. TxI does
NOT preserve E8: triality is a symmetry of E8 only when it acts on
both D4 factors at once.

**T7 (full S3).** S = diag(1,1,1,-1) is orthogonal of order 2,
preserves the D4 roots, fixes 8v setwise and swaps 8s <-> 8c.
SxS preserves E8, fixes vv setwise and swaps ss <-> cc. The group
<T,S> has order 6 and acts as the full symmetric group S3 on
{8v,8s,8c} and on {vv,ss,cc}: the complete outer-automorphism
action, realized diagonally inside E8.

**T8 (global census).** Ordered D4 simple chains
(leaf, central, leaf, leaf) inside E8 number exactly 3,628,800.
The canonical D4 has exactly 1,152 ordered bases (192 chambers x
6 leaf orderings, enumerated directly). Hence E8 has exactly
3,150 D4 subsystems, 315 through each root. Corollary, importing
classical conjugacy of D4 subsystems and the complement property
as named lemmas: 1,575 D4xD4 decompositions.

## Verification
Preregistration frozen first (sha256 09700855..., exploratory
scratch disclosed). Certificate 32,749 bytes, regeneration
byte-identical, manifest OK. Independent verifier shares no code:
roots re-derived by bounded enumeration from the lattice
definition, witnesses from the certificate, every census field
recomputed, chain count by adjacency-bitmask triangles: 33/33
PASS. Adversarial suite: positive control accepted, corruptions
rejected mathematically. Python 3 stdlib only.

## Honest scope
- Classical D4 triality, 8v/8s/8c, D4xD4 branching credited;
  novelty of the assembled census package conditional.
- The 1,575 decompositions corollary imports classical conjugacy;
  the certificate proves the canonical complement and the global
  subsystem count, not conjugacy.
- Sector labels s/c depend on the parity convention recorded in
  the certificate; swapping the convention swaps ss/cc and
  reverses the T cycle direction.
- No physics claim. Crystal Prism interpretation must earn its
  seat through scoring, action consistency and falsification;
  this theorem stands before that argument and after it.
