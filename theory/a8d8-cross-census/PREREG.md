# Preregistration — Mission 001 A8×D8 cross-incidence census (Crew 6066, 2026-12-27)

Disclosure: a short exploratory scratch computation preceded this
preregistration (pairwise intersection sizes/component shapes from the
Crew 6064/6065 certificates). All bars below are then re-derived from
scratch by the generator and independently by the verifier; no bar is
changed after the certificate exists.

Bars:
B1. E8 roots: 240, exact integer arithmetic, norm^2=8 scaled.
B2. A8 family: exactly 960 subsystems of 72 roots, each reflection-closed
    with A8 simple Gram pattern for its listed simples; completeness
    imported as named lemma from Crew 6065 chain identity
    (696,729,600 = 960 x 725,760), rechecked arithmetically.
B3. D8 family: exactly 135 subsystems of 112 roots, each reflection-closed
    with D8 simple Gram pattern; completeness imported as named lemma
    from Crew 6064 chain identity (1,393,459,200 = 135 x 10,321,920).
B4. All 960 x 135 = 129,600 cross pairs classified: intersection size,
    connected-component root counts (non-orthogonality graph), exact
    rank, Dynkin type from components+rank, never size alone.
B5. Row/column distributions: distribution over D8 partners is the same
    for every A8, and over A8 partners the same for every D8 (or the
    exact failure pattern is reported).
B6. Weyl orbital structure: W(E8) pair-orbits on A8×D8 computed; whether
    each intersection type is a single orbit is decided, not assumed.
B7. Distinct intersection sets per type and their incidence multiplicities.
B8. Certificate regenerates byte-identically; manifest hashes verify.
B9. Independent verifier (no shared code, different root construction,
    families rebuilt by orbit under all root reflections, intersections
    by bitsets, ranks by Fraction elimination) passes all checks.
B10. Adversarial corruptions all rejected mathematically; positive
    control accepted; verifier never reads the manifest.

Honest scope: classical A8/D8 maximal subsystems credited; novelty of
assembled cross-census conditional; no physics claim; ledger untouched.
