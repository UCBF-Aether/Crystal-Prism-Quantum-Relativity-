#!/usr/bin/env python3
"""
PAPER 4 — PERTURBATIONS, TEST 1: linear growth of the aether + P(k) shape.
CPQR Paper 4. Solves the linear growth equation for the aether density contrast
delta_a(k, a) in an expanding universe, with the aether as a fluid with sound
speed c_a (parameterized). The baryons are smooth before recombination and track
the aether after (delta_b = delta_a for a > a_rec). The total matter perturbation
sources gravity. Output: the transfer function T(k) = delta_m(k, a=1) / delta_m(k->0, a=1)
for a grid of c_a, compared to the c_a = 0 (pure CDM) case, and the maximum c_a
that keeps T(k) within 10% of CDM out to k = 0.2 h/Mpc (the SDSS/BOSS range).
HONEST SCOPE: the aether's cosmological sound speed c_a is NOT specified by Papers 1-3.
The hydro (Paper 3) gives a first-sound speed ~599 km/s in the DENSE cluster environment,
but the cosmological background density is far lower, and for a superfluid c_s^2 = dP/drho
scales with density — so the cosmological c_a is a free parameter here. This test
CONSTRAINS it; it does not derive it. If the required c_a is implausibly low, that is
a result (a falsification pressure), not a fit.
Growth equation (scale factor a, ' = d/da):
  d2δ/da2 + (3/a + dlnH/da) dδ/da + [ (c_a k/(a^2 H))^2 - (3/2)(Om_m(a)/a^2) f(a) ] δ = 0
  f(a) = f_a (aether fraction) for a < a_rec, 1 for a > a_rec.
Background: flat, H0 = 67.4, Omega_m = 0.315, Omega_L = 0.685, Omega_b = 0.04924.
a_eq = 1/3400 (matter-radiation equality), a_rec = 1/1090 (recombination).
Prints only, never writes a file.
"""
import math

H0 = 67.4
OM_M = 0.315
OM_L = 0.685
OM_B = 0.04924
OM_A = OM_M - OM_B
F_A = OM_A / OM_M
A_EQ = 1.0 / 3400.0
A_REC = 1.0 / 1090.0

def E_of_a(a):
    return math.sqrt(OM_M * a**-3 + OM_L)

def H_of_a(a):
    return H0 * E_of_a(a)

def dlnH_da(a):
    # d ln H / da = (1/2)(1/E^2) d(E^2)/da ; E^2 = Om_m a^-3 + Om_L
    E2 = OM_M * a**-3 + OM_L
    dE2 = -3.0 * OM_M * a**-4
    return 0.5 * dE2 / E2

def Om_m_of_a(a):
    return OM_M * a**-3 / E_of_a(a)**2

def f_of_a(a):
    return F_A if a < A_REC else 1.0

def growth_rhs(a, y, k, ca):
    """y = [delta, d delta/da]. Returns [d delta/da, d2 delta/da2]."""
    d, dd = y
    H = H_of_a(a)
    # pressure term (c_a k/(a^2 H))^2 ; k in h/Mpc, H in km/s/Mpc, c_a in km/s
    # convert k to 1/Mpc: k_h * h ; use h = H0/100
    h = H0 / 100.0
    k_mpc = k * h
    press = (ca * k_mpc / (a * a * H)) ** 2
    grav = 1.5 * Om_m_of_a(a) / (a * a) * f_of_a(a)
    d2 = -(3.0 / a + dlnH_da(a)) * dd - (press - grav) * d
    return [dd, d2]

def rk4_step(a, y, da, k, ca):
    k1 = growth_rhs(a, y, k, ca)
    y2 = [y[i] + 0.5 * da * k1[i] for i in range(2)]
    k2 = growth_rhs(a + 0.5 * da, y2, k, ca)
    y3 = [y[i] + 0.5 * da * k2[i] for i in range(2)]
    k3 = growth_rhs(a + 0.5 * da, y3, k, ca)
    y4 = [y[i] + da * k3[i] for i in range(2)]
    k4 = growth_rhs(a + da, y4, k, ca)
    return [y[i] + (da / 6.0) * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i]) for i in range(2)]

def grow(k, ca, nsteps=4000):
    """Integrate delta_a from a_eq to a=1 in ln(a). Returns delta_m(a=1)."""
    # initial condition: growing mode delta = a, d delta/da = 1 at a_eq
    a = A_EQ
    y = [a, 1.0]
    lna_end = 0.0
    lna = math.log(a)
    dlna = (lna_end - lna) / nsteps
    for _ in range(nsteps):
        da = a * dlna
        y = rk4_step(a, y, da, k, ca)
        a = a * math.exp(dlna)
    # total matter perturbation at a=1 (baryons track aether, f=1)
    return y[0]

# --- k grid (h/Mpc) and c_a grid (km/s) ---
k_grid = [0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0]
ca_grid = [0.0, 1.0, 3.0, 10.0, 30.0, 100.0, 300.0]

print("=== PAPER 4 TEST 1: aether growth + P(k) shape ===")
print(f"Background: H0={H0}, Om_m={OM_M}, Om_L={OM_L}, Om_b={OM_B}, Om_aether={OM_A:.5f}")
print(f"a_eq={A_EQ:.6f}, a_rec={A_REC:.6f}")
print("c_a is PARAMETERIZED (not derived). Constraint = max c_a keeping T(k) within")
print("10% of CDM out to k = 0.2 h/Mpc.\n")

# baseline (CDM, c_a = 0) transfer function
base = {}
for k in k_grid:
    base[k] = grow(k, 0.0)
# normalize: T(k) = delta(k)/delta(k->0); use k=0.001 as the large-scale anchor
norm = base[0.001]
print("k (h/Mpc) | " + " | ".join(f"c_a={ca:>6.0f}" for ca in ca_grid) + "   [T(k), normalized at k=0.001]")
for k in k_grid:
    row = []
    for ca in ca_grid:
        d = grow(k, ca)
        T = (d / norm) if ca == 0.0 else (d / grow(0.001, ca))
        row.append(T)
    print(f"{k:>9.3f} | " + " | ".join(f"{v:>8.4f}" for v in row))

# constraint: largest c_a with T(k)/T_CDM(k) >= 0.9 for all k <= 0.2
print("\n--- Constraint: T(k)/T_CDM(k) at k = 0.2 h/Mpc ---")
for ca in ca_grid:
    d = grow(0.2, ca)
    d0 = grow(0.2, 0.0)
    # normalize both at k=0.001
    T = (d / grow(0.001, ca))
    T0 = (d0 / grow(0.001, 0.0))
    print(f"c_a = {ca:>6.0f} km/s: T/T_CDM at k=0.2 = {T/T0:.4f}  {'OK' if T/T0 >= 0.9 else 'SUPPRESSED'}")

# Jeans wavenumber at z=0 for reference: k_J = a H/c_a * sqrt(3 Om_m/2), a=1
print("\n--- Comoving Jeans wavenumber at z=0 (k_J, h/Mpc) ---")
h = H0 / 100.0
for ca in ca_grid[1:]:
    kJ_mpc = 1.0 * H0 / ca * math.sqrt(1.5 * OM_M)
    kJ_h = kJ_mpc / h
    print(f"c_a = {ca:>6.0f} km/s: k_J = {kJ_h:.4f} h/Mpc")
print("\nSDSS/BOSS measures P(k) to k ~ 0.2 h/Mpc. If k_J < 0.2, the aether is")
print("pressure-supported on observed scales and P(k) is suppressed there.")
