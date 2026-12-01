#!/usr/bin/env python3
"""
MACS J0025.4-1222 — VORTEX MEMORY TEST (Paper 2, test 2) — 2026-12-01.
Bradač et al. 2008, ApJ 687, 959. The SECOND dissociative merger.

GEOMETRY (different from Bullet): ONE central X-ray peak between two
subclusters of near-equal mass. The gas from both pooled in the middle;
the galaxies passed through to opposite sides.
  Scale: 6.61 kpc/arcsec (z=0.586, H0=70). Cluster sigma = 835 km/s.
  Collision velocity ~2000 km/s, gas sound speed ~1300 km/s (supersonic).
  Table 2 offsets from the gas peak (arcmin -> kpc, x6.61 kpc/" x60):
    SE lensing: (-0.70,-0.43)' -> (-278,-171) kpc, |.|=326 kpc
    SE galaxies: (-0.79,-0.50)' -> (-313,-198) kpc, |.|=371 kpc
    NW lensing: (+0.46,+0.20)' -> (+182,+79) kpc, |.|=199 kpc
    NW galaxies: (+0.39,+0.18)' -> (+155,+71) kpc, |.|=170 kpc
  Axis (SE->NW) length 540 kpc; both subclusters lie on it (axial
  distances = 2D distances to <1 kpc). So per-subcluster, in the
  galaxies' frame (x=0 at galaxies, x<0 toward gas):
    SE: gas at -370 kpc, lensing peak at -44 kpc (370-326).
    NW: gas at -170 kpc, lensing peak at +28 kpc (198-170, BEYOND the
        galaxies, away from gas — like the Bullet main cluster).
  Table 3 masses (1e14 M_sun): SE total 2.5, stars 0.027 (2.7e12);
  NW total 2.6, stars 0.019 (1.9e12); gas peak total 6.2, gas 0.55
  (5.5e13 projected <500 kpc), stars 0.05. Gas split equally between
  the two near-equal subclusters: M_gas = 2.75e13 each.
  Gas fraction 9%, stellar 1% (<500 kpc of X-ray peak).

STATIC MODEL (falsification to beat): vortex at the baryonic centroid.
  SE: x_bar = -370 * 2.75/(2.75+0.27) = -337 kpc; observed -44. Miss 293 kpc.
  NW: x_bar = -170 * 2.75/(2.75+0.19) = -159 kpc; observed +28. Miss 187 kpc.

TAU — DERIVED, not fitted (tau = R/sigma, the dynamical time):
  R = 200 kpc (subcluster scale), sigma = 835 km/s -> tau = 234 Myr.
  (Sensitivity: R in [150,300] kpc -> tau in [176,351] Myr.)
T — time since core passage, ESTIMATED from the paper:
  galaxy-galaxy separation 540 kpc / collision velocity ~2000 km/s
  -> T ~ 265 Myr. (Sensitivity: T in [200,350] Myr.)
  Note tau ~ T here too (both are dynamical times) — as in the Bullet
  Cluster (tau 108 Myr, T 150 Myr).

PRE-REGISTERED BAR (before compute):
  PASS only if, using the DERIVED tau = 234 Myr (NOT fitted) and
  T = 265 Myr, the memory model puts the vortex peak within 50 kpc of
  the observed lensing peak for BOTH the SE and NW subclusters.
  This is a STRONGER test than the Bullet Cluster (where tau was fitted).
  Sensitivity to tau and T is reported, not hidden.
"""
import numpy as np

def run(M_gas, M_star, D, T, tau, sigma_gas, sigma_star, label, x_obs):
    x = np.arange(-800.0, 401.0, 2.0)
    dv = D / T
    dt = 1.0
    nsteps = int(T / dt)
    def gauss(x, mu, sig, mass):
        return mass * np.exp(-0.5 * ((x - mu) / sig) ** 2) / (sig * np.sqrt(2 * np.pi))
    rho_star = gauss(x, 0.0, sigma_star, M_star)
    rho_v = rho_star + gauss(x, 0.0, sigma_gas, M_gas)
    for it in range(nsteps):
        t = (it + 1) * dt
        rho_bar = rho_star + gauss(x, -dv * t, sigma_gas, M_gas)
        rho_v += (rho_bar - rho_v) * (dt / tau)
    ipeak = int(np.argmax(rho_v))
    return x[ipeak], rho_v[ipeak]

print("=" * 70)
print("MACS J0025.4-1222 — VORTEX MEMORY TEST (derived tau, no fitting)")
print("=" * 70)
print("Derived tau = R/sigma = 200 kpc / 835 km/s = 234 Myr")
print("Estimated T = 540 kpc / 2000 km/s = 265 Myr")
print()
# static-model misses (for reference)
for name, D, Mg, Ms, x_obs in [("SE", 370, 2.75e13, 2.7e12, -44),
                                ("NW", 170, 2.75e13, 1.9e12, +28)]:
    x_bar = -D * Mg / (Mg + Ms)
    print(f"{name}: static centroid {x_bar:.0f} kpc, observed {x_obs:+.0f} kpc, "
          f"static miss {abs(x_bar-x_obs):.0f} kpc")

print()
print("--- MEMORY MODEL, derived tau=234 Myr, T=265 Myr ---")
results = {}
for name, D, Mg, Ms, x_obs, sg, ss in [
        ("SE", 370, 2.75e13, 2.7e12, -44, 300, 100),
        ("NW", 170, 2.75e13, 1.9e12, +28, 300, 100)]:
    xp, pk = run(Mg, Ms, D, 265, 234, sg, ss, name, x_obs)
    results[name] = xp
    print(f"  {name}: vortex peak x={xp:+.0f} kpc (obs {x_obs:+.0f}, off by {xp-x_obs:+.0f}) "
          f"-> {'PASS' if abs(xp-x_obs) <= 50 else 'FAIL'}")

print()
print("--- SENSITIVITY: tau x T grid (peak position, kpc) ---")
print("SE (obs -44):")
print("        T=200   T=265   T=350")
for tau in [176, 234, 300, 351]:
    row = []
    for T in [200, 265, 350]:
        xp, _ = run(2.75e13, 2.7e12, 370, T, tau, 300, 100, "SE", -44)
        row.append(f"{xp:+6.0f}")
    print(f"  tau={tau:3.0f}: " + "  ".join(row))
print("NW (obs +28):")
print("        T=200   T=265   T=350")
for tau in [176, 234, 300, 351]:
    row = []
    for T in [200, 265, 350]:
        xp, _ = run(2.75e13, 1.9e12, 170, T, tau, 300, 100, "NW", +28)
        row.append(f"{xp:+6.0f}")
    print(f"  tau={tau:3.0f}: " + "  ".join(row))

print()
print("--- SENSITIVITY: widths (tau=234, T=265) ---")
for sg, ss in [(200, 75), (300, 100), (400, 150)]:
    xp_se, _ = run(2.75e13, 2.7e12, 370, 265, 234, sg, ss, "SE", -44)
    xp_nw, _ = run(2.75e13, 1.9e12, 170, 265, 234, sg, ss, "NW", +28)
    print(f"  sg={sg} ss={ss}: SE peak {xp_se:+.0f} (obs -44), NW peak {xp_nw:+.0f} (obs +28)")

print()
print("=" * 70)
print("VERDICT")
print("=" * 70)
ok = all(abs(results[n] - obs) <= 50 for n, obs in [("SE", -44), ("NW", +28)])
print(f"  Derived-tau test (tau=234 Myr, T=265 Myr): {'PASS' if ok else 'FAIL'}")
print("  SE off by", f"{results['SE']-(-44):+.0f}", "kpc; NW off by", f"{results['NW']-28:+.0f}", "kpc.")
