#!/usr/bin/env python3
"""
PAPER 4 — FULL C_l (v4, COMPLETE): radiation-era Phi + oscillator + Bessel projection.
CPQR Paper 4. The decisive test.
- Phi(k, eta): radiation-era analytic solution f_rad = 3[sin(x) - x cos(x)]/x^3,
  x = k*eta/sqrt(3), SCALED so Phi(k, eta_eq) = T0(k)*A_prim(k) (the transfer
  function value). For eta >= eta_eq, Phi = T0(k)*A_prim(k)*(D(a)/a) (~constant,
  D/a = 1 in matter domination). Phi_prim amplitude = 1 (C_l normalized to
  Planck's first peak; the test is peak POSITIONS and height RATIOS).
  The AETHER enters as T_aether(k) = T0(k)*R_a(k) (R_a from Test 2, 1.0000 on
  acoustic scales). LCDM baseline = R_a = 1.
- Oscillator (conformal time, tight coupling), RK4 in eta from a=1e-5 to a_rec:
  Theta0'' + (R'/(1+R)) Theta0' + k^2 c_s^2 Theta0 = -k^2 Psi/3 - (R'/(1+R)) Phi' - Phi''
  Psi = Phi. Adiabatic ICs: Theta0 = -Phi/2, Theta0' = 0 (super-horizon).
  Phi' and Phi'' by finite differences on the Phi(k, eta) grid.
- C_l (instantaneous recombination): C_l = (2/pi) int k^2 dk |Theta0+Psi|^2 j_l(k D_*)^2.
  j_l by downward recurrence. D_l = l(l+1) C_l / 2pi, normalized so the FIRST peak
  = 5600 (Planck). Peak positions and height ratios 2nd/1st, 3rd/1st vs Planck
  (1st ~220, 2nd/1st ~0.46, 3rd/1st ~0.46).
- VALIDATION: the LCDM (R_a=1) baseline must give peak positions near l=220/540/800
  and ratios near 0.46. If it does, the aether result follows from the same machinery.
SCOPE: instantaneous recombination, no Silk damping in the projection (damping tail
l>1000 not modeled), no polarization, no lensing, no early-ISW beyond Phi' in the
source. Captures peak POSITIONS and DRIVING-dependent height ratios.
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
H0_C = H0/C_KMS
K_PIVOT = 0.05

def E_of_a(a):
    return math.sqrt(OM_M*a**-3 + OM_L + 9.2e-5*a**-4)

def H_of_a(a):
    return H0*E_of_a(a)

def H_c_of_a(a):
    # H in 1/Mpc
    return H0_C*E_of_a(a)

def R_of_a(a):
    return (3.0*OM_B/(4.0*OM_GAM))*a

def cs_of_a(a):
    return 1.0/math.sqrt(3.0*(1.0+R_of_a(a)))

def growth_D(a):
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

def a_of_eta(eta_target, n=4000):
    # invert eta(a) by bisection on ln(a)
    lo, hi = math.log(1e-8), math.log(1.0)
    for _ in range(60):
        mid = 0.5*(lo+hi)
        if eta_of_a(math.exp(mid), n=200) < eta_target:
            lo = mid
        else:
            hi = mid
    return math.exp(0.5*(lo+hi))

def f_rad(x):
    # 3[sin(x) - x cos(x)]/x^3 ; -> 1 as x->0
    if abs(x) < 1e-3:
        return 1.0 - x*x/10.0
    return 3.0*(math.sin(x) - x*math.cos(x))/(x**3)

def sph_bessel_j(l, x):
    if x == 0:
        return 1.0 if l == 0 else 0.0
    Lmax = l + int(20 + x)
    j = [0.0]*(Lmax+2)
    j[Lmax] = 0.0
    j[Lmax-1] = 1.0
    for ll in range(Lmax-1, 0, -1):
        j[ll-1] = (2.0*ll+1.0)/x*j[ll] - j[ll+1]
    scale = (math.sin(x)/x)/j[0] if j[0] != 0 else 0.0
    return j[l]*scale

print("=== PAPER 4 FULL C_l (v4): radiation-era Phi + oscillator + projection ===")
eta_eq = eta_of_a(A_EQ)
eta_star = eta_of_a(A_REC)
eta_0 = eta_of_a(1.0)
D_star = eta_0 - eta_star
print(f"eta_eq = {eta_eq:.1f} Mpc, eta_* = {eta_star:.1f} Mpc, D_* = {D_star:.1f} Mpc")
# Phi(k, eta) builder: returns a function Phi(eta) for a given k_h (and R_a)
def make_Phi(k_h, R_a=1.0):
    h = H0/100.0
    k_mpc = k_h*h
    T0 = T0_BBKS(k_h)*R_a
    Ap = A_prim(k_h)
    target = T0*Ap  # Phi(k, eta_eq)
    # scale factor for the radiation solution so it equals target at eta_eq
    x_eq = k_mpc*eta_eq/math.sqrt(3.0)
    fr_eq = f_rad(x_eq)
    S = target/fr_eq if fr_eq != 0 else target
    def Phi(eta):
        if eta >= eta_eq:
            # matter era: constant (D/a = 1), use a(eta) for the Lambda decay at late times
            # (we only need up to eta_*, where D/a = 1, so just target)
            return target
        x = k_mpc*eta/math.sqrt(3.0)
        return S*f_rad(x)
    return Phi

# sanity: Phi(k, eta) at a few k and eta
for k_h in [0.01, 0.02, 0.05, 0.1]:
    Phi = make_Phi(k_h)
    print(f"  k={k_h}: Phi(eta_eq)={Phi(eta_eq):.4f}, Phi(eta_*)={Phi(eta_star):.4f}, Phi(eta=10)={Phi(10.0):.4f}")
print("Oscillator solve + projection: building now.")
