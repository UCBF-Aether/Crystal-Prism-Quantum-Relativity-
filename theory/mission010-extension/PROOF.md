# Proof outline

Stabilizers: exact Schreier-Sims (sympy) on roots+families domain gives
root-permutation generators; orders match Missions 006/009 for all 22
parents. Independent verifier checks generators are Gram-preserving
(hence in O(E8 roots) = W(E8) up to antipode, itself in W(E8)), stabilize
(a,d,e), and generate a group of the stated order by recursive
orbit-stabilizer; therefore they generate the full stabilizer.

Completeness: BFS orbit partition of each family under stabilizer
generators is exhaustive; sizes sum to 960/135/1120 respectively.
Orbit-stabilizer: quadruple stabilizer order = parent stabilizer order /
extension orbit size, checked integrally for all 4,453 orbits.
Quadruple correspondence: fixing a parent representative, W-orbits on
quadruples over that parent orbit biject with stabilizer orbits on x,
standard orbit-stabilizer/double-coset argument.

Collisions: profiles computed exactly from root sets; grouping by
profile hash per census gives collision classes listed in certificate.
Inequivalence of colliding orbits is certified by the exhaustive orbit
partition itself. Candidate invariants were tested against every
collision: region patterns resolve 188 of 483 P0 classes, adjacency
counts resolve all but one, colored degree sequence resolves the last.
P3 completeness on the domain follows from exhaustive census (level 2)
plus H1-H3 (level 3, scoped). No claim that P3 is canonical or minimal.
