#!/usr/bin/env python3
"""
PAPER 5 (scoping) — SUPERFLUID TRANSITION CHECK: can z_crit be derived?
CPQR Paper 5 scoping. The question: is the aether in its superfluid phase at
recombination (z ~ 1100)? If yes, the CAMB C_l result (Paper 4 Test 4) is
physically justified (the aether is a superfluid with low sound speed at
recombination). If no, the aether was a normal fluid at recombination and the
C_l match needs re-examination.
PHYSICS: for a Bose-Einstein condensate, the critical temperature is
  T_c = (2 pi hbar^2 / (m k_B)) * (n / zeta(3/2))^(2/3)
where n = number density, m = particle mass, zeta(3/2) = 2.612.
The aether's mass density at recombination: rho_a(rec) = rho_a(0)*(1+z)^3.
  rho_a(0) = Omega_a * rho_crit0. Omega_a = 0.266.
  n = rho_a / m.
So T_c = (2 pi hbar^2 / (m k_B)) * (rho_a/(m*zeta(3/2)))^(2/3)
      = (2 pi hbar^2 / k_B) * rho_a^(2/3) / (zeta(3/2)^(2/3) * m^(5/3)).
T_c depends on m^(-5/3). WITHOUT m, T_c CANNOT be computed.
WHAT THIS SCRIPT DOES (parametric, honest):
- Computes rho_a at recombination.
- Computes T_c as a function of assumed particle mass m (over a wide range).
- Finds the m that would make T_c = T_photon(rec) = 3000 K (IF the aether were
  in thermal equilibrium with the photons — a strong assumption, likely false
  since dark matter is decoupled).
- States plainly: m is NOT derived in CPQR, and the aether's own temperature
  T_aether(rec) is NOT specified (it is decoupled from the photons). So z_crit
  CANNOT be derived from first principles. This is an OPEN problem, not a
  derivable result. The script quantifies what m would be needed under stated
  assumptions, so the gap is explicit.
Prints only, never writes a file.
"""
import math

HBAR = 1.054571817e-34  # J s
K_B = 1.380649e-23      # J/K
ZETA_32 = 2.612
OM_A = 0.266
RHO_CRIT0 = 8.5e-27     # kg/m^3 (approx, H0=67.4)
Z_REC = 1089.9
T_PHOTON_REC = 2.7255*(1+Z_REC)  # K

rho_a0 = OM_A*RHO_CRIT0
rho_a_rec = rho_a0*(1+Z_REC)**3

def T_c_of_m(m_kg):
    # T_c = (2 pi hbar^2 / k_B) * rho_a^(2/3) / (zeta^(2/3) * m^(5/3))
    pref = 2*math.pi*HBAR**2/K_B
    return pref * (rho_a_rec**(2.0/3.0)) / (ZETA_32**(2.0/3.0) * m_kg**(5.0/3.0))

print("=== SUPERFLUID TRANSITION CHECK (Paper 5 scoping) ===")
print(f"rho_a(0) = {rho_a0:.3e} kg/m^3, rho_a(rec, z={Z_REC:.0f}) = {rho_a_rec:.3e} kg/m^3")
print(f"T_photon(rec) = {T_PHOTON_REC:.0f} K")
print("\nT_c as a function of assumed aether particle mass m:")
print("  m (eV/c^2)   |   T_c (K)   |  T_c vs T_photon(rec)")
for m_eV in [1e-22, 1e-10, 1e-5, 1e-3, 1.0, 1e3, 1e6]:
    m_kg = m_eV*1.78266192e-36
    Tc = T_c_of_m(m_kg)
    print(f"  {m_eV:10.1e}  |  {Tc:10.3e}  |  {'SUPERFLUID (T_c > T_photon)' if Tc > T_PHOTON_REC else 'normal (T_c < T_photon)'}")
# solve for m where T_c = T_photon(rec)
# T_c = C * m^(-5/3) => m = (C / T_c)^(3/5)
pref = 2*math.pi*HBAR**2/K_B
C = pref * (rho_a_rec**(2.0/3.0)) / (ZETA_32**(2.0/3.0))
m_star_kg = (C/T_PHOTON_REC)**(3.0/5.0)
m_star_eV = m_star_kg/1.78266192e-36
print(f"\nMass at which T_c = T_photon(rec) (IF aether in thermal equilibrium with photons):")
print(f"  m* = {m_star_eV:.3e} eV/c^2  ({m_star_kg:.3e} kg)")
print("\nHONEST ASSESSMENT:")
print("- The aether particle mass m is NOT derived in CPQR (the masses problem).")
print("- The aether's own temperature T_aether(rec) is NOT specified; dark matter is")
print("  decoupled from the photons, so T_aether != T_photon in general.")
print("- Therefore z_crit CANNOT be derived from first principles. It is OPEN.")
print("- The parametric result above shows what m would be needed IF the aether")
print("  were in thermal equilibrium with the photons. That assumption is likely")
print("  false, so this is a consistency scale, not a derivation.")
print("- If the aether is cold (T_aether << T_photon), it is superfluid at recombination")
print("  for a wide range of m. The transition check needs m AND the thermal history.")
