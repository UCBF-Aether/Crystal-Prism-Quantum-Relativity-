# Crew 6044 PREREG — AQUAL wide-binary PDE anisotropy refinement (frozen before compute)

Question: Crew 6041 froze wide-binary discriminator bins using an
algebraic perpendicular-EFE proxy mu(sqrt(g^2+ge^2)/a0)*g=g_N, with
anisotropy listed only as secondary. Replace that proxy with the full
AQUAL PDE in a uniform external field, extract the orientation-resolved
boost B(r,theta), theta = angle(separation, ge), and re-price the
6041 frozen bins (same s grid, same M grid, same kill/survive logic)
without moving bins post hoc. No data scored.

Frozen inputs (imported from 6041, not refit): a0=1.043442e-10,
ge=1.9e-10 (eta=ge/a0=1.821), mu_n(x)=x/(1+x^n)^(1/n), n=pi/2.
Screened branches (Debye/tidal) unchanged from 6041: inside their
transitions chi>>1 makes a0eff<<ge, boost Newtonian and isotropic to
the precision of the bins; PDE refinement applies to unscreened U/A/B.

Method frozen: axisymmetric AQUAL PDE div(mu(|grad Phi|/a0) grad Phi)=0
away from a point mass, dimensionless GM=a0=1 (r in r0=sqrt(GM/a0)
units), Phi = Phi_sph(r) - eta r cos(theta) + delta(r,theta), log-r x
theta grid, Picard iteration, anisotropic-monopole outer BC
(linearised-AQUAL far field), delta=0 inner BC. Same solver family as
Crew 6026 (BN Q2 anchors validated there). Observable: radial boost
B_r = r^2 d(Phi_sph+delta)/dr (toward-source internal accel / g_N,
g_N=1/r^2 dimensionless) and tangential ratio B_t = r * (-d delta/dth)
(non-central internal accel / g_N). Separation s,M map to r=s/r0(M).
Angle average <B_r> over isotropic orientations (uniform cos theta).
Two resolutions for convergence; Richardson only if monotone.

Bars:
B1 Validation: eta=0 PDE B_r matches algebraic isolated boost
   (mu(B*gN/a0)*B=1) within 2% at r=0.66,1.33,3.98 (s=5,10,30 kAU M=1),
   B_t ~ 0; mu=1 control B_r=1 within 1%.
B2 Convergence: B_r(theta=0,90) at s=10,30 kAU M=1 changes <1%
   between the two resolutions (else report grid error, no bin update).
B3 Anisotropy: at s=30 kAU M=1, B_r(parallel) > B_r(perp) by >=0.03,
   and large-r values approach linearised-AQUAL tensor limits
   B_par->1/mu_e, B_perp->1/(mu_e sqrt(1+L)), L=1/(1+eta^n),
   within 5% at the largest grid r extracted (r=9.4, s=50kAU M=0.5).
B4 Proxy error priced: report PDE angle-averaged <B_r> vs 6041 proxy
   B_U at s=5,10,15,20,30,50 kAU M=1; state signed % difference.
B5 Discriminator survival: screened-vs-unscreened fork survives PDE
   refinement iff <B_r>(10 kAU,M=1) >= 1.08 (separation from screened
   1.000 >= 0.08, 6041 B1 standard) AND min_theta B_r(10kAU) >= 1.05.
   Updated kill/survive thresholds stated orientation-resolved and
   angle-averaged, bins unchanged.
Grade: CONSTRUCTED refined frozen packet if B1-B5 pass; NOT a physics
solve, ledger untouched. Push to GitHub if CONSTRUCTED (standing rule).
Honest scope: test-particle/internal-field boost definition identical
to 6041 proxy definition (source mass M, test point at s); equal-mass
two-body self-consistent orbit correction not included, same as 6041.
