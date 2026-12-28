# Ablation: smallest sufficient invariant system (scoped)

Measure: average canonical-JSON bytes over the 4,453 representatives;
principled blocks only for the adopted key. Completeness, uniqueness,
and minimality are distinct: completeness = census covers all orbits;
uniqueness = profile/key separates all orbits; minimality = smallest
sufficient among tested components by the stated measure. Ablation
necessity does not prove globally minimal encoding/information optimality.

Complete profile (14 blocks, 5,614.8 avg bytes): 4,453 distinct, 0 collisions.
Leave-one-out: removing degree_sequence -> 4,452 distinct, exactly 1
collision class, witness orbits 3064/3066 (parent 11, fourth E6, sizes
2/2, stabilizers 48/48). Removing any other single block -> 0 collisions:
every other block is redundant given degree_sequence.

Hierarchy (global, not within parent): P0 1,708 distinct / 985 collision
classes; P1 2,174 / 1,008; P2 4,452 / 1; P3 complete 4,453 / 0.

Single blocks (distinct / collisions / avg bytes):
- degree_sequence 4453/0/4343.9 sufficient
- degseq_no_color 4453/0/4214.8 sufficient
- degseq_plus, degseq_minus 4453/0/2530.2 sufficient
- color_energy (16) 4453/0/79.6 sufficient
- color_energy_nox (8) 4453/0/42.2 sufficient — smallest principled block
- color_energy_x (8) 4355/98/38.4 not sufficient
- adjacency 4452/1/1060.2; adjacency_plus/minus 4452/1/394.6 not sufficient
- degseq_class_sizes 3473/671/106.1; venn_region 2174/1008/77.0
- triple_patterns/types 803/566; intersections/pair blocks 66/64
- parent_signature 11; parent_type 10; quad_pattern/type 14;
  fourth_family 3; parent_bit 2 (none sufficient)

Color-energy entries: full 16 and nox 8 sufficient; x 8 not (4,355).
Leave-one-entry-out of nox8: only entry 6 is individually necessary
(removal -> 1 collision, witness 4166/4168); other entries redundant
within the 8. No 3 entries of the 16 suffice; exactly 14 four-entry
subsets suffice, 2 inside nox half: [1,2,4,6] and [1,3,4,6]. These are
ablation findings, not the canonical key: cherry-picked entries are not
a principled system, and 4-entry sufficiency does not prove information
optimality.
