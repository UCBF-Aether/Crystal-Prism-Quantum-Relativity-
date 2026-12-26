"""Crew 5990C: CPQR statistical vacuum -> thermodynamics bridge, numeric checks.
Stdlib only. Labels in REPORT.md; this script verifies the known-science end."""
import math

kB = 1.380649e-23      # J/K, SI exact by definition (SETTING/unit anchor)
hbar = 1.054571817e-34 # J s (SETTING: architecture gives modes, not quantum of action)
c = 299792458.0

def simpson(f, a, b, n=200000):
    h = (b - a) / n; s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(a + i * h)
    return s * h / 3

# 1) Phonon gas: 3 acoustic branches, DOS per branch V w^2/(2 pi^2 c_s^3).
# u = 3 * int hbar w * DOS/V / (exp(hbar w/kT)-1) dw ; substitute x=hbar w/kT
# u = 3 (kT)^4/(2 pi^2 hbar^3 c_s^3) * int x^3/(e^x-1) dx, int = pi^4/15
I3 = simpson(lambda x: x**3 / math.expm1(x) if x > 0 else 0.0, 0, 60, 60000)
print(f"int x^3/(e^x-1) = {I3:.10f}  pi^4/15 = {math.pi**4/15:.10f}  relerr {abs(I3-math.pi**4/15)/(math.pi**4/15):.2e}")
# coefficient: 3/(2pi^2)*pi^4/15 = pi^2/10  (photon 2 pol: pi^2/15)
print(f"phonon u coeff 3 branches = pi^2/10 = {math.pi**2/10:.6f}; photon 2 pol pi^2/15 = {math.pi**2/15:.6f}; ratio {1.5}")

# 2) CMB check at T=2.725 K (photon branch of the same mode counting, c_s=c, 2 pol)
T = 2.725
u = math.pi**2/15 * (kB*T)**4 / (hbar*c)**3
s = 4*u/(3*T)
n = 2*1.2020569/math.pi**2 * (kB*T/(hbar*c))**3  # zeta(3)
print(f"CMB u={u:.4e} J/m3 (known 4.17e-14), s={s:.4e} J/m3/K, n_gamma={n/1e6:.1f} /cm3 (known ~410)")

# 3) Temperature definition 1/T = dS/dE, phonon gas S=(4/3)a V T^3, E=a V T^4 (a=pi^2 kB^4/(10 hbar^3 cs^3))
cs = c  # sector speed is a SETTING (Crew 5988A); form independent of value
a = math.pi**2 * kB**4 / (10 * hbar**3 * cs**3)
for T in (1.0, 300.0):
    dS_dE = (4*a*T**2) / (4*a*T**3)  # (dS/dT)/(dE/dT)
    print(f"T={T}: 1/(dS/dE)={1/dS_dE:.6f} K  (identity check)")
    Cv = 4*a*T**3
    print(f"   Cv/V={Cv:.4e} J/m3/K, Cv ~ T^3 Debye; P=u/3 -> w=1/3 exactly")

# 4) Boltzmann weights from entropy maximization, two-level system numeric:
# maximize S=-kB sum p ln p s.t. sum p=1, sum p E = Ebar -> p ~ exp(-E/kT)
# verify: ratio p1/p0 = exp(-dE/kT) for dE=kB*300, T=300 -> e^-1
print(f"two-level p1/p0 = {math.exp(-1):.6f} = e^-1 (Boltzmann factor)")

# 5) Harmonic mode: mean energy hbar w/(e^{hbar w/kT}-1); equipartition limit kT, freeze-out
for x in (0.01, 1.0, 10.0):  # x = hbar w/kT
    print(f"hbar w/kT={x}: <E>/kT = {x/math.expm1(x):.6f} (equipartition=1, freeze-out->0)")

# 6) Where settings enter: Debye cutoff from lattice spacing a_lat (SETTING),
# T_D = hbar cs kD/kB, kD=(6 pi^2 / a_lat^3)^(1/3); zero-point density ~ hbar c/a^4
for a_lat in (1e-10, 1.616e-35):
    kD = (6*math.pi**2)**(1/3)/a_lat
    TD = hbar*c*kD/kB
    uzp = hbar*c/a_lat**4
    print(f"a={a_lat:.3g} m: T_D={TD:.3e} K, u_zp~{uzp:.3e} J/m3, u_zp/u_Lambda={uzp/5.25e-10:.3e}")
print("kB: converts dimensionless entropy ln(Omega) to J/K (unit setting).")
print("hbar: sets mode energy quantum hbar*w (action setting). Architecture")
print("supplies mode counting + dispersion form; neither value is derived here.")
