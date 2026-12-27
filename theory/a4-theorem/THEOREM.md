# A4 20 Census Theorem (Crew 6045)

**Scope.** A finite exact theorem: the A4xA4 decomposition of E8,
realized with explicit simple systems, with the full census of the
200 mixed roots as weight pairs of the two A4 factors (5, 5bar, 10,
10bar on each side), four 50-root sectors, weight pair/difference/
sum censuses, the Petersen graph inside each 10-orbit, and the
global census of A4 subsystems of E8 (24,192). Certificate +
independent verifier + adversarial suite included. No physics claim.
A4xA4 maximal-subsystem / 5, 10 representation / Petersen graph
theory is classical and credited; novelty of the assembled census
package is conditional (absence in searched sources is not proof
of first).

## Setting
240 E8 roots, x2 integer coordinates (norm^2 = 8; unscaled inner
product = scaled/4). Bourbaki simples. Side A is the A4 on nodes
{5,6,7,8} (20 roots). Side B is the set of roots orthogonal to side
A, itself an A4 (20 roots), with explicit simples in the
certificate. The remaining 200 roots are mixed. This is the
root-level shadow of the A4xA4 branching of the 248.

## Theorem
**T1 (decomposition).** 240 = 20 (A4) + 20 (A4 orthogonal
complement) + 200 (mixed). Each side has root pair census (scaled)
{4: 60, 0: 60, -4: 60, -8: 10} and per-root profile
{-8: 1, -4: 6, 0: 6, 4: 6, 8: 1}.

**T2 (weights).** Projecting the mixed roots onto either A4 span
gives exactly 30 weights in four Weyl orbits: 5 (omega_1) and 5bar
(omega_4) with norm^2 16/5 scaled and fiber 10 roots each, and 10
(omega_2) and 10bar (omega_3) with norm^2 24/5 scaled and fiber 5
roots each. Simple reflections permute the 30 weights with orbits
exactly 5/10/10/5.

**T3 (sectors and joint bijection).** By (A-orbit, B-orbit) the 200
mixed roots split into exactly four sectors of 50:
(omega_1, omega_2), (omega_2, omega_4), (omega_3, omega_1),
(omega_4, omega_3), with B-orbit labels in the certificate's B
simple-system convention. The joint projection to (A-weight,
B-weight) is a bijection onto 200 weight pairs, and every mixed
root has norm split 16/5 + 24/5 = 8 across the two spans.

**T4 (weight censuses).** Each 5-orbit is a regular simplex: all 10
pair dots -4/5 scaled; ordered differences 21 distinct (the 20 A4
roots once each, plus zero with multiplicity 5); unordered sums 10
distinct. Each 10-orbit has pair dots {-16/5: 15, 4/5: 30};
ordered differences 51 distinct with multiplicities {10: 1, 3: 20,
1: 30}; unordered sums 35 distinct with multiplicities {3: 5,
1: 30}. Identical on both sides, all eight orbits.

**T5 (Petersen graph).** Adjacency at dot -16/5 inside each
10-orbit is strongly regular srg(10,3,0,1): the Petersen graph,
in all four 10-orbits.

**T6 (global A4 census).** Ordered A4 simple chains (a,b,c,d) of
E8 roots (adjacent dots -4, nonadjacent 0, scaled) number exactly
5,806,080. Every A4 subsystem has exactly 240 ordered simple
bases (120 chambers x 2 chain orientations; enumerated directly
for the canonical subsystem in the package, standard A4 base
count in general). Hence E8 has exactly 24,192 A4 root
subsystems, and since the E8 Weyl group is transitive on roots
(single root length; root graph dot=+-4 connected, checked), each
root lies in exactly 2,016 of them.

**Corollary [IMPORTED lemma].** If the classical conjugacy of A4
subsystems in E8 is imported, every A4 subsystem has an A4
orthogonal complement (as the canonical one does, T1), giving
exactly 12,096 A4xA4 decompositions. This corollary is not proved
by the certificate alone and is labelled imported.

## Verification
Certificate (84,688 bytes, sha256 518e266f...) regenerates
byte-identically. Independent verifier shares no code: roots
re-derived from the E8 lattice definition by bounded enumeration,
A4 closure by interval sums, projections by Gaussian elimination,
chain count by explicit candidate lists: 31/31 PASS. Adversarial
18/18: positive control accepted; dropped/altered roots, weights,
fibers, mixed entries, fake censuses, sectors, Petersen params,
and global counts all rejected mathematically.
