#!/usr/bin/env python3
"""
BULLET CLUSTER TEST for CPQR — 2026-12-01.
1E 0657-56, Clowe et al. 2006, ApJ 648, L109.

THE TEST (spatial, geometric — no fitting):
  In CPQR the vortex is a function of the baryonic distribution:
  V_vortex(R) = alpha * V_flat * (1 - exp(-R/r_scale)), V_flat from the
  BTFR on the TOTAL baryonic mass. The vortex is centered on the system's
  baryonic centroid, and the lensing (effective-gravity) peak follows the
  vortex. So CPQR predicts the lensing peak of each subcluster at its
  BARYONIC CENTROID.
  The data put the lensing peaks at the GALAXIES, ~200 kpc from the gas
  that holds ~85% of the baryons. If the baryonic centroid is far from
  the observed lensing peak, CPQR fails the spatial test.

PRE-REGISTERED BAR (before compute):
  PASS only if the predicted lensing peak (baryonic centroid) is within
  50 kpc of the observed lensing peak for BOTH subclusters. (Lensing
  peaks are localized to ~10-20 kpc; the gas-galaxy separation is
  ~200 kpc, so 50 kpc is generous.) FAIL otherwise.

INPUTS (Clowe et al. 2006, Table 2; 100-kpc apertures, 1e12 M_sun):
  Main BCG:    gas 5.5+-0.6, stars 0.54+-0.08, kappa 0.36+-0.06
  Main gas:    gas 6.6+-0.7, stars 0.23+-0.02, kappa 0.05+-0.06
  Sub BCG:     gas 2.7+-0.3, stars 0.58+-0.09, kappa 0.20+-0.05
  Sub gas:     gas 5.8+-0.6, stars 0.12+-0.01, kappa 0.02+-0.06
  BCG-plasma separation: main 47.45" = 209 kpc, sub 43.97" = 194 kpc
  (4.413 kpc/arcsec). Lensing-peak offsets from BCG (arcsec):
  main r_kappa = (2.50, -11.50), sub r_kappa = (7.10, 6.50).
  Plasma offsets from BCG (arcsec):
  main r_p = (-42.84, 20.40), sub r_p = (43.68, 5.10).
  Subcluster baryonic difference M_b,plasma - M_b,BCG = (2.64+-0.68)e12
  M_sun (3.9 sigma). Lensing peaks displaced from plasma at ~8 sigma,
  consistent with galaxy centroids.

METHOD:
  u-coordinate along the BCG->plasma axis (u=0 at BCG, u=1 at plasma).
  u_kappa = (r_kappa . r_p)/|r_p|^2  (observed lensing peak).
  u_bar   = M_b,plasma/(M_b,plasma + M_b,BCG)  (baryonic centroid,
  two-aperture model: the baryonic mass near each end).
  CPQR predicts the lensing peak at u_bar. Discrepancy = |u_bar-u_kappa|
  * separation (kpc).
"""
import math

KPC_PER_ARCSEC = 4.413

# Clowe Table 2: (gas, stars) in 1e12 M_sun, 100-kpc apertures
data = {
    "main": {"bcg": (5.5, 0.54), "gas": (6.6, 0.23),
             "r_kappa": (2.50, -11.50), "r_p": (-42.84, 20.40), "sep_kpc": 209},
    "sub":  {"bcg": (2.7, 0.58), "gas": (5.8, 0.12),
             "r_kappa": (7.10, 6.50), "r_p": (43.68, 5.10), "sep_kpc": 194},
}

print("=" * 70)
print("BULLET CLUSTER — CPQR SPATIAL TEST (Clowe et al. 2006)")
print("=" * 70)
results = {}
for name, d in data.items():
    Mb_bcg = sum(d["bcg"])
    Mb_gas = sum(d["gas"])
    rk = d["r_kappa"]; rp = d["r_p"]
    # u-coordinate of the observed lensing peak
    u_kappa = (rk[0]*rp[0] + rk[1]*rp[1]) / (rp[0]**2 + rp[1]**2)
    # baryonic centroid (two-aperture model)
    u_bar = Mb_gas / (Mb_gas + Mb_bcg)
    # 2D distances from the BCG
    dist_kappa = math.hypot(*rk) * KPC_PER_ARCSEC
    dist_p = math.hypot(*rp) * KPC_PER_ARCSEC
    # discrepancy along the axis, and the full 2D distance between the
    # baryonic centroid and the observed lensing peak
    du = u_bar - u_kappa
    disc_axis = abs(du) * d["sep_kpc"]
    # baryonic centroid position (arcsec, along the axis)
    bar_pos = (u_bar * rp[0], u_bar * rp[1])
    disc_2d = math.hypot(bar_pos[0]-rk[0], bar_pos[1]-rk[1]) * KPC_PER_ARCSEC
    results[name] = dict(u_kappa=u_kappa, u_bar=u_bar, disc_axis=disc_axis,
                         disc_2d=disc_2d, Mb_bcg=Mb_bcg, Mb_gas=Mb_gas)
    print(f"\n--- {name.upper()} subcluster ---")
    print(f"  M_b at BCG aperture   = {Mb_bcg:.2f}e12 M_sun")
    print(f"  M_b at plasma aperture = {Mb_gas:.2f}e12 M_sun")
    print(f"  Gas fraction of baryons at plasma: {d['gas'][0]/Mb_gas*100:.0f}%")
    print(f"  BCG-plasma separation = {d['sep_kpc']} kpc")
    print(f"  Observed lensing peak: u = {u_kappa:+.3f} ({dist_kappa:.0f} kpc from BCG)")
    print(f"  Baryonic centroid:     u = {u_bar:.3f} ({u_bar*d['sep_kpc']:.0f} kpc from BCG)")
    print(f"  CPQR predicts lensing peak at u = {u_bar:.3f} (the centroid)")
    print(f"  Discrepancy (axis) = {disc_axis:.0f} kpc ; (2D) = {disc_2d:.0f} kpc")

print()
print("=" * 70)
print("VERDICT vs the 50 kpc bar")
print("=" * 70)
for name, r in results.items():
    print(f"  {name}: predicted peak {r['disc_2d']:.0f} kpc from observed peak "
          f"(bar: 50 kpc) -> {'PASS' if r['disc_2d'] <= 50 else 'FAIL'}")
passed = all(r['disc_2d'] <= 50 for r in results.values())
print(f"\n  OVERALL: {'PASS' if passed else 'FAIL'}")

print()
print("=" * 70)
print("SECONDARY — AMPLITUDE (rough, not the decisive test)")
print("=" * 70)
# BTFR V_flat for a subcluster's total baryonic mass; vortex effective
# mass inside R=250 kpc, M_eff ~ V_vortex^2 * R / G (saturated vortex).
# Subcluster total baryons ~ gas 8.88e12 (500 kpc) + stars 1.85e12.
# Main total baryons ~ gas 2.05e14 (1.5 Mpc) + stars 4.46e12.
# (Gas/star totals from the MOND Bullet paper, fitted to Clowe apertures.)
a0 = 1.1375e-10; G = 6.67430e-11; MSUN = 1.98847e30; alpha = 1.0441
for name, Mbar in [("sub", 8.88e12 + 1.85e12), ("main", 2.05e14 + 4.46e12)]:
    Vflat = (a0 * G * Mbar * MSUN) ** 0.25 / 1000.0   # km/s
    Vv = alpha * Vflat                                # saturated vortex speed
    R = 250 * 3.085677581e19                          # 250 kpc in m
    Meff = (Vv * 1000.0) ** 2 * R / G / MSUN         # M_sun
    print(f"  {name}: M_bar = {Mbar:.2e} M_sun -> V_flat = {Vflat:.0f} km/s, "
          f"V_vortex(sat) = {Vv:.0f} km/s")
    print(f"         M_eff(vortex, <250 kpc) ~ {Meff:.2e} M_sun")
print("  Observed lensing mass <250 kpc of subcluster BCG: (2.3+-0.2)e14 M_sun")
print("  (Bradac et al., strong+weak lensing, HST). BUT the lensing")
print("  normalization is disputed: JWST gives 0.38x the HST value for the")
print("  subcluster (Academia MOND paper), i.e. ~0.9e14 M_sun. So the vortex")
print("  (2.55e13, an UPPER bound — it assumes the vortex is fully saturated")
print("  at 250 kpc) is a factor ~3-9 short of the lensing mass. The shortfall")
print("  is worse than MOND's factor-2 residual (Angus et al. 2007), and the")
print("  BTFR itself underpredicts the subcluster dispersion (V_flat 634 km/s")
print("  vs observed ~849 km/s). The SPATIAL miss above is the decisive")
print("  failure, not this — but the amplitude does not rescue it either.")

print()
print("=" * 70)
print("WHY THERE IS NO MOND-STYLE RESCUE FOR CPQR")
print("=" * 70)
print("  MOND (Angus et al. 2006) gets a partial rescue because its boost")
print("  depends on the LOCAL acceleration: the galaxies sit in low-g regions,")
print("  so the MOND enhancement is stronger there, and the effective mass can")
print("  peak at the galaxies even though the baryons peak at the gas.")
print("  CPQR's vortex has NO local-acceleration dependence: V_vortex depends")
print("  on the TOTAL baryonic mass (V_flat) and the distance from the vortex")
print("  center. It is a smooth structure centered on the baryonic centroid.")
print("  Nothing in the model boosts the galaxies' region over the gas'.")
print("  A 'vortex memory/inertia' rescue (the vortex staying with the")
print("  galaxies for 150 Myr after the collision) is unformulated: the CPQR")
print("  vortex is static, tied to the current baryons, with no time evolution")
print("  and no inertia in the model. It would be a new hypothesis, not a")
print("  consequence. The turn-on problem (CV R2 = 0.10) is already the same")
print("  kind of missing dynamics.")
print()
print("VERDICT: FAIL — CPQR (static vortex tied to baryons) predicts the")
print("lensing peaks at the baryonic centroids, ~90-140 kpc from where they")
print("are observed (at the galaxies). The Bullet Cluster is a spatial")
print("falsification of the vortex as currently formulated, independent of")
print("any fitting. It joins the falsification log as #11.")
