# Crew 6036 prereg — derive Tc/gamma tidal premise (frozen before compute)
Imports: 6033 tidal domain (Tc=1.85e-25 s^-2 calibrated at Sun, T=2GM/R^3,
T_gen/T_gal=2.33e5, 4 premises), 6030 chi action (ratio>=4326, A<=1/8),
6028 u=0.184 v=0.064 w=-0.824 C=1.551, 6017 Landau
V=sum r_a x_a+u(sum x)^2+v sum x^2+w(Psi prod+c.c.), x_a=|Psi_a|^2,
A^2=sum x/4, A^2=-2r/C equal branch. Scaffold a0=1.043442e-10,
Omega0=4.4592e-16 Hz, V=234 km/s, C44=4.6205e34 Pa, S_gal=1.6e-12 J/m3,
lambda_chi=1e4 AU, r0_sun=7539 AU.
Question: derive Tc and gamma (delta r = -gamma*T or equivalent) from
condensate-Weyl/strain coupling with named crystal constants, no Sun
calibration, no fitted continuous parameter.
Bars:
B1 SOLVED: gamma from named constants only (C44,f0 bounds,a/xi/lambda,
Omega0,a0,V,Sigma,c,hbar,G), Tc within factor 3 of 1.85e-25, delta A^2
enough for A_gal=1/16->A_dom=1/8 (delta r target from C), orientation
robust (no radial direction with zero effect unless alignment mechanized),
fifth-force/backreaction energy density not excluded, settings count
strictly below 6033's 4. Push if SOLVED.
B2 Exact coupling classification: linear-in-Weyl operator form, equal-FCC
value, mode splitting e_a for radial [100]/[110]/[111], sum x response
order in gamma*T/|r| from Landau minimization (u,v,w above).
B3 Natural-scale audit: gamma required vs candidates (tau^2=1/Omega0^2,
(lambda/c)^2, (a/c)^2 Fermi a<1e-26, strain dr/depsilon O(1..1/|r|)
with L in {a,lambda,r0}, elastic E:E coefficient C44 L^4/(f0 A^2 c^4)
with f0 in 6033 window) — each miss factor stated, no menu picking.
B4 CONSTRUCTED fallback: explicit scalar coupling action delta r=
-gamma2*(E:E), gamma2 required, Tc(gamma2) relation, profile exponent,
mean/median chi_gal direction, discriminators vs 6033 linear, settings
accounting. Push if graded CONSTRUCTED (per task + push rule).
B5 Honest grade: SOLVED only if B1 all pass; else CONSTRUCTED conditional
+ exact no-go parts labelled, ledger untouched, WALLABY/settings unchanged.
