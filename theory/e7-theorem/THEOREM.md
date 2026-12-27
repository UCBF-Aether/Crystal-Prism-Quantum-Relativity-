# E7 56 Representation Census Theorem (Crew 6040)

**Scope.** A finite exact theorem: the 56 weights of the minuscule
E7 representation, realized inside one ambient E8 as projections of
the 112 mixed roots, with full pair/difference/sum/triple/quadruple
censuses, Weyl transitivity, root-weight incidence, E6 and D6
branching splits, and the Gosset graph parameters. Certificate +
independent verifier + adversarial suite included. No physics claim.
The E7 56, minuscule weight theory, and the Gosset 3_21 polytope
are classical and credited; novelty of the assembled census package
is conditional (absence in searched sources is not proof of first).

## Setting
240 E8 roots, x2 integer coordinates (norm^2 = 8; unscaled inner
product = scaled/4). Bourbaki simples, canonical E7 = nodes {1..7}.
u = (0,0,0,0,0,0,2,2) is (up to sign) the unique root orthogonal to
the E7 span: the A1 complement in E7xA1 inside E8. Mixed roots have
|<r,u>| = 4 scaled. Weights are their projections onto the E7
hyperplane r - (<r,u>/8)u.

## Theorem
**T1 (decomposition).** 240 = 126 (E7 roots, <r,u>=0) + 2 (A1, +-u)
+ 112 mixed (56 with <r,u>=+4, 56 with -4). Projection fibers are
exactly 56 weights x 2 roots; the two roots in a fiber differ by u.
This is the root-level shadow of 248 = (133,1)+(1,3)+(56,2).

**T2 (weight census).** 56 distinct weights, norm^2 = 6 scaled
(3/2 unscaled), 28 antipodal pairs. Pair inner products (scaled)
take only three values: {2: 756, -2: 756, -6: 28} over the 1,540
pairs; per weight {2: 27, -2: 27, -6: 1} plus itself. No orthogonal
weight pairs exist.

**T3 (difference/sum census).** Ordered differences: 939 distinct,
multiplicities {56: 1 (zero), 12: 126, 2: 756, 1: 56}, norms
{0: 1, 8: 126, 16: 756, 24: 56}; the 126 norm-8 differences are
exactly the E7 roots, each occurring 12 times. Unordered distinct-
pair sums: 883 distinct, multiplicities {28: 1 (zero, the antipodal
pairs), 6: 126, 1: 756}, norms {0: 1, 8: 126, 16: 756}.

**T4 (minuscule / Weyl).** Exactly one dominant weight, Dynkin
labels (0,0,0,0,0,0,1) on nodes 1..7: the minuscule weight omega_7.
Simple reflections permute the 56 weights and the orbit of any one
weight is all 56 (transitive; verified also with all 126 root
reflections in the independent verifier).

**T5 (root-weight incidence).** Per weight, the 126 E7 roots split
27/72/27 by inner product -4/0/+4 scaled; per root, the 56 weights
split 12/32/12. The 72 roots orthogonal to a weight form a connected
E6; antipodal weights give the same set, so there are exactly 28
such E6 sets, pairwise intersecting in exactly 40 connected roots
(D5), and each E7 root lies in exactly 16 of the 28.

**T6 (branching).** E6xU1 (E6 = nodes 1..6): 56 = 1+27+27+1, the
singlets an antipodal pair, charges (scaled dot with a singlet)
{-6: 1, -2: 27, +2: 27, +6: 1}; each 27 has pair census
{2: 216, -2: 135}. D6xA1 (charge under one E7 root): 56 = 12+32+12,
with 60 D6 roots orthogonal to that root.

**T7 (Gosset graph).** Adjacency = inner product 2: 27-regular on
56 vertices (the Gosset 3_21 graph), common neighbours exactly
16 (adjacent), 10 (inner product -2), 0 (antipodal). Triple inner-
product census (sorted triples, scaled): (-2,-2,-2): 2,520;
(-2,-2,2): 12,096; (-2,2,2): 7,560; (2,2,2): 4,032;
(-6,-2,2): 1,512. Zero-sum quadruples: exactly 1,008 =
630 all-(-2) pattern + 378 two-antipodal-pair pattern.

## Verification
Certificate (14,795 bytes, sha256 bb6b4bbf...) regenerates
byte-identically. Independent verifier shares no code: roots
re-derived from the E8 lattice definition by bounded enumeration,
weights taken from the certificate, every field recomputed:
31/31 PASS. Adversarial 12/12: positive control accepted; dropped/
duplicated/altered weight, altered/swapped fiber, fake censuses,
altered u, fake dominant labels all rejected mathematically.
