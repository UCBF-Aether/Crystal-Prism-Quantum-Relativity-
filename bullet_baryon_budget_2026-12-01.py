#!/usr/bin/env python3
"""
BARYON BUDGET CHECK — can unseen baryons (WHIM/CGM/ICL) close the
Bullet Cluster amplitude gap?

The vortex mass within 250 kpc is M_eff = (alpha*V_flat)^2 * R / G,
with V_flat = (a0*G*M_bar)^(1/4) from the BTFR. Therefore
  M_eff  proportional to  sqrt(M_bar).
To raise M_eff by a factor F you need M_bar up by F^2. Closing a 5x
gap needs 25x more baryons. The cosmic baryon fraction caps how much
more there can be.

INPUTS (sourced, not fitted):
  M200 main = 1.5e15 M_sun, sub = 1.49e14 (JWST weak+strong lensing)
    and 2.5e14 (Springel & Farrar simulation setup, arXiv:1109.0826).
    NOTE: Clowe et al. 2006 does NOT quote M200; these are later
    values matched to Clowe's lensing. Stated, not hidden.
  f_b = Omega_b/Omega_m = 0.049/0.315 = 0.155 (Planck).
  M_bar seen (X-ray gas + stars, subcluster, MOND-paper totals) = 1.07e13.
  Lensing mass (<250 kpc): HST 2.3e14, JWST 0.9e14 (0.38x HST).
  Baseline vortex: BTFR V_flat=634 km/s -> M_eff=2.55e13;
    sigma-scaled V_flat=849 km/s -> M_eff=4.57e13.

TEST (user's bar): does the cosmic baryon budget bring M_eff within
1.5x of the lensing mass? Uses f_b*M200 as M_bar — the UPPER BOUND
(all the subcluster's baryons, including WHIM/CGM/ICL).
"""
import math

A0 = 1.1375295473059159e-10
G_SI = 6.67430e-11
ALPHA = 1.0441
R_KPC = 250.0
R_M = R_KPC * 3.085677581e19  # metres per kpc (250 kpc = 7.71e21 m)
MSUN_KG = 1.98847e30
FB = 0.049 / 0.315          # cosmic baryon fraction
MBAR_SEEN = 1.07e13         # X-ray gas + stars, subcluster
LENS_HST = 2.3e14
LENS_JWST = 0.9e14

def vflat(mbar):
    return (A0 * G_SI * mbar * MSUN_KG) ** 0.25 / 1000.0  # km/s

def meff(vflat_kms):
    v = ALPHA * vflat_kms * 1000.0
    return v * v * R_M / G_SI / MSUN_KG  # M_sun within 250 kpc

print("BARYON BUDGET CHECK — Bullet subcluster amplitude")
print(f"  f_b = Omega_b/Omega_m = {FB:.3f} (Planck)")
print(f"  M_bar seen (X-ray gas + stars) = {MBAR_SEEN:.2e} M_sun")
print()
print("  Subcluster M200 and the cosmic-baryon upper bound on M_bar:")
for label, m200 in [("JWST lensing", 1.49e14), ("simulation setup", 2.5e14)]:
    mb_tot = FB * m200
    vf = vflat(mb_tot)
    me = meff(vf)
    print(f"    {label}: M200={m200:.2e} -> M_bar(max)={mb_tot:.2e} "
          f"(+{mb_tot/MBAR_SEEN:.1f}x seen), V_flat={vf:.0f} km/s, M_eff={me:.2e}")
print()
print("  Reference points (seen baryons only):")
print(f"    BTFR  V_flat={vflat(MBAR_SEEN):.0f} km/s -> M_eff={meff(vflat(MBAR_SEEN)):.2e}")
print(f"    sigma-scaled V_flat=849 km/s -> M_eff={meff(849.0):.2e}")
print()
print("  Gap to the lensing mass (<250 kpc):")
for label, mb_tot in [("seen only", MBAR_SEEN),
                      ("+cosmic baryons (JWST M200)", FB * 1.49e14),
                      ("+cosmic baryons (sim M200)", FB * 2.5e14),
                      ("sigma-scaled (ref)", None)]:
    if mb_tot is None:
        me = meff(849.0)
    else:
        me = meff(vflat(mb_tot))
    print(f"    {label}: M_eff={me:.2e} | vs HST {LENS_HST:.1e}: "
          f"{LENS_HST/me:.1f}x short | vs JWST {LENS_JWST:.1e}: {LENS_JWST/me:.1f}x short")
print()
print("  The scaling that kills it: M_eff proportional to sqrt(M_bar).")
print("  Closing a 5x gap needs 25x more baryons; the cosmic fraction")
print("  allows at most ~3.6x (3.88e13/1.07e13). And the sigma-scaling")
print("  (849 km/s) ALREADY implies M_bar ~ 3.4e13 — i.e. it already")
print("  assumed essentially the full cosmic baryon budget. The WHIM")
print("  cannot add beyond what sigma-scaling already took.")
print()
print("  VERDICT: FAIL. Even giving the vortex ALL the cosmic baryons")
print("  in the subcluster, M_eff reaches only ~4.9e13 — still 4.7x short")
print("  of the HST lensing mass (2.3e14) and 1.9x short of the JWST mass")
print("  (0.9e14). The user's 1.5x bar is NOT met on either normalization.")
print("  The amplitude gap is NOT a missing-baryon problem; it is a")
print("  vortex-amplitude problem (the saturated vortex does not make")
print("  enough mass per unit baryon).")
