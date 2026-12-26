# Crew 6005C — derive a0(z)/reservoir from CPQR cosmology strain, no fit
**Grade: PARTIAL (exact conditional forms) / NOT SOLVED. Ledger untouched (84).**
`PREREG.md` before run, `crew6005c.py`, `run.log` (rerun identical).

## a0(z): conditional exact, exponent not forced
Scaffold: tau=V/a0=71.06 Myr, Omega0=a0/V=4.4592e-16 Hz — identities in
{a0,V}, no new scale (5989C). IF medium tick tracks expansion,
Omega(z)=Omega0 E(z), AND saturation V is z-constant, THEN
a0(z)=V Omega(z)=a0 E(z) exactly. Neither premise is in CPQR strain:
V(z)=V E(z)^q gives a0(z)=a0 E(z)^(1+q), any exponent p. Equivalently
a0=cH(z)/2pi is the 5989B imported postulate (2pi unforced), restated.
Strain u=k a0(z)^2/G=u0 E(z)^(2p): matter-era w=p-1. p=1 tracking gives
w=0 (5989A: excluded as sole DE), p=0 frozen gives w=-1; both satisfy
strain premises. A relaxation equation eps_dot=-Gamma eps+H would force
p=1 in steady state, but Gamma/k/eps-coefficient are new settings.
Prediction if p=1: BTFR Vf +13.4% at z=0.89 (Vf∝E^1/4), cluster excess
+28.5% — testable on high-z galaxies, not derived here.

## Reservoir: imported closure + unforced kernel
Floor fg_src=max(fg,0.157-fstar) infers missing baryon mass
(fb-fb_meas)*M_obs FROM the observed total mass assuming cosmic baryon
closure fb=0.157 (e.g. CL-J1226: +1.50e14 Msun inferred). That closure
is imported cosmology, not CPQR strain. Kernel weight w for beyond-R500
gas sourcing inside lensing: w=1 (6004C full strength), w=0 local,
w=0.5/decaying/shell kernels all satisfy vortex premises; nonlinear
sqrt superposition has no unique kernel and no screening length (6003A).

## Menu diagnostic (seen 12, choosing best = fit, forbidden)
Screened median/mean/worst: p=1,w=1 (6004C) 5.7/7.1/17.9;
p=0.5,w=1 5.8/8.3/25.8; p=0,w=1 5.9/9.9/33.8; p=2,w=0.5 6.7/7.0/15.8
— neighbour cells pass or beat it, so cluster score cannot select p,w.
Countermodels M-frozen (0,0), M-tracking (1,1), M-half (0.5,0.5),
M-V-evolves all satisfy strain/scaffold premises: underdetermination.

## Verdict / upgrade
a0(z)=a0 E(z) and reservoir floor remain named candidate premises
(P-tick-tracking + V-const; P-baryon-closure + w=1 kernel), not derived
from CPQR cosmology strain. Upgrade: derive tick-tracking/relaxation
Gamma and V-constancy from medium dynamics, derive reservoir kernel
from field equation, then blind-test frozen p=1,w=1 on new clusters
AND high-z BTFR (+13.4% Vf at z=0.89 kill/survive bar).
