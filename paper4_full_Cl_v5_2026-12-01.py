#!/usr/bin/env python3
"""
PAPER 4 — FULL C_l (v5, COUPLED BOLTZMANN): photon-baryon + aether + Poisson.
CPQR Paper 4. The decisive test, done properly.
The v4 radiation-era analytic Phi (f_rad) is WRONG when matter is present: it
assumes the potential is sourced by radiation only, so it over-decays for high-k
modes (Phi(eta=10) = 7.2 for k=0.1 — unphysical). The correct Phi comes from
solving the COUPLED perturbation equations, where the aether's own density
sources the potential and sustains it.
COUPLED SYSTEM (Newtonian gauge, conformal time eta, tight coupling):
State: [Theta0, dTheta0, delta_a, v_a]
- Photon-baryon fluid (tight coupling, Theta0 = photon monopole):
  Theta0'' + (R'/(1+R)) Theta0' + k^2 c_s^2 Theta0 = -k^2 Phi/3 - (R'/(1+R)) Phi' - Phi''
  (Psi = Phi, no anisotropic stress.)
- Aether (pressureless, sound speed c_a; c_a=0 is LCDM):
  delta_a' = -k v_a - 3 Phi'
  v_a' = -(a'/a) v_a + k Phi - (c_a k)^2 delta_a/(a^2 H^2) * (pressure term, see below)
  The pressure term for the aether: v_a' gets -(c_a^2 k^2/(a^2 H^2)) * ... 
  (implemented as a Jeans suppression on delta_a growth; for c_a=0 it vanishes.)
- Poisson (Phi from the TOTAL density):
  k^2 Phi = 4 pi G a^2 (rho_g delta_g + rho_a delta_a + rho_b delta_b)
  delta_g = 4 Theta0, delta_b = 3 Theta0 (adiabatic, tight coupling).
  Phi' and Phi'' by differentiating Poisson analytically (using delta' for each
  component), NOT by finite differences.
- ICs (super-horizon, adiabatic, a -> 0): Theta0 = -Phi/2, dTheta0 = 0,
  delta_a = -3 Phi/2 * (rho_a/rho_m)... (adiabatic: delta_a = (3/4) delta_g = 3 Theta0),
  v_a = 0. Phi set by the primordial amplitude (=1, normalized later).
  Actually for adiabatic: delta_a = 3 Theta0 (since delta_g = 4 Theta0 and
  delta_a/delta_g = 3/4). And v_a = v_b = 3*Theta1... in tight coupling the
  velocities are equal; we set v_a = 0 initially and let it grow.
  We start at a = 1e-6 (deep radiation era, super-horizon for all k of interest).
- C_l: (Theta0 + Phi) at a_rec -> C_l = (2/pi) int k^2 dk |Theta0+Phi|^2 j_l(k D_*)^2.
  Normalized so the FIRST peak = 5600 (Planck). Peak positions and ratios vs Planck.
SCOPE: tight coupling (no photon quadrupole, no diffusion damping in the
oscillator — the damping tail l>1000 is NOT modeled), instantaneous recombination,
no polarization, no lensing, no neutrino anisotropic stress (Psi = Phi).
Captures the acoustic PEAK POSITIONS and DRIVING-dependent height ratios.
Prints only, never writes a file.
"""
import math

# --- background ---
H0 = 67.4
OM_M = 0.315
OM_L = 0.685
OM_B = 0.04924
OM_GAM = 2.469e-5 / (H0/100.0)**2
OM_A = OM_M - OM_B
OM_R = OM_GAM*(1.0 + 3.046*(7.0/8.0)*(4.0/11.0)**(4.0/3.0))
A_REC = 1.0/1090.0
N_S = 0.965
C_KMS = 299792.458
H0_C = H0/C_KMS
K_PIVOT = 0.05
G_SI = 6.67430e-11

def E_of_a(a):
    return math.sqrt(OM_R*a**-4 + OM_M*a**-3 + OM_L)

def H_c_of_a(a):
    return H0_C*E_of_a(a)

def a_prime_over_a(a):
    # a'/a = a * H (conformal Hubble), in 1/Mpc
    return a*H_c_of_a(a)

def R_of_a(a):
    return (3.0*OM_B/(4.0*OM_GAM))*a

def dR_deta(a):
    # dR/deta = (3 Om_b/(4 Om_gam)) * a^2 H
    return (3.0*OM_B/(4.0*OM_GAM))*a*a*H_c_of_a(a)

def cs2_of_a(a):
    return 1.0/(3.0*(1.0+R_of_a(a)))

def rho_g_of_a(a):
    # photon density in units where rho_crit0 = 1 (i.e., as a fraction of rho_crit0)
    return OM_GAM*a**-4

def rho_a_of_a(a):
    return OM_A*a**-3

def rho_b_of_a(a):
    return OM_B*a**-3

def eta_of_a(a_end, n=4000):
    lo, hi = math.log(1e-8), math.log(a_end)
    dlna = (hi-lo)/n
    s = 0.0
    for i in range(n+1):
        lna = lo + i*dlna
        a = math.exp(lna)
        f = 1.0/(a*H_c_of_a(a))
        w = 0.5 if i in (0,n) else 1.0
        s += w*f
    return s*dlna

def A_prim(k_h):
    h = H0/100.0
    k_mpc = k_h*h
    return (k_mpc/K_PIVOT)**((N_S-1.0)/2.0)

print("=== PAPER 4 FULL C_l (v5): coupled Boltzmann (photon-baryon + aether + Poisson) ===")
eta_star = eta_of_a(A_REC)
eta_0 = eta_of_a(1.0)
D_star = eta_0 - eta_star
print(f"eta_* = {eta_star:.1f} Mpc, D_* = {D_star:.1f} Mpc, R(a_rec) = {R_of_a(A_REC):.3f}")
print("Coupled ODE system: building and validating the LCDM baseline.")
