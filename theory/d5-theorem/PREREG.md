# Crew 6042 preregistration — D5 / 27-lines census theorem

Frozen before certificate generation. Disclosure: exploratory scratch
arithmetic preceded these bars (same honesty convention as Crews
6035/6040); the bars below are what the certificate/verifier package
must pass.

Setting: E8 roots x2-scaled (norm^2=8, unscaled dot = scaled/4),
Bourbaki simples, canonical E6 = nodes {1..6}, A2 complement =
roots orthogonal to the E6 span. Mixed roots project onto the E6
span; the 27 sector is selected by the A2-projection triple of the
omega_1 fiber (the conjugate sector is 27bar).

Bars:
B1. Decomposition 240 = 72 (E6) + 6 (A2) + 162 (mixed); E6-span
    projection fibers exactly 54 weights x 3 roots; A2-span
    projections exactly 6 values x 27 roots; sector split 27 + 27.
B2. Weight census (27 sector): norm^2 = 16/3 scaled (4/3 unscaled),
    pair inner products only {4/3: 216, -8/3: 135} scaled, per
    weight {4/3: 16, -8/3: 10} plus itself. Cross-sector census
    exact. Dominant weight labels (1,0,0,0,0,0) = omega_1.
B3. Difference/sum census exact: ordered differences 343 distinct,
    multiplicities {27:1, 6:72, 1:270}, E6 roots each occurring
    exactly 6 times as differences; unordered sums 243 distinct,
    multiplicities {5:27, 1:216}.
B4. Weyl action: E6 simple reflections permute the 27 weights,
    orbit of one weight = all 27 (transitive, minuscule).
B5. Root-weight incidence: per weight E6 roots split 16/40/16 by
    inner product -4/0/+4 scaled; per root weights split 6/15/6.
    Roots orthogonal to a weight = 40 forming a connected rank-5
    D5; 27 distinct such D5 sets; pairwise intersections exactly
    20 (connected rank 4, A4) for dot 4/3 pairs and 24 (connected
    rank 4, D4) for dot -8/3 pairs; each E6 root in exactly 15.
B6. Completeness: independent backtracking enumeration of ALL D5
    simple systems inside the E6 root set yields exactly 27 D5
    subsystems, equal as sets to the 27 weight-orthogonal D5 sets.
    (Bijection: 27 lines <-> 27 D5 subsystems of E6.)
B7. Schlaefli graph (adjacency dot 4/3, skew lines): strongly
    regular (27,16,10,8). Meet graph (dot -8/3): srg(27,10,1,5).
    Triple inner-product census exact; zero-sum triples =
    tritangent triples = 45, each weight in exactly 5; mutually
    skew sixes = 72, each weight in 16; double sixes = 36, each
    six in exactly one double six.
B8. D5 branching: under the D5 orthogonal to one weight, the 27
    splits 1 + 16 + 10 (singlet + spinor + vector) by inner
    product with that weight, with exact pair censuses of the
    16 and the 10.
B9. Package: certificate regeneration byte-identical, independent
    verifier (different root construction, no shared code) all
    pass, adversarial corruptions rejected mathematically.
Grade SOLVED only if all bars pass as scoped. Novelty conditional:
E6 27 / 27 lines on a cubic surface / Schlaefli graph / D5 in E6
theory is classical and credited; no physics claim; ledger
untouched (parent grades).
