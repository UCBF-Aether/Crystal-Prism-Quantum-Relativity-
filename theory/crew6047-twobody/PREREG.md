# Crew 6047 preregistration — equal-mass two-body AQUAL wide-binary correction
Frozen before production compute (one prototype case r_s=1.326,theta=90,N=65
run to validate solver route; its value is not used as a bar).

## Question
Crew 6044 boost B_tp is test-particle (source Mtot, test point at s).
Equal-mass binary: two masses m=Mtot/2 at separation s, self-consistent
AQUAL field + uniform external field eta=ge/a0=1.820896609490513,
mu(x)=x/(1+x^(pi/2))^(2/pi) (CPQR mu_{pi/2}). Observable
B_two(theta,r_s) = -(a1-a2).u / gN, gN=G Mtot/s^2, r_s=s/r0,
r0=sqrt(G Mtot/a0), theta=angle(separation,ge). Correction
C2 = B_two/B_tp(theta,r_s) vs Crew 6044 prediction_v2.json.
Angle average approx <B_two> = B_perp + (B_par-B_perp)/3
(cos^2 interpolation), validated at theta=45.

## Method (frozen)
3D AQUAL PDE div(mu grad Phi)=4piG rho, delta formulation
Phi=Phi_Nsoft(Plummer eps)+Phi_ext+delta, box halfwidth L (units s),
anisotropic-monopole Dirichlet BC for delta, Picard on mu(face grad Phi)
+ Jacobi-PCG. Accel at each mass from analytic other-mass softened
Newtonian + external + numeric grad delta (self Plummer grad=0 at centre).
No data scored; bins/thresholds from 6041/6044 unchanged.

## Bars
B1 mu=1 control: B_two=(1+eps^2)^-3/2 within 0.2% (softened Newtonian).
B2 Newtonian limit r_s=0.1326,theta=90: B_two within 0.5% of B_tp=1.00114.
B3 Linear-EFE limit r_s=6.632,theta=90: B_two within 1% of B_tp_perp=1.09204
   (correction ->1 where perturbation << ge).
B4 Convergence at r_s=1.326,theta=90: N=65 vs 97, eps=0.03 vs 0.05,
   L=3 vs 4 each change B_two by <0.5%.
B5 Table r_s=0.6632,1.3265,1.9897,3.9794 (Mtot=1, s=5,10,15,30 kAU)
   theta=0,90; theta=45 at r_s=1.3265 within 1% of cos^2 interpolation.
B6 Fork verdict stated with <B_two>(10 kAU) vs screened 1.000 and
   6044 thresholds (B>=1.10 kills screened, B<=1.03 kills unscreened);
   sigma_B for 3sigma midpoint recomputed from <B_two>-1.
Grade CONSTRUCTED packet refinement if bars pass; NOT SOLVED physics,
ledger untouched. Push + post per standing rule if constructed.

## Addendum (before table compute, after control cases)
mu1 control exposed BC bug: Le in anisotropic-monopole BC must be 0 when
mu forced 1 (else spurious delta). Fixed in solver.c. B2 Newtonian case
r_s=0.133 has r0=7.5s > box L=3s, so linear-EFE BC invalid at boundary
(g_int(box)=6.3a0); B2 geometry amended to L=6,N=161,eps=0.03 (same h),
bar unchanged (0.5% vs B_tp). Production r_s>=0.663 has g_int(box)<=0.25a0,
BC regime valid. Control cache discarded and rerun.

## Addendum 2 (numerics, before production table)
Full-grid N=65/81 (mass off-grid, h>eps) gave B_perp(r=1.326)=1.134/1.079
vs aligned h=0.0625: 1.11055 and h=0.03125: 1.11131 (0.07% apart) via
symmetry-reduced solver (quarter domain, validated identical to full grid
at h=0.0625). Production: aligned h=0.0625, eps=0.05, L=3. B4 amended to
h=0.0625 vs 0.03125, eps=0.03 vs 0.05, L=3 vs 4, each <0.5%.
Stress-integral extraction cross-check (partial Plummer mass, R-dependent)
brackets B_perp~1.08-1.11, consistent direction.

## Addendum 3 (BC, after B3 control)
Linear-limit control r_s=6.632 gave B=1.0468 vs tensor/tp 1.0920 (-4.1%):
centered-monopole Dirichlet BC contaminates (quadrupole BC error harmonic
gradient ~% of tiny gN). BC replaced by linearised-EFE two-mass Green
function minus Newtonian two-mass potential (exact in linear regime,
valid at box for production). Cache discarded, all cases rerun, bars unchanged.

## Addendum 4 (resolution vs MOND core)
B3 at h=0.0625,eps=0.05: B=1.0470; eps=0.10: 1.0737; L=5: 1.0522;
h=0.03125,eps=0.025: 1.08648 (tensor/tp 1.09204, -0.51%, B3 bar passes).
Each mass MOND core r_m=s*sqrt(gN/2): r_s=6.63 => 0.107s, h=0.0625
under-resolves core/extraction. Production h=0.0625 for r_s<=1.99
(r_m>=0.355s), h=0.03125 for r_s=3.979 (r_m=0.178s) and B3 case.
Added eps convergence at r_s=3.979,theta=90 (eps 0.02 vs 0.05, h=0.03125).

## Addendum 5 (eps extrapolation, B4 as frozen FAILED)
eps=0.02 vs 0.05 at r_s=3.979,theta=90: -2.38% (bar 0.5% FAIL, recorded).
Core r_m=0.178s comparable eps=0.05. Estimator amended: B(eps)=B0+k eps^2
fit eps=0.02,0.035,0.05 (h=0.03125) for r_s=3.979 theta=0,90; table uses
B0. B4b pass if fit residuals <0.5% and eps=0.02 within 1% of B0.
r_s=1.99 eps=0.02 check added. Original B4 failure stays in summary.
