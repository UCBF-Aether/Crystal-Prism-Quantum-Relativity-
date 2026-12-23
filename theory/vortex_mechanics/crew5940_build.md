# Crew 5940 — C+U support derivation

Date 2026-12-23. Prereg: `crew5940_prereg.md` (bars fixed before compute).
Script: `crew5940_check.py` (exit 0, log `crew5940_check.log`).
Numbers: `crew5940_summary.json`. Independent rerun:
`crew5940_verify.py` (fresh seed 777, direct coordinate checks, log
`crew5940_verify.log`, exit 0) — agrees. Geometry reused from
5918/5920/5935/5938. Closed 5918–5938 not repeated; 5938's joint MC
scan not re-run.

## Verdict: PARTIAL (mechanism exact + support narrowed to 2; not derived)
Per prereg bars, PARTIAL is earned: exact complementary block anatomy
plus staircase narrowing of the support from 6 unions to 2 candidates
including C+U, with the remaining binary choice named. SOLVED is not
met: no staircase-only principle with no sign/threshold/dimension
input uniquely outputs C+U. Ledger 84 counted wins (42/18/22/2)
unchanged, reported not edited.
Prereg slip disclosed: Q1a wrote maximal E_C = 6; 6 roots of norm^2 2
give 12. Bar judged on extremality/rank as registered; count at the
maximum is 4 (below), not the mis-stated value.

## Mechanism: the targets are exactly block-complementary
Blocks C={1,2,3}, Phi={5,6,7}, U={4,8} (1-indexed). Block energies
E_B(S) = sum_{r in S} ||r_B||^2:
- Representative A2 orbit: (E_C, E_Phi, E_U) = (12, 0, 0) for all 4
  members — maximal E_C among all 1120 A2s, attained by exactly 4
  A2s, i.e. exactly the representative orbit. Its plane lies in C
  (span projection energy 2.0 on C, 0 elsewhere); E4 score
  = 9||Pi_plane g||^4 <= 9||g_C||^4 (identity err 9.8e-15).
- Unique D5: (0, 48, 32) — E_C = 0, uniquely minimal among the 27
  D5s (mean 13.33, max 15; no other D5 at 0), E_Phi maximal (48,
  tied by 5), E_U maximal (32, tied by 7). Its span is exactly
  Phi+U (dim 5, projection energy 5.0 on Phi+U, ~0 on C). Verify:
  exactly 40 E8 roots vanish on C — the unique D5 is the coordinate
  D5 on coords {4,5,6,7,8}; exactly 12 roots are supported in C.
- So the pair partitions the coordinates: A2 plane in C, D5 span
  = Phi+U, C and Phi+U complementary. That is the complementary-
  targets mechanism of 5938, exact: the A2 score sees only g_C;
  the D5 score sees only g_Phi and g_U.
- Factorisation in C+U (verify, err 0.0): with g_Phi = 0, the A2
  target score depends only on g_C and the D5 target score only on
  g_U — independent components of an isotropic gradient. In C+Phi
  they also factor (g_C vs g_Phi), but 5938: U-alone D5 strict-win
  is 1.00000 vs Phi-alone 0.65455, and A2 competitors are helped
  less by U than by Phi. C+U is the union where each target keeps
  its best private block (C for A2, U for D5) and the shared
  competitor-feeding block Phi is absent.
- Honest limit (Q1d): expected E4 does NOT explain the D5 side.
  In C+U the unique D5's expected E4 is 3.429, rank 23/27, below
  the competitor mean 4.286 (MC verify 3.413) — yet its strict-win
  rate is 0.260 (5938). The enrichment is a tail/factorisation
  effect (score driven by the 2-dim g_U alone, where it always
  wins when isolated), not a mean advantage. A2 side: rep expected
  E4 in C+U 2.057, rank 1 (tied by 40), vs C+Phi 1.500 (tied by
  80) — mean ordering does favour C+U there.

## Why C+U is natural — and why it is still not derived
- G alone cannot pick it (Q2): G's action matrices on C and Phi are
  identical for all 192 elements (C and Phi are isomorphic G-reps);
  all 6 proper unions are G-invariant; of the 8 dim-5 transversals
  (one coord per pair + both unpaired) exactly 2 are G-invariant:
  C+U = {1,2,3,4,8} and Phi+U = {4,5,6,7,8}. Any purely
  G-invariant criterion ties them, but 5938 joint rates are 42.3x
  vs 0. Symmetry narrows 8 transversals to 2; it cannot break the
  C/Phi tie. P must do that.
- P weights break it (Q3): w_i = ||P e_i||^2 is 0.276393 on C,
  0.723607 on Phi, 0 on U (pair sums exactly 1). C+U is exactly
  the set of minority-weight coordinates {w_i < 1/2} = {1,2,3,4,8}
  (verify), and a lower level set of W; lower level sets among the
  6 unions are exactly {U, C+U}, upper are {Phi, C+Phi}. Mean
  projected energy trace(P Pi_S P^T)/dim: U 0, C+U 0.1658, C
  0.2764, Phi+U 0.4342, C+Phi 0.5, Phi 0.7236. Among transversals
  C+U uniquely minimises projection (next 0.2553); among all unions
  only U is lower.
- Canonical potentials do not land on C+U (Q4): V1 = sum w_i g_i^2
  and V2 = sum w_i g_i^4 extremise on Phi axes (max, 0.7236) or
  the U plane (min, 0); pair-energy quartic V3 extremises on one
  pair (max 1) or equal pair energies (min 0.25, generic full
  support). No closed-list potential has C+U as extremizer set.
- Minimal-projection principle (Q5): "internal gradient" alone
  outputs U (mean projection 0), where the A2 target scores 0 and
  joint win is 0 (5938). Getting C+U needs one extra binary input:
  either dimension/transversal (support is a dim-5 transversal, or
  a lower level set strictly larger than U), or minority-vs-majority
  sign (w < 1/2 rather than the Phi+U majority transversal). Each
  is a single named binary choice, but staircase data does not
  force it — the hand-pick is narrowed from 6 unions to 2
  candidates ({U, C+U} by level sets, {C+U, Phi+U} by G-invariant
  transversals), not removed.

## Grade
**PARTIAL** — mechanism proved exactly (targets block-complementary:
A2 all-C energy attained only by the rep orbit; unique D5 zero-C,
span exactly Phi+U; C+U factorises the two target scores onto
independent g_C / g_U components, D5 enrichment a tail effect with
below-mean expected score) and support narrowed to 2 candidates by
staircase data alone (G-invariant transversals; P-weight lower level
sets; C+U = minority-weight coordinates, unique minimal-projection
transversal). NOT SOLVED: one binary input (minority sign, or
transversal/dimension) remains unforced; canonical potentials
extremise elsewhere; direction inside C+U and E4/E6 form remain
unselected (5936/5937 territory). No mass ratio, hypercharge value,
or embedding selection is derived. A future claim needs dynamics
that forces the gradient onto minority-weight coordinates — or
equivalently a dim-5 transversal support — from staircase/time-field
data; absent that, 5938's 42.3x joint enrichment stays conditional
on a 1-bit support choice.
