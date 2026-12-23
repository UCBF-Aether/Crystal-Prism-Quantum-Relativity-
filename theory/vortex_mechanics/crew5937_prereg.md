# Crew 5937 preregistration — FORM SELECTION (E4 vs E2)
Date: 2026-12-23. Registered BEFORE any computation in this crew
(novelty grep + reading Crew 5935 record only).

## Novelty check (grep first, as tasked)
Counts in `~/workspace/theory/CPQR-SOLVED.md` / `vortex_mechanics/STATUS.md`:
`\b5935\b` 0/0, `\b5937\b` 0/0, `form selection` 0/0,
`coupling form` 1/3 (all unrelated: e5 mass-law forms; galaxy
turn-on f(x)), `row(P)` 0/0, `quartic` 27/9 (generic).
No ledger entry derives E4-vs-E2 form for BERPC gradient coupling.
Ledger 84 counted wins (42 SOLVED, 18 DERIVED, 22 VERIFIED,
2 CONSTRUCTED); report only, do not edit unless SOLVED-grade.

## Given (Crew 5935 PARTIAL, not repeated)
Gradient g, score_k(S;g)=sum_{r in S}(g.r)^{2k}, maximise.
E2: unique D5 never wins for g in row(P) (0/60000), canonical
directions never select it. E4: row(P) strict-win 0.2236 =
6.04x uniform 1/27; ker(P) 2.18x; canonical e4/e5/P-row1 select
it. Representative A2 orbit: 0 wins in all row/ker cells, both
forms. Closed 5918-5934 (combinatorics/fiber/volume/VEV-align/
jewel/E9-E11/clock/fractal/push/phonons) and 5935's direction/
history/generation tests: not reopened. Geometry reused from
5918/5920/5935, credited.

## Question
Is there a canonical principle from staircase/projection dynamics
that selects the coupling FORM (not direction), explaining why
row(P) enriches the unique D5 under E4 and excludes it under E2?

## Closed candidate principles (fixed now, no additions after numbers)
F1 Derivative expansion / analyticity: generic even coupling
   sum_r F(g.r), F analytic => a2*score2 + a4*score4 + ...;
   small |g| => E2 leads unless a2=0 exactly. Test: is a2=0
   forced by any staircase/projection symmetry? (Symmetries act
   linearly on g; check invariance of score2 under G/Weyl/sign.)
   Mixed form score2 + lambda*score4: measure lambda_c where
   (a) canonical e4/e5 strictly select unique D5, (b) row(P)
   enrichment crosses 1x and 2x. lambda_c quantifies tuning.
F2 Faithfulness / minimal distinguishing invariant: score2 =
   c_S||Pi_S g||^2 depends only on span(S). score4 is first term
   seeing internal root arrangement. Test tie-breaking power:
   canonical-direction winner-set sizes E2 vs E4 (5935 data,
   recomputed), and whether span alone determines S here.
F3 Quadratic impossibility: is unique D5's row(P) quadratic form
   Q_u(h)=sum_{r in S_u}(h.Pr)^2 dominated — i.e. does NO symmetric
   matrix A (any anisotropic quadratic coupling Tr(A Q_S), rank-1
   g g^T included) make it strict winner among 27? LP feasibility.
   Same test ker(P), and quartic tensor separation (g^{⊗4} exists
   by 5935; check tensor norm/extremality rank among 27).
F4 Moment explanation of row(P) enrichment: sphere means
   E_row[score2]=(1/3)sum|Pr|^2, E_row[score4]=(1/5)sum|Pr|^4
   (unit h in R3); ker(P) analogues in R5 (1/5, 3/35).
   Rank unique D5 among 27 in each moment; check mean advantage
   sign/magnitude vs 5935 win rates. Shell-signature link:
   sum|Pr|^{2k} from shell counts.
F5 Fixed-coefficient resummations (dynamics-motivated, one scale a):
   sum log(1+a(g.r)^2) [integrating out modes / determinant],
   sum sqrt(1+a(g.r)^2) [Born-Infeld/eikonal],
   sum (1-exp(-a(g.r)^2)) [saturating]. Scan a in log grid
   1e-2..1e3: row(P) unique-D5 win prob (seeded MC, tie-aware,
   N=20000) + canonical e4/e5 winner; a->0 must recover E2,
   a->infty log/|x|/counting limits. Any a* threshold = input
   scale unless a is fixed by staircase data (phi, root length).
F6 A2 control: same F1/F5 forms, representative A2 orbit row(P)
   win prob — a form principle that also rescues A2 would be
   stronger; 5935 says E2/E4 give 0.

## Bars (fixed in advance)
- SOLVED: a principle in F1-F6, derived from staircase/projection
  dynamics with NO free coefficient/sign/scale/threshold input,
  uniquely selects E4 (or a form retaining >=2x row(P) enrichment
  + canonical selection), and does not leave A2 at exactly 0
  without explanation. Ledger entry then warranted.
- PARTIAL: form anatomy proved/quantified but selection still
  needs an input — e.g. F3 impossibility + F4 moment mechanism
  explain the flip, while F1 shows generic dynamics prefers E2
  (E4 = subleading/fine-tuned, lambda_c/a* measured), or F2
  faithfulness is a postulate, not dynamics.
- NOT SOLVED: no structural explanation of flip/enrichment and
  no quantified tuning cost.
Independent rerun: separate seed/code path for headline MC + LP.
Files: crew5937_prereg.md, crew5937_check.py, crew5937_summary.json,
crew5937_build.md, crew5937_check.log.
