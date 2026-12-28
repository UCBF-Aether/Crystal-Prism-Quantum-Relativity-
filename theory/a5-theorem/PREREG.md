# Crew 6057 preregistration — A5 census theorem

Frozen before certificate generation. Disclosure: exploratory scratch
arithmetic preceded these bars (same honesty convention as Crews
6035/6040/6042/6045/6048/6051/6054); the bars below are what the
certificate/verifier package must pass.

Setting: E8 roots x2-scaled (norm^2 = 8, unscaled dot = scaled/4).
Canonical A5 = Bourbaki nodes {4,5,6,7,8} with simples
alpha4=(0,-2,2,0,0,0,0,0), alpha5=(0,0,-2,2,0,0,0,0),
alpha6=(0,0,0,-2,2,0,0,0), alpha7=(0,0,0,0,-2,2,0,0),
alpha8=(0,0,0,0,0,-2,2,0).
Complement simples: A2: (-2,0,0,0,0,0,0,-2), (1,-1,-1,-1,-1,-1,-1,1);
A1: (-2,0,0,0,0,0,0,2). Dynkin labels of a root r w.r.t. a factor
are dot(r, simple_i)/4. A2 weight chirality sets:
P = {(1,0),(0,-1),(-1,1)} (the 3, dominant omega1),
Q = {(-1,0),(0,1),(1,-1)} (the 3bar, dominant omega2).

Bars:
B1. Decomposition 240 = 30 (A5) + 6 (A2) + 2 (A1) + 202 mixed,
    the 8 complement roots being exactly the roots orthogonal to
    the A5, splitting as A2 + A1 with the simples above, pairwise
    orthogonal factor spans. Root pair censuses: A5 {-8:15,-4:120,
    0:180,4:120}; complement {-8:4,-4:6,0:12,4:6}.
B2. Mixed sectors by projection norm^2 triple (A5,A2,A1):
    (10/3,8/3,2) x72, (16/3,8/3,0) x90, (6,0,2) x40; each triple
    sums to 8. A5 projection weights: 12 / 30 / 20 distinct with
    fibers 6 / 3 / 2. Joint (A5,A2,A1) Dynkin labels are a
    bijection on each sector (72/90/40 distinct triples).
    Chirality correlation: sector 72 pairs A5 omega1-orbit with
    A2 set P and omega5-orbit with Q, both A1 signs;
    sector 90 pairs omega2-orbit with Q and omega4-orbit with P,
    A1 label 0; sector 40 is omega3-orbit, A2 label (0,0), both
    A1 signs. Dimension shadow of the classical branching
    248 = (35,1,1)+(1,8,1)+(1,1,3)+(6,3,2)+(6bar,3bar,2)
          +(15,3bar,1)+(15bar,3,1)+(20,1,2).
B3. A5 weight censuses per sector (12/30/20 weights):
    pair dots {2/3:30,-2/3:30,-10/3:6} /
    {8/3:90,4/3:120,-4/3:120,-8/3:90,-16/3:15} /
    {2:90,-2:90,-6:10}; ordered-difference distinct counts
    73 / 301 / 141 with multiplicity profiles
    {12:1,2:60,1:12} / {30:1,8:30,6:30,2:210,1:30} /
    {20:1,6:30,2:90,1:20}; unordered-sum (i<=j) distinct
    73 / 301 / 141 with profiles {6:1,1:72} /
    {15:1,4:30,3:30,1:240} / {10:1,3:30,1:110}.
B4. Sector pair censuses: internal {-8:36,-4:648,0:1224,4:648} /
    {-8:45,-4:990,0:1980,4:990} / {-8:20,-4:200,0:360,4:200};
    cross 72-90 {-4:1440,0:3600,4:1440}, 72-40 {-4:720,0:1440,
    4:720}, 90-40 {-4:720,0:2160,4:720}. A5-vs-sector dots:
    {-4:360,0:1440,4:360} / {-4:720,0:1260,4:720} /
    {-4:360,0:480,4:360}; complement-vs-sector:
    {-4:216,0:144,4:216} / {-4:180,0:360,4:180} /
    {-4:40,0:240,4:40}.
B5. Global chain census: ordered A5 simple chains (a1..a5,
    adjacent dot -4, nonadjacent dot 0) number exactly
    58,060,800, with exactly 241,920 starting at each root.
    Canonical A5 ordered chains inside its 30 roots: 1,440,
    exactly 48 starting at each of its roots.
B6. Weyl orbit: the orbit of the canonical 30-root A5 set under
    the 8 simple reflections has exactly 40,320 members; since
    40,320 x 1,440 = 58,060,800, these are ALL A5 subsystems,
    each with exactly 1,440 ordered bases, the action is
    transitive, each root lies in exactly 5,040 subsystems, and
    each subsystem's orthogonal complement is an A2+A1 (image of
    the canonical complement), giving exactly 40,320
    A5xA2xA1 decompositions with no imported conjugacy lemma.
B7. Pair intersections: versus the canonical subsystem, the
    40,320 subsystems intersect it in sizes
    {0:2400, 2:17280, 4:9450, 6:7650, 8:2520, 12:920, 14:45,
     20:54, 30:1}, no other size occurs, and every intersection
    of a given size has the same pair-dot census, of type
    empty / A1 / A1xA1 / A2 / A2+A1 / A3 / A3+A1 / A4 / A5
    respectively. By transitivity this is the distribution for
    every subsystem.
B8. Package: certificate regenerates byte-identically, manifest
    verifies, independent verifier (no shared code, lattice-
    definition roots, Gaussian-elimination projections, brute
    chain count from a fixed root plus root-transitivity, orbit
    by reflection formula on root tuples) passes all checks,
    adversarial corruptions are rejected mathematically.
    Classical A5xA2xA1 branching credited; novelty of the
    assembled census package conditional (absence != first);
    no physics claim; ledger untouched for parent grading.

Amendment (disclosed, same session, before any certificate was
written): the first generator run refuted B7's "same census per
size" clause. Size 6 splits as A2 x7,560 plus 3A1 x90; size 12
splits as A3 x870 plus A2xA2 x50. All other sizes have a single
census/type as stated. B7 is refined to exactly that split; no
other bar changes.
