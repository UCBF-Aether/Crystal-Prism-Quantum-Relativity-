import math

# Crew 6006B: derive tick tracking Omega(z)=Omega0 E(z) and V constancy
# from medium dynamics. Honest audit: exact conditional routes, natural
# countermodels, underdetermination. No score fitting.

c = 299792458.0
G = 6.67430e-11
Mpc = 3.085677581e22
hbar = 1.0545718e-34
eV = 1.602176634e-19
kB = 1.380649e-23
a0 = 1.043442e-10
V = 234e3
Om = 0.3
Omega0 = a0 / V
tau = V / a0

def E(z):
    return math.sqrt(Om * (1 + z) ** 3 + 1 - Om)

def H0_si(h):
    return h * 1e3 / Mpc

print("== Scaffold identities: Omega0 is defined, not yet a physical tick ==")
print(f"Omega0=a0/V={Omega0:.6e} Hz; tau=V/a0={tau:.6e} s = {tau/3.15576e7/1e6:.2f} Myr")
for h in (67.4, 70.0):
    H0 = H0_si(h)
    print(f"H0={h}: beta=Omega0/H0={Omega0/H0:.3f}; alpha=V/c={V/c:.6e}; "
          f"alpha*beta=a0/(cH0)={a0/(c*H0):.6f}; 1/(2pi)={1/(2*math.pi):.6f}; "
          f"cH0/(2pi a0)={c*H0/(2*math.pi*a0):.4f}")
print("Tracking+Vconst is exactly alpha=V/c and beta=Omega/H both constant.")
print("Carrier Lagrangian (5991A) contains phase foliation/speed c_ph, no Omega0")
print("frequency term: identifying scaffold Omega0 with a medium tick is P-tick-id.")

print("\n== V constancy: microphysical formula and its epoch sensitivities ==")
m0 = 3.3258e-28
N_T = 374.6
g_FCC = 1.35047
N_coh = N_T * 2 * g_FCC
m_eff = m0 / N_coh
xi = 1.3729e-9
E0 = 144 * eV
V_micro = hbar / (m_eff * xi)
V_closed = N_coh * E0 / (m0 * c)  # using xi=hbar c/E0
print(f"N_coh={N_coh:.1f}; m_eff={m_eff:.4e} kg; xi={xi:.4e} m; hbar c/E0={hbar*c/E0:.4e} m")
print(f"V=hbar/(m_eff xi)={V_micro/1e3:.2f} km/s; closed N_coh E0/(m0 c)={V_closed/1e3:.2f} km/s")
print("log sensitivities: dlnV = dlnN_coh + dlnE0 - dlnm0 - dlmc (closed form).")
print("IF N_coh,E0,m0,c are epoch-independent settings, V const is exact.")
print("Medium dynamics stated so far does not prove that epoch-independence:")
print("E0(z) or N_coh(z) collective/coherence evolution gives V(z) with same local formula.")
for q in (-0.5, 0.0, 0.5, 1.0):
    print(f" countermodel V=V0 E(z)^{q:+.1f}: V(z=.89)/V0={E(0.89)**q:.3f}, V(z=2.3)/V0={E(2.3)**q:.3f}")
print(f"Elastic-speed reading V=f sqrt(K/rho): unfractioned w=(V/c)^2={(V/c)**2:.3e};")
print(" constant-w adiabatic medium gives constant sound speed, but phonon w=1/3")
print(f" gives c/sqrt3={c/math.sqrt(3)/1e3:.0f} km/s and strain w=-1 gives c: sector fraction f is extra.")

print("\n== Natural tick scalings vs required E(z) ==")
def p_eff_power(n, z):
    # Omega proportional (1+z)^n; p_eff=dlnOmega/dlnE
    dlnE_dln1pz = 1.5 * Om * (1 + z) ** 3 / E(z) ** 2
    return n / dlnE_dln1pz

def ricci_ratio(z):
    # R=6(Hdot+2H^2), flat LCDM: R/H0^2 = 3 Om(1+z)^3 + 12(1-Om) up to sign convention magnitude here
    R = 3 * Om * (1 + z) ** 3 + 12 * (1 - Om)
    R0 = 3 * Om + 12 * (1 - Om)
    return math.sqrt(R / R0)

models = [
    ("intrinsic oscillator / fixed gap", lambda z: 1.0, 0.0),
    ("comoving mode / thermal T", lambda z: 1 + z, 1.0),
    ("GP chemical potential, conserved n: mu~n", lambda z: (1 + z) ** 3, 3.0),
    ("horizon/tracking target", lambda z: E(z), None),
    ("Ricci coupling sqrt(R/R0)", ricci_ratio, None),
]
for name, fn, n in models:
    pe = "p=1 exact" if name.startswith("horizon") else (
        "era-dependent" if n is None else
        f"p_eff(z0/.89/2.3)={p_eff_power(n,0):.2f}/{p_eff_power(n,0.89):.2f}/{p_eff_power(n,2.3):.2f}")
    print(f"{name}: Omega ratio z=.89 {fn(0.89):.3f}, z=2.3 {fn(2.3):.3f}; {pe}")
print(f"required E(.89)={E(0.89):.3f}, E(2.3)={E(2.3):.3f}.")
print("Expanding oscillator theta''+3H theta'+omega0^2 theta=0 keeps adiabatic")
print("frequency omega0; H is damping, not a frequency-setting attractor to beta H.")
print("Conserved-density GP tick overshoots; intrinsic tick undershoots (p=0);")
print("comoving/thermal tick is (1+z), only accidentally p_eff~0.90 near z=.89.")

print("\n== Relaxation route: strongest conditional form, coefficients audited ==")
print("Strain lag eps_dot = H - Gamma eps, a0=A eps, Gamma,A,V fixed:")
print("steady a0=A H/Gamma, so a0(z)/a0=E(z) and Omega=a0/V tracks IF V const.")
print("Today fixes only A/Gamma=a0/H0. Source coefficient 1, A, Gamma are premises;")
print("no stated medium equation supplies eps, its H source, or A.")
H0 = H0_si(67.4)
for Gamma_over_H0 in (1, 10, Omega0 / H0, 1000):
    Gamma = Gamma_over_H0 * H0
    A = a0 * Gamma / H0
    print(f" Gamma/H0={Gamma_over_H0:.1f}: required A={A:.3e} m/s^2 = {A/a0:.1f} a0; "
          f"relaxation time={1/Gamma/3.15576e7/1e6:.1f} Myr")
print("Gamma=Omega0 is self-referential unless independently derived; then A=beta a0.")
print("Gamma=H0 gives A=a0 but lag is order unity (integrated below).")

# Integrate d eps/dln s = 1 - (Gamma/H) eps, s=1/(1+z), from s=0.01 to 1.
# eps normalized so steady today would be H0/Gamma; report eps/(H/Gamma).
def relaxation_ratio(z_target, Gamma_over_H0, eps_init_mode="steady"):
    s = 0.01
    z = 1 / s - 1
    Gamma = Gamma_over_H0  # in H0 units
    eps = E(z) / Gamma if eps_init_mode == "steady" else 0.0
    target_s = 1 / (1 + z_target)
    steps = 20000
    ds = (target_s - s) / steps
    for i in range(steps):
        def deriv(ss, ee):
            zz = 1 / ss - 1
            return (1 - (Gamma / E(zz)) * ee) / ss
        k1 = deriv(s, eps)
        k2 = deriv(s + ds / 2, eps + ds * k1 / 2)
        k3 = deriv(s + ds / 2, eps + ds * k2 / 2)
        k4 = deriv(s + ds, eps + ds * k3)
        eps += ds * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        s += ds
    return eps / (E(z_target) / Gamma)

for Gamma_over_H0 in (1, 10, Omega0 / H0, 1000):
    r89 = relaxation_ratio(0.89, Gamma_over_H0)
    r0 = relaxation_ratio(0.0, Gamma_over_H0)
    print(f" integrated Gamma/H0={Gamma_over_H0:.1f}: eps/steady z=.89 {r89:.4f}, z=0 {r0:.4f} "
          f"(lag {100*(1-r89):.2f}% at z=.89)")
print("Fast relaxation tracks; slow relaxation does not. Gamma value/mechanism is the setting.")
print("Maxwell reading eps_dot=H-Gamma eps is viscoelastic lag, not literal FCC strain:")
for Gamma_over_H0 in (1, 10, Omega0 / H0):
    eps0 = 1 / Gamma_over_H0
    K_req = 2 * (a0**2 / G) / eps0**2  # u=k a0^2/G with k=1, u=1/2 K eps^2
    print(f" Gamma/H0={Gamma_over_H0:.1f}: eps0={eps0:.4f}; K required for k=1 strain energy "
          f"{K_req:.3e} Pa, vs C44=4.6205e34 Pa (ratio {K_req/4.6205e34:.3e})")
print("So eps must be a soft collective/defect lag with its own modulus/viscosity,")
print("not C44 crystal strain; K, eta= K/Gamma, rho, length in A are extra premises.")

print("\n== Attractor-to-H route ==")
print("Omega_dot=-Gamma(Omega-beta H): tracking lag fraction ~ |Hdot|/(Gamma H)")
for z in (0, 0.89, 2.3):
    Omz = Om * (1 + z) ** 3 / E(z) ** 2
    lag_self = 1.5 * Omz * H0 * E(z) / Omega0  # Gamma=Omega0, if Omega tracks
    print(f" z={z}: Omega_m(z)={Omz:.3f}; lag if Gamma=Omega0 {100*lag_self:.3f}%; "
          f"lag if Gamma=H(z) {100*1.5*Omz:.1f}%")
print("Attractor works only after beta H target is inserted. beta=204 is not derived;")
print("free harmonic statistical vacuum has no such relaxation (5994C gamma=0 analogue).")

print("\n== Dimensional frequency audit: what medium scale equals Omega0? ==")
rho_crit = 3 * H0**2 / (8 * math.pi * G)
candidates = [
    ("H0", H0),
    ("H0/(2pi)", H0 / (2 * math.pi)),
    ("sqrt(G rho_crit)", math.sqrt(G * rho_crit)),
    ("c/xi_coh", c / xi),
    ("V/xi_coh", V / xi),
    ("kB T_CMB/hbar", kB * 2.725 / hbar),
    ("1/tau identity", 1 / tau),
]
for name, val in candidates:
    print(f" {name}: {val:.3e} Hz; ratio to Omega0 {val/Omega0:.3e}")
print("Only identity 1/tau and beta H0 (beta inserted) land on Omega0.")
print(f"Length V/Omega0=V^2/a0={V*V/a0:.3e} m = {V*V/a0/Mpc*1e3:.1f} kpc; tracking means")
print("this coherence length scales as H^-1 at fixed tiny fraction of Hubble radius: unforced.")
# Ricci coupling coefficient
R0_over_H02 = 3 * Om + 12 * (1 - Om)
xi_needed = Omega0**2 / (R0_over_H02 * H0**2)
print(f"Ricci tick Omega^2=xi_R R needs xi_R={xi_needed:.1f} today (conformal 1/6 gives "
      f"Omega/H0={math.sqrt(R0_over_H02/6):.3f}, not beta={Omega0/H0:.1f}); radiation R~0 breaks it.")

print("\n== Strain-energy tracker audit ==")
u_unit_k = a0**2 / G
rho_crit_c2 = rho_crit * c**2
for k in (1, math.pi):
    print(f" u=k a0^2/G, k={k:.3f}: u={k*u_unit_k:.3e} Pa; fraction of critical {k*u_unit_k/rho_crit_c2:.3f}")
print("u proportional H^2 is fixed critical fraction by definition. Constant-w medium")
print("cannot track all eras: w=0 matter, w=1/3 radiation, w=-1 Lambda. Tracker potential/")
print("fraction is imported dynamics + coefficient, and k~1 component is DE-scale (5989A).")

print("\n== Explicit countermodel family (local premises unchanged) ==")
for p in (0, 0.5, 1, 2):
    for q in (-0.5, 0, 0.5):
        print(f" Omega~E^{p}, V~E^{q:+.1f} => a0~E^{p+q:.1f}; a0(.89)/a0={E(0.89)**(p+q):.3f}; "
              f"BTFR Vf shift {100*(E(0.89)**((p+q)/4)-1):+.1f}%")
print("Realize V(z) via E0(z)/N_coh(z), Omega(z) via mu(z)=hbar Omega(z) density/coupling")
print("or relaxation target; each epoch carrier/vortex/thermo forms unchanged with")
print("epoch parameters. Stated premises contain no epoch-derivative equation forbidding")
print("p,q. Therefore tick tracking + V constancy are NOT jointly derived.")
print("\nVerdict: PARTIAL exact conditional routes; NOT SOLVED. Ledger untouched.")
