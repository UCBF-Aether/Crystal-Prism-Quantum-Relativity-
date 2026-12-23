# Crew 5936 — direction selection by dynamics / history / arrow

Date 2026-12-23. Prereg: `crew5936_prereg.md` (bars fixed before compute).
Script: `crew5936_check.py` (exit 0, 556 s, seed 5936; log
`crew5936_check.log`). Numbers: `crew5936_summary.json`.
Geometry reused from Crew 5918/5920/5935. Closed 5918–5935 respected.

## Verdict: PARTIAL (one dynamics mechanism; selection not derived)
Prereg PARTIAL bar (i) is met by exactly one candidate: gradient
ascent on the projection-quartic potential. SOLVED is not met:
potential form and sign are chosen, E4-vs-E2 coupling is chosen,
the rep A2 orbit is never selected, and every history/arrow
candidate adds no selection power. Ledger 84 counted wins
(42/18/22/2) unchanged, reported not edited.

## What works: projection-quartic dynamics (D2b, max)
V(g) = sum_a ((P g)_a)^4 on S^7. P rows are orthonormal (err 0.0),
so |P g| <= 1 and V <= (|P g|^2)^2 <= 1, equality iff g = ±P row a:
global maxima are exactly the 3 staircase axes (mod sign), a
G-orbit, and G fixes the unique D5 (verified all 192 elements).
Gradient ascent from 1000 isotropic ICs: 1000/1000 endpoints
strictly select the unique D5 under E4 (basin fraction 1.0,
bar was >= 0.5); each axis wins D5-E4 with relative margin
0.035144 (independent direct root sums, seed 777; ascent median
axis distance 0, first-200 endpoint unique-D5 fraction 1.0).
So given this potential, dynamics removes the continuous direction
choice entirely — direction is selected up to a symmetry that
fixes the target. Caveats, all load-bearing: (1) form is chosen —
projection-quadratic V = ||P g||^2 maximises on the whole row(P)
S^2 (endpoint unique-D5 fraction 0.243 ≈ static row(P) 0.2236,
889 clusters: subspace only); (2) sign is chosen — minimising
the same quartic lands in ker(P) (basin unique-D5 0.089);
(3) coupling form is chosen — at the axes D5-E2 is an 8-way tie
(basin strict 0.0), only E4 selects; (4) A2 fails — axes pick
single non-representative A2s (58/7/63), orbit-exact fraction 0;
(5) ascent is slow near the ker(P) saddle (measure-zero stable
manifold; finite-time endpoints still all selected unique D5).
A derivation of why the time-field potential is +sum_a ((Pg)_a)^4
and the coupling quartic would be needed to go further; neither
is supplied here.

## What does not work
- D1 root-sum potentials: V2/V4/V6 exactly isotropic (anisotropy
  0.0; V4 = 36.0, std 1e-14 — E8 has no invariant below degree 8
  except |g|^2 powers). V8 is anisotropic (max 39.0 at half-integer
  directions, min 28.5) but endpoint unique-D5 fractions
  0.034/0.023 ≈ uniform 1/27, A2 orbit 0. The principled
  first-anisotropic form selects nothing relevant.
- D2 shell-weighted quartics: rho^2 weight maximises (value 42)
  on a continuum (891 clusters, endpoint fraction 0.235 ≈ static
  row(P)); rho^4 weight has discrete maxima (6 clusters) but they
  select tied wrong D5 pairs {1,25}/{2,26} — target fraction 0.0.
  Weight choice flips continuum/discrete/wrong: form is the pick.
- D3 co-evolution (g ascends incumbent's coupling, S switches):
  history locks in the IC. Mean switches 0.0–0.26; final target
  fractions = static baselines (D5 E4 R8 0.036–0.0375 ≈ 1/27;
  row(P) 0.257/0.231 vs static 0.228, <2x; E2 row(P) 0.0;
  A2 R8 0.001–0.003 ≈ uniform, row(P) 0.0). Distinct finals
  17–27 D5s, 650–679 A2s. No bar (ii) enrichment.
- D4 arrow-as-sweep (E2->E4 lambda sweep, delta=0.05 hysteresis):
  arrow direction matters but hurts — row(P) sweep-up final
  target 0.082, sweep-down 0.171, both below static E4 0.228
  (fresh-seed rerun 0.081/0.167 vs static 0.224). Ker(P)
  0.071/0.075 vs static 0.081; R8 ≈ uniform both ways.
  Hysteresis lag blocks the target more than it protects it.
- D5 arrow-as-alignment/rotation-sign: alignment fixes at most
  the row(P) subspace (S^2 remains; static prob 0.224 rerun).
  CW-only rotation: final target CW vs CCW 0.038/0.036 (E2 R8),
  0.044/0.044 (E4 R8), 0.196/0.216 (E4 row(P)), finals differ
  42–53% — sign changes who wins, not whether the target does.
  |g|(t) history: scale/sign invariance (5935), no effect.

## Grade
**PARTIAL** — dynamics can select the gradient direction up to
G (basin 1.0, margin 0.035144) conditional on a chosen
projection-quartic potential, chosen sign, and chosen E4
coupling; A2 orbit, generations, and form/sign derivation remain
open, and history/hysteresis/arrow candidates (D3–D5) add zero
or negative selection. Next claim needs a derivation of the
potential/coupling form from staircase/time-field dynamics, not
another direction scan.
