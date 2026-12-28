# Report — Mission 003 D8xE6 cross-incidence census (Crew 6068)

Grade: SOLVED as scoped (exact finite theorem). Ledger untouched
at 84 for Cory to grade. Novelty conditional, classical D8/E6
credited, no physics claim.

Preregistration frozen first (PREREG.md sha256
9250aeb4b468b395ddac3403c746a173f9daad5044f5b263106fb5350c14d907;
exploratory scratch disclosed there). All 10 bars pass under exact
re-derivation; no bar changed, no assert constant corrected during
the build.

Headline: 135 D8 x 1,120 E6 = 151,200 pairs; intersections only
D5 (40 roots, 30,240 pairs) or A5+A1' (32 roots, components 30+2;
40,320 of the 161,280 A5+A1 subsystems of E8, the other class
A5+A1'' having 120,960),
120,960 pairs), typed by component classification of all 47,880
distinct intersection sets plus representative rank/closure/
pair-dot census. Degrees 224/896 per D8, 27/108 per E6. Distinct
sets 7,560 (the full Paper 11 D5 census, each from exactly 4
pairs) and 40,320 (each from exactly 3 pairs). Each relation is a
single W(E8) pair-orbit. Common D5-neighbour counts 56/32 by D8
pair type and 11/3/5/9 by E6 pair type; Gram formulas as in
THEOREM.md; eigenvalues 6048^1, 288^84; incidence rank 85 (the
same rank as Mission 001), singular values 12√42 (the same top
value as Mission 002) and 12√2; nullities 50 / 1,035.

Verification: certificate 20,678 bytes, sha256
f6cb8c7ce583536fdeee1d1d570a9f5f5e3356d56611e8825cfea55637744538,
regeneration byte-identical (cmp-verified). Independent verifier
shares no code with the generator — roots by bounded lattice
enumeration, D8 family rebuilt by orbit under all 240 root
reflections (completeness rests on the chain-counting identity;
the orbit computation proves transitivity), E6 family by
enumerating every A2 subsystem,
adjacency-bitmask components, Fraction ranks, pair orbits by BFS
under a backtracking-found simple system — 35/35 PASS in ~5 s,
never reads the manifest. Adversarial 26/26: positive control
accepted, 25 corruptions rejected mathematically.

Imported as named lemmas: D8 completeness (Crew 6064 chain
identity), E6 completeness (Paper 11 / Crew 6023), within-family
eigenmatrices (Crew 6064 D8 scheme; E6 association scheme
package). Everything else is recomputed here from the roots.

This is the third bridge of the E8 Structural Atlas three-family
(A8, D8, E6) programme — the E7xA1 and A4xA4 families lie
outside it: Mission 001 A8xD8 (rank 85), Mission 002
A8xE6 (rank 785), Mission 003 D8xE6 (rank 85). Triple
intersections A8∩D8∩E6 are the natural Phase 3 target.
