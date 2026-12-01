#!/usr/bin/env python3
"""
ICL TEST — does the intracluster light (diffuse stars) close the
Bullet amplitude gap on the JWST normalization?

Literature (Hernandez 2026, arXiv:2604.10811, detailed MOND modelling
of the Bullet Cluster; ICL fraction from Jimenez-Teja et al. 2018):
  - ICL = 7% to 23% of the total stellar galactic mass for merging
    clusters; Hernandez takes 20%.
  - Whole system: X-ray gas 2.545e14, galaxies 1.69e13, ICL 3.4e12
    (20% of galaxies). Gas is ~15x the stellar mass.
  - The ICL is a STELLAR component. It adds to the stars, not to
    the gas. Stars are only ~17% of M_bar (gas dominates), so the
    ICL can only boost M_bar by a small fraction.

Subcluster baseline (MOND-paper totals, as used throughout):
  gas 8.88e12 + stars 1.85e12 = M_bar 1.07e13.
ICL (20% of stars) = 0.37e12. New M_bar = 1.107e13 (+3.5%).
M_eff scales as sqrt(M_bar), so the boost is sqrt(1.035) = 1.017x.

Also tested: ICL at 7% and 23% (the literature range), and the
"user arithmetic" (boosting the WHOLE M_bar by 2.5x) to show why
that conflates the stellar mass with the total baryonic mass.

M_cyl uses the 3D projection factor from bullet_3d_projection:
central 1.47 (r_s=10, R_trunc=1210), range 1.37-1.62.
"""
import math

A0 = 1.1375295473059159e-10
G_SI = 6.67430e-11
ALPHA = 1.0441
R_M = 250.0 * 3.085677581e19
MSUN_KG = 1.98847e30
PROJ = 1.47          # central projection factor
PROJ_LO, PROJ_HI = 1.37, 1.62

GAS = 8.88e12
STARS = 1.85e12
MBAR0 = GAS + STARS
LENS_JWST = 0.9e14
LENS_HST = 2.3e14

def vflat(mbar):
    return (A0 * G_SI * mbar * MSUN_KG) ** 0.25 / 1000.0

def meff_sph(vf):
    v = ALPHA * vf * 1000.0
    return v * v * R_M / G_SI / MSUN_KG

print("ICL TEST — Bullet subcluster amplitude (JWST normalization)")
print(f"  Baseline M_bar = gas {GAS:.2e} + stars {STARS:.2e} = {MBAR0:.2e}")
print(f"  Stars are {100*STARS/MBAR0:.0f}% of M_bar; gas dominates.")
print()
print("  ICL as a fraction of stellar mass (Jimenez-Teja 2018 range 7-23%):")
for frac in [0.07, 0.20, 0.23]:
    icl = frac * STARS
    mb = MBAR0 + icl
    vf = vflat(mb)
    me = meff_sph(vf)
    mc = me * PROJ
    mc_lo, mc_hi = me * PROJ_LO, me * PROJ_HI
    print(f"    ICL {frac:.0%} of stars = {icl:.2e}: M_bar={mb:.3e} (+{100*(mb/MBAR0-1):.1f}%), "
          f"V_flat={vf:.0f}, M_cyl={mc:.2e} (range {mc_lo:.2e}-{mc_hi:.2e})")
    print(f"      vs JWST {LENS_JWST:.1e}: {LENS_JWST/mc:.2f}x short "
          f"(range {LENS_JWST/mc_hi:.2f}-{LENS_JWST/mc_lo:.2f}x); "
          f"vs HST {LENS_HST:.1e}: {LENS_HST/mc:.2f}x short")
print()
print("  The 'user arithmetic' (boost WHOLE M_bar by 2.5x) — shown to be")
print("  a conflation of stellar mass with total baryonic mass:")
mb_user = MBAR0 * 2.5
vf_user = vflat(mb_user)
me_user = meff_sph(vf_user)
mc_user = me_user * PROJ
print(f"    M_bar x2.5 = {mb_user:.2e}: V_flat={vf_user:.0f}, M_cyl={mc_user:.2e}")
print(f"      vs JWST: {LENS_JWST/mc_user:.2f}x short (would close it).")
print(f"    BUT: that 2.5x would require the ICL to be 1.5x the ENTIRE")
print(f"    M_bar (1.6e13 of diffuse stars) — ~9x the total galaxy")
print(f"    stellar mass (1.85e12). The literature ICL is 7-23% OF THE")
print(f"    STARS (0.13-0.43e12), not 150% of all baryons. The 2.5x")
print(f"    boost is unphysical; the real ICL boost is ~1.02x on M_eff.")
print()
print("  VERDICT: ICL does NOT close the gap. Even at the top of the")
print("  literature range (23%), the BTFR M_cyl reaches only 3.82e13 —")
print("  still 2.35x short of JWST and 6.0x short of HST. The sigma-scaled")
print("  M_cyl (6.7e13) does not move at all with ICL, because sigma-scaling")
print("  replaces V_flat with the observed dispersion and does not use M_bar;")
print("  it stays 1.34x short of JWST and 3.4x short of HST. Falsification")
print("  #12 STANDS. The amplitude gap is not an ICL accounting error.")
print()
print("  NOTE (flagged, not claimed): Hernandez 2026 whole-system gas")
print("  (2.545e14) implies a larger subcluster TOTAL M_bar (~2.5e13")
print("  on a crude 10:1 split) than the 500-kpc MOND total (1.07e13).")
print("  If the subcluster's total M_bar is really ~2.5e13, the JWST")
print("  gap would close — but that is a GAS-aperture question (more")
print("  gas beyond 500 kpc), not an ICL question, and it needs a")
print("  proper subcluster baryon budget from Hernandez's model, not")
print("  a 10:1 split. Not run here; flagged as the next aperture check.")
