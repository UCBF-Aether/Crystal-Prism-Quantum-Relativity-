# Crew 6045 preregistration — A4 20 census theorem

Frozen before certificate generation. Disclosure: exploratory scratch
arithmetic preceded these bars (same honesty convention as Crews
6035/6040/6042); the bars below are what the certificate/verifier
package must pass.

Setting: E8 roots x2-scaled (norm^2=8, unscaled dot = scaled/4),
Bourbaki simples. Canonical A4 (side A) = nodes {5,6,7,8}; side B =
the roots orthogonal to side A, with an explicit simple system
recorded in the certificate. Mixed roots project onto both A4 spans.

Bars:
B1. Decomposition 240 = 20 (A4) + 20 (A4 orth complement) + 200
    (mixed); each side is a connected rank-4 A4 with root pair
    census {4:60, 0:60, -4:60, -8:10} scaled and per-root profile
    {-8:1, -4:6, 0:6, 4:6, 8:1}.
B2. Projections: each side has exactly 30 projected weights in four
    Weyl orbits 5 + 5bar + 10 + 10bar (dominant labels omega_1,
    omega_4, omega_2, omega_3), norms^2 scaled 16/5 (5-orbits) and
    24/5 (10-orbits), fibers 10 roots over each 5-weight and 5 roots
    over each 10-weight.
B3. Sectors: the 200 mixed roots split into exactly four sectors of
    50 by (A-orbit, B-orbit) dominant-label pair, recorded exactly;
    the joint projection (A-weight, B-weight) is a bijection from
    mixed roots to 200 weight pairs; norm split 16/5 + 24/5 = 8.
B4. Weight censuses: 5-orbit pair dots all -4/5 (regular simplex),
    differences 21 distinct (20 A4 roots once each + zero x5), sums
    10 distinct. 10-orbit pair dots {-16/5:15, 4/5:30}, differences
    51 distinct with multiplicities {10:1, 3:20, 1:30}, sums 35
    distinct {3:5, 1:30}. Same on both sides, all four orbits.
B5. Petersen graph: adjacency at dot -16/5 inside each 10-orbit is
    strongly regular srg(10,3,0,1) (the Petersen graph).
B6. Weyl action: A4 simple reflections permute each side's 30
    weights with orbits exactly 5/5/10/10 (minuscule 5 and 10).
B7. Global census: ordered A4 simple chains (a,b,c,d) in E8 number
    exactly 5,806,080; each A4 subsystem has exactly 240 ordered
    simple bases (120 chambers x 2 chain orientations; verified by
    direct enumeration on the canonical subsystem); hence exactly
    24,192 A4 subsystems, and by E8 Weyl transitivity on roots each
    root lies in exactly 2,016 of them.
B8. Package: certificate regeneration byte-identical, independent
    verifier (different root construction, no shared code) all pass,
    adversarial corruptions rejected mathematically.

Grade SOLVED only if all bars pass as scoped. Novelty conditional:
A4xA4 maximal subsystem / 5, 10 representations / Petersen graph
theory is classical and credited; no physics claim; ledger
untouched (parent grades). The optional corollary "12,096 A4xA4
decompositions" additionally imports the classical conjugacy of A4
subsystems in E8 as a named lemma and is labelled as such.
