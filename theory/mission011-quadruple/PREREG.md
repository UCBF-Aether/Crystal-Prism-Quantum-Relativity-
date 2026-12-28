# Mission 011 preregistration (frozen before ablation results)

Objective: unified quadruple reconstruction theorem for ordered quadruples
(a,d,e,x), a in A8 family (960), d in D8 (135), e in E6 centralizers (1120),
x fourth family A/D/E, roles explicit. No input-keyed orbit labels.

Bars:
B1. One engine validates all fourth families, canonical sorted-root encoding,
    rejection reasons for malformed/non-member inputs.
B2. Complete profile (parent Mission 009 profile + fourth family + P0 + P1
    Venn + P2 adjacency + P3 colored degree sequence) is W(E8)-invariant:
    Weyl-equivalent quadruples have identical profiles (proof + tests).
B3. Global uniqueness: equal complete profiles imply same W(E8) orbit under
    H1 family completeness, H2 Missions 006-009 triple classification,
    H3 Mission 010 extension census (4453 orbits) + stabilizer correspondence.
B4. Parent-extension compatibility: reconstruction returns parent orbit and
    fourth family consistent with input; every admissible quadruple maps to
    exactly one of 4453 extension orbits.
B5. Ablation: systematic removal of each profile block; a block is necessary
    (within tested system) iff removal creates collisions, with explicit
    collision witnesses preserved. Smallest sufficient subset reported by
    stated measure (fewest blocks, then smallest total encoded size);
    minimal-among-tested only, no absolute/global minimality claim.
B6. Independent verifier (no shared code) exhaustively rechecks all 4453
    orbits: stabilizer orders, sizes, profile hashes, ablation collision
    counts, table bijectivity.
B7. Adversarial suite: invalid inputs, Weyl transforms, tampered table/
    certificate, collision witnesses, idempotence on representatives.
B8. Safe wording: classical double-coset formalism credited, novelty
    conditional, no first/physics claim. Ledger 84 pending Cory grading.
