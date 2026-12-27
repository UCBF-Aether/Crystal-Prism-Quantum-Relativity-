# D5 / 27-Lines Census Theorem (Crew 6042)

**Scope.** A finite exact theorem: the 27 weights of the minuscule
E6 representation (the 27 lines on a cubic surface), realized inside
one ambient E8 as projections of the 162 mixed roots of E6xA2, with
the bijection to the 27 D5 subsystems of E6, full pair/difference/
sum/triple censuses, Schlaefli graph parameters, tritangent planes,
sixes and double sixes, and D5 branching 27 = 1+16+10. Certificate +
independent verifier + adversarial suite included. No physics claim.
E6 27 / 27 lines / Schlaefli graph theory is classical and credited;
novelty of the assembled census package is conditional (absence in
searched sources is not proof of first).

## Setting
240 E8 roots, x2 integer coordinates (norm^2 = 8; unscaled inner
product = scaled/4). Bourbaki simples, canonical E6 = nodes {1..6}.
The orthogonal complement of the E6 span carries 6 roots forming A2.
Mixed roots project onto the E6 span (54 weights, fibers of 3) and
onto the A2 span (6 values, fibers of 27). The 27 sector is selected
by the A2-projection triple of the omega_1 fiber; the other sector
is its negative, 27bar. This is the root-level shadow of
248 = (78,1) + (1,8) + (27,3) + (27bar,3bar).

## Theorem
**T1 (decomposition).** 240 = 72 (E6) + 6 (A2) + 162 (mixed).
E6-span projection fibers are exactly 54 weights x 3 roots;
A2-span projections are exactly 6 values x 27 roots. The weights
split 27 + 27bar, conjugate sectors exact negatives of each other.

**T2 (weight census).** 27 weights, norm^2 = 16/3 scaled (4/3
unscaled), unique dominant weight omega_1 (labels (1,0,0,0,0,0) on
nodes 1..6). Pair inner products (scaled) take only two values:
{4/3: 216, -8/3: 135} over the 351 pairs; per weight {4/3: 16,
-8/3: 10} plus itself. Cross-sector census: {8/3: 270, -4/3: 432,
-16/3: 27} (the 27 antipodal pairs).

**T3 (difference/sum census).** Ordered differences: 343 distinct,
multiplicities {27: 1 (zero), 6: 72, 1: 270}, norms {0: 1, 8: 72,
16: 270}; the 72 norm-8 differences are exactly the E6 roots, each
occurring 6 times. Unordered distinct-pair sums: 243 distinct,
multiplicities {5: 27, 1: 216}, norms {16/3: 27, 40/3: 216}.

**T4 (minuscule / Weyl).** E6 simple reflections permute the 27
weights and the orbit of any one weight is all 27 (transitive);
verified also with all 72 root reflections in the independent
verifier.

**T5 (27 lines <-> 27 D5 subsystems).** Per weight, the 72 E6 roots
split 16/40/16 by inner product -4/0/+4 scaled; per root, the 27
weights split 6/15/6. The 40 roots orthogonal to a weight form a
connected rank-5 D5, giving 27 distinct D5 sets. Pairwise
intersections are exactly 20 connected rank-4 roots (A4) for the
216 pairs at dot 4/3 and 24 connected rank-4 roots (D4) for the
135 pairs at dot -8/3. Each E6 root lies in exactly 15 of the 27.
Completeness: independent backtracking enumeration of ALL D5 simple
systems inside E6 yields exactly these 27 subsystems and no others,
so the weight-orthogonal construction is a bijection between the
27 lines and the 27 D5 subsystems of E6.

**T6 (Schlaefli graph and cubic-surface combinatorics).** Adjacency
at dot 4/3 (skew lines) is strongly regular srg(27,16,10,8); the
meet graph at dot -8/3 is srg(27,10,1,5). Triple inner-product
census (sorted, scaled): (-8/3,-8/3,-8/3): 45; (-8/3,-8/3,4/3):
1,080; (-8/3,4/3,4/3): 1,080; (4/3,4/3,4/3): 720. Zero-sum triples
= tritangent triples = 45, each weight in exactly 5. Mutually skew
sixes = 72, each weight in exactly 16; double sixes = 36, each six
in exactly one double six.

**T7 (D5 branching).** Under the D5 orthogonal to one weight, the
27 splits 1 + 16 + 10 (singlet + spinor + vector) by inner product
16/3, 4/3, -8/3 with that weight. The 16 has pair census
{4/3: 80, -8/3: 40}; the 10 has pair census {4/3: 40, -8/3: 5}.

## Verification
Certificate (85,225 bytes, sha256 751d78e2...) regenerates
byte-identically. Independent verifier shares no code: roots
re-derived from the E8 lattice definition by bounded enumeration,
weights and D5 sets taken from the certificate, every field
recomputed, D5 completeness by backtracking enumeration of all D5
simple systems in E6: 38/38 PASS. Adversarial 15/15: positive
control accepted; dropped/duplicated/altered weight, altered fiber
root, swapped fibers, fake censuses, dropped/altered D5 set, fake
graph degree, fake tritangent/double-six/branching counts all
rejected mathematically.
