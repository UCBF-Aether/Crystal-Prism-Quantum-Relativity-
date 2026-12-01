#!/usr/bin/env python3
"""
K44 PHONON HUNT — 2026-12-01.
Question (TOMORROW_K44_2026-11-30.md): does the lattice-phonon K44 land on
the value that absorbs the G fudge 0.966535, so the fudge dissolves?

CORRECTION TO THE SPEC, derived analytically BEFORE this run (algebra in
the header, numbers verified by the script below):
  G = c^3 / (3*sqrt(5) * C44p * g * f),  C44p = K44 * S,  f = 0.966535.
  G depends on K44 and f ONLY through the product P = K44 * f.
  Current: P = 0.283 * 0.966535 = 0.27353.
  To remove the fudge (f -> 1) and keep G, need K44' = P = 0.27353.
  The spec's K44' = 0.283 / 0.966535 = 0.2928 is INVERTED: it gives
  P' = 0.2928, so G drops by 0.27353/0.2928 = 0.9341 (7.7% low).
  The Nov-30 "verified degeneracy" was wrong. Correct target: 0.27353.

PRE-REGISTERED BAR (before compute):
  PASS only if the bond-law/phonon K44 lands within 0.5% of 0.27353
  AND the route is non-circular (spring constant NOT taken from pinned C44).
  The circularity audit (§5) is part of the verdict, not an afterthought.

ROUTES (two independent ways to the same C44):
  A. Born / direct strain: FCC, NN central springs, k = S/a_SI^2.
     Analytic: C44 = k/A, C11 = 2k/A, C12 = k/A (ratio 2:1:1).
     Numerical: finite shear/uniaxial strain on the 12 NN vectors,
     full bond-law V(d), quadratic fit.
  B. Phonon sound velocity: dynamical matrix, [100] transverse branch,
     v_T^2 = k*A^2/(4*m0), C44 = rho * v_T^2. Numerical slope at small q.
"""
import math
import numpy as np

# ---------------- constants ----------------
a_SI = 1.3729e-15          # cubic cell edge (m)
S_MeV = 746.3              # bond-law scale (MeV)
m0 = 3.326e-28             # mass per atom (kg)
G_CODATA = 6.67430e-11
c = 299792458.0
phi = (1 + math.sqrt(5)) / 2
EV_J = 1.602176634e-19
E2_4PIEPS0 = 2.307e-28     # e^2/(4 pi eps0), J*m (script literal)
FUDGE = 0.966535
K44_LIT = 0.283
C44_PINNED = 4.6205e34     # measured/edge C44 (Pa)
C44_BREATHER = 4.6677e34   # K44=0.283 Coulomb chain C44 (Pa)

S_J = S_MeV * 1e6 * EV_J
k_SI = S_J / a_SI**2        # NN spring constant, J/m^2
n_SI = 4.0 / a_SI**3
coulomb_scale = (20**2) * E2_4PIEPS0 * n_SI**(4/3)   # Pa per unit K44
g_fac = (3 / phi) * (33 / (28 * phi))

def G_of(K44, fudge):
    C44p = K44 * coulomb_scale
    return c**3 / (3 * math.sqrt(5) * C44p * g_fac * fudge)

def pct(x):
    return abs(x - G_CODATA) / G_CODATA * 100

print("=" * 70)
print("§1  TARGET CORRECTION — the spec's 0.2928 is inverted")
print("=" * 70)
P = K44_LIT * FUDGE
print(f"  P = K44 * fudge = 0.283 * 0.966535 = {P:.5f}")
print(f"  Correct fudge-absorbing K44' = P = {P:.5f}")
print(f"  Spec's K44' = 0.283/0.966535 = {K44_LIT/FUDGE:.5f} (WRONG direction)")
for K44, f, label in [(K44_LIT, FUDGE, "current (0.283 + fudge)"),
                      (K44_LIT, 1.0, "0.283, no fudge"),
                      (P, 1.0, "0.27353, no fudge (correct absorb)"),
                      (K44_LIT/FUDGE, 1.0, "0.2928, no fudge (spec value)")]:
    G = G_of(K44, f)
    print(f"  G({label}) = {G:.4e}  ({pct(G):.2f}% off CODATA)")

print()
print("=" * 70)
print("§2  ROUTE A — Born / direct strain (analytic + numerical)")
print("=" * 70)
A = a_SI
# FCC NN vectors (cubic cell edge A)
NN = []
for s1 in (-1, 1):
    for s2 in (-1, 1):
        NN.append((0.0, s1*A/2, s2*A/2))
        NN.append((s1*A/2, 0.0, s2*A/2))
        NN.append((s1*A/2, s2*A/2, 0.0))
print(f"  NN bonds: {len(NN)}, NN distance = {A/math.sqrt(2):.4e} m")
print(f"  k = S/a^2 = {k_SI:.4e} N/m  (bond-law harmonic stiffness)")
C44_analytic = k_SI / A
C11_analytic = 2 * k_SI / A
C12_analytic = k_SI / A
print(f"  Analytic: C44 = k/A = {C44_analytic:.4e} Pa")
print(f"            C11 = 2k/A = {C11_analytic:.4e}, C12 = k/A = {C12_analytic:.4e}")
print(f"            ratio C11:C12:C44 = {C11_analytic/C44_analytic:.3f}:{C12_analytic/C44_analytic:.3f}:1"
      f" (audit A4 expects 2:1:1)")

# Numerical: full bond-law V(d), finite strain, quadratic fit.
# V(d) = 0.5 d^2 - (sqrt2/2) d^3 + d^4, d = bond-length change in units of a_SI.
def V_red(d):
    return 0.5*d*d - (math.sqrt(2)/2)*d**3 + d**4

def strain_energy(strain_fn, gammas):
    # energy density change per unit volume, per atom volume A^3/4,
    # bonds counted once per atom (12 NN / 2).
    out = []
    for g in gammas:
        dE = 0.0
        for R in NN:
            Rp = strain_fn(np.array(R, dtype=float), g)
            dl = np.linalg.norm(Rp) - np.linalg.norm(R)   # metres
            d = dl / a_SI                                  # lattice units
            dE += S_J * V_red(d)
        dE /= 2.0                       # each bond shared by 2 atoms
        out.append(dE / (A**3 / 4.0))   # J/m^3
    return np.array(out)

gammas = np.array([0.002, 0.004, 0.006, 0.008, 0.010])
# shear: x -> x + g*y ; C44 from (1/2) C44 g^2
E_shear = strain_energy(lambda R, g: R + np.array([g*R[1], 0.0, 0.0]), gammas)
C44_num = 2 * np.polyfit(gammas**2, E_shear, 1)[0]
# uniaxial x: C11 from (1/2) C11 e^2
E_uni = strain_energy(lambda R, g: R * np.array([1+g, 1.0, 1.0]), gammas)
C11_num = 2 * np.polyfit(gammas**2, E_uni, 1)[0]
# biaxial x+y: C11+C12 from (C11+C12) e^2 — fit quad+cubic+const, the V(d)
# cubic term biases a pure quadratic fit here (it cancels for shear).
# Design [eps^2, eps^3, 1]; the eps^2 coefficient is C11+C12.
E_bi = strain_energy(lambda R, g: R * np.array([1+g, 1+g, 1.0]), gammas)
M = np.column_stack([gammas**2, gammas**3, np.ones_like(gammas)])
C11pC12_num = np.linalg.lstsq(M, E_bi, rcond=None)[0][0]
C12_num = C11pC12_num - C11_num
print(f"  Numerical (full V, quad fit): C44 = {C44_num:.4e} Pa")
print(f"            C11 = {C11_num:.4e} Pa, C12 = {C12_num:.4e} Pa")
print(f"            ratio = {C11_num/C44_num:.3f}:{C12_num/C44_num:.3f}:1")
print(f"            C44 num vs analytic: {(C44_num/C44_analytic-1)*100:+.3f}%")

print()
print("=" * 70)
print("§3  ROUTE B — phonon sound velocity ([100] transverse)")
print("=" * 70)
# Dynamical matrix, NN springs, wavevector q along x, transverse (y) branch.
# D_yy(q) = (k/m) * sum_R (1-cos(q.R)) * (Rhat_y)^2 ; slope -> v_T^2.
def Dyy(q):
    s = 0.0
    for R in NN:
        Rv = np.array(R, dtype=float)
        nrm = np.linalg.norm(Rv)
        Rh = Rv / nrm
        s += (1 - math.cos(q * Rv[0])) * Rh[1]**2
    return (k_SI / m0) * s

qs = np.array([1e12, 2e12, 3e12, 4e12, 5e12])  # 1/m; q*A ~ 1e-3..7e-3 << 1,
# but (q*A)^2/2 ~ 1e-6, well above float64 eps (earlier 1e6..5e6 underflowed 1-cos to 0)
w2 = np.array([Dyy(q) for q in qs])
vT2 = np.polyfit(qs**2, w2, 1)[0]
rho = m0 / (A**3 / 4.0)
C44_ph = rho * vT2
print(f"  v_T^2 = {vT2:.4e} (m/s)^2, v_T = {math.sqrt(vT2):.3e} m/s")
print(f"  rho = {rho:.4e} kg/m^3")
print(f"  C44 = rho*v_T^2 = {C44_ph:.4e} Pa")
print(f"  vs analytic: {(C44_ph/C44_analytic-1)*100:+.3f}%")
print(f"  analytic v_T^2 = k*A^2/(4m) = {k_SI*A*A/(4*m0):.4e}")

print()
print("=" * 70)
print("§4  K44 FROM THE BOND LAW")
print("=" * 70)
C44_bond = C44_analytic
K44_bond = C44_bond / coulomb_scale
print(f"  C44 (bond law) = {C44_bond:.4e} Pa")
print(f"  Coulomb scale 400*2.307e-28*n^(4/3) = {coulomb_scale:.4e} Pa")
print(f"  K44 (bond law) = {K44_bond:.5f}")
print(f"  vs literal 0.283: {(K44_bond/K44_LIT-1)*100:+.2f}%")
print(f"  vs CORRECT target {P:.5f}: {(K44_bond/P-1)*100:+.2f}%  (bar: within 0.5%)")
print(f"  vs SPEC target 0.2928: {(K44_bond/(K44_LIT/FUDGE)-1)*100:+.2f}%  (spec target is wrong)")
print(f"  K44 (bond law) from numerical C44: {C44_num/coulomb_scale:.5f}")
print(f"  K44 (bond law) from phonon C44:  {C44_ph/coulomb_scale:.5f}")

print()
print("=" * 70)
print("§5  CIRCULARITY AUDIT — where does S = 746.3 MeV come from?")
print("=" * 70)
S_from_pinned = C44_PINNED * a_SI**3 / (1e6 * EV_J)
print(f"  S implied by pinned C44: C44*a^3 = {S_from_pinned:.2f} MeV")
print(f"  Bond-law S used: {S_MeV} MeV  (difference {(S_MeV/S_from_pinned-1)*100:+.3f}%)")
print("  bond_law_audit_2026-10-29.py header: 'k = C44*a = 6.34e19 N/m,")
print("  task number' — the spring constant is TAKEN FROM pinned C44.")
print("  So C44(bond law) = k/A = (C44_pinned*a)/a = C44_pinned, by construction.")
print("  The route returns its input. It cannot adjudicate K44.")
print(f"  k from pinned C44: {C44_PINNED*a_SI:.4e} N/m vs k used: {k_SI:.4e} N/m")

print()
print("=" * 70)
print("§6  G TABLE — what each K44 does (fudge kept vs removed)")
print("=" * 70)
for K44, f, label in [(K44_LIT, FUDGE, "literal 0.283 + fudge (current)"),
                      (K44_LIT, 1.0, "literal 0.283, no fudge"),
                      (K44_bond, FUDGE, "bond-law 0.2802 + fudge"),
                      (K44_bond, 1.0, "bond-law 0.2802, no fudge"),
                      (P, 1.0, "correct target 0.27353, no fudge")]:
    G = G_of(K44, f)
    print(f"  G({label}) = {G:.4e}  ({pct(G):.2f}% off CODATA)")

print()
print("=" * 70)
print("VERDICT")
print("=" * 70)
ok_target = abs(K44_bond / P - 1) < 0.005
print(f"  (1) Target correction: spec's 0.2928 is INVERTED. Correct: {P:.5f}.")
print(f"      The Nov-30 'verified degeneracy' was wrong — owned here.")
print(f"  (2) Bond-law K44 = {K44_bond:.4f}, {(K44_bond/P-1)*100:+.2f}% from the")
print(f"      correct target — FAILS the 0.5% bar. (It is 4.3% from the")
print(f"      spec's wrong target, which is now moot.)")
print(f"  (3) Circularity: k is taken from pinned C44 (audit header).")
print(f"      The bond-law route returns its input and cannot adjudicate.")
print(f"  (4) Ewald/phonon-dispersion route: still no specification")
print(f"      (Oct-29 adjudication FP-B BLOCKED). Not computable without")
print(f"      inventing one, which FP2 forbids.")
print(f"  (5) Note, not a win: bond-law K44 + fudge gives G 0.23% off,")
print(f"      but that only shuffles the 1.02% edge-vs-breather C44")
print(f"      dispute, which the adjudication left unresolved.")
print(f"  VERDICT: FAIL — the fudge does NOT dissolve into the bond-law")
print(f"  phonon factor. G-factor 0.966535 stays OPEN. K44 ab-initio stays OPEN.")
print(f"  The 1-1/sqrt(2)=0.29289 'candidate' is dead twice over: it matched")
print(f"  the WRONG target, and it has no mechanism.")
