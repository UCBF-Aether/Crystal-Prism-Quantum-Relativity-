# Preregistration — Mission 003: D8 x E6 cross-incidence census (Crew 6068)

Frozen 2026-12-27 before the certificate generator was written.
Disclosure: a short exploratory scratch computation preceded this
preregistration (pair histogram, degrees, component patterns, common
neighbour counts). Every bar below is then re-derived from scratch by
the generator and again by an independent verifier sharing no code.
No bar may be changed after freezing; failures are reported as-is.

Object: all 135 D8 subsystems and all 1,120 E6 centralizers of E8
(family completeness imported as named lemmas: Crew 6064 chain
identity for D8; A2-centralizer census of Paper 11 / Crew 6023 for
E6). All 135 x 1,120 = 151,200 cross pairs. This is the third and
final bridge of the E8 Structural Atlas three-family programme
(Mission 001 A8xD8 frozen, Mission 002 A8xE6 frozen).

Bars:
B1. Families rebuilt exactly: 135 D8 (112 roots each), 1,120 E6
    (72 roots each); root incidence 63 per root (D8), 336 (E6).
B2. Intersection sizes over all 151,200 pairs take exactly the
    values {40, 32} with counts 30,240 / 120,960.
B3. Type by geometry, never size alone: every distinct intersection
    set component-classified; patterns exactly (40) and (30, 2);
    representative rank/closure/pair-census confirms D5 (rank 5)
    and A5+A1 (rank 6).
B4. Degrees regular: per D8 (224, 896); per E6 (27, 108)
    in size order (40, 32).
B5. Distinct intersection sets: 7,560 / 40,320, each arising from
    exactly 4 / 3 pairs respectively.
B6. Each of the two cross relations is a single W(E8) orbit on
    cross pairs, sizes 30,240 / 120,960 (Schurian).
B7. Common D5-neighbour counts constant by within-family relation:
    D8 pairs (diag 224; size56: 56; size48: 32);
    E6 pairs (diag 27; size40: 11; size24: 3; size20: 5; size12: 9).
B8. Gram formulas for the size-40 incidence operator B (135 x 1120):
    BB^T = 224I + 56A56 + 32A48 (D8 side) and
    B^T B = 27I + 11A40 + 3A24 + 5A20 + 9A12 (E6 side);
    eigenvalues 6048^1, 288^84, 0^50 (D8 side) and
    6048^1, 288^84, 0^1035 (E6 side) via the imported within-family
    eigenmatrices (Crew 6064 D8 scheme; E6 scheme package);
    rank 85; singular values 12*sqrt(42), 12*sqrt(2).
B9. Certificate regenerates byte-identically; manifest hashes OK.
B10. Independent verifier (no shared code, different root and family
    constructions) passes all checks; adversarial corruptions all
    rejected mathematically (verifier never reads the manifest).

Honest scope: classical D8/E6 theory credited; novelty conditional
(absence of a located prior table is not proof of first); no physics
claim; ledger untouched at 84 for Cory to grade.
