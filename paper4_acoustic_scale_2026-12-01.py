#!/usr/bin/env python3
"""
PAPER 4 — TEST 0: acoustic scale under the minimal "aether as matter" assumption.
CPQR Paper 4 scope test. Computes the sound horizon r_s at recombination and the
angular diameter distance D_A to recombination, then the acoustic scale
theta_* = r_s / D_A and the first-peak multipole l1 ~ pi / theta_*.
Minimal assumption: the aether is a pressureless fluid (w_a = 0, rho_a ~ a^-3),
replacing CDM one-for-one, with the SAME total matter density as Planck
(Omega_m = 0.315) and the SAME dark-energy component (Omega_Lambda = 0.685).
Under this assumption H(z) is IDENTICAL to Lambda-CDM, so this is a CONSISTENCY
check (verifies the background is well-posed and the integrator is right), NOT a win.
Pre-registered bar (PAPER4_SCOPE.md F1): theta_* within 1% of Planck 2018
(theta_* = 1.0411e-2 rad, r_s = 147.09 Mpc, first peak l ~ 220).
Prints only, never writes a file (Pydroid style).
Planck 2018 values: H0 = 67.4 km/s/Mpc, Omega_b h^2 = 0.02237, Omega_m = 0.315,
Omega_Lambda = 0.685, T_CMB = 2.7255 K, z_* = 1089.9, N_eff = 3.046.
"""
import math

# --- constants ---
C_KMS = 299792.458          # km/s
H0 = 67.4                   # km/s/Mpc
h = H0 / 100.0
OM_B_H2 = 0.02237
OM_M = 0.315
OM_L = 0.685
T_CMB = 2.7255              # K
Z_STAR = 1089.9             # recombination
N_EFF = 3.046

# derived densities
Om_b = OM_B_H2 / h**2
Om_gam = 2.469e-5 / h**2    # photon density (T_CMB = 2.7255 K)
Om_nu = N_EFF * (7.0/8.0) * (4.0/11.0)**(4.0/3.0) * Om_gam  # massless-neutrino approx
Om_r = Om_gam + Om_nu       # total radiation
Om_a = OM_M - Om_b          # aether replaces CDM one-for-one
Om_k = 1.0 - OM_M - OM_L - Om_r

print("=== PAPER 4 TEST 0: acoustic scale, 'aether as matter' ===")
print(f"H0 = {H0} km/s/Mpc, Omega_b = {Om_b:.5f}, Omega_aether(CDM) = {Om_a:.5f}")
print(f"Omega_m = {OM_M}, Omega_L = {OM_L}, Omega_r = {Om_r:.6f}, Omega_k = {Om_k:.6f}")
print(f"z_* = {Z_STAR}")

def E_of_z(z):
    """H(z)/H0 for flat LCDM with aether-as-matter."""
    a = 1.0 / (1.0 + z)
    return math.sqrt(Om_r * (1+z)**4 + OM_M * (1+z)**3 + Om_k * (1+z)**2 + OM_L)

def R_of_z(z):
    """Baryon-to-photon momentum ratio R = 3 rho_b / (4 rho_gamma)."""
    return (3.0 * Om_b / (4.0 * Om_gam)) / (1.0 + z)

def cs_of_z(z):
    """Sound speed of the photon-baryon fluid (units of c)."""
    return 1.0 / math.sqrt(3.0 * (1.0 + R_of_z(z)))

# --- sound horizon r_s = integral_{z_*}^inf c_s(z)/H(z) dz ---
# integrate in log(1+z) from z_* to z=1e7 (radiation-dominated tail negligible beyond)
def sound_horizon(z_end):
    n = 20000
    lo, hi = math.log1p(z_end), math.log1p(1.0e7)
    s = 0.0
    dz_log = (hi - lo) / n
    for i in range(n + 1):
        lz = lo + i * dz_log
        z = math.expm1(lz)
        # integrand: c_s / H(z) * (1+z)  [dz = (1+z) dln(1+z)]
        f = cs_of_z(z) / (H0 * E_of_z(z)) * (1.0 + z)
        w = 0.5 if i in (0, n) else 1.0
        s += w * f
    # r_s in Mpc: c (km/s) * integral (1/H in Mpc/km/s) -> Mpc
    return C_KMS * s * dz_log

# --- comoving distance to recombination D_C = integral_0^{z_*} c/H(z) dz ---
def comoving_distance():
    n = 20000
    lo, hi = 0.0, math.log1p(Z_STAR)
    s = 0.0
    dz_log = (hi - lo) / n
    for i in range(n + 1):
        lz = lo + i * dz_log
        z = math.expm1(lz)
        f = 1.0 / (H0 * E_of_z(z)) * (1.0 + z)
        w = 0.5 if i in (0, n) else 1.0
        s += w * f
    return C_KMS * s * dz_log

Z_DRAG = 1059.9   # drag epoch (Planck 2018); r_d is the sound horizon THERE
r_s = sound_horizon(Z_STAR)      # sound horizon at recombination (for theta_*)
r_d = sound_horizon(Z_DRAG)      # sound horizon at the drag epoch (Planck's 147.09)
D_C = comoving_distance()
D_A = D_C / (1.0 + Z_STAR)
# FIX: theta_* = r_s(comoving) / D_M(comoving). Flat universe: D_M = D_C.
# (Using the physical D_A with the comoving r_s is off by (1+z_*) — that was the bug.)
theta_star = r_s / D_C
l1 = math.pi / theta_star

print(f"\nr_s (sound horizon, z_*) = {r_s:.2f} Mpc")
print(f"r_d (sound horizon, drag) = {r_d:.2f} Mpc   [Planck 2018: 147.09 Mpc]")
print(f"D_C (comoving dist)      = {D_C:.1f} Mpc")
print(f"D_A (angular diam dist)  = {D_A:.2f} Mpc")
print(f"theta_* = r_s / D_C      = {theta_star:.6f} rad  [Planck 2018: 0.010411 rad]")
print(f"peak spacing pi/theta_* = {l1:.1f}  [first peak at l ~ 220 after the standard")
print(f"~0.27 phase shift from radiation driving + baryon loading]")

# --- verdict ---
planck_rd = 147.09
planck_theta = 0.010411
err_rd = abs(r_d - planck_rd) / planck_rd * 100
err_th = abs(theta_star - planck_theta) / planck_theta * 100
print(f"\nr_d error vs Planck: {err_rd:.3f}%")
print(f"theta_* error vs Planck: {err_th:.3f}%")
print(f"\nF1 BAR (theta_* within 1% of Planck): {'PASS' if err_th < 1.0 else 'FAIL'}")
print("NOTE: this is a CONSISTENCY check, not a win. Under 'aether as matter' H(z) is")
print("identical to Lambda-CDM, so the peak positions match by construction. The real")
print("content of Paper 4 is the perturbations (peak heights) and any deviation of")
print("the aether's w(a) from 0 — see PAPER4_SCOPE.md.")
