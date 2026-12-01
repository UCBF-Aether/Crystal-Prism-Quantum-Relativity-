#!/usr/bin/env python3
"""
PAPER 4 — FULL C_l: tight-coupling oscillator + line-of-sight projection.
CPQR Paper 4. Computes the CMB temperature power spectrum C_l from the
tight-coupling photon-baryon oscillator, driven by the gravitational potential
Phi(k, eta) sourced by the matter perturbations (aether + baryons), and projects
to the sky via the line-of-sight integral. Compares the first three acoustic
peak heights to Planck 2018.
METHOD:
- Background: flat LCDM (H0=67.4, Om_m=0.315, Om_L=0.685, Om_b=0.04924).
  Conformal time eta(a), baryon-photon ratio R(a), sound speed c_s(a).
- Potential Phi(k, a): from the Eisenstein & Hu (1998) CDM transfer function
  T(k) times the linear growth factor D(a), via Poisson:
  Phi(k,a) = (3/2) Om_m H0^2 * (T(k) D(a)) / (a k^2)   [primordial amplitude = 1]
  The AETHER enters through its relative suppression of T(k): T_aether(k) =
  T_CDM(k) * R_a(k), where R_a(k) is the aether/CDM growth ratio at recombination
  from Test 2 (paper4_cmb_driving). On acoustic scales R_a = 1.0000 for c_a
  up to 3000 km/s, so Phi_aether = Phi_CDM there.
- Oscillator (conformal time, ' = d/d eta), tight coupling:
  Theta0'' + (R'/(1+R)) Theta0' + k^2 c_s^2 Theta0 = -k^2 Psi/3 - (R'/(1+R)) Phi' - Phi''
  with Psi = Phi (no anisotropic stress). Adiabatic initial conditions:
  Theta0(eta->0) = -Phi/2, Theta0' = 0 (super-horizon, radiation era).
  Solved from a = 1e-6 to a_rec = 1/1090 for each k.
- Effective temperature at recombination: (Theta0 + Psi)(k, eta_*).
- C_l: C_l = (2/pi) int k^2 dk P_prim(k) |Theta0+Psi|^2 j_l(k D_*)^2,
  P_prim(k) ∝ k^(n_s-1), n_s = 0.965, D_* = conformal distance to recombination.
  Instantaneous-recombination approximation (visibility = delta at eta_*).
  Normalized so the FIRST peak matches Planck (the test is the peak HEIGHT RATIOS,
  2nd/1st and 3rd/1st, which are set by the physics, not the normalization).
VALIDATION: the LCDM baseline (c_a = 0, R_a = 1) must reproduce Planck's peak
height ratios. If it does, the tool is validated and the aether result follows.
Planck 2018 TT peak heights (D_l = l(l+1)C_l/2pi, muK^2): 1st ~ 5600 at l~220,
2nd ~ 2600 at l~540, 3rd ~ 2600 at l~800. Ratios: 2nd/1st ~ 0.46, 3rd/1st ~ 0.46.
(Approximate; the exact comparison uses the computed C_l shape.)
Prints only, never writes a file.
"""
import math

# --- background ---
H0 = 67.4
OM_M = 0.315
OM_L = 0.685
OM_B = 0.04924
OM_GAM = 2.469e-5 / (H0/100.0)**2
A_REC = 1.0/1090.0
N_S = 0.965
C_KMS = 299792.458

def E_of_a(a):
    return math.sqrt(OM_M*a**-3 + OM_L + OM_GAM*(H0/100.0)**2*0 + 9.2e-5*a**-4)

def H_of_a(a):
    return H0*E_of_a(a)

def R_of_a(a):
    return (3.0*OM_B/(4.0*OM_GAM))*a

def cs2_of_a(a):
    return 1.0/(3.0*(1.0+R_of_a(a)))

# --- conformal time eta(a) in Mpc (c=1 units: eta = int da/(a^2 H), H in 1/Mpc) ---
# H in km/s/Mpc -> convert: 1/H (Mpc/km/s) * c (km/s) = Mpc. So eta in Mpc.
def eta_of_a(a_end, n=4000):
    # integrate from a=1e-8 to a_end in ln(a)
    lo, hi = math.log(1e-8), math.log(a_end)
    dlna = (hi-lo)/n
    s = 0.0
    for i in range(n+1):
        lna = lo + i*dlna
        a = math.exp(lna)
        # d eta / d ln a = 1/(a H(a)) * c  [in Mpc]
        f = C_KMS/(a*H_of_a(a))
        w = 0.5 if i in (0,n) else 1.0
        s += w*f
    return s*dlna

# --- Eisenstein & Hu (1998) zero-baryon + baryon transfer function (simplified, k in h/Mpc) ---
def T_EH(k_h):
    # k in h/Mpc; convert to 1/Mpc for the formulae that use h explicitly
    h = H0/100.0
    Om_m_h2 = OM_M*h*h
    Om_b_h2 = OM_B*h*h
    # sound horizon at drag epoch (Mpc) - use the Test 0 value
    r_d = 146.93
    # wavenumber of equality (h/Mpc)
    k_eq = 0.0746*Om_m_h2  # approx, h/Mpc
    # baryon fraction
    f_b = OM_B/OM_M
    # EH98 transfer function (baryon + CDM, simplified shape)
    # Use the BBKS-like form with the EH scale-dependent suppression
    q = k_h/(13.41*k_eq)
    # sound-horizon suppression scale
    k_silk = 1.6*(Om_b_h2**0.52)*(Om_m_h2**0.73)*(1.0+(10.4*Om_m_h2)**-0.95)
    # BBKS transfer function
    T0 = math.log(2.0*math.e+1.8*q)/(math.log(2.0*math.e+1.8*q)+q*q*(14.2+731.0/(1.0+62.5*q)))
    # baryon suppression (acoustic oscillations averaged) - smooth suppression
    # approximate the Silk damping + baryon suppression as a Gaussian cut
    T = T0*math.exp(-(k_h/k_silk)**2*0.5) if k_h > 0 else 1.0
    return T

# --- linear growth factor D(a), normalized D(1)=1 (matter + Lambda, Carroll-Press-Turner) ---
def growth_D(a):
    # D(a) = (5 Om_m/2) E(a) int_0^a da'/(a'^3 E(a')^3)
    n = 2000
    lo, hi = 0.0, a
    # integrate in a (avoid a=0 singularity by starting at 1e-6)
    lo = 1e-6
    da = (hi-lo)/n
    s = 0.0
    for i in range(n+1):
        ap = lo + i*da
        f = 1.0/(ap**3 * E_of_a(ap)**3)
        w = 0.5 if i in (0,n) else 1.0
        s += w*f
    s *= da
    D = (5.0*OM_M/2.0)*E_of_a(a)*s
    return D

# --- potential Phi(k, a) for a mode, primordial amplitude = 1 ---
def Phi_of_k_a(k_h, a, R_a=1.0):
    # k in h/Mpc -> convert to 1/Mpc
    h = H0/100.0
    k_mpc = k_h*h
    T = T_EH(k_h)*R_a
    D = growth_D(a)
    # Phi = (3/2) Om_m H0^2 * (T D) / (a k^2) ; H0 in km/s/Mpc, k in 1/Mpc
    # Phi is dimensionless; H0^2/k^2 has units (km/s)^2, need /c^2 to be dimensionless
    # Poisson in units where c=1: Phi = (3/2) Om_m (H0/c)^2 (T D)/(a k^2)
    H0_c = H0/C_KMS  # 1/Mpc
    return 1.5*OM_M*(H0_c**2)*(T*D)/(a*k_mpc**2)

print("=== PAPER 4 FULL C_l: tight-coupling oscillator + projection ===")
print("Building background (eta_*, D_*) and validating the LCDM baseline...")
eta_star = eta_of_a(A_REC)
eta_0 = eta_of_a(1.0)
D_star = eta_0 - eta_star
print(f"eta_* = {eta_star:.1f} Mpc, eta_0 = {eta_0:.1f} Mpc, D_* = {D_star:.1f} Mpc")
print(f"R(a_rec) = {R_of_a(A_REC):.3f}, c_s(a_rec) = {math.sqrt(cs2_of_a(A_REC)):.4f} c")
print(f"D(a_rec) = {growth_D(A_REC):.4f}, D(1) = {growth_D(1.0):.4f}")
# sanity: T(k) at a few k
for k_h in [0.01, 0.02, 0.05, 0.1, 0.2]:
    print(f"  T_EH(k={k_h} h/Mpc) = {T_EH(k_h):.4f}, Phi(k,a_rec) = {Phi_of_k_a(k_h, A_REC):.4e}")
print("\nOscillator + C_l computation is the next step in this script.")
