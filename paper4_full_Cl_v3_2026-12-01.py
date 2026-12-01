#!/usr/bin/env python3
"""
PAPER 4 — FULL C_l (v3): oscillator from a_eq + Bessel projection, peak ratios vs Planck.
CPQR Paper 4. Clean, defensible version.
- Potential: Phi(k,a) = T0(k) * (D(a)/a) * A_prim(k), with T0 = BBKS transfer
  function (correct Meszaros shape, NO Silk damping — the damping tail l>1000 is
  out of scope), D(a) = linear growth factor (matter+Lambda, D->a early), and
  A_prim(k) = (k/k_pivot)^((n_s-1)/2), k_pivot = 0.05/Mpc, n_s = 0.965.
  Overall amplitude = 1 (the C_l is normalized to Planck's first peak; the test
  is the peak-height RATIOS, which are set by the physics, not the amplitude).
  The AETHER enters as T_aether(k) = T0(k) * R_a(k), R_a from Test 2 (1.0000 on
  acoustic scales for c_a up to 3000 km/s). LCDM baseline = R_a = 1.
- Oscillator in conformal time eta, from a_eq to a_rec (modes relevant to the
  peaks enter near a_eq; before that Theta0 = -Phi/2 super-horizon, so starting
  at a_eq with Theta0 = -Phi/2, Theta0' = 0 is a good approximation):
  Theta0'' + (R'/(1+R)) Theta0' + k^2 c_s^2 Theta0 = -k^2 Psi/3 - (R'/(1+R)) Phi' - Phi''
  Psi = Phi. Solved by RK4 in eta. Phi, Phi', Phi'' from the analytic Phi(k,a)
  converted to eta (d/d eta = a^2 H d/da).
- C_l (instantaneous recombination): C_l = (2/pi) int k^2 dk P_prim(k) |Theta0+Psi|^2
  j_l(k D_*)^2, P_prim(k) = A_prim(k)^2 (already in Phi, so use |Theta0+Psi|^2
  directly with the k^2 dk measure and the primordial tilt in A_prim).
  j_l = spherical Bessel via upward recurrence (stable for the l, x range here).
- Output: D_l shape, peak positions (l) and height ratios 2nd/1st, 3rd/1st vs
  Planck 2018 TT (1st ~5600 muK^2 at l~220, 2nd/1st ~0.46, 3rd/1st ~0.46).
  VALIDATION: LCDM (R_a=1) peak positions and ratios must be near Planck's.
SCOPE: instantaneous recombination, no Silk damping in the projection, no
polarization, no lensing, no early-ISW beyond Phi' in the oscillator source.
Captures peak POSITIONS and DRIVING-dependent height ratios. Damping tail l>1000
NOT modeled.
Prints only, never writes a file.
"""
import math

# --- background ---
H0 = 67.4
OM_M = 0.315
OM_L = 0.685
OM_B = 0.04924
OM_GAM = 2.469e-5 / (H0/100.0)**2
A_EQ = 1.0/3400.0
A_REC = 1.0/1090.0
N_S = 0.965
C_KMS = 299792.458
K_PIVOT = 0.05  # 1/Mpc

def E_of_a(a):
    return math.sqrt(OM_M*a**-3 + OM_L + 9.2e-5*a**-4)

def H_of_a(a):
    return H0*E_of_a(a)

def R_of_a(a):
    return (3.0*OM_B/(4.0*OM_GAM))*a

def cs_of_a(a):
    return 1.0/math.sqrt(3.0*(1.0+R_of_a(a)))

def growth_D(a):
    # Carroll-Press-Turner growth factor, matter + Lambda ONLY (no radiation:
    # the radiation era is encoded in T(k), not in D(a)). D->a at early times.
    def E_ml(ap):
        return math.sqrt(OM_M*ap**-3 + OM_L)
    n = 2000
    lo, hi = 1e-6, a
    da = (hi-lo)/n
    s = 0.0
    for i in range(n+1):
        ap = lo + i*da
        f = 1.0/(ap**3 * E_ml(ap)**3)
        w = 0.5 if i in (0,n) else 1.0
        s += w*f
    s *= da
    return (5.0*OM_M/2.0)*E_ml(a)*s

def T0_BBKS(k_h):
    h = H0/100.0
    Om_m_h2 = OM_M*h*h
    k_eq = 0.0746*Om_m_h2
    q = k_h/(13.41*k_eq)
    if q <= 0:
        return 1.0
    L = math.log(2.0*math.e+1.8*q)
    C = 14.2 + 731.0/(1.0+62.5*q)
    return L/(L + q*q*C)

def A_prim(k_h):
    h = H0/100.0
    k_mpc = k_h*h
    return (k_mpc/K_PIVOT)**((N_S-1.0)/2.0)

def Phi_of_k_a(k_h, a, R_a=1.0):
    # Phi(k,a) = T0(k) * (D(a)/a) * A_prim(k) * R_a ; amplitude = 1
    return T0_BBKS(k_h)*R_a*A_prim(k_h)*(growth_D(a)/a)

# --- conformal time eta(a) ---
def eta_of_a(a_end, n=4000):
    lo, hi = math.log(1e-8), math.log(a_end)
    dlna = (hi-lo)/n
    s = 0.0
    for i in range(n+1):
        lna = lo + i*dlna
        a = math.exp(lna)
        f = C_KMS/(a*H_of_a(a))
        w = 0.5 if i in (0,n) else 1.0
        s += w*f
    return s*dlna

# --- spherical Bessel j_l(x) by upward recurrence (Miller) ---
def sph_bessel_j(l, x):
    if x == 0:
        return 1.0 if l == 0 else 0.0
    # downward recurrence from a high L for stability, then normalize
    Lmax = l + int(20 + x)
    j = [0.0]*(Lmax+2)
    j[Lmax] = 0.0
    j[Lmax-1] = 1.0
    for ll in range(Lmax-1, 0, -1):
        j[ll-1] = (2.0*ll+1.0)/x*j[ll] - j[ll+1]
    # normalize using j_0 = sin(x)/x
    scale = (math.sin(x)/x)/j[0] if j[0] != 0 else 0.0
    return j[l]*scale

print("=== PAPER 4 FULL C_l (v3) ===")
eta_star = eta_of_a(A_REC)
eta_0 = eta_of_a(1.0)
D_star = eta_0 - eta_star
print(f"eta_* = {eta_star:.1f} Mpc, D_* = {D_star:.1f} Mpc")
print(f"Phi(k,a_rec): " + ", ".join(f"k={k}: {Phi_of_k_a(k, A_REC):.4f}" for k in [0.01, 0.02, 0.05, 0.1]))
print(f"D(a_eq)/a_eq = {growth_D(A_EQ)/A_EQ:.4f}, D(a_rec)/a_rec = {growth_D(A_REC)/A_REC:.4f}, D(1)/1 = {growth_D(1.0):.4f}")
print("Oscillator + projection: building now.")
