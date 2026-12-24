# Crew 5982 — branching rules vs shell occupancy (2026-12-24)
Grade: PARTIAL. Branching exact from roots/weights, but standard Lie theory;
shells do not separate reps. Position-partition holds only for P-aligned
embeddings. Ledger unchanged: 84 counted wins — 42 SOLVED, 18 DERIVED,
22 VERIFIED, 2 CONSTRUCTED.

- B1 PASS 248: roots split 72 E6 + 6 A2 + 81 + 81. Rest splits into 6 A2
  pairing groups of 27; triplet groups share one E6 weight set (27 weights,
  |w|^2=4/3, pairings vs E6 roots {-1:16,0:40,+1:16}), antitriplet = negatives.
  248=(78,1)+(1,8)+(27,3)+(27bar,3bar), derived not cited.
- B2 PASS E6->D5xU1: roots by charge <r,w0>: 40 (D5) + 16 + 16bar;
  78=45+1+16+16bar. 27 charges <w,w0>: +1/3 x16, -2/3 x10, +4/3 x1
  => 27=16+10+1 (D5 comps distinct, norms 5/4, 1, 0); 27bar conjugate.
- B3 PASS 56: E7 (126 roots) minuscule orbit of u=(-1/2,1/2,1,0..) size
  exactly 56, |w|^2=3/2, pairings {-1,0,1}. U1 coeff: +1/3 x27 (E6 comps =
  27 set exactly), -1/3 x27 (27bar set), +-1 x1+1 (comp 0).
  56=27+27bar+1+1 -> D5: (16+10+1)+(16bar+10+1)+1+1.
- B4 FAIL-predictive (shells), PASS-aligned (positions): sector shell
  signatures overlap heavily (E6 7 shells, 27x3 9 shells, shared shells
  1,4,7,9; D5 3 shells vs 16/16bar 4 shells shared). Staircase does NOT
  predict reps by shell. But aligned embedding partitions positions exactly:
  E6 35 + A2 6 + (27,3) 48 + (27bar,3bar) 48 = 137, pairwise disjoint;
  D5 19 + 16-sector 8 + 16bar-sector 8 = 35. E7 67, E6 35, E8 137 reproduced.
  27 weights project to 16 positions, 8 exact r2 values, none on root shells;
  56 weights to 34 positions, 6 r2 values, none on root shells.
- B5 verify (all embeddings): 1120 A2 subsystems; position-partition
  (35,6,48,48 disjoint, sum137) holds for exactly 80/1120 — the minimum-35
  class; all others overlap (sums 138-228). 27 D5s: partition of 35 holds
  for 7/27 (19+8+8 x1 unique, 17+9+9 x6), fails 20/27.

Interpretation: branching is intrinsic/standard; rep-on-position prediction
is P-alignment (one-bit/selection anatomy again), not staircase-intrinsic.
No mass/alpha/scale/coupling. PARTIAL, outside ledger.
Files: crew5982_branching_prereg.md, _check.py/.log, _verify.py/.log, _summary.md
