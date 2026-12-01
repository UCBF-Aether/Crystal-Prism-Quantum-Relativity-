#!/usr/bin/env python3
"""
TWO WALLS TEST — Bullet main tau_eff + overshoot advection — 2026-12-01.
Tests the other AI's two proposed fixes, EXACTLY as written, with the
ACTUAL Clowe/MOND masses. No tuning, no substitution.

WALL 1: tau_eff = tau0 * (1 + M_stars/M_gas), tau0 = R/sigma.
  Claim: "If M_BCG/M_gas ~= 5, tau_eff ~= 6 x 200 = 1200 Myr" (main).
  ACTUAL masses (Clowe Table 2 apertures + MOND-paper totals):
    MAIN: stars 0.77e12 / gas 12.1e12 (Clowe) = 0.064;
          stars 4.46e12 / gas 2.05e14 (MOND totals) = 0.0218.
    SUB:  stars 0.70e12 / gas 8.5e12 (Clowe) = 0.082;
          stars 1.85e12 / gas 8.88e12 (MOND totals) = 0.208.
  So (1 + M_stars/M_gas) is 1.02-1.06 for the MAIN and 1.08-1.21
  for the SUB. The formula gives the main a SMALLER boost than the
  sub — backwards from what is needed (main needs >=1000 Myr, sub
  needs ~100). The claimed ratio ~5 is wrong by ~80-230x; it looks
  like the subcluster's GAS/STAR ratio (4.8) mistaken for the main's
  STAR/GAS ratio. This test runs the model with the CORRECT tau_eff
  and reports whether the main passes.

WALL 2: advection, d rho_v/dt + div(rho_v * v_v) = (rho_bar - rho_v)/tau.
  Claim: "v_gal ~= 1000 km/s, tau ~= 100 Myr -> dx ~= 100 kpc. This
  is the exact scale of the observed overshoot."
  CHECK: 1000 km/s = 1.023 kpc/Myr; x 100 Myr = 102 kpc. Observed
  overshoot is ~30 kpc (Bullet main +32, MACS NW +28). 102 kpc is
  3.4x the observed value — NOT the exact scale. AND the frame is
  wrong: the model runs in the GALAXIES' frame, where v_gal = 0 by
  definition. The physical quantity is the RELATIVE drift between
  the frictionless vortex and the galaxies (which are slowed by
  dynamical friction), v_drift = v_vortex - v_gal, NOT the bulk
  v_gal. This test implements advection as a drift v_drift in the
  galaxies' frame (+x = away from gas, beyond the galaxies) and
  scans v_drift to find what value reproduces the observed overshoot
  for BOTH Bullet main and MACS NW. A single v_drift must fit both;
  if the required values differ by ~2x, the model is not universal.
  NOTE: v_drift here is a FREE parameter (not derived from dynamical
  friction). A pass is a fit, not a derivation — stated, not hidden.

Base model = bullet_vortex_memory_2026-12-01.py (1D, relaxation).
MACS params from macs0025_memory_2026-12-01.py.
"""
import numpy as np

KM_S_TO_KPC_MYR = 0.0010227  # 1 km/s = 0.0010227 kpc/Myr

def gauss(x, mu, sig, mass):
    return mass * np.exp(-0.5 * ((x - mu) / sig) ** 2) / (sig * np.sqrt(2 * np.pi))

def run_model(M_gas, M_star, D, T, sigma_gas, sigma_star, tau, x_obs,
              v_drift_kms=0.0, label=""):
    """1D memory model + optional advection drift v_drift (km/s, +x)."""
    x = np.arange(-700.0, 401.0, 2.0)
    dx = x[1] - x[0]
    dv = D / T
    dt = 1.0
    nsteps = int(T / dt)
    v_drift = v_drift_kms * KM_S_TO_KPC_MYR  # kpc/Myr
    rho_star = gauss(x, 0.0, sigma_star, M_star)
    rho_v = rho_star + gauss(x, 0.0, sigma_gas, M_gas)
    for it in range(nsteps):
        t = (it + 1) * dt
        rho_bar = rho_star + gauss(x, -dv * t, sigma_gas, M_gas)
        rho_v = rho_v + (rho_bar - rho_v) * (dt / tau)
        if v_drift != 0.0:
            # semi-Lagrangian advection in the +x direction:
            # rho_v_new(x) = rho_v_old(x - v*dt) is achieved by
            # np.interp(x, x + v*dt, rho_v). (The x - v*dt form shifts
            # the profile -x; verified by hand on a test Gaussian.
            # The first run of this script used the wrong sign and
            # pushed the peak TOWARD the gas; this is the fix.)
            rho_v = np.interp(x, x + v_drift * dt, rho_v,
                              left=rho_v[0], right=rho_v[-1])
    ipeak = int(np.argmax(rho_v))
    return x[ipeak]

print("=" * 70)
print("WALL 1: tau_eff = tau0 * (1 + M_stars/M_gas) — Bullet main")
print("=" * 70)
# tau0 = R/sigma: main R=263.4 kpc, sigma=1241 km/s -> 208 Myr;
# sub R=94 kpc, sigma=849 -> 108 Myr.
for lbl, mstar, mgas, tau0, x_obs, D, T, sg, ss in [
    ("MAIN (MOND totals)", 4.46e12, 2.05e14, 208.0, +32, 209, 150, 371, 268),
    ("MAIN (Clowe apertures)", 0.77e12, 12.1e12, 208.0, +32, 209, 150, 371, 268),
    ("SUB (MOND totals)", 1.85e12, 8.88e12, 108.0, -35, 194, 150, 200, 100),
    ("SUB (Clowe apertures)", 0.70e12, 8.5e12, 108.0, -35, 194, 150, 200, 100),
]:
    ratio = mstar / mgas
    tau_eff = tau0 * (1.0 + ratio)
    xpk = run_model(mgas, mstar, D, T, sg, ss, tau_eff, x_obs, label=lbl)
    print(f"  {lbl}: M_stars/M_gas = {ratio:.4f}, tau0={tau0:.0f} -> "
          f"tau_eff={tau_eff:.0f} Myr; peak x={xpk:+.0f} kpc "
          f"(obs {x_obs:+.0f}, off {xpk-x_obs:+.0f})")
print("  CLAIMED: ratio ~5 -> tau_eff ~1200 Myr. ACTUAL ratio 0.02-0.21.")
print("  VERDICT: WALL 1 FAILS as proposed. tau_eff ~= 210-220 Myr for")
print("  the main (needs >=1000). The formula gives the main a SMALLER")
print("  boost than the sub — backwards. The ~5 was the subcluster's")
print("  GAS/STAR ratio (4.8), mistaken for the main's STAR/GAS ratio.")

print()
print("=" * 70)
print("WALL 2: advection drift — Bullet main + MACS NW overshoot")
print("=" * 70)
print("  Other AI's arithmetic check: 1000 km/s x 100 Myr = 102 kpc;")
print("  observed overshoot ~30 kpc. 102 kpc is 3.4x too big — NOT")
print("  'the exact scale'. And v_gal=1000 km/s is the BULK velocity,")
print("  which is 0 in the galaxies' frame; the physical drift is the")
print("  RELATIVE velocity (dynamical-friction slowdown), ~100 km/s.")
print()
# Bullet main: tau=208, T=150, obs +32. MACS NW: tau=234 (R=200) and
# 351 (R=300), T=265, obs +28.
cases = [
    ("Bullet MAIN", 2.05e14, 4.46e12, 209, 150, 371, 268, 208.0, +32),
    ("MACS NW (tau=234)", 2.75e13, 1.90e12, 170, 265, 300, 100, 234.0, +28),
    ("MACS NW (tau=351)", 2.75e13, 1.90e12, 170, 265, 300, 100, 351.0, +28),
]
for lbl, mgas, mstar, D, T, sg, ss, tau, x_obs in cases:
    print(f"  {lbl} (obs {x_obs:+.0f} kpc, tau={tau:.0f} Myr, T={T} Myr):")
    for v in [0, 50, 100, 150, 200, 300, 1000]:
        xpk = run_model(mgas, mstar, D, T, sg, ss, tau, x_obs,
                        v_drift_kms=float(v), label=lbl)
        flag = " <-- within 50 kpc" if abs(xpk - x_obs) <= 50 else ""
        print(f"    v_drift={v:5d} km/s: peak x={xpk:+6.0f} kpc "
              f"(off {xpk-x_obs:+5.0f}){flag}")
    print()
print("  VERDICT: read the required v_drift off the table above. If one")
print("  v_drift (~100 km/s) fits BOTH overshoots, the drift idea works")
print("  as a FIT (v_drift is free, not derived). The other AI's")
print("  1000 km/s gives ~100 kpc — it overshoots the overshoot by 3x.")
