# Crew 6048 preregistration — D4 triality census theorem

Frozen before certificate generation. Disclosure: exploratory scratch
arithmetic preceded these bars (same honesty convention as Crews
6035/6040/6042/6045); the bars below are what the
certificate/verifier package must pass.

Setting: E8 roots x2-scaled (norm^2=8, unscaled dot = scaled/4).
Canonical D4xD4 coordinate split R^8 = R^4 + R^4: left D4 roots
+-2e_i+-2e_j (i<j<=4), right D4 roots in coordinates 5..8.
Weights x2-scaled: 8v = {+-2e_i}, 8s = {(+-1)^4, even # minus},
8c = {(+-1)^4, odd # minus}. Mixed sectors: vv = integer crossing
roots, ss/cc = spinor roots with even/odd minus-parity in each half.
Triality T = explicit rational matrix cycling the three outer D4
simples and fixing the central simple; swap S = diag(1,1,1,-1).

Bars:
B1. Decomposition 240 = 24 (D4L) + 24 (D4R) + 64 (vv) + 64 (ss)
    + 64 (cc); right D4 is exactly the orthogonal complement of
    left; each mixed sector projects bijectively onto the 8x8
    weight pairs of its type. Dimension shadow of
    248 = (28,1)+(1,28)+(8v,8v)+(8s,8s)+(8c,8c).
B2. Weight census (each of 8v/8s/8c): 8 weights, norm^2=4 scaled,
    pair dots {-4:4, 0:24}; dot-0 graph srg(8,6,4,6); ordered
    differences 33 distinct, multiplicities {8:1, 2:24, 1:8},
    the 24 multiplicity-2 differences exactly the D4 roots;
    unordered sums 25 distinct, multiplicities {4:1, 1:24},
    the 24 nonzero sums exactly the D4 roots.
B3. Incidence: per weight D4 roots split {-4:6, 0:12, 4:6} by dot;
    per root weights split {-4:2, 0:4, 4:2} in each sector.
    Roots orthogonal to a weight: 12, connected rank 3 (A3);
    4 distinct such sets per sector, 12 across all 24 weights.
B4. Sector pair censuses: internal pair dots of each 64-sector
    {-8:32, -4:384, 0:1216, 4:384}; cross-sector dots
    {-4:1024, 0:2048, 4:1024} for each sector pair; D4L-to-sector
    dots {-4:384, 0:768, 4:384}.
B5. Triality: T orthogonal, T^3=I, trace 1, permutes D4 simples
    (leaf cycle, central fixed), preserves the 24 D4 roots,
    cycles weight sets 8v->8c->8s->8v, no fixed weights,
    6 fixed D4 roots forming A2, root orbits 6 fixed + 6 triples.
B6. Diagonal triality: TxT preserves all 240 E8 roots, preserves
    D4L/D4R setwise, cycles sectors vv->cc->ss->vv, exactly 12
    fixed roots, 88 orbits (12 fixed + 76 triples). TxI does NOT
    preserve E8 (triality must act on both factors).
B7. Full S3: S=diag(1,1,1,-1) order 2 orthogonal, preserves D4
    roots, fixes 8v setwise, swaps 8s<->8c; SxS preserves E8,
    fixes vv setwise, swaps ss<->cc; <T,S> has order 6 and acts
    as the full symmetric group on {8v,8s,8c} and on {vv,ss,cc}.
B8. Global census: ordered D4 simple chains (leaf,central,leaf,
    leaf) in E8 number exactly 3,628,800; canonical D4 ordered
    bases exactly 1,152; hence 3,150 D4 subsystems, 315 through
    each root. (1,575 D4xD4 decompositions corollary imports
    classical conjugacy/complement as a named lemma.)
B9. Package: certificate regenerates byte-identically, manifest
    OK, independent verifier (lattice-definition roots, bitmask
    chain count, no shared code) all PASS, adversarial suite
    rejects corruptions mathematically.
