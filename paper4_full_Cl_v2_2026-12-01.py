#!/usr/bin/env python3
"""
PAPER 4 — FULL C_l (v2): oscillator driven by growth-solver Phi + Bessel projection.
CPQR Paper 4. Replaces the Eisenstein & Hu transfer function (v1, too crude — the
Gaussian Silk damping over-suppressed high k) with Phi(k, a) computed DIRECTLY from
the Test 1 growth solver, which integrates the actual aether growth equation.
- Phi(k, a) = (3/2) Om_m (H0/c)^2 * delta_m(k, a) / (a k^2), delta_m from the
  growth ODE integrated from a_eq. The aether enters via its sound speed c_a
  (Test 1/2 machinery). LCDM baseline = c_a = 0.
- Oscillator in conformal time eta (tight coupling):
  Theta0'' + (R'/(1+R)) Theta0' + k^2 c_s^2 Theta0 = -k^2 Psi/3 - (R'/(1+R)) Phi' - Phi''
  Psi = Phi. Solved by RK4 in eta from a=1e-5 to a_rec for each k.
  Adiabatic ICs: Theta0 = -Phi/2, Theta0' = 0 (super-horizon).
- (Theta0 + Psi) at recombination -> C_l via instantaneous-recombination projection:
  C_l = (2/pi) int k^2 dk P_prim(k) |Theta0+Psi|^2 j_l(k D_*)^2,
  P_prim ∝ k^(n_s-1), n_s = 0.965. j_l = spherical Bessel (computed by recurrence).
- Output: D_l = l(l+1) C_l / 2pi (arbitrary normalization; the FIRST peak is
  normalized to Planck's ~5600 muK^2) and the peak-height ratios 2nd/1st, 3rd/1st
  vs Planck (~0.46, ~0.46). VALIDATION: the LCDM (c_a=0) ratios must be near
  Planck's. If they are, the aether result (same machinery, c_a = 31 km/s) follows.
SCOPE: instantaneous recombination (no visibility-function width, no Silk damping
in the projection, no polarization, no lensing). This captures the peak POSITIONS
and the DRIVING-dependent height ratios; the damping tail (l > 1000) is NOT modeled.
Prints only, never writes a file.
"""
import math

# --- background (same as Test 0) ---
H0 = 67.4
OM_M = 0.315
OM_L = 0.685
OM_B = 0.04924
OM_GAM = 2.469e-5 / (H0/100.0)**2
OM_A = OM_M - OM_B
A_EQ = 1.0/3400.0
A_REC = 1.0/1090.0
N_S = 0.965
C_KMS = 299792.458
H0_C = H0/C_KMS  # 1/Mpc

def E_of_a(a):
    return math.sqrt(OM_M*a**-3 + OM_L + 9.2e-5*a**-4)

def H_of_a(a):
    return H0*E_of_a(a)

def R_of_a(a):
    return (3.0*OM_B/(4.0*OM_GAM))*a

def cs_of_a(a):
    return 1.0/math.sqrt(3.0*(1.0+R_of_a(a)))

def dlnH_da(a):
    E2 = OM_M*a**-3 + OM_L + 9.2e-5*a**-4
    dE2 = -3.0*OM_M*a**-4 - 4.0*9.2e-5*a**-5
    return 0.5*dE2/E2

def Om_m_of_a(a):
    return OM_M*a**-3/E_of_a(a)**2

def f_of_a(a):
    return (OM_A/OM_M) if a < A_REC else 1.0

# --- growth ODE (Test 1 machinery) ---
def growth_rhs(a, y, k_mpc, ca):
    d, dd = y
    H = H_of_a(a)
    press = (ca*k_mpc/(a*a*H))**2
    grav = 1.5*Om_m_of_a(a)/(a*a)*f_of_a(a)
    d2 = -(3.0/a + dlnH_da(a))*dd - (press - grav)*d
    return [dd, d2]

def rk4_step_growth(a, y, da, k_mpc, ca):
    k1 = growth_rhs(a, y, k_mpc, ca)
    y2 = [y[i]+0.5*da*k1[i] for i in range(2)]
    k2 = growth_rhs(a+0.5*da, y2, k_mpc, ca)
    y3 = [y[i]+0.5*da*k2[i] for i in range(2)]
    k3 = growth_rhs(a+0.5*da, y3, k_mpc, ca)
    y4 = [y[i]+da*k3[i] for i in range(2)]
    k4 = growth_rhs(a+da, y4, k_mpc, ca)
    return [y[i]+(da/6.0)*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in range(2)]

def delta_on_grid(k_h, ca, a_grid):
    """delta_m(k, a) on a_grid (log-spaced), integrated from a_eq. Returns list."""
    h = H0/100.0
    k_mpc = k_h*h
    a = A_EQ
    y = [a, 1.0]
    out = []
    # integrate in ln(a), recording at grid points
    gi = 0
    # a_grid is ascending; start from a_eq
    lna = math.log(a)
    nsteps = 6000
    lna_end = math.log(a_grid[-1])
    dlna = (lna_end - lna)/nsteps
    for s in range(nsteps+1):
        # record if we've passed a grid point
        while gi < len(a_grid) and a >= a_grid[gi] - 1e-12:
            out.append(y[0])
            gi += 1
        if s == nsteps:
            break
        da = a*dlna
        y = rk4_step_growth(a, y, da, k_mpc, ca)
        a = a*math.exp(dlna)
    while gi < len(a_grid):
        out.append(y[0]); gi += 1
    return out

def Phi_on_grid(k_h, ca, a_grid, delta_grid):
    h = H0/100.0
    k_mpc = k_h*h
    return [1.5*OM_M*(H0_C**2)*d/(a*k_mpc**2) for d, a in zip(delta_grid, a_grid)]

# --- conformal time eta(a) ---
def eta_grid(a_grid):
    # eta(a) = int_0^a da'/(a'^2 H(a')) * c ; compute cumulative in ln(a)
    etas = []
    eta = 0.0
    # integrate from a=1e-8
    n = 8000
    lo, hi = math.log(1e-8), math.log(a_grid[-1])
    dlna = (hi-lo)/n
    # build eta at fine grid, then interpolate to a_grid
    fine_a = []
    fine_e = []
    a = math.exp(lo)
    for i in range(n+1):
        fine_a.append(a)
        fine_e.append(eta)
        if i == n:
            break
        # trapezoid step in ln(a): d eta = c/(a H) d ln a
        a2 = a*math.exp(dlna)
        f1 = C_KMS/(a*H_of_a(a))
        f2 = C_KMS/(a2*H_of_a(a2))
        eta += 0.5*(f1+f2)*dlna
        a = a2
    # interpolate
    for ag in a_grid:
        # binary search
        import bisect
        j = bisect.bisect_left(fine_a, ag)
        if j == 0:
            etas.append(fine_e[0])
        elif j >= len(fine_a):
            etas.append(fine_e[-1])
        else:
            a0, a1 = fine_a[j-1], fine_a[j]
            e0, e1 = fine_e[j-1], fine_e[j]
            t = (ag-a0)/(a1-a0) if a1 > a0 else 0.0
            etas.append(e0 + t*(e1-e0))
    return etas

print("=== PAPER 4 FULL C_l (v2): growth-solver Phi + oscillator + projection ===")
# a-grid for Phi (log-spaced from a_eq to a_rec)
import math as _m
N_A = 60
a_grid = [A_EQ*math.exp(i*math.log(A_REC/A_EQ)/(N_A-1)) for i in range(N_A)]
etas = eta_grid(a_grid)
eta_star = etas[-1]
eta_0 = eta_grid([1.0])[0]
D_star = eta_0 - eta_star
print(f"eta_* = {eta_star:.1f} Mpc, D_* = {D_star:.1f} Mpc, R(a_rec) = {R_of_a(A_REC):.3f}")
# sanity: Phi(k, a_rec) for LCDM at a few k
for k_h in [0.01, 0.02, 0.05, 0.1]:
    d = delta_on_grid(k_h, 0.0, a_grid)
    p = Phi_on_grid(k_h, 0.0, a_grid, d)
    print(f"  k={k_h} h/Mpc: delta(a_rec)={d[-1]:.4f}, Phi(a_rec)={p[-1]:.4e}, Phi(a_eq)={p[0]:.4e}")
print("\nOscillator solve + C_l projection: next step (building).")
