# Crew 6037 preregistration — staircase overlay chord theorem

Frozen before certificate generation. Exploratory census values from
Crew 6014B (overlay counts/intersections) and Crew 6013B (staircase
table) are prior inputs, re-derived exactly here; the mechanism
classifications in B2/B6 are decided by this crew's computation, with
counterexample reporting if a proposed key does not determine its target.

Setting: all staircase steps overlaid in one ambient E8 (240 roots,
x2 integer coordinates, norm^2=8, original inner product = scaled/4).
Canonical nested chain by Bourbaki Dynkin node deletion:
E8{1..8} > E7{1..7} > E6{1..6} > E5=D5{1..5} > E4=A4{1,3,4,5}
> E3=A2xA1{1,3,5} > E2 span{1,5} > E1 span{1} > E0{}.
E1/E2 are CPQR-convention abelian steps E1/E2 (not Seiberg E1/E2;
U1, U1xU1, zero algebra
roots); span-root counts 2 and 4 are never conflated with algebra
root counts 0 and 0. Exact integer/Fraction arithmetic only.

## Bars (all must pass for SOLVED as scoped)
B1 Overlay census: step span-root counts, algebra root counts,
   orthogonal-complement root counts/types (rank+count+connectedness),
   mixed counts, entry layers, nested intersections, union/common
   intersection, |S_i cap (S_j)^perp| matrix, overlay multiplicities,
   chords with multiplicity vs distinct.
B2 Entry mechanism: decide exactly whether entry layer is determined
   by simple-root coefficient support (support subset of step nodes),
   for every root; antipodal map preserves entry layer.
B3 Chord census: all 28,680 unordered root pairs by entry-layer pair
   and inner product (full cell table); +1/-1 symmetry in every cell;
   chords by smallest algebra step containing both endpoints;
   antipodal pairs by entry layer.
B4 E7 translates: 120 distinct 126-root sets (one per root line);
   pairwise intersection table by (size, defining-root |dot|,
   component partition, rank); mechanism: intersection type is a
   function of defining-root |dot| (A1xA1 vs A2 orthogonal complement).
B5 E6 translates: 1,120 A2 subsystems / 1,120 distinct 72-root
   orthogonal complements; pairwise intersection table by (size,
   component partition) over all 626,640 pairs, rank on reps.
B6 E6 mechanism: decide exactly whether E6-translate intersection
   size is determined by the relative position of the defining A2
   pair (shared-root count, span dimension, generated root subsystem
   size/type); report the exact table or an explicit counterexample.
B7 Canonical step vs all translates: intersection-size distributions
   for E3..E8 against the 120 E7 and 1,120 E6 translates.
B8 Certificate + independent verifier (no shared code, different root
   construction and span/entry route) + adversarial corruptions
   (manifest-refreshed) rejected mathematically; regeneration
   byte-identical.
B9 Honest scope: staircase/node-deletion/subsystem counts credited as
   known; novelty conditional (absence in searched sources is not
   first); no physics claim; ledger untouched by this crew.

Grade SOLVED only as the scoped finite theorem (staircase overlay
entry-layer chord census + translate intersection classification).
Push to GitHub if SOLVED (Cory's standing solve rule, 2026-12-27).
