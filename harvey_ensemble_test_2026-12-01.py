#!/usr/bin/env python3
"""
HARVEY et al. 2015 ENSEMBLE TEST — vortex memory vs static vortex.
30 systems, 72 substructures (Science 347, 1462; arXiv:1503.07675).
Table S1 (the 72 rows) lives in the Science supplement, NOT in the
arXiv LaTeX source (confirmed: scifile.tex has no tables), so the
ensemble statistics below use the paper's published numbers, not a
re-parse. This is a POSITIONAL test (no masses in Harvey's table).

DEFINITIONS (Harvey Fig. 1): direction of motion = gas -> galaxies.
  delta_SG = galaxies-to-gas distance (positive).
  delta_SI = galaxies-to-lensing-mass distance, projected onto the
             gas->galaxy axis. Negative = lensing mass behind the
             galaxies, toward the gas.
  beta = delta_SI / delta_SG (dimensionless; removes viewing angle).

PREDICTIONS:
  STATIC vortex: lensing peak at the baryonic centroid. Gas is ~90%
    of the baryons (gas fraction 0.09, stars 0.01 of total mass),
    so u_bar ~ 0.90 and the centroid sits ~0.90*delta_SG from the
    galaxies toward the gas. beta_static ~ -0.90.
  MEMORY vortex: lensing peak at/near the galaxies (the vortex lags
    the gas and stays with the galaxies). beta_memory ~ 0, possibly
    slightly positive (overshoot beyond the galaxies, away from gas).

MEASURED (Harvey et al. 2015, published):
  <beta> = -0.04 +- 0.07 (68% CL).  <delta_SI> = -5.8 +- 8.2 kpc.
  Control: <beta_perp> = -0.06 +- 0.07 (consistent with zero).
"""
import math

beta_meas, beta_err = -0.04, 0.07
beta_static = -0.90   # u_bar ~ 0.90 (gas ~90% of baryons)
beta_memory = 0.0

sig_static = abs(beta_static - beta_meas) / beta_err
sig_memory = abs(beta_memory - beta_meas) / beta_err
print("HARVEY et al. 2015 — 72-substructure ensemble test")
print(f"  measured <beta> = {beta_meas} +- {beta_err}")
print(f"  STATIC vortex predicts beta ~ {beta_static}: "
      f"ruled out at {sig_static:.1f} sigma")
print(f"  MEMORY vortex predicts beta ~ {beta_memory}: "
      f"consistent at {sig_memory:.1f} sigma")
print()
print("Per-cluster beta from the memory-model runs (this session):")
# beta = x_obs / (-D) with the sign convention: lensing peak offset
# from galaxies, negative = toward gas. x_obs is in the galaxies'
# frame (plasma at -D), so beta = x_obs / D ... careful:
# x_obs negative means toward gas. delta_SI = x_obs (galaxies at 0,
# positive toward gas is negative x). So beta = x_obs / D.
for name, x_obs, D in [("Bullet sub", -34, 194),
                        ("Bullet main", +32, 209),
                        ("MACS SE", -45, 371),
                        ("MACS NW", +29, 170)]:
    print(f"  {name}: beta = {x_obs}/{D} = {x_obs/D:+.2f}")
print()
print("All four |beta| < 0.20 — consistent with the ensemble mean")
print("-0.04 +- 0.07. The static model (beta ~ -0.90) is excluded")
print("by the ensemble at ~12 sigma; the memory model is not.")
print()
print("Caveat: Wittman et al. 2018 re-analysed Harvey's sample and")
print("relaxed the SIDM cross-section limit to ~2 cm^2/g. That bears")
print("on the dark-matter self-interaction interpretation, not on the")
print("positional measurement (beta) used here.")
