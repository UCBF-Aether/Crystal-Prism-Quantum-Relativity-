"""
Derive the aether particle mass m from the BEC critical temperature at recombination.

The question: if the aether is a Bose-Einstein condensate, what particle mass m
makes its critical temperature T_c equal to the photon temperature at recombination
(z = 1100)? And is that a DERIVATION of m, or a bound?

T_c = (2*pi*hbar^2 / (m*k_B)) * (n / zeta(3/2))^(2/3),  n = rho_a / m.

Setting T_c = T_gamma(z=1100) and solving for m:
    m = [ (2*pi*hbar^2) / (k_B*T_gamma) ]^(3/5) * [ rho_a / zeta(3/2) ]^(2/5)

This script also tests the sensitivity to the key assumption (thermal equilibrium
with photons, T_aether = T_gamma), compares m to known particle masses, and checks
whether m connects to the CPQR constants alpha and the G-factor.

All at once, no menu, prints only, never writes to a file.
"""

import math

# --- Constants (SI) ---
HBAR = 1.054571817e-34      # J s
K_B  = 1.380649e-23         # J/K
H_PLANCK = 6.62607015e-34   # J s
ZETA_32 = 2.6123753483      # zeta(3/2)
EV_TO_KG = 1.78266192e-36   # kg per eV/c^2
T_CMB0 = 2.7255             # K
Z_REC = 1100.0

# --- CPQR / cosmology inputs (from Papers 1, 4, 5) ---
OMEGA_A = 0.266
RHO_CRIT0 = 8.5e-27         # kg/m^3 (approx, H0=67.4)
RHO_A0 = OMEGA_A * RHO_CRIT0
RHO_A_REC = RHO_A0 * (1.0 + Z_REC)**3
T_GAMMA_REC = T_CMB0 * (1.0 + Z_REC)
A0_MEASURED = 1.1375e-10    # m/s^2 (Paper 1 grind)
ALPHA_CPQR = 1.0441
G_FACTOR = 0.966535

print("=" * 70)
print("AETHER PARTICLE MASS FROM THE BEC CRITICAL TEMPERATURE AT z=1100")
print("=" * 70)
print(f"rho_a(rec) = {RHO_A_REC:.3e} kg/m^3")
print(f"T_gamma(rec) = {T_GAMMA_REC:.1f} K")
print()

# --- 1. Solve for m: T_c = T_gamma at z=1100 ---
m_kg = ((2.0 * math.pi * HBAR**2) / (K_B * T_GAMMA_REC))**(3.0/5.0) \
     * (RHO_A_REC / ZETA_32)**(2.0/5.0)
m_ev = m_kg / EV_TO_KG
print("1. m FROM T_c = T_gamma AT z=1100 (thermal equilibrium assumed)")
print(f"   m = {m_kg:.3e} kg = {m_ev:.3f} eV/c^2")
print()

# --- 2. Sensitivity: what if T_aether != T_gamma? ---
# T_c scales as m^(-5/3), so m scales as T_aether^(-3/5).
print("2. SENSITIVITY TO THE THERMAL-EQUILIBRIUM ASSUMPTION")
print("   (m scales as T_aether^(-3/5); T_aether is UNKNOWN in CPQR)")
for ratio in [1.0, 0.5, 0.1, 0.01, 0.001]:
    m_r = m_ev * ratio**(-3.0/5.0)
    print(f"   T_aether/T_gamma = {ratio:<6} -> m = {m_r:>10.3f} eV/c^2")
print()

# --- 3. T_c as a function of m (crossover, not a pin) ---
print("3. T_c AT RECOMBINATION vs m (is it a crossover or a pin?)")
print("   T_c > T_gamma means superfluid; T_c < T_gamma means normal.")
for m_test in [1e-22, 1e-10, 1e-5, 1e-3, 0.01, 0.1, 0.9, 1.0, 10.0, 1e3]:
    n = RHO_A_REC / (m_test * EV_TO_KG)
    Tc = (2.0 * math.pi * HBAR**2 / (m_test * EV_TO_KG * K_B)) \
       * (n / ZETA_32)**(2.0/3.0)
    state = "SUPERFLUID" if Tc > T_GAMMA_REC else "normal"
    print(f"   m = {m_test:>10.1e} eV -> T_c = {Tc:>10.3e} K  ({state})")
print()

# --- 4. Comparison to known particle masses ---
print("4. COMPARISON TO KNOWN PARTICLE MASSES")
print(f"   Derived m (T_c = T_gamma)     : {m_ev:.3f} eV/c^2")
print("   Neutrino masses (individual)  : ~0.01 - 0.05 eV/c^2")
print("   Sum of neutrino masses (Planck): < 0.12 eV/c^2")
print("   QCD axion window              : 1e-6 - 1e-3 eV/c^2")
print("   Fuzzy dark matter (ultralight): ~1e-22 eV/c^2")
print("   Electron mass                 : 511,000 eV/c^2")
print(f"   Ratio m / (sum nu masses)     : {m_ev/0.12:.1f}x the Planck upper bound")
print(f"   Ratio m / (QCD axion, 1e-3)   : {m_ev/1e-3:.1f}x")
print(f"   Ratio m / (fuzzy DM, 1e-22)   : {m_ev/1e-22:.1e}x")
print(f"   Ratio m / (electron)          : {m_ev/511000:.2e}")
print()

# --- 5. Koide / Barut: does m connect to the lepton masses? ---
print("5. KOIDE / BARUT CONNECTION?")
print("   Koide relates e, mu, tau (0.511 / 105.7 / 1776 MeV).")
print("   Barut gives mass RATIOS within the lepton family.")
print(f"   m = {m_ev:.3f} eV is ~6 orders of magnitude below the electron.")
print("   No Koide or Barut formula produces a ~1 eV mass from the")
print("   lepton masses. There is no equation in CPQR linking m to")
print("   the lepton spectrum. NO CONNECTION FOUND.")
print()

# --- 6. Quantum circulation kappa = h/m ---
kappa = H_PLANCK / m_kg
print("6. QUANTUM CIRCULATION kappa = h/m")
print(f"   kappa = {kappa:.3e} m^2/s")
print("   (superfluid helium-4: kappa ~ 1e-7 m^2/s)")
print(f"   Ratio to helium-4 kappa: {kappa/1e-7:.1e}x")
print()

# --- 7. Does m connect to alpha or the G-factor? ---
print("7. DOES m CONNECT TO alpha = 1.0441 OR THE G-FACTOR 0.966535?")
print("   CPQR has NO equation linking m to alpha or to 0.966535.")
print("   alpha = 0.66/(1 - 1/e) is a galaxy-fit amplitude (Paper 1).")
print("   0.966535 is a hardcoded literal in the G chain (K44 hunt).")
print("   Deriving m from the BEC equation does not touch either one.")
print("   NO CONNECTION FOUND.")
print()

# --- 8. The verdict ---
print("=" * 70)
print("VERDICT")
print("=" * 70)
print(f"m = {m_ev:.2f} eV/c^2 IF the aether is in thermal equilibrium with")
print("the photons at recombination AND exactly at its critical temperature.")
print()
print("That is a CROSSOVER POINT, not a derivation:")
print("  - Any m < ~0.8 eV gives T_c > T_gamma (superfluid).")
print("  - Any m > ~0.8 eV gives T_c < T_gamma (normal).")
print("  - m = 0.9 eV is where T_c = T_gamma. It does not pin m down.")
print("  - The thermal-equilibrium assumption (T_aether = T_gamma) is")
print("    UNJUSTIFIED: dark matter is decoupled from photons, so")
print("    T_aether << T_gamma is the standard assumption, which would")
print("    push m up by orders of magnitude (see section 2).")
print("  - m does NOT land near any known particle mass (neutrino,")
print("    axion, fuzzy DM, electron). It is ~7x above the Planck")
print("    neutrino-sum bound and ~900x above the QCD axion window.")
print("  - m does NOT connect to alpha or the G-factor. No equation.")
print()
print("RESULT: m is BOUNDED (m < ~1 eV for superfluid-at-recombination")
print("under thermal equilibrium), NOT DERIVED. The mass problem stays open.")
print("=" * 70)
