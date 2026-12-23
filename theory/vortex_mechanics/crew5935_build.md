# Crew 5935 — time field / VEV selection (gradient direction + history)

Date 2026-12-23. Prereg: `crew5935_prereg.md` (bars fixed before compute).
Script: `crew5935_check.py` (exit 0, ~24 s, seed 5935; log
`crew5935_check.log`). Numbers: `crew5935_summary.json`.
Geometry reused from Crew 5918/5920. Closed routes respected: no
layer-aligned VEV repeat (5921), no D5 volume (5920), no
combinatorics/group/fiber/jewel/E9-E11/clock/fractal/push/phonons.

## Verdict: PARTIAL (mechanism only; selection NOT derived)

Per prereg bars, PARTIAL is earned two ways: (i) canonical staircase
directions strictly select the unique D5 under the quartic coupling,
and (ii) the unique D5 is enriched >=2x over uniform under principled
gradient distributions. SOLVED is not met: no direction selects both
targets, generations need 2 direction dof for 2 ratios, and the
direction / coupling form / distribution remain inputs. The time
field relocates the hand-pick; it does not remove it. Ledger 84
counted wins (42/18/22/2) unchanged, reported not edited.

## What the coupling can and cannot do (exact checks)
- Linear coupling sum_{r in S} g.r = 0 identically (S = -S; numeric
  max 0.0). A time gradient cannot couple linearly to a root system.
- Quadratic E2 = -sum (g.r)^2 = -c_S ||Pi_S g||^2 exactly
  (c_D5 = 16, c_A2 = 6; identity err <= 5.4e-14). Prereg wrote
  c_A2 = 3 — corrected in script; a positive constant, winners
  unchanged, disclosed here rather than editing the prereg.
- Winner invariant under g -> -3.7 g (checked): |grad tau| (the
  scale) and its sign cannot select anything. Only direction and
  history can.
- Isotropic g in R8 cannot select: all 27 D5s (resp. 1120 A2s) are
  conjugate under the Weyl group, so win probabilities are exactly
  uniform. MC confirms: D5 E2 0.03637, E4 0.03755 (uniform 1/27 =
  0.03704); A2-orbit E2 0.00357 (uniform 4/1120 = 0.00357), E4
  0.00295. Every candidate wins for some direction (27/27, 1120/1120
  distinct winners) — direction choice IS candidate choice.

## Canonical directions (closed list of 8)
- E4 (quartic) strictly selects the unique D5 for 3 of 8: e5 (phi
  axis) and e4 (unpaired axis), score 16 vs 13, relative margin
  0.1875 exactly; normalised P row 1, margin 0.0351.
- E2 selects it for none (winner tie-sets of size 8-16 containing or
  excluding it). Coupling form is decisive and underived.
- No canonical direction selects the representative A2 orbit under
  E2 or E4 (winner sets 1-84, never the 4-orbit; w/u directions pick
  a single non-representative A2, index 880).
- T4 pair components for every canonical direction are degenerate or
  zero ((1,0,0), (0,0,0), or (1,1,1)/sqrt3): no generation splitting.

## Monte Carlo enrichment (tie-aware; strict-win probabilities)
Exact ties at the top are common for g in row(P) (60.9% D5-E2, 67.7%
D5-E4 of samples); stats are strict-win / in-tie-set / fractional
credit, since plain argmax biases toward index 0 = the unique D5.
Its row(P)-E4 wins are all strict, so the headline survives.
- row(P) gradient (physical 3-space), E4: unique D5 strict-win
  0.22360 (Wilson95 [0.21788, 0.22943]), enrichment 6.04x over 1/27.
  But E2: 0.00000 in 60000 — never wins. Form flips the answer.
- ker(P) gradient (internal), E4: 0.08085 [0.07715, 0.08471],
  enrichment 2.18x. E2: 0.02922 (0.79x, depleted).
- Representative A2 orbit: 0 wins in every row(P)/ker(P) cell
  (E2 n=60000, E4 n=20000 each); only 46-52 (row) / 416-424 (ker)
  of 1120 A2s ever reach the top. Constrained gradients structurally
  exclude the extremal embedding while enriching the unique D5 —
  the two targets pull opposite ways; no candidate here gets both.
- Independent verification (fresh seed 777, direct root sums,
  separate code path): row(P) E4 strict 0.22940, ker(P) 0.08160,
  R8 0.03720; canonical e4/e5 score 16 vs 13. Matches.

## History (T3 hysteresis) and generations (T4)
- Rotating g(t) a full turn with 5% switching margin: final incumbent
  differs clockwise vs counter-clockwise in 44% of 200 random planes
  (mean switches 2.74 CW / 2.43 CCW). History dependence is real but
  generic — the path and initial incumbent are the new hand-pick.
  Per prereg, generic hysteresis alone earns nothing.
- T4 m_a propto (g_a)^2: direction on S2 has 2 dof, ratios to fit
  are 2, predicted ratios 0. Lepton ratios fitted exactly
  (residual 1.1e-16) by direction choice alone — a fit, not a
  prediction, and canonical directions give degenerate components.

## Grade
**PARTIAL** — mechanism with quantitative consequence (canonical E4
selection of unique D5, margins 0.1875/0.0351; 6.04x / 2.18x
enrichment), selection not derived: direction, E2-vs-E4 form, and
gradient distribution are all unselected inputs; A2 orbit never
selected or enriched; generations are a 2-dof fit. A future claim
needs dynamics that fixes grad(tau)'s direction and coupling form
from staircase data, and a route that selects D5 and the extremal
embedding together. No hypercharge value or mass ratio is derived.
