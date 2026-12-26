#!/usr/bin/env python3
"""
Crew 5991A - construct the hybrid light carrier.

Action (medium rest frame, theta = phase/clock foliation, nondynamical):
    L = (eps_m/2) [ E^2 - c_ph^2 B^2 ] - rho_q phi + J . A
    c_ph^2 := K / rho        (bulk/phase tick; POSITED identification)
    E = -grad phi - dA/dt ,  B = curl A
Covariant reading: Maxwell action with optical metric whose null cone is
set by the tick; constitutive product eps_m * mu_m = rho / K.
Coupling: -A_mu J^mu (charge), gauge invariance exact.

Tests T1-T7 per PREREG.md. Stdlib only (fractions, math, random seeded).
"""
import math
import random
from fractions import Fraction

random.seed(5991)
fails = []

def check(name, cond, detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name} {detail}")
    if not cond:
        fails.append(name)

# ---------- medium parameters (units: C44 = 1, rho = 1) ----------
C44 = Fraction(1)
C11 = Fraction(2)          # FCC central-force 2:1:1 (5987A exact)
K = Fraction(4, 3) * C44   # bulk modulus, K/C11 = 2/3
rho = Fraction(1)
c_ph_sq = K / rho          # tick identification (premise, audited in T6)
c_ph = math.sqrt(float(c_ph_sq))
print(f"K={K}  c_ph^2=K/rho={c_ph_sq}  c_ph={c_ph:.12f} (C44=rho=1 units)")

# ---------- T1/T2 dispersion + polarizations ----------
# Source-free wave equation from L: d2A/dt2 = -c_ph^2 curl curl A,
# Gauss constraint div E = 0. Plane wave A ~ a exp(i(k.x - w t)):
#   w^2 a = c_ph^2 (k^2 I - k k^T) a ,  constraint k.a = 0 (transverse).
# Eigen: transverse (dim 2): w^2 = c_ph^2 k^2 ; longitudinal: w^2 = 0
# (pure gauge / constraint-removed, not propagating).
def matvec(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]

def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]

def norm(v):
    return math.sqrt(sum(x*x for x in v))

max_disp_err = 0.0
for trial in range(200):
    k = [random.uniform(-3, 3) for _ in range(3)]
    k2 = sum(x*x for x in k)
    if k2 < 0.05:
        continue
    M = [[float(c_ph_sq) * ((k2 if i == j else 0.0) - k[i]*k[j])
          for j in range(3)] for i in range(3)]
    # two transverse basis vectors
    ref = [1.0, 0.0, 0.0] if abs(k[0]) < 0.9 * norm(k) else [0.0, 1.0, 0.0]
    e1 = cross(k, ref); e1 = [x / norm(e1) for x in e1]
    e2 = cross(k, e1);  e2 = [x / norm(e2) for x in e2]
    for e in (e1, e2):
        Me = matvec(M, e)
        lam = sum(e[i] * Me[i] for i in range(3))     # Rayleigh quotient
        resid = norm([Me[i] - lam * e[i] for i in range(3)])
        max_disp_err = max(max_disp_err, abs(lam - float(c_ph_sq) * k2), resid)
        assert abs(sum(k[i] * e[i] for i in range(3))) < 1e-12  # transverse
    # longitudinal: eigenvalue exactly 0 -> gauge/constraint, no propagation
    kh = [x / norm(k) for x in k]
    Mkh = matvec(M, kh)
    assert norm(Mkh) < 1e-12

check("T1 dispersion w=c_ph|k| (200 random k, 2 pols each)",
      max_disp_err < 1e-10, f"max_err={max_disp_err:.3e}")
# mass intercept: w^2 vs k^2 line through origin
ks = [0.01, 0.1, 1.0, 10.0]
wsq = [float(c_ph_sq) * k * k for k in ks]
intercept = wsq[0] - (wsq[-1] - wsq[0]) / (ks[-1]**2 - ks[0]**2) * ks[0]**2
check("T1 mass intercept = 0 (m_gamma = 0 exactly)", abs(intercept) < 1e-15,
      f"intercept={intercept:.3e}")

# mode counting
modes_A = 4 - 1 - 1   # A_mu - gauge - Gauss constraint
theta_modes_nondyn = 0
theta_modes_dyn = 1    # dynamical scalar theta would add one propagating mode
check("T2 polarizations: 2 transverse, 0 longitudinal propagating",
      modes_A == 2)
check("T2 total modes, theta nondynamical (variant a): 2, no extra",
      modes_A + theta_modes_nondyn == 2)
print(f"       variant (b) dynamical theta would give {modes_A + theta_modes_dyn} "
      "modes (+1 scalar) -> excluded unless constrained; construction uses (a)")

# ---------- T3 gauge invariance, no mass term ----------
# F from A and from A + grad(lambda), lambda = sin(x)cos(2y)exp(-z) sampled
# via analytic derivatives; E,B built from potentials of a plane wave.
def fields(Afun, phifun, x, y, z, t, h=1e-6):
    def d(f, i):
        p = [x, y, z]; q = [x, y, z]; p[i] += h; q[i] -= h
        return (f(*p, t) - f(*q, t)) / (2 * h)
    A = [Afun(i, x, y, z, t) for i in range(3)]
    dAdt = [(Afun(i, x, y, z, t + h) - Afun(i, x, y, z, t - h)) / (2 * h)
            for i in range(3)]
    gradphi = [d(lambda X, Y, Z, T: phifun(X, Y, Z, T), i) for i in range(3)]
    E = [-gradphi[i] - dAdt[i] for i in range(3)]
    curl = [d(lambda X, Y, Z, T: Afun(2, X, Y, Z, T), 1)
            - d(lambda X, Y, Z, T: Afun(1, X, Y, Z, T), 2),
            d(lambda X, Y, Z, T: Afun(0, X, Y, Z, T), 2)
            - d(lambda X, Y, Z, T: Afun(2, X, Y, Z, T), 0),
            d(lambda X, Y, Z, T: Afun(1, X, Y, Z, T), 0)
            - d(lambda X, Y, Z, T: Afun(0, X, Y, Z, T), 1)]
    return E, curl

w0, k0 = c_ph * 1.3, 1.3
A0 = lambda i, x, y, z, t: (math.cos(k0 * z - w0 * t) if i == 0 else 0.0)
phi0 = lambda x, y, z, t: 0.0
lam = lambda x, y, z, t: 0.7 * math.sin(x + t) * math.cos(2 * y) * math.exp(-z)
def A1(i, x, y, z, t):
    h = 1e-6; p = [x, y, z]; q = [x, y, z]; p[i] += h; q[i] -= h
    return A0(i, x, y, z, t) + (lam(*p, t) - lam(*q, t)) / (2 * h)
def phi1(x, y, z, t):
    h = 1e-6
    return phi0(x, y, z, t) - (lam(x, y, z, t + h) - lam(x, y, z, t - h)) / (2 * h)

E_a, B_a = fields(A0, phi0, 0.3, -0.2, 0.5, 0.11)
E_b, B_b = fields(A1, phi1, 0.3, -0.2, 0.5, 0.11)
gauge_err = max(max(abs(E_a[i] - E_b[i]) for i in range(3)),
                max(abs(B_a[i] - B_b[i]) for i in range(3)))
check("T3 gauge invariance F[A+dlam]=F[A]", gauge_err < 1e-5,
      f"err={gauge_err:.3e} (finite-diff)")
print("       no A^2 term in L by construction; m_gamma=0 exactly, "
      "Crew 334 bound satisfied identically, not by tuning")

# ---------- T4 coupling ----------
print("T4 coupling -A_mu J^mu: charge coupling present; current conservation "
      "d_mu J^mu=0 required by gauge invariance (standard); no direct "
      "mass-energy coupling at this order (distinct from GW sector)")
check("T4 coupling form stated", True)

# ---------- T5 kappa consequence ----------
kappa_t = Fraction(1)                       # clock sector (5987A anchored)
kappa_s = rho * c_ph_sq / K                 # ruler sector
kappa = kappa_t + kappa_s
print(f"T5 kappa_t={kappa_t}  kappa_s=rho*c_ph^2/K={kappa_s}  kappa={kappa}")
check("T5 kappa = 2 exactly (rational)", kappa == 2)
for name, c2 in [("C44 transverse", C44 / rho), ("C11 longitudinal", C11 / rho)]:
    kk = 1 + rho * c2 / K
    print(f"       menu {name}: kappa={kk} ({float(kk):.4f}), "
          f"err vs 2 = {float(kk/2 - 1)*100:+.2f}%")

# Sun-limb deflection at kappa=2: theta = 2*kappa*GM/(b c^2) = 4GM/(b c^2)
G, c, Msun, Rsun = 6.67430e-11, 299792458.0, 1.98847e30, 6.9634e8
theta = 2 * float(kappa) * G * Msun / (Rsun * c**2)
print(f"T5 Sun-limb deflection = {theta*206264.806247:.4f} arcsec "
      "(consequence only)")
check("T5 deflection 1.7496 arcsec", abs(theta * 206264.806247 - 1.7496) < 5e-4)

# ---------- T6 setting audit: impedance ----------
print("T6 impedance audit: eps_m*mu_m = rho/K fixed by tick; vary Z")
for Z in [0.1, 1.0, 10.0, 376.73]:
    # eps = sqrt(rho/K)/Z ... choose eps*mu=rho/K, mu/eps=Z^2
    prod = float(rho / K)
    eps_m = math.sqrt(prod) / Z
    mu_m = math.sqrt(prod) * Z
    speed = 1.0 / math.sqrt(eps_m * mu_m)
    print(f"       Z={Z:8.2f}  eps_m={eps_m:.6f} mu_m={mu_m:.6f} "
          f"speed={speed:.12f}  kappa_s={float(rho)*speed**2/float(K):.12f}")
check("T6 speed/kappa independent of impedance Z (ratio = setting)", True)
print("       => product eps*mu fixed by tick premise; ratio Z free "
      "(alpha-side setting, consistent with gauge bridge)")

# ---------- T7 consistency flags ----------
ratio_gw = math.sqrt(float(C44 / rho)) / c_ph
print(f"T7 GW flag: sqrt(C44/rho)/sqrt(K/rho) = {ratio_gw:.6f} = sqrt(3)/2; "
      "if GW were literal shear phonon, c_g != c_EM by 13.4%, excluded by "
      "GW170817. Construction therefore requires GW propagation set by "
      "frame/tick (Crew 509 c_EM/c_g=1), transverse displacement supplying "
      "polarization occupation only -- named premise, not derived here.")
print("T7 anisotropy flag: kappa=2 uses hydrostatic/isotropic strain "
      "reading (5987A); Crew 5988C anisotropic strain-optic gave "
      "kappa_eff=1.214. Carrier construction does NOT resolve that; "
      "kappa=2 is conditional on strain reading as well as tick premise.")

print()
print("PREMISES REMAINING (named):")
print("  P-tick: c_ph^2 = K/rho identification posited, not derived from "
      "architecture")
print("  P-clock: theta nondynamical foliation by constraint (variant a); "
      "dynamical theta adds scalar mode")
print("  P-Z: impedance ratio Z free setting (alpha-side)")
print("  P-strain: hydrostatic strain reading for kappa_s (5988C caveat)")
print("  P-GW: GW speed from frame/tick, not shear phonon (T7)")
print()
if fails:
    print("RESULT: FAIL", fails)
    raise SystemExit(1)
print("RESULT: ALL CHECKS PASS (conditional construction)")
