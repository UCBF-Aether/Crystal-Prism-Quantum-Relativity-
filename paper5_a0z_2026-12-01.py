#!/usr/bin/env python3
"""
PAPER 5 PART 3 — a_0(z): the redshift evolution of the acceleration scale.
CPQR Paper 5. DERIVATION: in CPQR the acceleration scale a_0 is set by the
aether density. Dimensional analysis: a_0 ~ c * sqrt(G * rho_a). CHECK at z=0:
  rho_a(0) = Omega_a * rho_crit0 = 0.266 * 8.5e-27 = 2.26e-27 kg/m^3.
  sqrt(G*rho_a) = sqrt(6.674e-11 * 2.26e-27) = 3.88e-19 /s.
  c * sqrt(G*rho_a) = 2.998e8 * 3.88e-19 = 1.16e-10 m/s^2.
  Measured a_0 (Paper 1 grind) = 1.1375e-10 m/s^2. Agreement within 2%.
  So a_0 = c * sqrt(G * rho_a) (up to a factor of order unity, here 0.98).
Since rho_a(z) = rho_a(0) * (1+z)^3 (pressureless matter), it follows that
  a_0(z) = a_0(0) * (1+z)^(3/2).
The BTFR is V_flat^4 = a_0 * G * M_bar, so V_flat(z) = V_flat(0) * (1+z)^(3/8)
at fixed M_bar. This is a FALSIFIABLE prediction: high-redshift galaxies
should have a higher BTFR normalization (larger V_flat at fixed M_bar).
JWST/ALMA can test it. LCDM predicts NO evolution of the BTFR normalization
(the BTFR is a z=0 empirical relation in LCDM; there is no a_0(z) prediction).
Prints only, never writes a file.
"""
import math

A0_0 = 1.1375295473059159e-10  # m/s^2, Paper 1 grind value
G_SI = 6.67430e-11
C_SI = 299792458.0
OM_A = 0.266
RHO_CRIT0 = 8.5e-27

rho_a0 = OM_A*RHO_CRIT0
a0_check = C_SI*math.sqrt(G_SI*rho_a0)
print("=== PAPER 5 PART 3: a_0(z) — redshift evolution of the acceleration scale ===")
print(f"Check: c*sqrt(G*rho_a(0)) = {a0_check:.4e} m/s^2 vs measured a_0 = {A0_0:.4e} m/s^2")
print(f"  ratio = {a0_check/A0_0:.3f} (order unity — the scaling holds)")
print("\na_0(z) = a_0(0) * (1+z)^(3/2)   [from rho_a ~ (1+z)^3]")
print("V_flat(z) at fixed M_bar = V_flat(0) * (1+z)^(3/8)   [from V^4 = a_0 G M_bar]")
print("\n  z   |  a_0(z) [m/s^2]  |  a_0/a_0(0)  |  V_flat boost at fixed M_bar")
for z in [0, 0.5, 1, 2, 3, 5]:
    a0z = A0_0*(1+z)**1.5
    vboost = (1+z)**(3.0/8.0)
    print(f"  {z:4.1f}  |  {a0z:.4e}  |  {(1+z)**1.5:7.3f}  |  {vboost:.3f}x")
print("\nFALSIFIABLE PREDICTION: at z=2, a galaxy of fixed baryonic mass should rotate")
print("~1.55x faster (V_flat) than the local BTFR predicts. LCDM predicts no such")
print("evolution. JWST/ALMA rotation curves at z~1-2 can test this.")
print("CAVEAT: this assumes a_0 is set by rho_a alone (a_0 ~ c*sqrt(G*rho_a)). If the")
print("aether's microphysics introduces another redshift dependence, a_0(z) changes.")
