# Crew 5963 prereg — INDEPENDENT rho/U0 DERIVATION CLOSING L (Crew A)
Date 2026-12-23. Written BEFORE computing (script after this file).
Novelty grep first (CPQR-SOLVED.md / vortex_mechanics/STATUS.md counts):
crew5963 0/0, "pairing matrix" 0/0, "U0/(rho" 0/0, "selection energy"
0/0; rho_lat 1/4, U0 8/3, "independent rho" 1/1, dislocation 15/4,
Peierls 1/1, Lindemann 14/23, Buckingham 3/4 (prior generic/other
routes, incl. 5960). Canonical action read directly:
CPQR-ACTION-CANONICAL.md (107 lines) + cpqr_action_v14.py (54 lines):
S has (1/2)rho(du)^2 - (1/2)C eps eps - V_E8(u) + (kappa/2)(lap u)^2;
rho appears once in each, no value/equation; V_E8 form principled,
no amplitude; "kappa, lambda, g_c values (not computed from first
principles)" OPEN. Closed 5918-5962 NOT repeated: no 5960 prefactor
menu re-score (kappa/sqrt2/pi/V/c/a0 readings), no selection re-score,
no 5961/5962 routes. 5960 taken as given: L=sqrt(alpha),
alpha=U0/C44 unfixed, L=1 slack x2.8 in alpha, enrich alpha in
[0.54,1.50], Floquet alpha<3.516 (L<1.87510), s=L/sqrt6.
Ledger 84 counted wins (42/18/22/2) unchanged unless SOLVED-grade;
ledger/STATUS not edited by this crew.

## Setup
Constants: C44=4.6205e34 Pa (property, provenance uncertified),
a=1.372937e-15 m postulated, a0=1.043442e-10 m/s^2, kappa=0.8614
(galactic; NOT action kappa), V=234 km/s, c,hbar exact/known SI.
Model (5960): per-volume (1/2)I qdot^2 - U0 f(q,t), f=5954
f*(x)=cos x-(1/4)cos2x normalised E1=1, L=omega0 tau, tau=a/c.
Generalisation to prove/check: q=strain, u=a q, I=rho a^2 =>
L^2 = U0/(rho c^2) for ANY rho,U0 (5960 alpha is the rho=rho_lat
special case). Closing L = fixing the single ratio U0/rho from a
canon equation NOT defining rho from c, NOT normalising U0=C44,
NOT importing a measured particle mass as site mass.

## Fixed routes (only these count; no additions after numbers)
R1 Action audit: does canon fix rho or V_E8 amplitude (hence U0)?
   Counts of rho/V_E8 assignments in canonical+v14; classify.
R2 Pairing matrix: rho candidates {rho_lat=C44/c^2 [defined-from-c],
   m0/a^3, m0=C44a^3/(4c^2) [reverse-engineered, 5960],
   hbar/(a^4 c) [quantum voxel], E_coh/(a^3 c^2), E_coh=144 eV
   [asserted, derivations owed]} x U0 candidates {C44 [normalisation],
   hbar c/a^4 [quantum], E_coh/a^3 [asserted], V''/a, V''=3.90e19
   x/div1.33 row113 [pinned-C44 derived]}. Compute L=sqrt(U0/(rho c^2))
   all 12 pairings; provenance class each; which land in enrich
   L in [0.7348,1.2247] / Floquet L<1.87510, and is every in-window
   pairing one where numerator and denominator share the same
   circular/asserted scale (cancellation), while cross-scale
   (independent) pairings miss, and by how many dex?
R3 Defect route: screw-dislocation line energy per voxel,
   U0=(C44 b^2/(4pi a^2)) ln(R/r0), b=a, r0=a => alpha=ln(R/a)/(4pi)
   (rho=rho_lat). R/a required for alpha=0.54,1,1.50,3.516; is any
   canon cutoff R stated? (audit claim: none in canonical action.)
   Edge prefactor 1/(4pi(1-nu)) with nu from C11=2C44 reading
   (nu=1/4) as sensitivity only.
R4 Zero-point/Lindemann route: m independent = hbar/(a c);
   <u^2>=hbar/(2 m omega0)=(delta a)^2 => L=1/(2 delta^2).
   delta required for L in enrich window / L=1; L at delta=0.1,0.15.
   Same with m=m0 (circularity check: what delta does L=1 imply,
   and does m0's provenance already assume it?).
R5 Buckingham-Pi underdetermination: dimensionless groups from
   {C44,a,c,hbar,a0,V,kappa}: kappa, V/c, a0 a/V^2, a0 a/c^2,
   C44 a^4/(hbar c). Show alpha=F(groups) unconstrained by dimensions:
   exhibit explicit F1,F2 (powers of groups) giving alpha=0.54 and
   1.50 with all constants fixed. Hence a dynamical equation, not
   dimensional analysis, is the missing input; name it exactly:
   either rho from action kinetic coefficient, or V_E8/selection
   amplitude U0, or defect cutoff+core, each with provenance.

## Bars
SOLVED: a canon equation fixes U0/rho (hence L) uniquely, no
identity/normalisation/imported mass, L in Floquet window, s<=0.5,
independent rerun agrees. Ledger update then required.
DERIVED/VERIFIED: same uniqueness with stated conditional inputs
already canon-derived (not asserted/postulated).
PARTIAL: exact general L^2=U0/(rho c^2) + pairing-matrix provenance
result + R3/R4 quantified missing inputs + R5 theorem; L not closed
but the exact missing equation isolated beyond 5960's alpha statement.
NOT SOLVED: pairing matrix shows an independent in-window route
missed by classification, or formulas fail independent rerun, or
nothing beyond 5960 restated.
Independent rerun: separate script, Decimal/alternate algebra
(L via energies per voxel E_U=U0 a^3, m_rho=rho a^3, L^2=E_U/(m_rho c^2);
R3 via exp; R4 via delta inversion; Pi groups recomputed).
Deliverables crew5963_prereg/check/summary/build (+verify).
