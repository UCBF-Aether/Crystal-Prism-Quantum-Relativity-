# Crew 5935 preregistration — TIME FIELD / VEV SELECTION
Date: 2026-12-23. Registered BEFORE any computation in this crew
(novelty grep and reading closed-crew records only).

## Novelty check (grep first, as tasked)
`rg -i 'vev|selection|time field|gradient'` on
`~/workspace/theory/CPQR-SOLVED.md` and
`~/workspace/theory/vortex_mechanics/STATUS.md`, then word-boundary counts:
- CPQR-SOLVED.md: \bvev\b 33, \bselection\b 3574, \btime field\b 0,
  \bgradient\b 131, \bstaircase\b 2 (both "devil's staircase", mode-locking
  crew — not the BERPC staircase).
- STATUS.md: \bvev\b 26, \bselection\b 3237, \btime field\b 0,
  \bgradient\b 116, \bstaircase\b 0.
Raw "time field" substring hits are all "runtime fields". VEV/selection/
gradient language is old and generic; a time field coupled to the BERPC
staircase layers as a selection principle is not in either ledger.
Ledger stands at 84 counted wins (42 SOLVED, 18 DERIVED, 22 VERIFIED,
2 CONSTRUCTED); this crew reports, does not edit, the ledger.

## Closed, do not repeat
- 5921 breaking field/VEV aligned with staircase layers: alignment
  preserves S3, forced degenerate pair. This crew differs: the coupling
  is a *direction* (gradient of a time field), not a layer-aligned VEV,
  plus *history* dependence (path/hysteresis), which 5921 did not test.
- 5920 D5 volume, 5918 combinatorics/group/fiber, 5919 fiber spectra,
  and jewel/E9-E11/clock/fractal/push/phonons 5922-5932: not reopened.
  Geometry (E8 roots, projection P, shells, 27 D5s, 1120 A2s, group G
  order 192) is reused from 5918/5920 constructions, credited, not
  re-derived as novelty.

## Targets (given)
- Unique D5: 1 of 27 D5 subsystems of the representative E6, unique
  shell signature (hypercharge D5 of the BERPC record).
- Extremal embedding: representative (colour) A2, G-orbit size 4 of
  1120 A2 embeddings (its orthogonal complement is the extremal E6).
  Selection target = that 4-member orbit (a single member would need
  breaking G itself, which no candidate here claims).
- Generations: three distinct masses, ratios of a charged sector
  (lepton primary 1 : 206.77 : 3477.23, as 5919/5921).

## Hypothesis and closed candidate list (no additions after numbers)
Time field tau; only its gradient g = grad(tau) can couple
directionally. |g| is the scale, g/|g| the direction, and the path
g(t) the history. Candidates, fixed now:
T1. Quadratic coupling E2(S;g) = -sum_{r in S} (g.r)^2, S ranging over
    the 27 D5s and separately the 1120 A2s. (Linear coupling
    sum g.r vanishes identically since S = -S; checked numerically.)
T2. Quartic coupling E4(S;g) = -sum_{r in S} (g.r)^4 (first
    root-symmetric nonlinear term; cubic also vanishes by S = -S).
T3. History/hysteresis: incumbent candidate S is retained while
    g(t) rotates a full turn in a random 2-plane, switching only when
    a challenger beats the incumbent's E2 by relative margin
    delta = 0.05. Clockwise vs counter-clockwise final winner and
    switch counts compared (200 seeded planes, D5 set).
T4. Generations from pair-space gradient components:
    m_a proportional to (g_a)^2, a = 1,2,3 pair components.
Gradient distributions / direction sources, fixed now:
 (a) canonical staircase directions (closed list, representatives up
     to G-orbit): e1 (colour axis), e5 (phi axis), e4 (unpaired axis),
     (e4+e8)/sqrt2, (e4-e8)/sqrt2 (shell-0 roots), normalised first
     row of P, w = (1,1,1,0,phi,phi,phi,0)/|w| (staircase weights),
     u = (1,1,1,0,1,1,1,0)/|u|.
 (b) isotropic g in R8; (c) g in row(P) (physical 3-space gradient
     lifted); (d) g in ker(P) (internal gradient). Seeded Monte Carlo
     (seed 5935): N=60000 per distribution for E2, N=20000 for E4,
     both candidate sets. Winner frequencies, distinct winners,
     target win probability with 95% Wilson interval, relative margin
     (E_second - E_winner)/|E_winner|.
Invariance checks: winner under g -> -3.7 g identical (scale/sign
cannot select); E2 projector identity sum_{r in S}(g.r)^2 =
c_S ||Pi_S g||^2 verified numerically (c_D5=16, c_A2=3 per 5920/5918).

## Quantitative bars (fixed in advance)
- SOLVED: a canonical direction from list (a) (no continuous input,
  no hand-pick) under E2 or E4 (no fitted parameter beyond overall
  scale) strictly uniquely selects BOTH the unique D5 (1/27) and the
  representative A2 orbit (winner set = exactly its 4 members, or the
  representative alone), relative margin > 1e-9 in both, AND T4 gives
  3 distinct generation masses with both ratios of a charged sector
  within 1% using at most 1 fitted dimensionless parameter.
  (Selection derived with no hand-pick + quantitative consequence.)
- PARTIAL (mechanism): not SOLVED, but either (i) a canonical
  direction strictly selects one of the two targets, or (ii) the
  target win probability under a principled distribution (b/c/d)
  is enriched at least 2x over uniform (1/27 for D5; 4/1120 for the
  A2 orbit) with the Wilson interval excluding uniform, for E2 or E4.
  Generic unique-winner-for-generic-g and generic hysteresis alone do
  NOT earn PARTIAL: any random energy does that.
- NOT SOLVED: neither bar met — i.e. selection is relocated into the
  choice of direction/path/initial incumbent (continuous hand-pick),
  target not enriched, and/or T4 needs 2 direction dof for 2 ratios
  (fit, zero prediction).
Ledger: 84 counted wins unchanged unless SOLVED; report only, no edit.
Files: crew5935_prereg.md, crew5935_check.py, crew5935_summary.json,
crew5935_build.md (build log).
