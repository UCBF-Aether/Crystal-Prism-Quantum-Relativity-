# Crew 5937 — FORM SELECTION (E4 vs E2)

Date 2026-12-23. Prereg `crew5937_prereg.md` (bars before compute).
Script `crew5937_check.py` exit 0, log `crew5937_check.log`,
numbers `crew5937_summary.json`. Independent verify
`crew5937_verify.py` (seed 777, direct root sums) exit 0,
log `crew5937_verify.log`. Geometry reused 5918/5920/5935.
Closed 5918-5935 routes not repeated.

## Verdict: PARTIAL (form anatomy proved; form NOT derived)
Ledger 84 counted wins (42/18/22/2) unchanged, reported not edited.
No principle with zero free input selects E4. What is proved:
quadratic coupling is *structurally blind* to the unique D5 in
physical space, quartic is the first term that can see it, generic
nonlinear forms enrich it, and the tuning cost is quantified.
Selection still needs a coefficient/sign/scale input, and the
representative A2 orbit stays at exactly 0 under every form tested.

## Why E2 excludes it — exact, not statistical (F3)
For g in row(P), g=P^T h, quadratic score is h^T Q_S h with
Q_S=sum_{r in S}(Pr)(Pr)^T. For the unique D5:
**Q_u = 11.577708764 * I_3 exactly** (isotropy err 0.0 in verify;
projected roots form a tight frame / spherical 2-design in R3).
Its E2 score is the same constant 11.5777 for every physical
gradient direction. Stronger: LP separation infeasible, with
Farkas certificate **Q_u = 0.059017 Q_11 + 0.940983 Q_12**
(residual 5.3e-15). Hence for ANY symmetric A — any anisotropic
quadratic coupling Tr(A Q_S), rank-1 g g^T included —
Tr(A Q_u) <= max(Tr(A Q_11), Tr(A Q_12)): the unique D5 can
never be strict quadratic winner in row(P). 5935's 0/60000 is a
theorem, not a sampling fact. (ker(P): separable by some A, but
rank-1 win prob only 0.0298 < uniform; ker Q_u eigs
4.4223,4.4223,4.4223,16,16. R8: separable, as expected.)

## Why E4 enriches it (F4/F2)
Quartic score sees the 4th moment of projected roots, which is
anisotropic where the 2nd is not: sampled score4_u range
[6.98, 8.38], sphere mean 7.540. Moment ranks among 27 (row):
sum|Pr|^2 rank 7 (34.733, +6.4% over mean), sum|Pr|^4 rank 5
(37.700, +12.2% over mean); ker ranks 21/21 (below mean — yet
ker E4 still enriches 2.2x, so mean advantage is NOT the whole
mechanism; distribution shape / competitor splitting carries the
rest — stated plainly, not overclaimed). Quartic tensor Frobenius
norm rank 20/27: not extremal-norm either. Row MC (N=20000,
seed 5937): E2 0 wins, E4 0.2273 (6.14x); verify seed 777:
E2 0, E4 0.2294. Span alone does determine S in R8 (min projector
distance 1.225), so E2 blindness is specifically a *projection*
effect: row(P) restriction collapses Q_u to a scalar. E4 is the
first invariant faithful to the projected root arrangement
beyond its covariance — a conditional minimal-form principle:
*if* physical-gradient coupling selects the unique D5 at all,
it must do so nonlinearly (quartic or higher). That it does is
not derived.

## Why dynamics does not select E4 for free (F1/F5)
Generic analytic even coupling sum_r F(g.r) = a2 score2 +
a4 score4 + ...; score2 is invariant under every linear symmetry
(G, Weyl, sign), so no staircase/projection symmetry forces
a2=0. Derivative expansion therefore prefers E2 at small |g| —
the form that provably cannot select. E4-only is subleading /
fine-tuned unless |g| is at the nonlinear scale. Tuning cost,
mixed form score2 + lambda score4, row(P): enrichment crosses
1x at lambda=0.134, 2x at lambda=0.286, saturates 6.10x;
canonical e4/e5 select for any lambda>0 (E2 already ties them
at top, 9-way; E4 breaks tie 16 vs 13), but P-row1 needs
lambda>3.755. Verify lambda=0.3: 0.0751 vs main 0.0765.
Fixed-coefficient resummations (one scale a, row(P) enrichment):
log(1+a x^2) peaks 3.19x at a=10, sqrt(1+a x^2) plateaus 3.19x
(a>=30, |x| limit), 1-exp(-a x^2) peaks 3.56x at a=10; all
recover E2 exclusion as a->0 (enrichment <0.03 at a=0.01) and
need a=O(1-10) — a scale input staircase data does not fix
(phi/root-length give no derived a). Enrichment is thus generic
to nonlinear forms, strongest for pure E4 (6.1x), not an
E4 fingerprint. Sign of a4/a2 also remains an input.

## A2 control (F6)
Representative A2 orbit: 0/5000 row(P) wins under E2, E4, and
all three resummations at every a in [0.01,1000]. No form
principle here rescues both targets; per prereg that alone
blocks SOLVED.

## Grade
**PARTIAL** — mechanism/form anatomy: exact quadratic-blindness
theorem (Q_u=cI + convex-hull certificate), first-faithful-
invariant status of E4, generic-nonlinear enrichment, quantified
lambda_c/a* tuning. NOT SOLVED: canonical derivative expansion
selects E2, not E4; E4 dominance needs lambda>~0.13-0.29
(or a=O(1)) and a sign, none derived from staircase/projection
dynamics; A2 orbit unexplained at 0. Future claim needs dynamics
fixing a4/a2 (or a) and sign from staircase data, plus a joint
D5+A2 route. No hypercharge/mass value derived.
