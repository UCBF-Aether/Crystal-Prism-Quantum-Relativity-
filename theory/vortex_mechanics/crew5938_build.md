# Crew 5938 — extremal A2 under gradient: other orbits / forms, both targets together

Date 2026-12-23. Prereg: `crew5938_prereg.md` (bars fixed before compute).
Script: `crew5938_check.py` (exit 0, seed 5938, N=20000/distribution,
log `crew5938_check.log`). Numbers: `crew5938_summary.json`.
Independent rerun: `crew5938_verify.py` (fresh seed 777, direct root
sums, log `crew5938_verify.log`) — agrees (below). Geometry reused
from 5918/5920/5935. Closed routes respected; 5936/5937 (direction
dynamics, form-selection principle) not duplicated.

## Verdict: PARTIAL (mechanism only; selection NOT derived)

Per prereg bars, PARTIAL is earned by (ii) A2-target enrichment
>=2x under new form E6 in block-union subspaces and (iii) joint
both-target enrichment >=2x. SOLVED is not met: no canonical
root-orbit direction selects either target under any form, let alone
both; the winning subspace and form remain unselected inputs.
Ledger 84 counted wins (42/18/22/2) unchanged, reported not edited.

## Headline: the two targets want complementary blocks; C+U gets both
Blocks C={1,2,3} colour, Phi={5,6,7}, U={4,8} unpaired. Gradient
isotropic in a block-union subspace, strict-win probabilities
(N=20000, tie-aware):
- A2 target (rep orbit, 4/1120, uniform 0.00357): C alone 1.00000
  (280x — only the 4 rep-orbit A2s ever reach the top; confinement
  to the colour space where the orbit lives, near-tautological);
  C+U 0.08915 (24.96x); C+Phi 0.03055 (8.55x); every subspace
  without C (Phi, U, Phi+U) and row(P)/ker(P) controls: exactly 0.
- D5 target (unique, uniform 1/27), E6 form: U alone 1.00000;
  Phi 0.65455; C+U 0.26045 (7.03x); C+Phi 0.15145; C alone 0.00000.
  The D5 wants Phi/U components, the A2 wants C — opposite pulls,
  as in 5935, now localised to blocks.
- Joint both strict, same g, same form: C+U/E6 112/20000 = 0.00560,
  42.3x the independent-uniform baseline (1/27)(4/1120)=0.000132,
  Wilson95 [0.00466, 0.00673]; C+U/E4 (control form, joint quantity
  new) 103/20000, 38.9x; C+Phi/E6 27/20000, 10.2x; C+Phi/E4 9.45x.
  Every other distribution/form cell: joint 0 (R8/Emin: 1).
  P(A2 target | D5 strict) in C+U/E6 = 0.0215 (6.0x uniform).
  Winner-pair compatibility (winning D5 inside winning A2's
  complement E6): 0.0242 in C+U/E6 vs 0.00357 for random pairs;
  unique D5 is compatible with all 4 rep-orbit members.

## Other forms: mostly no new A2 information (exact identities)
- For any A2, with m=||Pi_S g||: E2 = 6 m^2 and E4 = 9 m^4 exactly
  (verify script: identity err <=1.5e-14), so E2/E4 A2 orderings are
  IDENTICAL; E6 = m^6(15 + 1.5 cos 6theta) (theta = in-plane angle)
  is a +-10% angular modulation — A2 strict-win counts under
  E2/E4/E6 came out identical in every cell. The A2 enrichment
  above is a subspace effect, not a sextic effect; form novelty
  for the A2 side is illusory and is not claimed.
- E1abs sum |g.r|: A2 strict wins 0 in every cell (top ties always);
  D5 strict 0 everywhere. Dead form.
- Emin (orthogonality-seeking): A2 enriched nowhere >=2x (best
  row(P) 0.00655, 1.83x); joint 0 except R8 (1/20000). Dead.
- Complement-E4 (select A2 via its 72-root E6 complement, N=10000):
  A2 target 0 in C, U, C+U, Phi+U, ker(P); row(P) 0.00670 (1.88x,
  below the 2x bar; fresh-seed verify 0.00800 at N=4000 — borderline,
  bar judged on the preregistered sample); C+Phi 1.04x. The extremal
  complement does not select the extremal embedding.

## Other orbits
- Canonical directions: one representative root from each of the 13
  G-orbits on roots. No form (E2/E4/E6/E1abs/Emin/compE4) strictly
  selects the D5 target, the A2 target, or both, for any of the 13.
  (Root r0 direction ties all 27 D5s at score 0 — it is orthogonal
  to the whole representative E6.)
- A2 orbit win-share map (45 G-orbits, E6): orbits ever reaching
  the top — C 1/45 (rep orbit only, enrichment 280, rank 1),
  C+U 19/45 (rep rank 1, 24.96x), C+Phi 30/45 (rep rank 3, 8.55x),
  row(P) 4/45 (rep excluded), ker(P) 18/45 (rep excluded),
  Phi/U/Phi+U rep excluded, R8 45/45 (rep 1.09x, uniform as it must
  be). Structural exclusion of the extremal orbit is exactly
  "gradient has no colour-block component or is P-locked".

## Independent verification (fresh seed 777, direct sums)
C+U/E6: D5 0.26283, A2 0.08750, joint 0.00483 (N=6000; main
0.26045 / 0.08915 / 0.00560). C/E6 A2 1.00000; U/E4 D5 1.00000;
row(P) compE4 A2 0.00800 (main 0.00670). E2/E4 A2 identities
err <=1.5e-14. Matches within MC error.

## Grade
**PARTIAL** — a joint mechanism exists on paper: a gradient
confined to colour+unpaired blocks (C+U, no Phi) under E4/E6
enriches BOTH targets together 39-42x over independent-uniform,
the first cell in 5935+5938 where the extremal A2 and unique D5
win together at all. Selection is NOT derived: why the gradient
would live in C+U (or C+Phi), why E4/E6 over E2 (identical A2
ordering; D5 side differs), and the direction inside the subspace
are all unselected inputs — the hand-pick is relocated to subspace
choice, exactly the 5935 caveat one level up. No mass ratio,
hypercharge value, or embedding selection is derived. A future
claim needs dynamics fixing the gradient's block support (5936's
territory) — if it cannot produce C+U-like support, this joint
enrichment is unreachable and the both-targets problem stays open.
