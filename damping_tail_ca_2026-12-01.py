#!/usr/bin/env python3
"""
CMB DAMPING TAIL TEST — CPQR aether sound speed c_a at recombination (z~1100)
vs the Lyman-alpha bound (c_a <= 14 km/s at z~3).
Run 2026-12-01. Prints only, never writes a file.

QUESTION: can the Planck damping tail (l > 1000) measure c_a at z~1100,
and so test whether c_a (hence g) is redshift-dependent?

METHOD: the Paper 4 growth machinery (same integrator as the Lyman-alpha
test, validated: T/T_CDM = 0.997 at k=0.2 h/Mpc for c_a=30), but the growth
is integrated only to recombination (a = A_REC = 1/1090) instead of z=0,
giving R_rec(k; c_a) = T(k;c_a)/T_CDM(k) at the epoch that sources the
damping tail. The temperature C_l at high l is driven by the gravitational
potentials at recombination, so to first order
  C_l(c_a)/C_l(0) ~= R_rec(k = l/chi_*, c_a)^2,
with chi_* the comoving distance to last scattering (from CAMB).
CAMB (Paper 5 setup) gives the baseline C_l and chi_*.

KEY PHYSICS (stated before running): the aether Jeans scale is
k_J(a) = a*H(a)*sqrt(1.5*Omega_m(a))/c_a. It EVOLVES: k_J ~ a^(-1/2) in
matter domination, so k_J is LARGER at high z (k_J ~ 100 Mpc^-1 at
z=1100 for c_a=14) than at low z (k_J ~ 6.6 Mpc^-1 at z=3). The CMB
damping tail probes k = l/chi_* ~ 0.07-0.22 Mpc^-1 — FAR below k_J at
recombination for any allowed c_a. The suppression there is expected
to be tiny. Lyman-alpha (k up to 2.5 Mpc^-1 at z~3) probes much closer
to k_J, which is why it bounds c_a at 14 km/s. This run quantifies
exactly how much weaker the damping tail is.

PRE-REGISTERED BAR (before running):
- A damping-tail MEASUREMENT of c_a needs |dC_l/C_l| >= 1% at l~2000
  (Planck's effective precision on the damping tail, conservative)
  for some c_a <= 14 km/s (the Lyman-alpha bound).
- Otherwise report the damping-tail SENSITIVITY: the c_a that gives a
  1% effect at l=2000. That is the bound the damping tail can set on
  c_a(z~1100). If it is >> 14 km/s, the damping tail does NOT beat
  Lyman-alpha and CANNOT test the redshift dependence at the level
  needed. Report that plainly.
- The redshift-dependence bound: c_a(z~1100) <= sensitivity, combined
  with c_a(z~3) <= 14, bounds g(z=1100)/g(z=3) <= (sensitivity/14)^2.

APPROXIMATIONS (stated, not hidden):
- The Paper 4 integrator omits radiation in H(a) (E^2 = Om_m a^-3 +
  Om_L). At z=1100 radiation is ~30% of matter, so H (and k_J) at
  recombination are underestimated by ~15%. The conclusion (effect
  << Planck precision) is robust to this; the sensitivity number
  carries ~15% systematic.
- C_l ratio ~= R_rec^2 is a first-order (potential-driven) estimate,
  good to ~10-20% for the SIZE of the effect. A full fit would need
  CAMB's CDM equations modified with a pressure term; that is only
  worth doing if this estimate shows a detectable effect.
"""
import sys, math
sys.path.insert(0, '/home/hatch/workspace/camb_venv/lib/python3.12/site-packages')
import camb
import numpy as np

# ---------- constants (same as Paper 4 / Lyman-alpha) ----------
H0 = 67.4
H = H0 / 100.0
OM_M = 0.315
OM_L = 0.685
OM_B = 0.04924
OM_A = OM_M - OM_B
F_A = OM_A / OM_M
A_EQ = 1.0 / 3400.0
A_REC = 1.0 / 1090.0
MPC_M = 3.085677581e22

# ---------- Paper 4 growth machinery, end scale factor parametrised ----------
def E_of_a(a):
    return math.sqrt(OM_M * a**-3 + OM_L)

def H_of_a(a):
    return H0 * E_of_a(a)

def dlnH_da(a):
    E2 = OM_M * a**-3 + OM_L
    dE2 = -3.0 * OM_M * a**-4
    return 0.5 * dE2 / E2

def Om_m_of_a(a):
    return OM_M * a**-3 / E_of_a(a)**2

def f_of_a(a):
    return F_A if a < A_REC else 1.0

def growth_rhs(a, y, k, ca):
    d, dd = y
    Hh = H_of_a(a)
    k_mpc = k * H
    press = (ca * k_mpc / (a * a * Hh)) ** 2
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
    return [y[i] + (da / 6.0) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(2)]

def grow_to(k, ca, a_end, nsteps=2000):
    a = A_EQ
    y = [a, 1.0]
    lna = math.log(a)
    dlna = (math.log(a_end) - lna) / nsteps
    for _ in range(nsteps):
        da = a * dlna
        y = rk4_step(a, y, da, k, ca)
        a = a * math.exp(dlna)
    return y[0]

def R_rec(k_h, ca):
    """T(k;ca)/T_CDM(k) AT RECOMBINATION, normalized at k=0.001 h/Mpc. k_h in h/Mpc."""
    if ca == 0.0:
        return 1.0
    d = grow_to(k_h, ca, A_REC)
    d0 = grow_to(k_h, 0.0, A_REC)
    n = grow_to(0.001, ca, A_REC)
    n0 = grow_to(0.001, 0.0, A_REC)
    return (d / n) / (d0 / n0)

def k_J_mpc(a, ca):
    """Aether Jeans wavenumber (comoving, Mpc^-1) at scale factor a."""
    Hh = H_of_a(a)
    return a * Hh * math.sqrt(1.5 * Om_m_of_a(a)) / ca

# ---------- verification: reproduce the Paper 4 / Lyman-alpha checks ----------
print("Check: R_rec at k=0.2 h/Mpc, c_a=30 (Paper 4 z=0 value was 0.997;")
print("  at recombination the suppression must be SMALLER, since k_J is larger): %.4f" % R_rec(0.2, 30.0))
print("Check: k_J at z=1100, c_a=14 km/s (expect ~100 Mpc^-1): %.1f Mpc^-1" % k_J_mpc(A_REC, 14.0))
print("Check: k_J at z=3,    c_a=14 km/s (expect ~6.6 Mpc^-1):  %.2f Mpc^-1" % k_J_mpc(0.25, 14.0))
print("Check: k_J at z=1100, c_a=31 km/s (expect ~45 Mpc^-1):  %.1f Mpc^-1" % k_J_mpc(A_REC, 31.0))

# ---------- CAMB baseline: C_l and chi_* ----------
pars = camb.CAMBparams()
pars.set_cosmology(H0=67.4, ombh2=0.02237, omch2=0.1200, mnu=0.06, omk=0, tau=0.054)
pars.InitPower.set_params(As=2.1e-9, ns=0.965)
pars.set_for_lmax(3000, lens_potential_accuracy=0)
pars.set_matter_power(redshifts=[0.0], kmax=10.0)
results = camb.get_results(pars)
powers = results.get_cmb_power_spectra(pars, CMB_unit='muK')
Cl_TT = powers['total'][:, 0]  # D_l = l(l+1)C_l/2pi in muK^2, index = l
chi_star = float(results.comoving_radial_distance(1090.0))
print()
print("CAMB baseline: chi_* (z=1090) = %.0f Mpc" % chi_star)
print("Baseline D_l (muK^2): l=1000: %.0f  l=1500: %.0f  l=2000: %.0f  l=2500: %.0f  l=3000: %.0f"
      % (Cl_TT[1000], Cl_TT[1500], Cl_TT[2000], Cl_TT[2500], Cl_TT[3000]))

# ---------- the damping-tail suppression ----------
LS = [1000, 1500, 2000, 2500, 3000]
CA_GRID = [14.0, 31.0, 100.0, 300.0, 1000.0, 3000.0, 7700.0]
print()
print("Damping-tail suppression: dC_l/C_l ~= R_rec(k=l/chi_*)^2 - 1")
print("k probed: l=1000 -> %.3f Mpc^-1 ; l=2000 -> %.3f ; l=3000 -> %.3f"
      % (1000.0 / chi_star, 2000.0 / chi_star, 3000.0 / chi_star))
print()
print("c_a [km/s] | k_J(z=1100) [Mpc^-1] | dC_l/C_l at l=1000 | l=1500 | l=2000 | l=2500 | l=3000")
for ca in CA_GRID:
    kJ = k_J_mpc(A_REC, ca)
    row = []
    for l in LS:
        k_mpc = l / chi_star
        R = R_rec(k_mpc / H, ca)
        row.append(R * R - 1.0)
    print("c_a=%7.1f | %8.2f | %+9.5f | %+9.5f | %+9.5f | %+9.5f | %+9.5f"
          % (ca, kJ, row[0], row[1], row[2], row[3], row[4]))

# ---------- sensitivity: the c_a that gives a 1% effect at l=2000 ----------
print()
print("--- Sensitivity: c_a giving |dC_l/C_l| = 1% at l=2000 (Planck detection threshold) ---")
def dCl_at_2000(ca):
    k_mpc = 2000.0 / chi_star
    R = R_rec(k_mpc / H, ca)
    return R * R - 1.0
lo, hi = 14.0, 50000.0
for _ in range(40):
    mid = math.sqrt(lo * hi)
    if abs(dCl_at_2000(mid)) < 0.01:
        lo = mid
    else:
        hi = mid
sens = math.sqrt(lo * hi)
print("Damping-tail sensitivity: c_a ~ %.0f km/s gives a 1%% effect at l=2000" % sens)
print("  (dC_l/C_l at c_a=14: %+.5f ; at c_a=31: %+.5f ; at c_a=%.0f: %+.5f)"
      % (dCl_at_2000(14.0), dCl_at_2000(31.0), sens, dCl_at_2000(sens)))
print("  vs Lyman-alpha bound: c_a <= 14 km/s  ->  damping tail is %.0fx WEAKER" % (sens / 14.0))
print("  redshift-dependence bound: g(z=1100)/g(z=3) <= (%.0f/14)^2 = %.0f" % (sens, (sens / 14.0) ** 2))
print("  (c_a ~ sqrt(g); a constant-c_a universe has c_a(z=1100) = c_a(z=3) <= 14,")
print("   which is %.0fx BELOW what the damping tail can see.)" % (sens / 14.0))

# ---------- why Lyman-alpha wins: the same R at z=3 vs z=1100 ----------
print()
print("--- Why Lyman-alpha wins: R(k) at the probed k, z=3 vs z=1100 ---")
def R_z0(k_h, ca):
    if ca == 0.0:
        return 1.0
    d = grow_to(k_h, ca, 1.0)
    d0 = grow_to(k_h, 0.0, 1.0)
    n = grow_to(0.001, ca, 1.0)
    n0 = grow_to(0.001, 0.0, 1.0)
    return (d / n) / (d0 / n0)
for ca in [14.0, 31.0]:
    print("c_a=%.0f: Lyman-alpha (k=2.5 Mpc^-1, z~3, R_z0): R=%.4f (suppression %.2f%%)"
          % (ca, R_z0(2.5 / H, ca), 100 * (1 - R_z0(2.5 / H, ca))))
    print("c_a=%.0f: Damping tail (k=0.145 Mpc^-1, z=1100, R_rec): R=%.5f (suppression %.4f%%)"
          % (ca, R_rec(0.145 / H, ca), 100 * (1 - R_rec(0.145 / H, ca))))
print()
print("VERDICT BAR: measurement needs |dC_l/C_l| >= 1% at l~2000 for c_a <= 14 km/s.")
print("Otherwise report the sensitivity as the bound and state plainly that the")
print("damping tail does not beat Lyman-alpha and cannot test the redshift")
print("dependence at the level needed.")
