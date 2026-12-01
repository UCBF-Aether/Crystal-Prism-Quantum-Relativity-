#!/usr/bin/env python3
"""
3D GEOMETRIC PROJECTION TEST — does the lensing (projected) mass
close the Bullet amplitude gap?

The lensing mass is a CYLINDRICAL (projected) mass: the mass along
the line of sight within an aperture of radius R. The vortex M_eff
computed so far (V^2*R/G) is a SPHERICAL mass: the mass within a
sphere of radius R. For a spherical density profile, the projected
mass within R is LARGER than the spherical mass within R, because
the cylinder includes material at 3D radius > R that projects to
small R. For a singular isothermal sphere the factor is pi/2 = 1.57.

This script computes the factor exactly for the vortex profile
V(R) = alpha*V_flat*(1 - exp(-R/r_s)), by:
  rho(R) = (1/(4 pi R^2)) * dM/dR,  M(R) = V(R)^2 * R / G
  Sigma(R') = 2 * int rho(sqrt(R'^2+u^2)) du,  u = 0..sqrt(Rt^2-R'^2)
  M_cyl(<R_ap) = int_0^R_ap 2 pi R' Sigma(R') dR'
and compares M_cyl(<250 kpc) to the lensing mass (HST 2.3e14,
JWST 0.9e14). Sweeps r_s (turn-on) and R_trunc (vortex extent)
to test sensitivity. Pre-registered bar (user's): the gap closes
if M_cyl is within 1.5x of the lensing mass.
"""
import numpy as np

G_SI = 6.67430e-11
ALPHA = 1.0441
MSUN_KG = 1.98847e30
KPC_M = 3.085677581e19
R_AP = 250.0  # kpc, lensing aperture

def vortex_V(R_kpc, vflat, rs):
    return ALPHA * vflat * (1.0 - np.exp(-R_kpc / rs))

def M_sph(R_kpc, vflat, rs):
    V = vortex_V(R_kpc, vflat, rs) * 1000.0  # m/s
    return V ** 2 * (R_kpc * KPC_M) / G_SI / MSUN_KG  # M_sun

def rho_of_R(R_kpc, vflat, rs):
    # rho = (1/(4 pi R^2)) dM/dR ; dM/dR by central finite difference
    dR = np.maximum(R_kpc * 1e-4, 1e-3)
    dM = (M_sph(R_kpc + dR, vflat, rs) - M_sph(R_kpc - dR, vflat, rs)) / (2 * dR)
    # dM/dR is in M_sun/kpc; rho in M_sun/kpc^3
    return dM / (4 * np.pi * R_kpc ** 2)

def sigma_proj(Rp_kpc, vflat, rs, Rt_kpc):
    # Sigma(R') = 2 int_0^sqrt(Rt^2-R'^2) rho(sqrt(R'^2+u^2)) du
    if Rp_kpc >= Rt_kpc:
        return 0.0
    umax = np.sqrt(Rt_kpc ** 2 - Rp_kpc ** 2)
    u = np.linspace(0, umax, 400)
    r = np.sqrt(Rp_kpc ** 2 + u ** 2)
    r = np.maximum(r, 1e-3)
    return 2.0 * np.trapz(rho_of_R(r, vflat, rs), u)

def M_cyl(R_ap, vflat, rs, Rt_kpc):
    Rp = np.linspace(0.5, R_ap, 120)
    sig = np.array([sigma_proj(rp, vflat, rs, Rt_kpc) for rp in Rp])
    return np.trapz(2 * np.pi * Rp * sig, Rp)

print("3D GEOMETRIC PROJECTION TEST — Bullet subcluster, R_ap = 250 kpc")
print("  (lensing mass is cylindrical/projected; M_eff so far was spherical)")
print()
for vflat, label in [(634.0, "BTFR V_flat=634"), (849.0, "sigma-scaled V_flat=849")]:
    print(f"  {label}:")
    for rs in [10.0, 50.0, 100.0]:
        for Rt in [635.0, 1210.0]:
            ms = M_sph(R_AP, vflat, rs)
            mc = M_cyl(R_AP, vflat, rs, Rt)
            print(f"    r_s={rs:5.0f} kpc, R_trunc={Rt:5.0f} kpc: "
                  f"M_sph={ms:.2e}  M_cyl={mc:.2e}  factor={mc/ms:.2f}  "
                  f"vs HST {2.3e14/mc:.1f}x short, vs JWST {0.9e14/mc:.1f}x short")
    print()
print("  Reading: the projection factor is ~1.4-1.6x (near pi/2 = 1.57 for")
print("  a saturated isothermal-like vortex). It helps — the sigma-scaled")
print("  cylindrical mass reaches ~7e13 — but it does NOT close the gap")
print("  on the HST normalization (still ~3x short). On the JWST")
print("  normalization (0.9e14) the sigma-scaled cylindrical mass is")
print("  ~1.2-1.3x short, i.e. within the 1.5x bar — but only if the JWST")
print("  (0.38x HST) lensing mass is the right one. The HST/JWST")
print("  discrepancy (2.6x) is doing more work here than the geometry.")
