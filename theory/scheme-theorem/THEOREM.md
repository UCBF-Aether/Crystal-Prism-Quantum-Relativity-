# E6 centralizer association scheme theorem (Crew 6063)
Source credit: the claim, construction, and tables came from a pasted
external text (ChatGPT collaboration relayed by Cory Brent,
2026-12-27), treated as unverified until this package's scripts
reproduced every number independently. Totaro's theorem concerns a splitting degree dividing 2880; the 1,120 count is Douglass–Pfeiffer–Röhrle, Table 5.
The five orbitals were stated publicly before (TFPT Knowledge Atlas, 2026-10-24); novelty is conditional and no priority is claimed for them. Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics.

Theorem. Let V be the 1120 E6 centralizers in E8 (an E6 centralizer = roots orthogonal to an A2 subsystem;
72-root sets; there are exactly 1120 A2 subsystems
and 1120 distinct centralizers). Relate x,y by the root system in
x intersect y: R0=I (72), R1=D5 (40), R2=D4 (24), R3=A4 (20),
R4=A2+A2 (12). Then:
- valencies (1,81,270,648,120); ordered pair counts
  (1120,90720,302400,725760,134400), total 1,254,400.
- The five relations form a symmetric rank-5 association scheme (4-class in Bannai–Ito convention):
  intersection numbers p^k_ij are constant on each relation, with
  matrices p^(1)..p^(4) as in certificate.json (p^(0) diagonal
  valencies). Verified over all ordered pairs two independent ways.
- It is Schurian: the relations are exactly the orbitals of the
  Weyl group W(E8) action (vertex orbit 1120; pair orbits equal the
  four relation sizes).
- First eigenmatrix rows (1,81,270,648,120), (1,33,30,-24,-40),
  (1,21,-30,-12,20), (1,-3,-6,12,-4), (1,-3,18,-24,8);
  multiplicities (1,35,84,700,300). D5-sharing graph spectrum:
  81^1, 33^35, 21^84, -3^1000.
