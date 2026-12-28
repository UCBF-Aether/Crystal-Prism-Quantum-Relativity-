# Mission 010 report: fourth-subsystem extension orbits

Mission 010 was redefined by Cory's explicit order from independent
verification at scale to extension theory. Track A frozen. Ledger 84
pending Cory grading.

## Census

66 censuses (22 parents x 3 fourth families), 4,453 extension orbits:
A8 fourth 1,761; D8 fourth 488; E6 fourth 2,204. Per parent (A/D/E):
1:142/31/174 2:79/23/96 3:77/20/97 4:217/47/268 5:144/35/177
6:96/26/119 7:144/35/177 8:102/28/132 9:31/12/41 10:96/26/119
11:102/28/132 12:69/21/88 13:79/23/96 14:69/21/88 15:39/14/48
16:26/11/32 17:44/14/54 18:69/21/88 19:45/16/60 20:45/16/60
21:20/9/26 22:26/11/32.

Stabilizer generators computed by exact Schreier-Sims; orders match
Missions 006/009 all 22 parents; independent verifier recomputes group
orders by recursive orbit-stabilizer, checks Gram preservation and
stabilization, partitions, representatives, profile hashes: ALL PASS.
Adversarial 11/11.

## Collision-to-discovery pipeline

Detect: P0 profile collisions 483 classes / 1,119 orbits.
Certify inequivalence: exhaustive stabilizer orbit partition.
Measure: every collision class in certificate with orbit IDs, sizes,
quadruple stabilizers, shared profile hash/base profile, resolution level.
Separate: P1 region patterns resolve 188 P0 classes; P2 adjacency counts
resolve 294 more, leaving exactly 1; P3 colored degree sequence resolves
the last. P1 collisions 306, P2 collisions 1, P3 collisions 0.
Generalize: tested across all 22 parents and all fourth families.

Sole P2 collision: parent 11, fourth E6, extension orbits 3064/3066,
sizes 2/2, quadruple stabilizers 48/48, base intersections (22,40,24),
pair patterns (20,2)/(40)/(24), quad core A3 pattern (12). What it
reveals: pairwise/triple/quadruple intersection architecture plus
region and adjacency counts still lose one binary distinction; the
distribution of root-level colored degrees retains it. Invariant
architecture is hierarchical, and the last distinction is genuinely
higher-order, echoing Missions 004-007 at quadruple level.

Achievement levels: (1) P3 separates sole P2 collision. (2) P3 separates
every collision in census, exhaustive. (3) Under H1-H3, parent+family+P3
is complete orbit identifier on admissible quadruples. Not claimed:
P3 canonical, minimal, or complete beyond this domain.

## Reconstruction boundary

P0 separates 3,817 of 4,453 orbit profiles; P1 4,101; P2 4,452; P3 all
4,453. Reconstruction with P3 is total/well-defined/bijective between
attainable (parent,family,P3) profiles and extension orbits under H1-H3.
With P0/P1/P2 alone reconstruction is explicitly non-unique exactly on
the listed collision classes. Orbit identified, not original quadruple.

Prior art: classical formalism, candidate-new explicit tabulation
conditional on searched sources. No physics claim.
