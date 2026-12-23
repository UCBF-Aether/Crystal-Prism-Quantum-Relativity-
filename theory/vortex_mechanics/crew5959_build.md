# Crew 5959 — generations=3 from driven alternatives? Floquet sidebands/harmonics/classes + mass/alpha
Date 2026-12-23. Prereg `crew5959_prereg.md` before compute (novelty:
crew5959/sideband/Floquet-replica/quasienergy/generation-class 0/0 in
CPQR-SOLVED.md+STATUS.md; Floquet 6/3 prior, none sidebands-as-
generations). Script `crew5959_check.py` exit 0, log+summary json;
independent `crew5959_verify.py` (Bessel series, explicit Floquet
harmonic matrix) exit 0 agrees; check rerun identical. Closed
5918-5956 not repeated (5951/5954/5956 taken as given).

## Verdict: PARTIAL (quantified no-go). Ledger 84 unchanged, not edited.
SOLVED bars all missed: no exactly-3 derivation, mu/tau not within 1%
by any pre-listed formula (even granting a fitted Bessel amplitude),
alpha undetermined. No mass/alpha/scale number derived.

## Classes: drive gives 1 state with infinite replicas, not 3 generations
Floquet quasienergy is defined mod Omega: eps+n*Omega (n in Z) are
replicas of ONE state, not distinct generations (verify: harmonic-
matrix eigenvalues spaced exactly Omega=2.000000, centre eig 0.13).
Counting replicas needs a hand truncation: signed counts |n|<=Nmax =
1,3,5,7 for Nmax=0,1,2,3 — "3" is exactly the choice Nmax=1, inserted,
not derived; no cutoff exists in the 5954 drive. Under t->-t pairing
n<->-n classes = 1,2,3,4 (3 needs Nmax=2, a different hand choice).
Combining with the 5956 A2 bit (1+26) multiplies, not fixes: at
Nmax=1, 6 signed / 4 paired classes. Spatial harmonics of driven
f(t,x) are {1,2} only — 2, not 3; nonlinear response generates all
orders. Sideband weights w_n=J_n(a)^2 sum to 1 with tail outside
|n|<=1 strictly positive for every a>0 (a=0.1: 3.12e-6; 0.3: 2.50e-4;
0.5: 1.89e-3; 1.0: 2.72e-2); a=0 gives 1 sideband. Exactly 3 nonzero
sidebands occurs for no a. Verify eigenvector tail matches (a=0.3:
tail 2.50e-4, n=+-2 components 0.0112 nonzero).

## Mass consequence: all pre-listed ladders miss 1% by large factors
Targets mu/e=206.768, tau/e=3477.44 (step ratio (tau/mu)/(mu/e)=0.0813,
neither additive nor geometric).
- Additive Floquet ladder m0+n*Delta: parameter-free tau/e=2(mu/e)-1
  =412.536, -88.14% vs target. Fitted to tau instead: mu/e=1739.22,
  +741%. Equal spacing is the wrong shape.
- Geometric ladder: tau/e=(mu/e)^2=42753.0, +1129%.
- Bessel-weight masses (e/mu/tau=n=2/1/0), granting a FITTED a scanned
  (0,10] at 2e5 points: linear J-ratios best joint max-log-err 0.606
  (a=0.03545: mu/e=112.83 -45.4%, tau/e=6364.5 +83.0%), 0 grid hits
  both within 1%; squared best 0.368 (a=0.33285: 143.09 -30.8%,
  5023.3 +44.5%), 0 hits. Root cause exact: small-a tau/e=(1/2)(mu/e)^2
  (verified 0.500000), i.e. Bessel ladder is geometric-shaped with the
  wrong curvature — one a cannot bend it to the observed step ratio.

## Alpha: undetermined by invariance; candidate menu misses
No alpha/charge appears in the 5951 functional or 5954 drive equations:
d(output)/d(alpha)=0 identically, any alpha compatible (extends 5956).
Pre-listed identifications (29: A_eff/E2_eff/basin/depth at
s=0.1,0.3,0.5,1.0; kappa*=0.45402; J_n(a)^2 n=0,1,2): none within 1%
of alpha=1/137.036; best is depth(s=0.5)=0.0078125, +7.06% — a menu
near-miss with no mechanism, not credited.

## What would reopen
A model-internal sideband cutoff/superselection rule selecting exactly
3 classes (new axiom, cf. 5956), plus a mass map whose step ratio is
0.0813 of mu/e (neither additive, geometric, nor Bessel), plus a charge
in the functional. Drive alone supplies none of the three.
Files: crew5959_prereg.md, crew5959_check.py/.log, crew5959_verify.py/.log,
crew5959_summary.json, crew5959_build.md.
