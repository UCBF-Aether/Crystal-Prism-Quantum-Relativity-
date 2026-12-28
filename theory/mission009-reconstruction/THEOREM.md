# Mission 009 Reconstruction Theorem

Hypotheses: H1 family completeness (960 A8, 135 D8, 1,120 E6; classical
counts, Douglass–Pfeiffer–Röhrle 2013 Table 5). H2 Missions 006–008:
signature+type gives 20 joint classes, W(E8) has 22 triple orbits, and
signature+type+bit separates all 22. H3 fixed-A8 block x960 lift by
W(E8) transitivity on the A8 family.

Theorem. The algorithm in ALGORITHM.md, which computes
(signature, type, b) from the input root sets only and applies the
certified 22-row profile table, is well-defined and total on admissible
triples, and the reconstruction map is a bijection between the 22
attainable profiles and the 22 W(E8) orbits. Every admissible input maps
to exactly one orbit, namely its own. Each orbit's canonical
representative is its global lexicographically smallest encoded triple.
The algorithm reconstructs the orbit, not the original triple: ambiguity
equals the orbit size (241,920 to 29,030,400 triples).

No precomputed orbit label keyed to the input triple is consulted; the
table is keyed by invariant profile. Novelty conditional per Crew 6074
prior-art audit; no physics claim.
