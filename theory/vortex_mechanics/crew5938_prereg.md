# Crew 5938 preregistration — EXTREMAL A2 UNDER GRADIENT: OTHER ORBITS / FORMS, BOTH TARGETS TOGETHER
Date: 2026-12-23. Registered BEFORE any computation in this crew
(novelty grep + reading closed-crew records only).

## Novelty check (grep first, as tasked)
Line counts `grep -i -c` on `~/workspace/theory/CPQR-SOLVED.md` /
`~/workspace/theory/vortex_mechanics/STATUS.md`: extremal 0/0,
sextic 0/0, complement 14/13 (generic), colour/color subspace and
block union 0/0. "5938" substring hits (72/72) are digits inside
unrelated numbers, not this crew. Ledger 84 counted wins (42 SOLVED,
18 DERIVED, 22 VERIFIED, 2 CONSTRUCTED); report only, do not edit
unless SOLVED-grade.

## Given / closed, do not repeat
- 5935 PARTIAL: unique D5 enriched 6.04x by E4 under row(P) gradient
  (strict 0.22360), 2.18x under ker(P); canonical E4 selects it 3/8;
  representative A2 orbit 0 wins in every row(P)/ker(P) E2/E4 cell;
  no candidate selected both targets; generations = 2-dof fit.
- 5918: 1120 A2 embeddings, 45 G-orbits (sizes 4x4,6x4,12x14,24x12,
  48x9,96x2), representative orbit size 4 (4/1120), stabilizer 48;
  signature = complete orbit invariant. 5919: representative E6
  (orthogonal complement of representative A2) has 35 projected
  positions. 5920: 27 D5s of representative E6, unique-signature
  D5 (19 positions) is the D5 target.
- Closed 5918-5934 (combinatorics/fiber/volume/VEV-layer/jewel/
  E9-E11/clock/fractal/push/phonons) not reopened. 5936 (direction
  dynamics/history/arrow) and 5937 (E4-vs-E2 form-selection
  principle) are parallel crews: this crew derives neither a
  direction nor a form principle; it tests the extremal A2 target
  under OTHER orbits and OTHER forms, jointly with the D5 target.
- Geometry (E8 roots, P, shells, 27 D5s, 1120 A2s, G order 192)
  reused from 5918/5920/5935 constructions, credited.

## Targets (both together, primary)
- D5 target: unique-signature D5, 1 of 27.
- A2 target: representative (extremal) A2 G-orbit, 4 of 1120; its
  members' orthogonal complements are E6s (representative's: 35
  projected positions). Selection = winner set exactly that orbit,
  or representative alone. A single non-representative member does
  not count (would need breaking G).
- Joint event: same gradient g, same form, D5 target strict winner
  AND A2 target strict winner (tie-aware, as 5935). Also conditional
  P(A2 target | D5 target) and winner-pair compatibility (winning
  D5 contained in orthogonal complement of winning A2).

## Closed candidate list (no additions after numbers)
Forms (score over roots r in S, maximise unless stated):
F1 E6 sextic sum (g.r)^6. F2 E1abs sum |g.r|. F3 Emin: minimise
E2 = sum (g.r)^2 (orthogonality-seeking sign flip). F4 (A2 only)
complement-E4: sum over the 72 roots of A2-perp E6 of (g.r)^4
(select the embedding via its extremal complement). Controls,
labelled as such, for joint/orbit quantities 5935 did not report:
E2, E4 maximised.
Gradient direction sets / distributions:
D-a Root-orbit directions: one representative root from each of the
  13 G-orbits on 240 roots (5918), up to sign (scores are even).
D-b Block-union subspaces: all nonempty proper unions of staircase
  coordinate blocks C={1,2,3} (colour), Phi={5,6,7}, U={4,8} —
  6 G-invariant subspaces; g isotropic inside each. (5935 tested
  only R8, row(P), ker(P).)
D-c Controls row(P), ker(P), R8 for the new forms F1-F4 + joint.
Monte Carlo seed 5938, N=20000 per distribution (F4 complement:
N=10000, same seed stream), tie-aware strict/in-tie/fractional
credit, Wilson 95% intervals, enrichment vs uniform (1/27 D5,
4/1120 A2 orbit, joint baseline (1/27)*(4/1120)).
Other orbits: all 45 A2 G-orbits — per-orbit fractional-credit win
share and enrichment vs orbit-size/1120, per distribution x form;
which orbits ever reach the top (structural exclusion map), and the
representative orbit's rank. D5 side: orbits of the 27 under the
order-48 subgroup preserving representative E6 (5920 sizes
[1,4,3,3,6,6,2,2]), same win-share accounting.

## Quantitative bars (fixed in advance)
- SOLVED: a root-orbit direction (D-a, no continuous input) under a
  single predeclared form strictly selects BOTH targets at once
  (D5 unique; A2 winner set = representative orbit or representative
  alone), relative margin > 1e-9 both. Selection derived, no
  hand-pick, no fitted parameter.
- PARTIAL (mechanism): not SOLVED, but any of (i) a root-orbit
  direction strictly selects the A2 target alone under F1-F4;
  (ii) A2-target strict-win probability enriched >=2x over 4/1120
  with Wilson interval excluding uniform, under a D-b/D-c
  distribution and form F1-F4; (iii) joint both-target strict-win
  probability enriched >=2x over (1/27)*(4/1120), Wilson excluding
  baseline, any predeclared distribution/form. Controls E2/E4
  earning (ii)/(iii) count only via the joint/orbit quantities not
  reported in 5935, and are labelled control-derived.
  Structural exclusion alone (0 wins, more orbits/forms) earns
  nothing: it extends a 5935 negative, it is not a mechanism.
- NOT SOLVED: neither bar met.
Ledger: 84 unchanged unless SOLVED; report only, no edit.
Files: crew5938_prereg.md, crew5938_check.py, crew5938_summary.json,
crew5938_build.md; independent rerun crew5938_verify.py.
