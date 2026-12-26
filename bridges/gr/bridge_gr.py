#!/usr/bin/env python3
"""Crew 5990A: CPQR medium -> weak-field GR reduction bridge, numeric checks.

Preregistration: PREREG.md (written before computing).
Pure standard library, no RNG. Anchored constants labeled; nothing fitted.
"""
import math
from fractions import Fraction

# ---- Anchored constants (CODATA / IAU nominal), inputs not derived ----
G = 6.67430e-11          # m^3 kg^-1 s^-2
c = 299792458.0          # m/s
M_sun = 1.98847e30       # kg
R_sun = 6.9634e8         # m
AU = 1.495978707e11      # m
M_earth = 5.9722e24      # kg
R_earth = 6.371e6        # m
ARCSEC = 206264.80624709636

print("== 1. Medium -> PPN dictionary (symbolic, exact rationals) ==")
# Clock: tick period x (1 + kappa_t s)  => proper time dtau = dt/(1+kappa_t s)
#        => g00 = -(1 - 2 kappa_t s) to first order. GR clock: kappa_t = 1.
# Ruler: cells per coordinate length x (1 + kappa_s s)
#        => proper length dl = (1 + kappa_s s) |dx|
#        => spatial conformal factor (1 + kappa_s s)^2 ~ 1 + 2 kappa_s s
#        => PPN gamma = kappa_s exactly (first order).
# Index: n = (cells) x (tick) factor = (1+kappa_s s)(1+kappa_t s)
#        ~ 1 + (kappa_t + kappa_s) s.
# Deflection for n = 1 + k GM/(r c^2): theta = 2k GM/(b c^2).
# With kappa_t = 1: theta = 2(1+gamma) GM/(b c^2)  [standard PPN result].
for name, ks in [("transverse C44", Fraction(3, 4)),
                 ("bulk/phase K", Fraction(1, 1)),
                 ("longitudinal C11", Fraction(3, 2))]:
    gamma = ks
    kappa = 1 + ks
    theta_coeff = 2 * kappa  # theta = coeff * GM/(b c^2)
    print(f"  sector {name:16s} kappa_s={ks}  gamma={gamma}  "
          f"kappa={kappa}  theta coeff={theta_coeff} (GR=4)")
print("  => gamma = kappa_s; gamma=1 iff bulk/phase sector (Crew 5988A).")

print("\n== 2. Sun-limb deflection numeric check ==")
def deflection_arcsec(kappa, M, b):
    return 2 * kappa * G * M / (b * c**2) * ARCSEC

# numeric integral of grad_perp ln n along straight ray, n=1+k GM/(r c^2)
def deflection_numeric(k, M, b):
    # substitute z = b tan t; integrand -> (k GM/(b c^2)) cos t
    N = 200000
    lo, hi = -math.pi / 2, math.pi / 2
    h = (hi - lo) / N
    tot = 0.0
    for i in range(N + 1):
        t = lo + i * h
        w = 1 if 0 < i < N else 0.5
        tot += w * math.cos(t)
    return k * G * M / (b * c**2) * tot * h * ARCSEC

for kappa in (0.0, 1.0, 1.75, 2.0, 2.5):
    print(f"  kappa={kappa:4.2f}  theta={deflection_arcsec(kappa, M_sun, R_sun):.4f} arcsec")
num = deflection_numeric(2.0, M_sun, R_sun)
closed = deflection_arcsec(2.0, M_sun, R_sun)
print(f"  integral check kappa=2: numeric {num:.6f} vs closed {closed:.6f} "
      f"ratio {num/closed:.12f}")
print("  anchored literature: GR 1.75 arcsec; VLBI gamma-1 ~ 1e-4 level;")
print("  Cassini gamma-1 = (2.1 +/- 2.3)e-5 (anchored, not derived here).")

print("\n== 3. Gravitational redshift (clock sector only, gamma-free) ==")
for name, M, R in [("Sun surface", M_sun, R_sun), ("Earth surface", M_earth, R_earth)]:
    z = G * M / (R * c**2)
    print(f"  {name:14s} z = GM/(Rc^2) = {z:.4e}  (equiv {z*c:.1f} m/s)")
print("  medium reading: tick stretch (1+s) => emitted freq / (1+s) => z=s.")
print("  anchored: solar z ~ 2.12e-6 measured; Pound-Rebka Earth tower z=gh/c^2.")

print("\n== 4. Shapiro delay (clock+ruler, proportional to 1+gamma) ==")
# One-way excess, superior conjunction, leading log term:
# dt = (1+gamma) (GM_sun/c^3) ln(4 r_e r_m / b^2), b = R_sun (grazing)
r_e, r_m = 1.000 * AU, 1.524 * AU
for gamma in (0.0, 0.75, 1.0, 1.5):
    dt = (1 + gamma) * G * M_sun / c**3 * math.log(4 * r_e * r_m / R_sun**2)
    print(f"  gamma={gamma:4.2f}  one-way excess = {dt*1e6:8.2f} microseconds")
print("  gamma=1 (bulk/phase) is the GR/Cassini-consistent value;")
print("  gamma=0 (clock only) gives exactly half: the missing-ruler failure.")

print("\n== 5. Newtonian limit ==")
# Slow particle: medium gradient acceleration a = -grad Phi, Phi = -GM/r
# (anchored profile). Check a at Earth surface and orbital speed identity.
a_earth = G * M_earth / R_earth**2
v_circ_au = math.sqrt(G * M_sun / AU)
print(f"  g_earth = GM/R^2 = {a_earth:.4f} m/s^2 (anchored ~9.80)")
print(f"  v_circ(1 AU) = sqrt(GM/r) = {v_circ_au/1000:.3f} km/s (anchored 29.78)")
print("  PPN geodesic slow-motion limit gives same a=-grad Phi with")
print("  Phi=-GM/r; medium must supply Phi profile via Poisson-type")
print("  coupling: ANCHORED/imported, not elastic-derived (5987A/5988B).")

print("\n== 6. Second order / beta honesty check ==")
# Exact isotropic GR index expansion (imported known result, for contrast):
# n = (1+s/2)^3/(1-s/2) = 1 + 2s + 7/4 s^2 + ...
# Linear medium bridge fixes only the 2s term; s^2 coefficient (hence PPN
# beta / perihelion) is NOT fixed by kappa_t, kappa_s linear premises.
s = 1e-6
n_exact = (1 + s / 2) ** 3 / (1 - s / 2)
coeff2 = (n_exact - 1 - 2 * s) / s**2
print(f"  GR exact isotropic n: s^2 coefficient -> {coeff2:.4f} (7/4=1.75)")
print("  linear medium: s^2 coefficient undetermined => beta not derived;")
print("  perihelion advance is beyond this bridge. Stated, not hidden.")

print("\n== 7. Units audit ==")
print("  s=GM/(rc^2): [m^3 kg^-1 s^-2 * kg / (m * m^2 s^-2)] = dimensionless OK")
print("  n, gamma, kappa dimensionless; theta rad; dt: GM/c^3 = seconds OK")
print("\nAll checks done. Nothing fitted; anchored inputs labeled in report.")
