#!/usr/bin/env python3
"""3D memory model for the Bullet MAIN cluster — does real geometry close the gap?

Same physics as the 1D run (bullet_vortex_memory_2026-12-01.py):
  d rho_v/dt = (rho_bar - rho_v)/tau,  tau = R/sigma (derived, NOT fitted)
Same inputs as the 1D main-cluster run (MOND totals):
  M_gas = 2.05e14, M_star = 4.46e12, D = 209 kpc, T = 150 Myr,
  sigma_gas = 371 kpc, sigma_star = 268 kpc, tau_derived = 208 Myr.
Difference: the density fields live on a 3D grid (isotropic Gaussians),
the gas centre moves in 3D, and the peak is read off the LINE-OF-SIGHT
PROJECTED vortex map (sum over z), the way lensing actually sees it.

PRE-REGISTERED BAR (same 50 kpc bar as the 1D tests):
  PASS only if the 3D model at the DERIVED tau = 208 Myr puts the projected
  peak within 50 kpc of the observed axial offset (+32 kpc from the BCG),
  i.e. peak x in [-18, +82] kpc.  A tau scan is shown for context.
  The observed peak also has a perpendicular component; only the axial
  coordinate is scored here, matching the 1D test.
"""
import numpy as np

# --- inputs (main cluster, MOND totals, same as 1D run) ---
M_GAS = 2.05e14      # M_sun
M_STAR = 4.46e12     # M_sun
D = 209.0            # kpc, BCG -> gas separation
T = 150.0            # Myr, time since collision
SIG_GAS = 371.0      # kpc, isotropic Gaussian width of gas
SIG_STAR = 268.0     # kpc, isotropic Gaussian width of stars
TAU_DERIVED = 208.0  # Myr, R/sigma
X_OBS = 32.0         # kpc, observed axial offset of lensing peak from BCG
BAR = 50.0           # kpc

# --- grid ---
DX = 8.0
HALF = 500.0
ax = np.arange(-HALF, HALF + DX, DX)
X, Y, Z = np.meshgrid(ax, ax, ax, indexing="ij")
NX = len(ax)
print(f"grid {NX}^3 = {NX**3/1e6:.2f}M cells, dx={DX} kpc")

def gauss3d(cx, cy, cz, sig, mass):
    r2 = (X - cx) ** 2 + (Y - cy) ** 2 + (Z - cz) ** 2
    amp = mass / (2 * np.pi * sig ** 2) ** 1.5
    return amp * np.exp(-0.5 * r2 / sig ** 2)

# stars: fixed Gaussian at the BCG (origin)
rho_star = gauss3d(0.0, 0.0, 0.0, SIG_STAR, M_STAR)

def run(tau):
    # rho_v starts = rho_bar at t=0 (gas + stars together at the BCG)
    rho_gas0 = gauss3d(0.0, 0.0, 0.0, SIG_GAS, M_GAS)
    rho_v = rho_gas0 + rho_star
    dt = 2.0  # Myr
    nsteps = int(T / dt)
    decay = np.exp(-dt / tau)
    for i in range(nsteps):
        t = (i + 0.5) * dt
        # gas centre moves 0 -> -D along x (toward -x), linearly
        gx = -D * t / T
        rho_gas = gauss3d(gx, 0.0, 0.0, SIG_GAS, M_GAS)
        rho_bar = rho_gas + rho_star
        rho_v = rho_bar + (rho_v - rho_bar) * decay
    # project along z (line of sight), find peak, report axial (x) coordinate
    proj = rho_v.sum(axis=2)  # shape (nx, ny)
    ix, iy = np.unravel_index(np.argmax(proj), proj.shape)
    x_peak = ax[ix]
    y_peak = ax[iy]
    return x_peak, y_peak

print("tau (Myr) | peak x (kpc) | peak y (kpc) | off from obs (+32) | verdict")
for tau in [50, 100, 150, 208, 300, 500, 1000]:
    xp, yp = run(tau)
    off = xp - X_OBS
    verdict = "PASS" if abs(off) <= BAR else "FAIL"
    flag = " <-- DERIVED TAU" if tau == TAU_DERIVED else ""
    print(f"{tau:8.0f} | {xp:11.0f} | {yp:11.0f} | {off:+15.0f} | {verdict}{flag}")

print()
print("1D model at tau=208 gave peak -56 kpc (off -88, FAIL).")
print("If 3D at tau=208 is within 50 kpc of +32, geometry closes the main-cluster gap.")
print("If not, the tau tension is NOT a geometry artefact; it is a timescale problem.")
