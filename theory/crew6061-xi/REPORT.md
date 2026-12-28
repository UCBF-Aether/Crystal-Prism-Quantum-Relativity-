# Crew 6061 — derive P-xi-nn kernel-range mechanism
Grade: **PARTIAL / exact no-go for range-and-onset mechanisms as scoped.
P-xi-nn NOT derived. Ledger 84 untouched; parent decides grading.**
Prereg 76352d6f frozen before script (exploratory scratch disclosed in
PREREG.md; bars unchanged from 6028). Script crew6061.py stdlib only,
rerun byte-identical (run.log/run2.log, summary.json).

## Question
6028: PFC kernel D(k)=r+lambda(1-(k/q)^2)^2 gives plain-FCC signs
(w<0, v>0, C>0) iff lambda in exact (12.2523, 18.6089); xi=d_nn gives
lambda=3pi^2/2=14.804 inside, as named premise P-xi-nn. Can a microscopic
mechanism derive xi=d_nn instead of naming it?

## Exact sub-theorems
- **T1 depth scaling.** V->sV leaves q and d_nn unchanged and scales
  curvature lambda by s (verified s=1/2,2 on M1). Interaction *range*
  alone cannot fix lambda; a strength/entropy ratio or an onset
  condition must enter.
- **T2 onset shape-number.** For D=1+A f(k d_nn) with onset D(q)=0,
  amplitude cancels: D_h=1-f(k_h)/f(q), lambda_eff is a pure shape
  number from f''(qd)/f(q). So onset-normalized mechanisms are
  falsifiable with no fitted parameter — and were tested that way.
- **T3 harmonic bound.** If all harmonic D_h<=2 (positive), then
  C=9-12/Dax-6/Ddiff-1/D2q <= 9-6-3-1/2 = -1/2 exactly. Quartic
  boundedness C>0 *requires* some D_h>2. PFC at xi=d_nn has
  D_h=(1.645, 41.12, 133.24): the diff/double harmonics are penalized
  by factors no onset-normalized attraction kernel below approaches.

## Mechanisms tested (all onset-normalized, no fitted weights)
- **M1 NN delta-shell** D=1-A j0(k d_nn): ordering extremum of j0 at
  kd=7.725 vs FCC qd=7.695 (+0.39%, a real near-match), but
  lambda_eff=7.46, xi_eff=0.710 d_nn, D_h=(0.550,1.000,0.842),
  C=-20.0, sextic A_c=0.192>1/8. FAIL.
- **M2 discrete FCC NN coupling:** D(Q)=D_h=0 exactly — harmonics are
  reciprocal-lattice vectors, aliasing makes harmonic slaving singular;
  curvature lambda_eff=(qd)^2/24=2.467, xi_eff=0.408 d_nn. FAIL.
  Any lattice-translation-invariant discrete coupling has this aliasing.
- **M3 PY hard-sphere liquid at freezing** eta=0.494: S_peak=3.134 at
  k sigma=6.983 (Hansen-Verlet regime), curvature lambda_eff=11.36,
  xi_eff=0.965 sigma — closest approach, xi near the core diameter —
  but still below the 12.2523 window edge, D_h=(0.994,1.107,0.899),
  C=-9.60, A_c=0.208>1/8. Density-consistent identification
  d_nn=1.144 sigma gives xi_eff=0.843 d_nn. Eta sensitivity
  0.40/0.45/0.494: lambda_eff=5.47/8.02/11.36, monotone, no crossing
  at freezing. FAIL, but the nearest miss and the right neighbourhood.
- **M4 attractive-tail RPA** (LJ WCA tail, Morse alpha d=3/6/9, minima
  at d_nn, onset-normalized): lambda_eff=7.62 / 0.57 / 7.91 / 10.49,
  xi_eff/d_nn=0.72/0.20/0.73/0.84, all D_h<=1.28, C=-8.7..-21.4,
  A_c=0.19-0.20>1/8. FAIL all.
- Every mechanism: max D_h<=1.63, hence C<=-1/2 by T3 (realized
  C=-7.5..-21.4), and sextic rescue fails physical amplitude
  A_c>1/8 everywhere. Sign w<0 and v>0 do hold in all cases —
  harmonic slaving flips w as in 6022 — boundedness is the wall.

## What the missing input actually is (M5, exact pricing)
PFC lambda is a *bending/spectral stiffness*, not an attraction range:
lambda=kappa_b q^4/B with kappa_b the (nabla^2+q^2)^2 coefficient and B
the density-fluctuation (entropy/bulk) coefficient. Since
(q d_nn)^4=36 pi^4 exactly, the window is exactly
kappa_b/(B d_nn^4) in (0.003494, 0.005307), and xi=d_nn is the single
value 1/(24 pi^2)=0.004222 inside it. A derivation must supply that
dimensionless bending ratio from substrate elasticity/tick dynamics;
nearest-neighbour range, onset, and liquid-freezing structure each
provably (as scoped above) supply D_h=O(1) instead of Ddiff~41.

## Verdict / next
P-xi-nn survives as a named premise, now with an exact obstruction
around it: range+onset mechanisms cannot reach the window (T1-T3 +
M1-M4), and the premise is equivalently one dimensionless bending
ratio in a priced interval. Next doors: (i) derive kappa_b/B from
tick/elastic sector coefficients (C44/B-type ratio with star-geometry
constant), (ii) spectral-filter mechanism from architecture projection
that penalizes off-shell modes by ~41x at diff harmonic, or
(iii) accept P-xi-nn at the Settings boundary beside P-ell.
Form derived, furnishing priced — Settings pattern, one ratio deep.
