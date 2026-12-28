# Proof

Well-defined/total: validation accepts exactly family members (H1);
profile computation is a finite root-set computation; exhaustive
fixed-A8 block census (151,200 triples, generator + independent verifier)
shows every attainable profile is one of the 22 table rows, and H3 lifts
totality to all 145,152,000 triples because profile is W-invariant
(Missions 007–008) and every orbit meets the block.

Bijective: table profiles are pairwise distinct (22 rows, checked);
each row is attained (canonical representative carries it, recomputed);
by H2 distinct profiles lie in distinct orbits and there are 22 orbits,
so profile classes coincide with orbits. Hence the map is injective and
surjective between attainable profiles and orbits, and an input maps to
its own orbit since its profile is constant on its orbit.

Canonical representative: W(E8) is transitive on the A8 family, so every
orbit contains triples with A equal to the lexicographically smallest A
encoding A_min; the global lex-min representative therefore lies in the
A=A_min slice. Generator transports each block orbit to that slice and
takes lex-min (D,E); independent verifier re-derives lex-min (D,E) per
profile by exhaustive A_min-block enumeration. Scope: global lex-min
under the fixed root ordering, proved as stated.

Weyl witness: constructive word by A-family BFS to A_min plus stabilizer
BFS on (d,e) index pairs; word verified by application before emission.
Default certificate instead carries an equivalent profile witness,
labelled as such, not a group element.

Computation vs proof: census/table/canonical minimality are certified
finite computation; invariance, bijectivity logic, and lex-min reduction
are proof under H1–H3. Verifier establishes reproducibility, not priority.
