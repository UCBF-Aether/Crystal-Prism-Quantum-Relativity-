# Crew 6063 report — E6 centralizer association scheme
Grade: SOLVED as scoped (exact finite theorem, certificate +
independent verifier + adversarial suite). Ledger untouched (84,
parent grades). Source: pasted external claim (ChatGPT text relayed
by Cory 2026-12-27), unverified until reproduced here; every pasted
number reproduced exactly. Totaro's theorem concerns a splitting degree dividing 2880; the 1,120 count is Douglass–Pfeiffer–Röhrle, Table 5.
The five orbitals were stated publicly before (TFPT Knowledge Atlas, 2026-10-24); novelty is conditional and no priority is claimed for them. Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics.
Terminology: an E6 centralizer = roots orthogonal to an A2 subsystem; the scheme is a rank-5 association scheme (4-class in Bannai–Ito convention).

Results: 1120 A2 subsystems, 1120 distinct E6 centralizers (72 roots
each). Intersection sizes only {72,40,24,20,12} = I/D5/D4/A4/A2+A2
(representative component structure checked). Valencies
(1,81,270,648,120); pair counts (1120,90720,302400,725760,134400).
Intersection numbers constant on all 1,254,400 ordered pairs, equal
to pasted matrices (generator: exact matrix products; verifier:
bitset popcounts, no shared code, lattice-enumeration roots).
Schurian: Weyl pair orbits = relation sizes. Eigenmatrix and
multiplicities (1,35,84,700,300) exact; D5 graph spectrum
81^1 33^35 21^84 -3^1000.
Verification: prereg e97efa6e frozen first, 6/6 bars pass,
certificate 54,180 bytes regenerates byte-identically, manifest OK,
independent verifier 22/22 PASS, adversarial 15/15 (14 corruptions
rejected mathematically). One verifier fix disclosed: A2+A2
component test uses non-orthogonality graph (dot=-4 graph splits
each A2 hexagon into two triangles).
