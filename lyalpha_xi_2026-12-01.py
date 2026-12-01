#!/usr/bin/env python3
"""
LYMAN-ALPHA JEANS TEST — CPQR aether sound speed vs eBOSS DR14 Ly-alpha P(k).
Run 2026-12-01. Prints only, never writes a file.

DATA (real, published): Chabanier, Millea & Palanque-Delabrouille 2019
(MNRAS 489, 2247; arXiv:1905.08103), file dat/lya/DR14_pm3d_19kbins.txt
from github.com/marius311/mpk_compilation — the Ly-alpha-inferred linear
3D matter power spectrum P_m(k, z=0), 19 k-bins. Columns: k [Mpc^-1],
P(k) [(Mpc/h)^3], 1-sigma error. (Notebook confirms: plotted as
errorbar(k/h, Pk) with ylabel P_m(k) [(Mpc/h)^3]; theory compared as
h^3*Pkz[k,0].)

METHOD: CAMB linear P(k, z=0) (Planck 2018, same setup as Paper 5) times
the aether growth suppression R(k; c_a)^2, where R = T(k;c_a)/T_CDM(k)
from the Paper 4 Test 1 growth integrator (aether as a fluid with sound
speed c_a; baryons track the aether after recombination). Chi^2(c_a) =
sum[(P_data - P_CAMB*R^2)/sigma]^2 over the 19 points.

CORRECTION TO THE FRAMING (stated before running): the aether's Jeans
scale is NOT 1/xi. The fluid Jeans wavenumber is
  k_J = H*sqrt(3*Omega_m/2)/c_a   (set by the SOUND SPEED c_a),
which at z=0 is 1.49 Mpc^-1 for c_a = 31 km/s. The healing length enters
through the Bogoliubov dispersion omega^2 = c_s^2 k^2 + hbar^2 k^4/(4 m^2):
the quantum-pressure term takes over at k ~ sqrt(2)/xi — the
QUANTUM-PRESSURE crossover, not the Jeans scale. The two scales are
related through c_s and m but are NOT the same, and CPQR (an interacting
BEC with free g) has an extra degree of freedom that fuzzy DM lacks:
in FDM the Jeans scale is set by m alone; in CPQR it is set by c_a =
sqrt(g n/m), while xi = hbar/sqrt(2 m g n) is set by g and rho_a.
So this test constrains c_a — hence the PRODUCT m*xi = hbar/(sqrt(2)*c_a)
— NOT xi alone. A xi claim must go through the degeneracy with the
other bounds (m <~ 1 eV from the CMB; xi <~ 3 kpc from SPARC #16).
The quantum-pressure scale k_Q(m) = (16*pi*G*rho_a*m^2/hbar^2)^(1/4)
is computed below to show it sits far above the data range for every
m consistent with the bounds — i.e. 1/xi is NOT what this data probes.

PRE-REGISTERED BAR (before running):
- A c_a DETECTION (suppression measured) needs chi^2 improvement >= 9
  over CDM (c_a=0) at an interior c_a.
- A c_a BOUND: the 95% upper limit where chi^2 = chi^2_min + 3.84.
- If no c_a improves chi^2 by >= 9, report the bound only, and the
  m*xi hyperbola edge it implies. Do NOT call it a xi measurement.
"""
import sys, math
sys.path.insert(0, '/home/hatch/workspace/camb_venv/lib/python3.12/site-packages')
import camb
import numpy as np

# ---------- constants ----------
H0 = 67.4
H = H0 / 100.0
OM_M = 0.315
OM_L = 0.685
OM_B = 0.04924
OM_A = OM_M - OM_B
F_A = OM_A / OM_M
A_EQ = 1.0 / 3400.0
A_REC = 1.0 / 1090.0
G_SI = 6.67430e-11
HBAR = 1.054571817e-34
EV_KG = 1.78266192e-36
RHO_A = 2.26e-27  # kg/m^3, cosmological aether density (Paper 6)
MPC_M = 3.085677581e22

# ---------- Paper 4 growth machinery (copied, nsteps reduced) ----------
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

def grow(k, ca, nsteps=2000):
    a = A_EQ
    y = [a, 1.0]
    lna = math.log(a)
    dlna = (0.0 - lna) / nsteps
    for _ in range(nsteps):
        da = a * dlna
        y = rk4_step(a, y, da, k, ca)
        a = a * math.exp(dlna)
    return y[0]

def R_of_k(k_h, ca):
    """T(k;ca)/T_CDM(k), normalized at k=0.001 h/Mpc. k_h in h/Mpc."""
    if ca == 0.0:
        return 1.0
    d = grow(k_h, ca)
    d0 = grow(k_h, 0.0)
    n = grow(0.001, ca)
    n0 = grow(0.001, 0.0)
    return (d / n) / (d0 / n0)

# ---------- load the Ly-alpha table ----------
rows = []
with open('/home/hatch/workspace/theory/lyalpha/DR14_pm3d_19kbins.txt') as f:
    for line in f:
        s = line.strip()
        if not s:
            continue
        k_mpc, P, sig = [float(x) for x in s.split()]
        rows.append((k_mpc, P, sig))
print("Ly-alpha points loaded:", len(rows), " k range %.3f-%.3f Mpc^-1" % (rows[0][0], rows[-1][0]))

# ---------- CAMB linear P(k, z=0) ----------
pars = camb.CAMBparams()
pars.set_cosmology(H0=67.4, ombh2=0.02237, omch2=0.1200, mnu=0.06, omk=0, tau=0.054)
pars.InitPower.set_params(As=2.1e-9, ns=0.965)
pars.set_matter_power(redshifts=[0.0], kmax=10.0)
results = camb.get_results(pars)
kh, z, Pk = results.get_matter_power_spectrum(minkh=1e-3, maxkh=10.0, npoints=800)
Pk0 = Pk[0]
logkh = np.log(kh)
logPk = np.log(Pk0)

def P_camb(k_mpc):
    """CAMB linear P(k,z=0) in (Mpc/h)^3 at k in Mpc^-1."""
    k_h = k_mpc / H
    return float(np.exp(np.interp(np.log(k_h), logkh, logPk)))

# ---------- verification against Paper 4 Test 1 ----------
print("Check: T/T_CDM at k=0.2 h/Mpc, c_a=30 km/s (Paper 4: 0.997): %.4f" % R_of_k(0.2, 30.0))
print("Check: CAMB P(k=0.2 h/Mpc) (Paper 5: 1910): %.0f" % P_camb(0.2 * H))
print("Check: CAMB P(k=0.1 h/Mpc) (Paper 5: 5558): %.0f" % P_camb(0.1 * H))

# ---------- chi^2 scan over c_a ----------
CA_GRID = [0.0, 10.0, 20.0, 30.0, 50.0, 75.0, 100.0, 150.0, 200.0, 300.0, 500.0]
print()
print("c_a [km/s] | chi^2 (19 pts) | chi^2/dof | R(k=1 Mpc^-1) | R(k=2.5 Mpc^-1)")
chis = []
for ca in CA_GRID:
    chi2 = 0.0
    for k_mpc, P, sig in rows:
        k_h = k_mpc / H
        R = R_of_k(k_h, ca)
        Pm = P_camb(k_mpc) * R * R
        chi2 += ((P - Pm) / sig) ** 2
    R1 = R_of_k(1.0 / H, ca)
    R25 = R_of_k(2.5 / H, ca)
    chis.append((ca, chi2))
    print("c_a=%6.1f | chi^2=%8.2f | %5.2f | R(1)=%.4f | R(2.5)=%.4f" % (ca, chi2, chi2 / 19.0, R1, R25))

chi0 = chis[0][1]
best_ca, best_chi2 = min(chis, key=lambda t: t[1])
print()
print("CDM baseline (c_a=0): chi^2 = %.2f (19 pts, dof 19)" % chi0)
print("Best c_a: %.1f km/s, chi^2 = %.2f, improvement vs CDM: %.2f" % (best_ca, best_chi2, chi0 - best_chi2))
# 95% upper bound: chi^2 = chi^2_min + 3.84
lim = best_chi2 + 3.84
bound = None
for ca, chi2 in chis:
    if chi2 <= lim:
        bound = ca
print("95%% upper bound on c_a (chi^2 <= %.2f): c_a <= %.1f km/s" % (lim, bound if bound is not None else float('nan')))

# ---------- translation to the (m, xi) plane ----------
print()
print("--- Translation: m*xi = hbar/(sqrt(2)*c_a) ---")
for ca in [30.0, 50.0, 100.0, 150.0, 200.0, 300.0]:
    mxi = HBAR / (math.sqrt(2.0) * ca * 1000.0)  # kg*m
    mxi_ev_m = mxi / EV_KG  # eV*m
    print("c_a=%6.1f km/s -> m*xi >= %.3g eV*m  (if c_a is an upper bound, m*xi is a LOWER bound)" % (ca, mxi_ev_m))
if bound:
    mxi = HBAR / (math.sqrt(2.0) * bound * 1000.0) / EV_KG
    print("At the 95%% bound c_a <= %.0f: m*xi >= %.3g eV*m" % (bound, mxi))
    print("  with m <= 1 eV (CMB): xi >= %.3g m (%.3g mm)" % (mxi / 1.0, mxi * 1000.0))
    print("  with xi <= 3 kpc (SPARC #16): m >= %.3g eV" % (mxi / (3.0 * 3.085677581e19)))

# ---------- quantum-pressure scale vs the data range ----------
print()
print("--- Quantum-pressure scale k_Q(m) = (16*pi*G*rho_a*m^2/hbar^2)^(1/4) ---")
print("Data range: k <= 2.52 Mpc^-1. 1/xi for the Paper 6 cases:")
for m_ev, label in [(1.0, "m=1 eV"), (1.35e-3, "m=1.35e-3 eV (xi=1 m)"), (4.4e-23, "m=4.4e-23 eV (xi=1 kpc)"), (1e-21, "m=1e-21 eV (Lya FDM bound)")]:
    m_kg = m_ev * EV_KG
    kQ = (16 * math.pi * G_SI * RHO_A * m_kg**2 / HBAR**2) ** 0.25  # 1/m
    kQ_mpc = kQ * MPC_M  # Mpc^-1
    xi_m = 1.35e-3 / m_ev  # from m = 1.35e-3/xi[m] at c=31 km/s
    print("%s: k_Q = %.3g Mpc^-1 ; 1/xi = %.3g Mpc^-1" % (label, kQ_mpc, (1.0 / xi_m) * MPC_M))
print("If k_Q and 1/xi are both >> 2.52 Mpc^-1, the healing length is NOT what this data probes.")
print("VERDICT BAR: detection needs chi^2 improvement >= 9 at interior c_a;")
print("otherwise report the c_a bound and the m*xi edge only.")
