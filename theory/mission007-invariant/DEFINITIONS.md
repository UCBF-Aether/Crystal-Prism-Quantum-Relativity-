# Definitions (Mission 007)
Root system: E8 roots in R^8, norm 2, 240 roots. Computational convention:
roots scaled by 2 as integer vectors; inner product = (scaled dot)/4.
Orthogonal iff inner product 0 (scaled dot 0) — scaling by a nonzero
constant does not change orthogonality, so this is well-defined.
Families: A = 960 A8 subsystems (72 roots each), D = 135 D8 subsystems
(112 roots), E = 1,120 E6 centralizers (72 roots; roots orthogonal to an
A2 subsystem). Triple: (a,d,e) in A x D x E; 145,152,000 triples.
Pairwise signature: (|a∩d|, |a∩e|, |d∩e|). Triple core T = a∩d∩e.
Triple type: root-system type of T by connected components of its
non-orthogonality graph.
Leftover set: Lset(a,d,e) = (a∩d) \ T. Graph Gamma: vertices Lset, edge
between distinct roots iff not orthogonal. Invariant:
L(a,d,e) = component sizes of Gamma, sorted descending; empty leftover
gives the empty pattern (). (Empty occurs for L_AE in some classes; L_AD
is never empty in the census: |a∩d|>=32, |T|<=30.)
Analogous L_AE, L_DE from (a∩e)\T, (d∩e)\T for the asymmetry audit.
