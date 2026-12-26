#!/usr/bin/env python3
"""Crew 5987A: coefficient 2 in n=1+2GM/(r c^2) from supersolid strain?

Preregistered in PREREG.md before running. No GR metric is imported:
the only gravitational inputs are the Newtonian potential scale
s = GM/(r c^2) (anchored: G, M measured) and the energy/redshift
argument for the phase sector. Everything else is medium mechanics.
"""
from fractions import Fraction
import mpmath as mp

G = 6.67430e-11          # m^3 kg^-1 s^-2 (anchored, measured)
c = 299792458.0          # m/s (defined)
M_sun = 1.98847e30       # kg (anchored)
R_sun = 6.9634e8         # m (anchored)
ARCSEC = 206264.80624709636

print("=== 1. Units of s = GM/(r c^2) ===")
# exponents (L, M, T): G=(3,-1,-2), M=(0,1,0), r=(1,0,0), c^2=(2,0,-2)
s_units = tuple(g + m - r - c2 for g, m, r, c2 in
                zip((3, -1, -2), (0, 1, 0), (1, 0, 0), (2, 0, -2)))
print("s exponents (L,M,T) =", s_units, "-> dimensionless:", s_units == (0, 0, 0))

print("\n=== 2. Deflection for n = 1 + kappa*s (numeric integral) ===")
# theta = integral d/db[ln n] dz, s = GM/(c^2 sqrt(b^2+z^2)); z = b tan t
def deflection(kappa, M=M_sun, b=R_sun):
    f = lambda t: kappa * (G * M / c**2) * (1.0 / b) * mp.cos(t)
    return float(mp.quad(f, [-mp.pi / 2, mp.pi / 2]))

theta_target = deflection(2.0)
for kappa in [0.0, 0.5, 0.75, 1.0, 1.5, 1.75, 2.0, 2.5]:
    th = deflection(kappa)
    closed = kappa * 2 * G * M_sun / (R_sun * c**2)
    err = 100.0 * (th - theta_target) / theta_target
    print(f"kappa={kappa:5.2f}  theta={th*ARCSEC:8.4f} arcsec  "
          f"closed-form ratio={th/closed if closed else 0:.12f}  err vs kappa=2: {err:+.1f}%")

print("\n=== 3. FCC central-force elastic constants (exact bond sum) ===")
# 12 nearest neighbours of FCC, conventional cell a=2 units so NN vectors
# have components in {-1,0,1}; spring constant k, natural length = NN distance
# (zero pressure, phi'=0). C_ijkl = k/(2*Omega*d^2) * sum_bonds x_i x_j x_k x_l
# Omega = a^3/4 = 2, d^2 = 2 (in these units). Exact rational arithmetic.
bonds = []
for sx in (-1, 1):
    for sy in (-1, 1):
        bonds.append((sx, sy, 0)); bonds.append((sx, 0, sy)); bonds.append((0, sx, sy))
assert len(bonds) == 12
Omega, d2 = Fraction(2), Fraction(2)
def C(i, j, k_, l):
    s = sum(Fraction(b[i] * b[j] * b[k_] * b[l]) for b in bonds)
    return s / (2 * Omega * d2)   # in units of k (a=2 units)
C11, C12, C44 = C(0, 0, 0, 0), C(0, 0, 1, 1), C(1, 2, 1, 2)
K_bulk = (C11 + 2 * C12) / 3
print(f"C11={C11}  C12={C12}  C44={C44}  K=(C11+2C12)/3={K_bulk}   (units k, a=2)")
print(f"ratios C11:C12:C44 = {C11/C44}:{C12/C44}:{C44/C44}, K/C11 = {K_bulk/C11}")

print("\n=== 4. Elastic equilibrium strain amplitude ===")
# Body-force balance: d(sigma)/dr ~ rho_med * GM/r^2  =>  sigma ~ rho_med*GM/r
# Hydrostatic strain eps = sigma/K = (rho_med c^2 / K) * s.
# rho_med c^2 is fixed by WHICH elastic speed is identified with c (a setting):
for name, modulus in [("longitudinal C11 = rho c^2", C11),
                      ("transverse   C44 = rho c^2", C44),
                      ("bulk         K   = rho c^2", K_bulk)]:
    eps_coeff = modulus / K_bulk          # eps = eps_coeff * s
    kappa_wave = eps_coeff                # elastic-wave-only: v ∝ a, n coeff = eps coeff
    kappa_two = 1 + eps_coeff             # phase tick (1) + lattice cells (eps coeff)
    print(f"{name}: eps/s={eps_coeff} ({float(eps_coeff):.4f})  "
          f"kappa_wave-only={float(kappa_wave):.4f} ({100*(float(kappa_wave)-2)/2:+.1f}%)  "
          f"kappa_phase+lattice={float(kappa_two):.4f} ({100*(float(kappa_two)-2)/2:+.1f}%)")

print("\n=== 5. Wave-speed scaling variants (given compression eps = -s) ===")
# v = sqrt(modulus/rho); rho ∝ a^-3 (fixed cell mass).
# density-only (modulus fixed): v ∝ a^(3/2) -> kappa = 3/2
# central-force (modulus ∝ k/a): v ∝ a     -> kappa = 1
# modulus ∝ rho (v const):                  -> kappa = 0
for name, kappa in [("density-only, modulus fixed", Fraction(3, 2)),
                    ("central-force modulus ~ 1/a", Fraction(1)),
                    ("modulus ~ rho (v constant)", Fraction(0))]:
    print(f"{name}: kappa={kappa} ({100*(float(kappa)-2)/2:+.1f}% vs 2)")

print("\n=== 6. Strain radial profile: elasticity alone vs field equation ===")
# centre of dilation (point defect): u ∝ 1/r^2 -> strain ∝ 1/r^3
# Kelvin point force:                u ∝ 1/r   -> strain ∝ 1/r^2
# Poisson potential:                 s ∝ 1/r   -> needed profile
for name, p in [("elastic dilation centre", 3), ("elastic point force (Kelvin)", 2),
                ("Poisson/Newtonian potential s", 1)]:
    print(f"{name}: strain ~ r^-{p}" + ("   <-- required for n-1 ~ 1/r" if p == 1 else ""))

print("\n=== 7. Two-sector sum sensitivity: kappa = kappa_temporal + kappa_spatial ===")
for kt in [Fraction(1)]:
    for ks in [Fraction(3, 4), Fraction(1), Fraction(3, 2)]:
        print(f"kappa_t={kt}, kappa_s={ks} -> kappa={kt+ks} "
              f"({100*(float(kt+ks)-2)/2:+.1f}% vs 2)")
print("\nDone. Grade per PREREG bars is assessed in REPORT.md.")
