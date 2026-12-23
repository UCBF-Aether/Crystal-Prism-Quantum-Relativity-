# Crew 5960 prereg — L DERIVATION: tick drive ratio from voxel/supersolid constants
Date 2026-12-23. Written BEFORE computing.
Novelty grep first (CPQR-SOLVED.md/STATUS.md counts): crew5960 0/0,
U0=C44 0/0, "Einstein frequency" 0/0, omega0=c/a 1/0 (5957 thread),
5960 bare = numeric substrings only. Known prior art respected:
5957 s_eff=L/sqrt(6) square wave, exact Floquet stable L<1.87510,
L=1 assumption only; 5954 kappa<0.45402 cos-drive, enrich 6.56x s=0.3,
7.18x s=0.5, collapse s=1.0; ledger row113 V''=3.90e19 x/div1.33
from pinned C44, m0=C44 a^3/(4c^2) reverse-engineered (Lindemann
circularity); Crew445/row150: rho_lat=C44/c^2 DEFINED from c, so
sqrt(C44/rho)=c is identity/circular, c_T=c not a prediction.
Closed 5918-5959 not repeated (no combinatorics/group/fiber/jewel/
E9-E11/clock-LCM/fractal/push/phonon/Hooke/photon convergence,
no selection re-score; enrich brackets used as given).
Ledger 84 (42/18/22/2); ledger/STATUS not edited unless SOLVED.

## Setup
L:=omega0*tau, tau=a/c, a=1.372937e-15 m postulated, c exact SI.
Constants allowed: a,c,C44=4.6205e34 Pa, a0=1.043442e-10 m/s^2,
V=234 km/s, kappa=0.8614, hbar (only where canon uses it: hbar c/a).
Physical model to test: per-volume Lagrangian for order parameter q,
(1/2) I qdot^2 - U0 f(q,t), f=5954/5957 dimensionless potential
(E1 amplitude 1). Then omega0^2=U0/I exactly. Voxel identifications
to test, each labelled: (i) q=shear strain, displacement u=a q,
I=rho a^2; (ii) rho=rho_lat=C44/c^2; (iii) U0=alpha*C44
(E0=C44 a^3 per voxel => density C44 at alpha=1).
General factorisation predicted: L=sqrt(alpha)*(c_s/c)*(k a) for
acoustic reading omega0=c_s k. A candidate counts DERIVED only if a
canon equation fixes alpha, c_s/c, ka (or U0,I) without: defining
rho from c (identity), setting alpha=1 by normalisation of f, or
picking a dimensionless prefactor (kappa, sqrt2, pi...) with no
equation linking it to q's curvature/inertia (menu/numerology).

## Tests (fixed candidate list, no additions after seeing numbers)
T1 Factorisation + underdetermination: show L=sqrt(alpha) under
(i)+(ii); alpha free => any L>0 compatible with all listed
constants (rescale U0, constants unchanged). Quantify alpha window:
Floquet L<1.87510; enrich-safe s<=0.5; enrich bracket s in [0.3,0.5]
(s=L/sqrt6). Predict alpha windows [0,3.516), [0,1.5], [0.54,1.5].
T2 Candidate prefactors, each classified derived/identity/menu/
unstable: L=1 (alpha=1 shear), sqrt2, sqrt3 (longitudinal readings
C11=2C44 / 3C44), 2 (zone-edge 2c/a, 5957), pi (k=pi/a),
kappa, sqrt(kappa), 1/kappa (galactic prefactor, no q equation),
V/c, sqrt(a0 a)/c-type a0/V readings (compute L=a0*tau/V and
sqrt(a0/a)*tau). For each: s, Floquet |cosh L cos L|<=1?, s<=0.5?
T3 Voxel oscillator: omega_E=sqrt(V''/m0), V''=3.90e19 x/div1.33
(row113 band 2.77-4.93e19), m0=C44 a^3/(4c^2). L_E=omega_E tau.
Classify: q=site displacement identification + reverse-engineered
m0 provenance; check window/s. Also E0 quantum reading
L=E0/(hbar c/a), E0=C44 a^3; and hbar omega0=hbar c/a (L=1 identity).
T4 Sensitivity: dln s/dln L=1; s, A_eff=s^2/4=L^2/24, ratio shift
L^2/48 at L=0.735,1,1.225,1.414,1.732,1.875; waveform factor
square 1/sqrt6 vs sinusoid 1/pi vs triangular (5957 values as given).
State what measurement/equation would fix alpha (independent rho
not defined from c, or U0 from defect/selection energy per voxel).

## Bars
SOLVED: a canon equation fixes L uniquely (no identity, no alpha=1
normalisation, no menu prefactor), L in Floquet window, s<=0.5.
PARTIAL: exact factorisation + alpha tolerance windows + candidate
classification; L=1 shown conditional on named identifications,
inside window, but alpha (or equivalent) remains input.
NOT SOLVED: conditional L=1 route fails window, or factorisation
wrong under independent rerun.
Independent rerun script: recompute from constants via separate
formulas (Decimal or alternate algebra: alpha windows from s bounds
directly, Floquet via matrix product trace, omega_E via
sqrt(4 V'' c^2/(C44 a^3))*a/c simplified independently).
