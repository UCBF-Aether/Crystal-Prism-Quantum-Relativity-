# Crew 5940 preregistration — C+U SUPPORT DERIVATION
Date: 2026-12-23. Registered BEFORE any computation in this crew
(novelty grep + reading closed-crew records only).

## Novelty check (grep first, as tasked)
`grep -i -c` on `~/workspace/theory/CPQR-SOLVED.md` /
`~/workspace/theory/vortex_mechanics/STATUS.md`: "support derivation",
"gradient support", "block support" 0/0 each; "C+U" and
"colour+unpaired" 0/0; "staircase" 1/0. Ledger 84 counted wins
(42 SOLVED, 18 DERIVED, 22 VERIFIED, 2 CONSTRUCTED); report only,
do not edit unless SOLVED-grade.

## Given / closed, do not repeat
- 5935 PARTIAL: unique D5 enriched 6.04x by E4 under row(P) gradient;
  rep A2 orbit 0 wins in row(P)/ker(P) cells; targets pull opposite.
- 5936 PARTIAL: quartic projection axes select D5 (basin 1.0) given
  chosen potential/sign/form; A2 orbit never selected.
- 5937 PARTIAL: quadratic coupling structurally blind to unique D5 in
  row(P) (Q_u = cI + Farkas certificate); E4 first faithful invariant;
  form/sign/scale not derived; A2 orbit 0 under all forms tested.
- 5938 PARTIAL: blocks C={1,2,3} colour, Phi={5,6,7} phi-partners,
  U={4,8} unpaired (1-indexed). Gradient isotropic in block-union
  subspace, E4/E6: joint both-target strict win C+U/E6 0.00560 =
  42.3x independent-uniform, C+U/E4 38.9x, C+Phi ~10x, all other
  unions 0; A2 target wants C, D5 target wants Phi/U; subspace, form
  and direction unselected. This crew does NOT re-run that MC scan;
  it asks whether staircase structure itself derives the C+U support
  and proves the complementary-target mechanism exactly.
- Closed 5918-5934 not reopened. Geometry (E8 roots, P with pairs
  (1,5),(2,6),(3,7) weights 1,phi, unpaired 4,8; G order 192;
  27 D5s, unique D5; 1120 A2s, rep orbit size 4) reused from
  5918/5920/5935/5938 constructions, credited.

## Questions (closed list, no additions after numbers)
Q1 Mechanism exact: block-energy anatomy of both targets.
  For a root set S, block energies E_B(S)=sum_{r in S} ||r_B||^2,
  B in {C,Phi,U} (trace of Q_S restricted to block B).
  (a) Rep A2: is E_C maximal possible (=6, all energy in C), and how
      many of 1120 A2s share E_C=6? E4 score identity
      9||Pi_plane g||^4 <= 9||g_C||^4 checked.
  (b) Unique D5 among 27: ranks of E_C, E_Phi, E_U (is it extremal
      in U and/or anti-extremal in C?).
  (c) Span anatomy: principal angles / projection energies of
      span(unique D5) (dim 5) and rep A2 plane (dim 2) against each
      block and each proper block union.
  (d) Expected E4 score under isotropic g in each proper block union,
      E[sum_r (g.r)^4] = 3/(d(d+2)) sum_r ||Pi_union r||^4, for both
      targets vs competitor means/maxima: does the exact expected-
      score ordering reproduce 5938's joint ordering
      (C+U > C+Phi >> rest = 0) without Monte Carlo?
Q2 G-symmetry obstruction: action matrices of G (192) on C vs Phi
  identical? All 6 proper unions G-invariant? Transversals (one coord
  from each pair + both unpaired, dim 5): how many, how many
  G-invariant, which? If C and Phi are isomorphic G-reps, any purely
  G-invariant support criterion ties C+U with Phi+U, whose 5938 joint
  rates differ (42.3x vs 0) — G alone cannot derive C+U.
Q3 P-weight narrowing: W = diag(||P e_i||^2) eigenvalues per block;
  which proper unions are lower/upper level sets of W? Mean projected
  energy trace(P Pi_S P^T)/dim S for each union; is C+U extremal
  among dim-5 G-invariant unions, and is any threshold/sign choice
  forced by staircase data or left as a binary input?
Q4 Canonical staircase potentials (closed list, both signs each):
  V1=sum_i w_i g_i^2, V2=sum_i w_i g_i^4 (w_i=||P e_i||^2),
  V3=sum over pairs/unpaired of (pair energy)^2.
  Extremizers on S^7 (analytic + numeric check): does any extremizer
  set equal / concentrate on C+U support (zero Phi component with
  both C and U components generic), rather than a single block/axis?
Q5 Minimal-projection transversal principle: among G-invariant
  proper unions, and among dim-5 transversals, rank by mean ||Pg||^2.
  Does "internal gradient = minimal physical projection" uniquely
  output C+U, or does it output U (dim 2) / need a dimension or
  threshold input not in staircase data?

## Quantitative bars (fixed in advance)
- SOLVED: a principle using only staircase data (P, G, shells/blocks;
  no target input, no chosen sign/threshold/dimension) whose unique
  output is C+U support (or a distribution concentrated there), so
  5938's joint enrichment becomes derived, not relocated.
- PARTIAL (mechanism + narrowing): Q1 proves exact complementary
  block anatomy (rep A2 all-C energy AND unique D5 extremal in the
  complementary block energies, ranks 1 or 27 as appropriate) AND
  Q2-Q5 narrow the support choice from 6 unions to at most 2
  candidates including C+U via staircase data, with the remaining
  binary choice (sign/threshold/C-vs-Phi/dimension) named exactly.
- NOT SOLVED: mechanism not extremal as stated, or narrowing fails,
  or every route needs target input / an unforced choice among >2.
Ledger: 84 unchanged unless SOLVED; report only, no edit.
Files: crew5940_prereg.md, crew5940_check.py, crew5940_summary.json,
crew5940_build.md; independent rerun crew5940_verify.py (fresh code
path, direct sums / random G elements / random g checks).
