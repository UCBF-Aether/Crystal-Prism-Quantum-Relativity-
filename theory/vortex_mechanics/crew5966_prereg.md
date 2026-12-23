# Crew 5966 prereg — LARGER-STRUCTURE DYNAMICS (E9/E10/E11 flow, not combinatorics)
Date 2026-12-23. Registered BEFORE computation (novelty grep only).

Context given, not re-derived: BERPC staircase E0-E8; selection
5935-5965: quadratic blind theorem, quartic+canonical pinning ~7x D5,
driven Kapitza stabilises saddle, 1-bit necessary, L=sqrt(alpha)
unfixed, masses/alpha/scale are settings. Closed, do not repeat:
5918-5965 combinatorics/group/fiber/jewel/E9-E11 combinatorics/
clock/fractal/push/photon/Hooke/overlay. This crew: DYNAMICS only.

## Novelty grep (before compute, case-insensitive)
CPQR-SOLVED.md: Kac-Moody 0, \bE9\b 2, \bE10\b 1, \bE11\b 1,
null root 0, affine Weyl 0, Weyl chamber 0, hyperbolic 3, Kapitza 6,
crew5966 0.
STATUS.md: Kac-Moody 0, \bE9\b 1, \bE10\b 2, \bE11\b 5, null root 0,
affine Weyl 0, Weyl chamber 0, hyperbolic 0, Kapitza 4, crew5966 0.
Prior E9-E11 hits are the closed combinatorics crews; affine/
hyperbolic FLOW, null-root flow, Weyl-chamber dynamics untested.
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED),
unchanged unless SOLVED-grade; report only, no ledger edit.

## Question
Can enlarging E8 -> E9 (affine) / E10 (hyperbolic) / E11
(very-extended) DYNAMICS set what E8 selection left as settings:
L=sqrt(alpha)=0.0854245..., a radius R, or a breaking magnitude?
Or does the flow itself prove the scale stays a continuous input?

## Closed candidate list (no additions after numbers)
Diagrams T_{2,3,r}: r=5 E8, r=6 E9, r=7 E10, r=8 E11 (star with
arms 2,3,r from branch node; Cartan A=2I-adjacency).
D1. Signature/determinant/null structure of A (exact integer det via
    Bareiss + numpy eigenvalues): finite vs affine vs Lorentzian.
D2. Affine null flow (E9): null vector delta (marks), A delta=0;
    translation q -> q + s*delta_hat family: potential/level
    invariance, s continuous => R/level is input, not output.
    Toda potential V(q)=sum_i exp(-(Aq)_i) [simple-root coordinates]:
    check V invariant / rescaled along the null direction and under
    q -> q + c*1-type shifts; gradient fixed-point search.
D3. Hyperbolic Weyl-chamber flow (E10,E11): Lorentzian form A^{-1};
    geodesic/billiard motion in fundamental chamber
    {x: (Ax)_i >= 0} with reflections s_i(x)=x-(Ax)_i * e_i-type
    Weyl action in root coordinates; simulate seeded trajectories,
    measure escape: norm/distance growth, wall-hit counts, whether
    any trajectory converges to a finite nonzero breaking magnitude
    (distance -> const) vs escapes to cusp/boundary.
D4. Homogeneity/scaling family: exhibit explicit 1-parameter family
    of exact solutions/trajectories of the same equations with
    continuously varying scale parameter (affine level k / geodesic
    speed / cusp depth), same Cartan data; check dimensionless
    outputs (incl. any candidate L) vary continuously across the
    family => no discrete L selected without extra input. Scan
    whether any canonical value (det, marks, Coxeter-type numbers,
    eigenvalue ratios) equals sqrt(alpha) or alpha within 1%
    without fitting (closed list: 1/|det|, 1/h, eigenvalue ratios
    min/max, null-mark ratios) — reported, not fished.
Controls: E8 (positive-definite, finite Weyl group order known
696,729,600 not recomputed; chamber is a cone, flow confined in
angle) vs E9/E10/E11; sign flip / time reversal of trajectories.

## Bars fixed in advance
SOLVED: dynamics with NO continuous input fixes L=sqrt(alpha)
(or R / breaking magnitude) to a discrete value matching within 1%,
script-verified + independent rerun. Ledger would change.
PARTIAL: quantitative no-go/anatomy — signatures + null flow +
escape/scaling family verified, proving scale remains a continuous
input/conserved quantity in all three enlargements (mechanism
clarified, setting not removed). Ledger unchanged.
NOT SOLVED: neither — e.g. flow does select a scale but wrong value,
or checks fail/inconclusive.
Files: crew5966_prereg.md, crew5966_check.py, crew5966_check.log,
crew5966_verify.py, crew5966_verify.log, crew5966_summary.json,
crew5966_build.md.
