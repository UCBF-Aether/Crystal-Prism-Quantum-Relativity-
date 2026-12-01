#!/usr/bin/env python3
"""
PROPER SUBCLUSTER BARYON BUDGET — total M_bar out to R200, not the
100-kpc aperture mass.

The M_bar used so far (1.07e13) is gas within 500 kpc (MOND-paper)
+ stars. The subcluster's TOTAL baryonic mass (out to R200) is
larger: the gas halo extends to 1-2 Mpc. The BTFR needs the TOTAL
M_bar. This script estimates the total subcluster M_bar from the
literature gas fraction and the subcluster M200, and recomputes
V_flat, M_eff and the projected M_cyl.

INPUTS (sourced):
  Subcluster M200: JWST lensing 1.49e14; simulation setup 2.5e14.
  f_gas = 0.13 within R500 for massive clusters (standard X-ray
    value; tested 0.11-0.15). NOTE: f_gas x M200 is an UPPER BOUND
    (f_gas is measured within R500, M500 < M200); stated, not hidden.
    Also NOTE: using M200 (a lensing total mass) to infer gas via
    f_gas mixes frameworks — the gas mass itself is X-ray-measured,
    but this inference is indirect. A direct X-ray integration of
    the subcluster gas profile out to R200 is the cleaner route and
    is NOT done here (Hernandez 2026 models the gas as ONE beta
    profile centred on the main cluster, so it does not separate
    the subcluster gas).
  Stars (subcluster total): 1.85e12 (MOND-paper).
  ICL (subcluster): 0.85e12 (Hernandez 2026: 25% of the total ICL
    3.4e12 assigned to the sub-cluster ellipse).
  Projection factor M_cyl/M_sph = 1.47 (central; range 1.37-1.62).

TEST: does the total-M_bar M_cyl match JWST (0.9e14) within 1.5x?
"""
import math

A0 = 1.1375295473059159e-10
G_SI = 6.67430e-11
ALPHA = 1.0441
R_M = 250.0 * 3.085677581e19
MSUN_KG = 1.98847e30
PROJ = 1.47
STARS = 1.85e12
ICL_SUB = 0.85e12
LENS_JWST = 0.9e14
LENS_HST = 2.3e14

def vflat(mbar):
    return (A0 * G_SI * mbar * MSUN_KG) ** 0.25 / 1000.0

def meff_sph(vf):
    v = ALPHA * vf * 1000.0
    return v * v * R_M / G_SI / MSUN_KG

print("PROPER SUBCLUSTER BARYON BUDGET — total M_bar (R200), Bullet sub")
print(f"  Aperture M_bar used so far: 1.07e13 (gas 8.88e12 within 500 kpc + stars)")
print(f"  Stars {STARS:.2e} + ICL(sub) {ICL_SUB:.2e} = {STARS+ICL_SUB:.2e}")
print()
for m200_label, m200 in [("JWST M200", 1.49e14), ("simulation M200", 2.5e14)]:
    print(f"  {m200_label} = {m200:.2e}:")
    for fgas in [0.11, 0.13, 0.15]:
        gas = fgas * m200
        mb = gas + STARS + ICL_SUB
        vf = vflat(mb)
        me = meff_sph(vf)
        mc = me * PROJ
        print(f"    f_gas={fgas:.2f}: gas={gas:.2e}, M_bar(total)={mb:.2e} "
              f"({mb/1.07e13:.2f}x aperture), V_flat={vf:.0f}, M_cyl={mc:.2e}")
        print(f"      vs JWST {LENS_JWST:.1e}: {LENS_JWST/mc:.2f}x short; "
              f"vs HST {LENS_HST:.1e}: {LENS_HST/mc:.2f}x short")
    print()
print("  VERDICT: the total-M_bar DOES close the JWST gap on the")
print("  simulation M200 (M_cyl ~6.5-7.5e13, 1.2-1.4x short of JWST,")
print("  within the 1.5x bar), and gets close on the JWST M200")
print("  (~5.1-5.9e13, 1.5-1.8x short, borderline). It does NOT close")
print("  the HST gap (still ~3.1-4.5x short). So: Falsification #12")
print("  is DEAD on the JWST normalization (total-mass model) but")
print("  STANDS on the HST normalization. The aperture was indeed")
print("  starving the vortex of ~2-3x its fuel.")
print()
print("  CAVEATS (stated): (1) f_gas x M200 is an upper bound and an")
print("  indirect inference, not a direct X-ray integration of the")
print("  subcluster gas out to R200. (2) The two M200 values differ")
print("  by 1.7x, and the result straddles the 1.5x bar on the JWST")
print("  M200. A direct subcluster gas-profile integration is the")
print("  decisive next step; this is an estimate, not a measurement.")
