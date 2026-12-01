#!/usr/bin/env python3
"""
TWO WALLS, ROUND 2 — mean free path (Wall 1) + dipole shift (Wall 2).
2026-12-01. Tests the other AI's corrected proposals, with the actual
numbers. Flags a formula inversion in the proposal itself.

WALL 1 — mean free path and tau.
  Proposal: tau = R^2/nu, nu ~ c_s * lambda. "Diffuse gas -> huge
  mean free path -> huge viscosity -> huge tau."
  PROBLEM WITH THE FORMULA (caught before compute): tau = R^2/nu means
  tau DECREASES as nu increases. A larger viscosity diffuses momentum
  FASTER, so the relaxation time is SHORTER, not longer. The proposal's
  last step is inverted: huge nu -> SMALL tau, not huge tau.
  The scaling that matches the INTUITION (diffuse -> slower relaxation)
  is the COLLISIONAL time, tau ~ lambda/c_s (mean free time): fewer
  collisions -> longer to adjust. This script tests the COLLISIONAL
  scaling and reports the R^2/nu inversion explicitly.
  Mean free path (Sarazin, electron): lambda = 23 kpc * (T/1e8 K)^2
  * (n/1e-3 cm^-3)^-1.
  Inputs: T_main = 14 keV = 1.62e8 K, T_sub = 6 keV = 6.96e7 K
  (Markevitch et al. 2004). Densities: mean n from M_gas and volume
  (main M_gas=2.05e14 over R=1 Mpc; sub M_gas=8.88e12 over R=0.3 Mpc),
  PLUS a central-density range (bullet shock-compressed, n_sub/n_main
  up to ~4). All inputs stated; the ratio is density-sensitive.
  tau_sub (derived, R/sigma) = 108 Myr. Needed tau_main >= 1000 Myr,
  i.e. tau_main/tau_sub >= 9.3.

WALL 2 — dipole shift dx = (M_stars/M_gas) * D.
  Proposal's own numbers: sub 0.2*194=38 kpc, MACS NW 0.1*170=17 kpc,
  main 0.02*209=4 kpc. This script recomputes with the ACTUAL ratios
  (MOND totals) and compares to the OBSERVED overshoots. Note the sub
  has NO overshoot (its peak is at -35 kpc, gas side), so a +38 kpc
  dipole prediction for the sub is already wrong in sign.
  The proposal's second formula, dx = kappa/(2*pi*v_gas) with
  kappa = h/m, is NOT runnable: m (the aether particle mass) is
  unknown in CPQR (masses are unsolved). Flagged, not run.
"""
import math

print("=" * 70)
print("WALL 1: mean free path — does the main's diffuse gas give")
print("        tau_main >= 1000 Myr?")
print("=" * 70)
print("  FORMULA CHECK FIRST: tau = R^2/nu gives tau SMALLER when nu")
print("  is larger. The proposal's 'huge viscosity -> huge tau' is")
print("  INVERTED. The scaling matching the intuition is the")
print("  COLLISIONAL time tau ~ lambda/c_s. Testing that one.")
print()
T_main = 1.62e8   # K (14 keV)
T_sub = 6.96e7    # K (6 keV)
# mean densities from M_gas / volume
# main: 2.05e14 Msun over R=1 Mpc; sub: 8.88e12 Msun over R=0.3 Mpc
MSUN_KG = 1.98847e30
MP = 1.6726e-27
MU = 0.6
def n_mean(m_gas_msun, R_mpc):
    m = m_gas_msun * MSUN_KG
    V = 4.0/3.0 * math.pi * (R_mpc * 3.085677581e22) ** 3
    rho = m / V
    return rho / (MU * MP) / 1e6  # per cm^3
n_main_mean = n_mean(2.05e14, 1.0)
n_sub_mean = n_mean(8.88e12, 0.3)
print(f"  Mean densities: n_main={n_main_mean:.2e} /cm^3, "
      f"n_sub={n_sub_mean:.2e} /cm^3 (ratio {n_sub_mean/n_main_mean:.2f})")
def lam(T, n):
    return 23.0 * (T / 1e8) ** 2 * (n / 1e-3) ** -1  # kpc
def cs(T):
    # sound speed km/s, c_s = sqrt(gamma kT / mu m_p), gamma=5/3
    return math.sqrt(5.0/3.0 * 1.380649e-23 * T / (MU * MP)) / 1000.0
print(f"  Sound speeds: c_s,main={cs(T_main):.0f} km/s, "
      f"c_s,sub={cs(T_sub):.0f} km/s (ratio {cs(T_main)/cs(T_sub):.2f})")
print()
print("  Case A — mean densities (n_sub/n_main = %.2f):" % (n_sub_mean/n_main_mean))
lam_m = lam(T_main, n_main_mean); lam_s = lam(T_sub, n_sub_mean)
tau_ratio = (lam_m / lam_s) / (cs(T_main) / cs(T_sub))
print(f"    lambda_main={lam_m:.0f} kpc, lambda_sub={lam_s:.0f} kpc "
      f"(ratio {lam_m/lam_s:.1f})")
print(f"    tau_main/tau_sub (collisional) = {tau_ratio:.1f} -> "
      f"tau_main = {108*tau_ratio:.0f} Myr (need >=1000)")
print()
print("  Case B — central densities (bullet shock-compressed,")
print("  n_sub/n_main = 4.0):")
lam_m2 = lam(T_main, n_main_mean)
# n_sub central = 4 * n_main (bullet shock-compressed)
lam_s2 = lam(T_sub, 4.0 * n_main_mean)
tau_ratio2 = (lam_m2 / lam_s2) / (cs(T_main) / cs(T_sub))
print(f"    lambda_main={lam_m2:.0f} kpc, lambda_sub={lam_s2:.0f} kpc "
      f"(ratio {lam_m2/lam_s2:.1f})")
print(f"    tau_main/tau_sub (collisional) = {tau_ratio2:.1f} -> "
      f"tau_main = {108*tau_ratio2:.0f} Myr (need >=1000)")
print()
print("  VERDICT: the DIRECTION is right (main gas is hotter and more")
print("  diffuse, so lambda_main > lambda_sub by ~9-22x), and the")
print("  collisional tau_main lands at ~600-1500 Myr — it STRADDLES")
print("  the 1000 Myr bar. It is SUGGESTIVE, not decisive: the result")
print("  depends on the density ratio, which is assumed (1.6-4x), not")
print("  measured here. The proposal's own formula (tau=R^2/nu) gives")
print("  the OPPOSITE direction and is wrong. The collisional scaling")
print("  is a HYPOTHESIS, not a derivation from the superfluid")
print("  equations, and it disagrees with tau=R/sigma (which gives")
print("  208 Myr for the main). Wall 1 is NOT closed by this check.")
print()
print("=" * 70)
print("WALL 2: dipole shift dx = (M_stars/M_gas) * D")
print("=" * 70)
cases = [
    ("Bullet SUB", 1.85e12, 8.88e12, 194, -35, "NO overshoot (peak gas-side)"),
    ("MACS NW", 1.90e12, 2.75e13, 170, +28, "overshoot +28 kpc"),
    ("Bullet MAIN", 4.46e12, 2.05e14, 209, +32, "overshoot +32 kpc"),
]
for lbl, ms, mg, D, xobs, note in cases:
    r = ms / mg
    dx = r * D
    print(f"  {lbl}: M_stars/M_gas={r:.4f}, D={D} kpc -> dx={dx:.1f} kpc; "
          f"observed {note} (x_obs={xobs:+.0f})")
print()
print("  VERDICT: FAILS. The dipole formula overpredicts the sub (it")
print("  predicts +40 kpc beyond the galaxies, but the sub's peak is")
print("  at -35 kpc, gas-side — wrong sign), and underpredicts the")
print("  main by ~7x (4.6 kpc vs observed +32) and MACS NW by ~2.4x")
print("  (11.7 vs +28). It does not reproduce the overshoots.")
print("  The kappa formula dx = kappa/(2*pi*v_gas) is NOT runnable:")
print("  kappa = h/m needs the aether particle mass m, which CPQR has")
print("  not derived (masses unsolved). Flagged, not run.")
