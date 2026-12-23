# Crew 5942 — amplitude pinning (external)

Date 2026-12-23. Prereg `crew5942_prereg.md` (bars before compute;
novelty grep there: "amplitude pin"/"Crew 5942" 0 in CPQR-SOLVED.md
and STATUS.md; prior supersolid = dead Dec-4 2/7 routes, prior
vortex-core = dead healing-length scaling). Script
`crew5942_check.py` exit 0, log `crew5942_check.log`, numbers
`crew5942_summary.json`. Verify `crew5942_verify.py` seed 777 exit 0.
Closed 5918-5941 not repeated. T2d background scan disclosed
post-prereg robustness, bars unchanged.

## Verdict: PARTIAL (canonical density pin preserves+enhances; not derived)
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2
CONSTRUCTED) unchanged, reported not edited.
PARTIAL per prereg: a standard pinning class preserves >=2x while
other standard classes destroy it — sharp ensemble distinction.
SOLVED not met: the winning constraint identification and sign(B)<0
are inputs, A2/joint never selected, no mass/alpha/scale number.

## Headline: fixed candidate density is magnitude-free and selects D5
Constraint Q_S x = rho (density/norm carried by the candidate's own
projections; canonical fixed-N ensemble): E = A rho + B rho^2 F/Q^2,
rho cancels in ordering. B<0 winner max F/Q^2, N=20000:
row(P) D5 p=0.2587, enrichment 6.98x; C+U p=0.2780, 7.51x.
Verify seed 777 N=4000: 7.08x row(P), 7.93x C+U. This beats the
fixed-amplitude lambda=0.286 values (1.85x row, 2.94x C+U) and needs
NO lambda value at all — the first pin in 5935-5942 with no free
dimensionless ratio. Contrast 5941: grand-canonical relaxation
(minimise over x, chemical-potential ensemble) erases selection
(0/20000); canonical fixed density enhances it. Ensemble is the
mechanism. Anatomy: Q_unique in row(P) is constant 11.5777
(std 4e-15, tight frame), mean F/Q^2 0.05626 vs best-other mean
0.05759, median margin ratio 0.975 — win is distributional, not a
margin blowout. A2: F/Q^2 = 1/4 for every A2 (mean 0.25000), strict
win impossible, A2 enrichment 0, joint 0 in both spaces. D5 only.

## Why it is not derived (three load-bearing inputs)
1. Constraint identity: Q_S x = rho says the fixed density is carried
   ONLY by candidate S's projections. No CPQR canon on disk gives an
   occupancy/particle-number/state-norm for candidates (supersolid
   hits are dead 2/7 routes). If density is total (all roots/background),
   x is common (T1) and lambda returns as a free ratio.
   Fragility (T2d, A=B=-1,rho=1, constraint x(Q+Qb)=rho): row(P)
   enrichment 6.98 (Qb=0) -> 6.43 (1) -> 2.39 (3) -> 0.76 (10) ->
   0.08 (100); C+U 7.51 -> 5.69 -> 3.53 -> 1.92 -> 0.58. Background
   density comparable to Q_unique=11.58 kills row(P). (Large Qb also
   lowers effective lambda=rho/Qb, so scan mixes both effects.)
2. Sign: B>0 reading (min F/Q^2) gives D5 enrichment exactly 0 both
   spaces. B<0 is the Josephson-conditional sign (5939), not derived
   for the root coupling; canonical Landau stability wants B>0 (5941).
3. Other normalised densities destroy it: quartic density Fx^2=rho
   (winner Q/sqrt(F)) 0x both; sextic Hx^3=rho 0x row / 0.65x C+U.
   Only quadratic-density (norm) pinning works — which is the
   physically standard one, but CPQR must say why density is
   quadratic in projections and candidate-local.

## Other pins: postulated value or worse
T1/T2a Common-x / reservoir density: preserves by construction
(lambda=0.286: 1.85x row, 2.94x C+U, joint 4.54x; lambda=1: 3.65x,
4.33x, joint 8.69x) but the pin must supply lambda itself in units
of A/B — one free dimensionless ratio, value postulated.
T2c Supersolid stiffness pins rho, not gradient magnitude t (a
velocity); critical velocity bounds t<=t_c only, i.e. an upper bound
on lambda with free ratio — never implies lambda>=0.286.
T3 Vortex core: f=tanh(r/sqrt2 xi), kappa(R)=int f^4 r dr/int f^2 r dr
= 0.260 (R=xi), 0.612 (2xi), 0.801 (3xi), 0.930 (5xi), 0.984 (10xi);
lambda_core=kappa lambda_inf, so 2x crossing needs lambda_inf>=1.10
(R=xi) to 0.291 (10xi) — core suppression only raises the bar, core
centre amplitude is 0, and psi_inf^2=mu/g_int with mu a reservoir
input absent from CPQR canon. Verify Simpson kappa matches.
T4 Cosmology: Pi=a0 t_age/c=0.151576. Illustrative lambda=Pi gives
1.06x row(P), 2.30x C+U, joint 3.78x — but lambda=F(Pi) is a free
function (5928 monomial closure stands; no mechanism). Drift:
lambda propto t crosses 0.286 only at t/t_age=1.887 (future);
lambda propto 1/t crossed it at 0.530. Epoch-dependent selection,
no derived value.

## Consequence
No mass/alpha/scale number from any pin. Best case is candidate
narrowing: unique D5 to p~0.26-0.28 under canonical density pin,
A2/joint untouched. What would upgrade this: CPQR derivation that
(a) candidates carry a fixed norm/density locally (occupancy or
state normalisation in canon), with background density Qb<<3 in
Q units, and (b) B<0 for the root coupling. Then D5 selection is
magnitude-free at ~7x in the physical row(P) space.

## Grade
**PARTIAL** — ensemble distinction is real and sharp: canonical
fixed-density pinning (Q x=rho, B<0) selects unique D5 6.98x row(P) /
7.51x C+U with rho cancelling, while relaxation (5941), quartic/
sextic density pins, B>0, vortex-core suppression, and cosmological
Pi all fail or postulate the value. NOT SOLVED: constraint identity,
background-density smallness, and sign(B) are inputs; A2/joint 0;
no observable derived.
