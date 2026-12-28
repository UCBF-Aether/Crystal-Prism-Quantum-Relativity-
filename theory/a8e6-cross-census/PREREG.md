# Preregistration — Mission 002: A8 x E6 cross-incidence census (Crew 6067)

Frozen 2026-12-27 before the certificate generator was written.
Disclosure: a short exploratory scratch computation preceded this
preregistration (pair histogram, degrees, component patterns, common
neighbour counts). Every bar below is then re-derived from scratch by
the generator and again by an independent verifier sharing no code.
No bar may be changed after freezing; failures are reported as-is.

Object: all 960 A8 subsystems and all 1,120 E6 centralizers of E8
(family completeness imported as named lemmas: Crew 6065 chain
identity for A8; A2-centralizer census of Paper 11 / Crew 6023 for
E6). All 960 x 1,120 = 1,075,200 cross pairs.

Bars:
B1. Families rebuilt exactly: 960 A8 (72 roots each), 1,120 E6
    (72 roots each); root incidence 288 per root (A8), 336 (E6).
B2. Intersection sizes over all 1,075,200 pairs take exactly the
    values {30, 22, 18} with counts 80,640 / 725,760 / 268,800.
B3. Type by geometry, never size alone: every distinct intersection
    set component-classified; patterns exactly (30), (20,2),
    (6,6,6); representative rank/closure/pair-census confirms
    A5, A4+A1, A2+A2+A2 with ranks 5, 5, 6.
B4. Degrees regular: per A8 (84, 756, 280); per E6 (72, 648, 240)
    in size order (30, 22, 18).
B5. Distinct intersection sets: 40,320 / 241,920 / 44,800, each
    arising from exactly 2 / 3 / 6 pairs respectively.
B6. Each of the three cross relations is a single W(E8) orbit on
    cross pairs, sizes 80,640 / 725,760 / 268,800 (Schurian).
B7. Common A5-neighbour counts constant by within-family relation:
    A8 pairs (diag 84; size36: 21; size24: 8; size18: 3);
    E6 pairs (diag 72; size40: 16; size24: 0; size20: 5; size12: 12).
B8. Gram formulas B^T B = 84I + 21A36 + 8A24 + 3A18 and
    BB^T = 72I + 16A40 + 0A24 + 5A20 + 12A12 for the A5-incidence
    operator B; eigenvalues 6048^1, 588^84, 36^700, 0^175 (A8 side)
    and 6048^1, 588^84, 36^700, 0^335 (E6 side) via the imported
    within-family eigenmatrices; rank 785; singular values
    12*sqrt(42), 14*sqrt(3), 6.
B9. Certificate regenerates byte-identically; manifest hashes OK.
B10. Independent verifier (no shared code, different root and family
    constructions) passes all checks; adversarial corruptions all
    rejected mathematically (verifier never reads the manifest).

Honest scope: classical A8/E6 theory credited; novelty conditional
(absence of a located prior table is not proof of first); no physics
claim; ledger untouched at 84 for Cory to grade.
