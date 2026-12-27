# Crew 6040 preregistration — E7 56 representation census

Frozen before certificate generation. Disclosure: exploratory scratch
arithmetic preceded these bars (same honesty convention as Crew 6035);
the bars below are what the certificate/verifier package must pass.

Setting: E8 roots x2-scaled (norm^2=8), Bourbaki simples, canonical
E7 = nodes {1..7}, A1 complement root u orthogonal to E7 span.
Mixed roots = E8 roots with |<r,u>| = 4 (scaled). Weights = their
projections onto the E7 hyperplane.

Bars:
B1. Decomposition 240 = 126 (E7) + 2 (A1) + 112 (mixed); projection
    fibers exactly 56 weights x 2 roots, pair difference = u.
B2. Weight census: 56 distinct weights, norm^2 = 6 (scaled; 3/2
    unscaled), antipodal 28 pairs, pair inner products only
    {2: 756, -2: 756, -6: 28} scaled, per-weight {2:27, -2:27, -6:1}.
B3. Difference/sum census exact (distinct counts, multiplicities,
    norms), including E7 roots appearing as weight differences.
B4. Weyl action: simple reflections permute the 56 weights, orbit of
    one weight = all 56 (transitive, minuscule); dominant weight has
    exactly one nonzero Dynkin label.
B5. Root-weight incidence: per weight E7 roots split 27/72/27 by
    inner product -4/0/+4; per root weights split 12/32/12. Roots
    orthogonal to a weight = 72 forming E6; 28 distinct such E6 sets
    (one per antipodal pair), pairwise intersection exactly 40.
B6. Branching: E6xU1 charges split 56 = 1+27+27+1 with 27-weight
    pair census; D6xA1 (root charge) split 56 = 12+32+12.
B7. Gosset graph: adjacency = inner product 2, degree 27, common
    neighbours 16 (adjacent) / 10 (inner product -2) / 0 (antipodal);
    triple inner-product census and zero-sum quadruple census exact.
B8. Package: certificate regeneration byte-identical, independent
    verifier (different root construction, no shared code) all pass,
    adversarial corruptions rejected mathematically.
Grade SOLVED only if all bars pass as scoped. Novelty conditional:
E7 56 / Gosset 3_21 / minuscule weight theory is classical and
credited; no physics claim; ledger untouched (parent grades).
