# Crew 6036 — Tidal premise: derive Tc/gamma from condensate-Weyl coupling

**Grade: CONSTRUCTED conditional (scalar E:E coupling) + exact linear-Weyl
no-go + natural-scale audit failure. NOT SOLVED as derived Tc/gamma.
Ledger untouched (84); parent grades. Pushed per task/push rule
(CONSTRUCTED).** Prereg frozen before compute (sha256 181a31a6…);
`crew6036.py` stdlib-only, 9/9 checks, rerun identical. Imports 6033
(Tc=1.85e-25 s^-2 Sun-calibrated, T ratio 2.33e5), 6030 (ratio>=4326,
A<=1/8), 6028 (u=.184 v=.064 w=-.824 C=1.552), 6017 Landau.

Target arithmetic: A_gal=1/16 -> r_gal=-C A^2/2=-0.003031;
A_dom=1/8 -> r_dom=-0.012125; required uniform shift dr=-0.009094.
Uniform linear coupling dr=-gamma Tc needs gamma_req=4.91e22 s^2
(1/sqrt(gamma)=4.51e-12 s^-1 = 1.01e4 Omega0).

## B2 exact: linear Weyl coupling cannot do the 6033 job
Only linear operator is anisotropic: dr_a=-gamma e_a, e_a=n_a E n_a,
E=diag(-T,T/2,T/2) radial frame, e_a/T=1/2-(3/2)cos^2(theta_a).
Tetrahedral star: sum_a n_a n_a^T=(4/3)I and tr E=0, so sum_a e_a=0
for EVERY orientation (script: 2000 random, max|sum|=1.6e-15).
Equal-amplitude FCC coupling vanishes identically — Weyl is traceless,
the FCC star is isotropic. Mode splitting only:
[100] radial: e/T=(0,0,0,0) — exactly zero effect, any gamma.
[110]: (-1/2,1/2,1/2,-1/2). [111]: (-1,1/3,1/3,1/3).
Landau minimization (6028 u,v,w): chi source S=sum x_a, need S/S0=4.
At gamma=gamma_req (s=gamma Tc/|r_gal|=3): S/S0 = 1.00 [100],
1.12 [110], 1.26 [111]. S/S0=4 needs s~17-19 (gamma~2.8e23), and
then the pattern is 2-mode/3-mode unequal (x~0.033-0.039, per-mode
amplitude >1/8), not equal FCC; [100] sectors still get nothing.
Crystal alignment to radial [111] everywhere around a star is not
mechanized (orientation field/defects, gradient cost unstated).
Linear P-tidal as stated in 6033 is therefore refuted as a uniform
r-shift mechanism; it survives only as anisotropic distortion.

## B3 natural-scale audit: no candidate within factor 3 (B1 fail)
gamma candidates vs gamma_req=4.91e22 s^2:
tau^2=1/Omega0^2=5.03e30 (x1.0e8 too big; dr at Tc=9.3e5),
1/H0^2=2.09e35 (x4.3e12), (lambda_chi/c)^2=2.49e13 (x5.1e-10),
(r0/c)^2=1.42e13 (calibration, x2.9e-10), (a/c)^2 Fermi a=1e-26:
1.1e-69. Strain route dr=(dr/deps) eps, eps=T L^2/c^2: at Tc,
eps=4.6e-12 (L=lambda_chi) / 2.6e-12 (L=r0), needing dr/deps~2-3e9
vs natural 1..1/|r|~330 — shortfall ~1e7. L needed for dr/deps=100
is 6.6e18 m (0.22 kpc), a galaxy-coherence length with no local
domain mechanism. Tc/gamma are NOT derived from named constants;
the gap is 8-10 orders on every non-calibrated route, both signs.

## B4 constructed fallback: scalar E:E coupling
Action term (6030 energy, f0 Landau scale):
  E_coup = -f0 gamma2 ∫ (E_ij E_ij)(sum_a x_a) d^3x,
  dr = -gamma2 (E:E) = -(3/2) gamma2 T^2  (point mass, exact).
Orientation-independent, uniform r-shift, sign gamma2>0 chosen
(enhancement; suppression is the other sign — a setting).
Required: gamma2_req=|dr|/(1.5 Tc^2)=1.77e47 s^4, and then
Tc = sqrt(|dr|/(1.5 gamma2)) — Tc is derived FROM gamma2+dr target,
not independently; one parameter replaces 6033's (Tc,gamma) pair.
Elastic estimate gamma2~C44 L^4/(f0 A_dom^2 c^4): matching gamma2_req
needs L=0.21 AU (f0=2.1e-3 floor) to 1.55 AU (f0=6); L=lambda_chi
overproduces x1e15-1e18, L=a underproduces astronomically. AU-scale
L has no named premise in the theory (not xi, lambda, r0, a) — menu
hit, not derivation, disclosed as such. f0 window: 6033 floor
f0>>2.1e-3; Delta u=f0*1.78e-4 << rho_dyn c^2=9.6e-5 J/m3 (8 kpc)
gives f0<<0.54 — window exists but narrow.
Backreaction: u_coup=f0|dr|(4A_dom^2)=1.2e-6 J/m3 at f0 floor;
domain E/(M_sun c^2)=4.0e-8 (1.1e-4 at f0=6) — gravitationally
negligible; centred domain has no net self-force by symmetry.
Profile gain vs 6033 linear: source tail (R_T/R)^6 vs (R_T/R)^3;
tail/core integral 1.00 vs 10.80 (interstellar cutoff), so mean
chi_gal 0.0089 -> ~0.0015, comfortably under retention 0.0101
(median already ~7e-11); 6033's borderline-mean price is removed.
Discriminators sharpen: screening boundary transition width in
radius ~2x narrower (T^2), domain radius still M^1/3 at fixed Tc,
wide-binary EFE step sharper; anisotropic linear distortion
([111] vs [100] sectors) is a separate small prediction if gamma
linear coupling also present.

## Settings accounting (B5)
6033: P-tidal(Tc,gamma), lambda, beta/f0, c_chi/Gamma = 4 premises.
6036 scalar: P-tidal2(gamma2 sign+magnitude), lambda, beta/f0,
c_chi/Gamma = 4 categories, parameter count -1, mean-chi price
removed, linear mechanism refuted. No net category reduction and
gamma2 magnitude underived => CONSTRUCTED conditional, NOT SOLVED.
Upgrade: derive gamma2 from a named AU-scale coherence or f0/C44
relation stated before fitting, or accept P-tidal2 in Settings
ledger beside P-screen-E/P-exponent/P-ell. WALLABY loss, beta
setting, settings boundary unchanged.
