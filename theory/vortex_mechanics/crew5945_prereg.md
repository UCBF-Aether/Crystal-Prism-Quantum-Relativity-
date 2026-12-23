# Crew 5945 prereg — MASS OVERLAY (fractal overlay multiplicity / interference density)
Date: 2026-12-23. Written BEFORE computing.

## Vision / question
Cory: mass as fractals combining, creating illusion of weight. Do overlay
density / alignment counts per generation, fractal overlay multiplicity, or
interference density in the E8 projection / BERPC staircase (E3..E8) produce
the charged-lepton mass ratios
  mu/e = 206.768,  tau/e = 3477.44,  tau/mu = 16.817
(two independent numbers; third is their quotient)?

## Novelty (grep before computing)
- CPQR-SOLVED.md: \bfractal\b|\boverlay\b|Crew 5931|Crew 5940-44|BERPC -> 3 hits,
  all old: flower-overlap visualization-only (line 285), Crew1332 fractal menu
  hole4 NOT SOLVED, Crew1448 fractal cosmology NOT SOLVED. No mass-overlay entry.
- STATUS.md: same grep -> 2 hits (1332, 1448). No 5931/594x/BERPC mass entry.
- Closed, NOT repeated: Crew 5931 fractal overlay (nesting 31/137=0.226,
  lambda^n mass hits 0/184, NOT SOLVED); Crews 5918-5944 (BERPC coupling /
  D5-A2 rows). This crew is the distinct count/density/interference version:
  no scaled-copy nesting fractions, no lambda^n menu rerun as in 5931 T6
  (F4 below is branching-count multiplicity with consecutive-generation
  structure enforced, a different, stricter test).
- Standing constraint (given): e/mu degeneracy theorem proven; generations
  identical in all E8-invariant quantities. So any E8-invariant overlay count
  gives ratio exactly 1. A success MUST name a symmetry-breaking input
  (staircase level, projection plane, alignment direction, iteration depth)
  and assign generations to distinct values of it by a stated rule, not by
  fitting. Absent such a rule, hits are numerology capped below SOLVED.

## Preregistered families (enumerated in script, trials counted)
F1 Staircase counts: root counts N(E8..E3)={240,126,72,40,20,8}, dims
   {8,7,6,5,4,3}, Coxeter numbers {30,18,12,8,5,3}. Candidates: a/b and
   (a/b)^2 for all ordered pairs a>b in the union set. Vs 3 targets.
F2 Coxeter-plane overlay: project 240 E8 roots to Coxeter plane (eigenvectors
   of Coxeter element, exponents 1 and 29). Distinct projected points,
   multiplicities, radius-shell counts, angle-ray counts; max/min density
   ratios. Also staircase overlay: E8 roots restricted to coordinate
   sublattices (support in first k coords, k=2..8) counts and ratios.
F3 Alignment / interference: for a fixed root r0, counts of roots by
   <r,r0> in {-2,-1,0,1,2}; structure factor S(q)=|sum_r exp(i q.r)|^2/240
   for q = s*r0, s in {0.25,0.5,...,3} and q = each root (dual points);
   distinct S values, max/min nonzero ratio, candidates vs targets.
F4 Fractal multiplicity: mass ~ M, M^2 (coherent), or sqrt(M), with
   M = b^n or cumulative (b^n-1)/(b-1), b in F1 union set, n=0..6.
   PRIMARY test: generations = consecutive depths n,n+1,n+2, same b
   (single construction; predicts equal successive ratios).
   SECONDARY (selection-penalised): any n1<n2<n3, trials counted.
   Also required effective multiplicities: linear (206.768, 3477.44),
   coherent sqrt (14.379, 58.970), checked against staircase counts and
   subset sums of {240,126,72,40,20,8}.
F5 Generation partition: roots split by <r,r0> sign/parity classes and by
   coordinate-type (112 integer vs 128 half-integer); class-count ratios.

## Bars (fixed now)
- Hit: |candidate/target - 1| <= 0.1% (tight) ; near: <= 1%.
- SOLVED: ONE construction (same family, same rule, generations assigned by
  stated rule, zero fitted parameters) gives BOTH independent ratios
  (mu/e and tau/e) as tight hits, and expected false tight hits over all
  enumerated trials < 0.01.
- PARTIAL: one construction gives both independent ratios within 1% with at
  least one tight, zero fitted parameters; or a new exact structural theorem
  bounding overlay ratios that was not already known (degeneracy = ratio 1
  does NOT count, it is given).
- NOT SOLVED: otherwise, including isolated single-ratio hits, hits needing
  per-generation fitted depths/branching, or hits within expected false-hit
  count. Report closest candidates and trial counts honestly.
- Ledger: 84 counted wins unchanged unless SOLVED-grade; do not edit ledger.

## Outputs
crew5945_check.py, crew5945_summary.json, crew5945_build.md (+ .log) in
~/workspace/theory/vortex_mechanics/. Script asserts root count 240,
staircase counts, target quotient consistency.
