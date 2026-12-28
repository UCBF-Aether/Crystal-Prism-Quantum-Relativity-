# E6 centralizer association scheme theorem (Crew 6063)
Source credit: the claim, construction, and tables came from a pasted
external text (ChatGPT collaboration relayed by Cory Brent,
2026-12-27), treated as unverified until this package's scripts
reproduced every number independently. Burt Totaro, "Splitting
Fields for E8-Torsors," identifies the index-1120 maximal subgroup
preserving an A2 subsystem; the group action is established
mathematics. Novelty of the explicit tables is conditional
(absence in searched sources is not proof of first). No physics claim.

Theorem. Let V be the 1120 E6 centralizers in E8 (72-root sets
orthogonal to an A2 subsystem; there are exactly 1120 A2 subsystems
and 1120 distinct centralizers). Relate x,y by the root system in
x intersect y: R0=I (72), R1=D5 (40), R2=D4 (24), R3=A4 (20),
R4=A2+A2 (12). Then:
- valencies (1,81,270,648,120); ordered pair counts
  (1120,90720,302400,725760,134400), total 1,254,400.
- The five relations form a symmetric association scheme of rank 5:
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
