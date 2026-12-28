# THEOREM — BERPC-1.0 Layer 1 statements

Status labels: [KNOWN] established mathematics, credited.
[CERTIFIED] finite exact computation, independently re-derived by
`exact_verify.py`. [IMPORTED] standard result used, not recomputed.
No statement below uses any physical hypothesis.

## Setup (see DEFINITIONS.md for full conventions)

Phi(E8) = 240 roots in R^8, scaled x2 to integers: 112 roots
(+-2,+-2,0,...) permutations + 128 roots (+-1)^8 with even number of
minus signs. Scaled Gram G = 4*(alpha.beta); G(alpha,alpha)=8.
Coordinate-pair golden-ratio projection pi (octahedral symmetry),
distinct from the classical E8 to H4 icosahedral projection of
Elser-Sloane and Moody-Patera: pi(x) = (x1+phi x5, x2+phi x6, x3+phi x7)/sqrt(2+phi)
on unscaled coordinates, phi=(1+sqrt5)/2. Equality of projected points
and shell radii decided by exact Q(phi) keys.

## T1. Projection census [CERTIFIED]

pi maps the 240 roots onto 136 nonzero positions; with the origin,
137 positions. Squared radii take exactly 12 values (11 nonzero +
origin shell in the scripts' shell indexing, which counts root shells
only; see DEFINITIONS.md). Root counts per shell, increasing radius:
[4,16,6,24,48,12,24,48,24,16,12,6], sum 240.
Fiber multiplicities: 60 positions x1 root, 64 x2, 13 x4 (incl. origin
fiber convention per Crew 6013A; 60+128+52=240).

## T2. A2 census and E6 centralizer signatures [CERTIFIED]

An A2 subsystem is a 6-root set {+-a, +-b, +-(a+b)} with
a.b = -1 (scaled G=-4). There are exactly 1,120 such subsystems.
For each, the centralizer root set {r : r.a = r.b = 0} has exactly
72 roots (the E6 root system [KNOWN: centralizer of A2 in E8 is
E6 x A2]). Across the 1,120 subsystems these 72-root sets take
exactly 45 distinct shell-occupancy signatures. The number of
distinct projected positions they occupy is distributed
{35: 80, 51: 512, 64: 120, 72: 408} (sum 1,120). Minimum 35.
Representative minimum occupancy (4,4,0,0,12,0,24,12,0,4,12,0)
occurs for exactly 4 subsystems.

## T3. Branching arithmetic [IMPORTED + arithmetic check]

248 = (78,1) + (1,8) + (27,3) + (27bar,3bar) under E6 x A2 [KNOWN].
Root-weight count: 240 = 72 + 6 + 81 + 81. The scripts certify the
72 (T2) and the 6 (definition); the 81+81 split is standard
representation theory, not separately enumerated by the exact scripts.
Do not cite the scripts as computing representation labels.

## T4. D5 uniqueness, scoped [CERTIFIED within stated scope]

Fix the E6 centralizer of a = (1,1,0,0,0,0,0,0),
b = (-1,0,1,0,0,0,0,0) (unscaled). Take a D5 subsystem (40 roots,
simple system with D5 Dynkin Gram) inside it, and its orbit under
reflections in the 72 E6 roots. The orbit has exactly 27 members.
Projected-position counts: {17: 6, 19: 1, 27: 16, 34: 4}.
Exactly one member occupies 19 positions; its occupancy signature
(4,0,0,0,0,0,24,0,0,0,12,0) occurs once among the 8 distinct
signatures (multiplicities [1,2,2,3,3,4,6,6]).
Scope limit: uniqueness is within this 27-member orbit of this fixed
E6. No claim is made over all D5 subsystems of E8 or all E6 choices;
extending the scope is an open audit item, not a result.

## T5. Shell stabilizer [CERTIFIED]

The group of linear maps of R^8 permuting the 240 roots and preserving
each projection shell (equivalently: basis-image assignments preserving
Gram matrix and shell of each basis root, extended linearly, verified
on all 240 roots) has order exactly 192.

## T6. Tetrahedral-star corollary [CERTIFIED, Crews 6018A/B]

Among the 136 nonzero projected positions, exactly 4 unordered
quadruples satisfy sum 0, equal R^2, pairwise dot -R^2/3, forming
2 antipodal 8-point tetrahedral stars, in the two body-diagonal shells
(radii ratio phi^3), giving one FCC orientation. No other shell
contains a pair with dot ratio -1/3. Existence/orientation are exact;
which shell condenses, physical scale, and dynamics are not determined
(settings, per CPQR Settings Theorem audit).

## Non-claims

Mathematics only; no physical claim. 137 != derivation of alpha.
Census != particle physics. Classical E8 to H4 icosahedral
projection and quasicrystal geometry credited; pi is the distinct
coordinate-pair golden-ratio projection (octahedral symmetry).
Novelty of the census package
is conditional on prior-art search, never asserted as first.
