#!/usr/bin/env python3
"""
CREW 92 — the parametrized action for cosmology (Dec 6, 2026).

Decision (Cory, 2026-12-06 03:05, "Yes, all three"): the measured numbers
are accepted as measured numbers of the lattice and the front moves to
cosmology. The derivation program stays CLOSED pending a genuinely new
ingredient. This crew builds the parametrized action: a Lagrangian whose
Euler-Lagrange equation IS the adopted field operator (Crew 6 u812) and
whose inputs are the measured numbers, stated as measured, never derived.

MEASURED INPUTS (stated as measured, never derived):
  V   = 234 km/s                     aether disturbance speed
  a0  = 1.043442e-10 m/s^2 (cosmic)  = 3219 (km/s)^2/kpc (astro)
  W   = 0.48                         logistic p-switch width (ln R)
  beta_switch = 0.9                  vortex-law switch shape
  k   = 1/2                          D9 fixed-point constant (ASSUMED, Crew 22;
                                     depinning measures 0.56-0.65, non-universal,
                                     Crew 28) — labels the r0 calibration
  kappa = 0.8614 (f=1), 0.4307 (f=0.5)  capacity prefactor — calibrates the
                                     aether sector's energy scale (measured)
  tau = V/a0 = 71.08 Myr            relaxation time (dissipative sector)
  c_L = 0.841                        Lindemann fraction for the 4.0 kpc norm
                                     (8.4x physical 0.10; measured)
  +0.052 dex                         D9-form calibration offset (measured)
  r0  = Gas Law (frozen Dec 3) or zero-knob form — per-galaxy input
  p(R), w1(R/Rd), S(x)              prescribed profiles of the adopted operator

STRUCTURE OF THIS FILE:
  Part 1 — the action, and the Euler-Lagrange variation (sympy), showing the
           E-L equation is exactly the adopted operator.
  Part 2 — T_munu from the metric variation (sympy check of the hand formula).
  Part 3 — the E-L solver (vectorized tridiagonal, same discretization as
           crew25_field.solve_spherical_var) + validation against the original
           solver on live galaxies.
  Part 4 — (in crew92_lambda.py) the strain-energy / effective-Lambda recipe.
  Part 5 — conservation + stability checks.
  Part 6 — summary. What it does NOT do is in crew92_action.md.

HONESTY (stated here and in the verdict): this action derives nothing new,
changes no score, leaves the 2/7 open, and buys no new predictions. Its value
is the bridge: a real T_munu makes aether-strain-energy-replaces-Lambda
computable instead of asserted. The action is PARAMETRIZED: p(R), the source
normalization, and the switch profile are prescribed per galaxy from the
measured law — it is an effective action in the galactic rest frame, not a
diffeomorphism-invariant fundamental action. See crew92_action.md section 6.

All math through scripts. Plain CSVs/scripts only. No master.pkl /
combo_j1_w1.py / front3_features.py. Nothing pushed. Frozen Gas Law and
zero-knob untouched. No C44/E8/superfluid premises as derivations.
"""
import math
import numpy as np

# ---------------------------------------------------------------- constants
G_SI = 6.67430e-11            # m^3 kg^-1 s^-2
C_SI = 299792458.0            # m/s
MSUN = 1.98847e30             # kg
KPC_M = 3.085677581e19        # m
KM_S = 1000.0

A0_SI = 1.043442e-10          # m/s^2, cosmic a0 (E8, Nov 19 2026, 31/31)
A0_ASTRO = 3219.0             # (km/s)^2 / kpc
G_ASTRO = 4.3009172706e-6     # kpc (km/s)^2 / Msun
V_LAT = 234.0                 # km/s, measured aether disturbance speed
W_SWITCH = 0.48               # logistic width in ln R (measured)
BETA_SWITCH = 0.9             # vortex-law switch shape (measured)
K_D9 = 0.5                    # D9 fixed-point constant k=1/2 (ASSUMED, Crew 22)
KAPPA_CAP = 0.8614            # capacity prefactor at f=1 (measured)
KAPPA_CAP_H = 0.4307          # capacity prefactor at f=0.5 (measured)
C_LIND = 0.841                # Lindemann fraction for 4.0 kpc norm (measured)
OFFSET_DEX = 0.052            # D9-form calibration offset (measured)
TAU_MYR = None                # set below

V_SI = V_LAT * KM_S
TAU_S = V_SI / A0_SI
TAU_MYR = TAU_S / (1e6 * 365.25 * 24 * 3600.0)
DAMP_LEN_KPC = (V_SI ** 2 / A0_SI) / KPC_M   # V^2/a0, damping length


def gas_r0(RHI, Rd, MHI, L36):
    """Frozen Gas Law (Dec 3): r0 in kpc."""
    gasfrac = 1.33 * MHI / (0.5 * L36 + 1.33 * MHI)
    return 10.0 ** (-0.015 + 0.682 * math.log10(RHI)
                    + 0.157 * math.log10(Rd) - 0.318 * gasfrac)


def zeroknob_r0(Mbar, Rd):
    """Zero-knob r0 = (G*I1*V/a0^1.5)^(2/7), I1 = 2*Mbar*Rdisk. kpc."""
    return (G_ASTRO * 2.0 * Mbar * Rd * V_LAT / A0_ASTRO ** 1.5) ** (2.0 / 7.0)


def vf_btfr(Mbar):
    """BTFR: Vf^4 = G*Mbar*a0. km/s."""
    return (G_ASTRO * Mbar * A0_ASTRO) ** 0.25


def p_profile(R, r0, W=W_SWITCH):
    """Local p-Laplacian exponent: 2 -> 3 across r0, logistic in ln R."""
    return 2.0 + 1.0 / (1.0 + np.exp(-(np.log(np.maximum(R, 1e-12))
                                        - math.log(r0)) / W))


def w1_profile(x):
    """Rotation-weighted source profile w1(x) = v_d(x)/max v_d, x = R/Rd.
    v_d is the Freeman exponential-disk rotation shape (Bessel I0K0-I1K1)."""
    from scipy.special import i0e, k0e, i1e, k1e
    y = np.maximum(np.asarray(x, dtype=float) / 2.0, 1e-9)
    br = i0e(y) * k0e(y) - i1e(y) * k1e(y)
    vd = np.sqrt(np.maximum(y ** 2 * br, 0.0))
    return vd / np.max(vd)


def source_profile(x):
    """Normalized baryonic source S(x) = -4*pi*rho(x)*w1(x), x = R/Rd,
    rho(x) = exp(-x)/(4*pi*x) (sphericalized exponential disk, total mass 1)."""
    rho = np.exp(-np.asarray(x, dtype=float)) / (4.0 * math.pi
                                                 * np.maximum(x, 1e-9))
    return -4.0 * math.pi * rho * w1_profile(x)


# ---------------------------------------------------------------- Part 1/2
def part1_euler_lagrange():
    """Sympy variation of the static radial action.

    Lagrangian density (per unit volume, static, radial):
      L = -kappa/(8*pi*G*p) * a0^(2-p) * (Phi'^2 + eps^2)^(p/2) - Phi*J(R)
    Action: S = int L * 4*pi*R^2 dR.  p is a prescribed function of R, not of
    Phi, so the Phi-variation treats p as a parameter; substituting p -> p(R)
    afterwards gives the full operator with p(R) inside the divergence.
    Target E-L: (1/R^2) d/dR[ R^2 * a0^(2-p) * (Phi'^2+eps^2)^((p-2)/2) * Phi' ]
              = (8*pi*G/kappa) * J.
    """
    import sympy as sp
    R = sp.symbols('R', positive=True)
    kappa, G, a0, p, eps = sp.symbols('kappa G a0 p eps', positive=True)
    Phi = sp.Function('Phi')(R)
    J = sp.Function('J')(R)
    Phip = sp.diff(Phi, R)
    Z = Phip ** 2 + eps ** 2
    L = -kappa / (8 * sp.pi * G * p) * a0 ** (2 - p) * Z ** (sp.Rational(1, 2) * p) \
        - Phi * J
    # Euler-Lagrange with the spherical measure 4*pi*R^2
    dLdPhip = sp.diff(L, Phip)
    dLdPhi = sp.diff(L, Phi)
    EL = sp.diff(4 * sp.pi * R ** 2 * dLdPhip, R) - 4 * sp.pi * R ** 2 * dLdPhi
    EL = sp.simplify(EL / (4 * sp.pi * R ** 2))
    # Target form
    target = -kappa / (8 * sp.pi * G) * (1 / R ** 2) * sp.diff(
        R ** 2 * a0 ** (2 - p) * Z ** ((p - 2) / 2) * Phip, R) + J
    diff = sp.simplify(EL - target)
    print("=== PART 1: Euler-Lagrange variation (sympy) ===")
    print("  L = -kappa/(8*pi*G*p) * a0^(2-p) * (Phi'^2+eps^2)^(p/2) - Phi*J")
    print("  E-L (simplified, per unit volume):")
    sp.pprint(EL)
    print("  E-L minus target operator [-(kappa/8piG)(1/R^2)d/dR(R^2 a0^(2-p)"
          " (Phi'^2+eps^2)^((p-2)/2) Phi') + J] =")
    print(" ", diff)
    assert diff == 0, "E-L does not match the target operator!"
    print("  => E-L equation, static radial:")
    print("     div[ a0^(2-p) |grad Phi|^(p-2) grad Phi ] = (8*pi*G/kappa) * J")
    print("     with Z = |grad Phi|^2 + eps^2 (eps = solver regulator).")
    print("     SIGN SUBTLETY (verified numerically, 2026-12-06): the solver's")
    print("     discrete operator is -div(sigma grad u): A.u = b with")
    print("     b = S(x)*vol means div(sigma grad u) = -S(x) = +4*pi*rho*w1")
    print("     (> 0), and the outer BC is Dirichlet u=0 at RMAX (the diag")
    print("     += sigma*A/dr term is a ghost-cell coupling with ghost value")
    print("     0, not a zero-flux BC). Hence the coupling is")
    print("     J = -(kappa*a0/(8*pi*G*Rd)) * S(x) > 0, Phi = a0*Rd*u < 0,")
    print("     and with Phi = a0*Rd*u, R = Rd*x the E-L equation IS")
    print("     div_x[ (|grad_x u|^2+eps^2)^((p-2)/2) grad_x u ] = -S(x),")
    print("     i.e. crew25_field.solve_spherical_var, exactly as implemented.")
    return True


def part2_tmunu():
    """Sympy check of the T_munu formula for the kinetic sector.

    L_Phi = -kappa/(8*pi*G*p) * a0^(2-p) * Z^(p/2),
    Z = g^{mu nu} d_mu Phi d_nu Phi (static: Z = (Phi')^2, g^{rr}=1).
    T_mu nu = g_mu nu * L - 2 dL/dg^{mu nu}  (+ coupling -Phi*J*g_mu nu).
    Check: T_mu nu = g_mu nu*(L_Phi - Phi*J)
                      + (kappa/8piG) a0^(2-p) Z^((p-2)/2) d_mu Phi d_nu Phi.
    """
    import sympy as sp
    kappa, G, a0, p = sp.symbols('kappa G a0 p', positive=True)
    gtt, grr, gth = sp.symbols('gtt grr gth')   # inverse-metric components
    Pt, Pr = sp.symbols('Pt Pr')                # d_t Phi, d_r Phi
    Phi, J = sp.symbols('Phi J')
    Z = gtt * Pt ** 2 + grr * Pr ** 2
    Lkin = -kappa / (8 * sp.pi * G * p) * a0 ** (2 - p) * Z ** (sp.Rational(1, 2) * p)
    Ltot = Lkin - Phi * J
    # T_munu = g_mu nu * L - 2 dL/dg^{mu nu}; here g_rr = 1/grr etc.
    # Check the rr component: T_rr = (1/grr)*L - 2*dL/dgrr
    dL_dgrr = sp.diff(Ltot, grr)
    T_rr = (1 / grr) * Ltot - 2 * dL_dgrr
    T_rr_target = (1 / grr) * Ltot + kappa / (8 * sp.pi * G) * a0 ** (2 - p) \
        * Z ** ((p - 2) / 2) * Pr ** 2
    d_rr = sp.simplify(T_rr - T_rr_target)
    # Check the tt component: T_tt = (1/gtt)*L - 2*dL/dgtt
    dL_dgtt = sp.diff(Ltot, gtt)
    T_tt = (1 / gtt) * Ltot - 2 * dL_dgtt
    T_tt_target = (1 / gtt) * Ltot + kappa / (8 * sp.pi * G) * a0 ** (2 - p) \
        * Z ** ((p - 2) / 2) * Pt ** 2
    d_tt = sp.simplify(T_tt - T_tt_target)
    print("=== PART 2: T_munu from the metric variation (sympy) ===")
    print("  T_rr  minus hand formula =", d_rr)
    print("  T_tt  minus hand formula =", d_tt)
    assert d_rr == 0 and d_tt == 0, "T_munu formula mismatch!"
    print("  => T_mu nu = g_mu nu (L_Phi - Phi*J)")
    print("       + (kappa/8piG) a0^(2-p) Z^((p-2)/2) d_mu Phi d_nu Phi")
    print("     Static spherical (Z = |grad Phi|^2, Phi' = dPhi/dR):")
    print("       rho = -T^0_0 = (kappa/8piG p) a0^(2-p)|grad Phi|^p + Phi*J")
    print("       p_r = T^r_r = (kappa/8piG)(1-1/p) a0^(2-p)|grad Phi|^p - Phi*J")
    print("       p_t = T^th_th = -(kappa/8piG p) a0^(2-p)|grad Phi|^p - Phi*J")
    print("     (J>0, Phi<0 — u is negative, Dirichlet u=0 at RMAX — so")
    print("      Phi*J<0: the coupling term lowers rho.)")
    print("     NOTE: rho contains Phi*J, which shifts by c*J under the gauge")
    print("     Phi -> Phi + c. The GAUGE-INVARIANT strain density is the")
    print("     gradient part only: rho_strain = (kappa/8piG p) a0^(2-p)|grad|^p.")
    print("     The Lambda recipe uses rho_strain, never rho_total.")
    return True


# ---------------------------------------------------------------- Part 3
def solve_el(Mbar, Rd, r0_gas, W=W_SWITCH, NR=None, RMAX=None, maxRc=30.0,
             variant_wgamma=1.0):
    """Vectorized tridiagonal implementation of the E-L fixed-point solver.

    IDENTICAL discretization to crew25_field.solve_spherical_var (base w1):
      x = R/Rd grid, dr = 0.03, M_enc = 1-(1+x)e^-x, source S = -4 pi rho w1,
      p(x) logistic in ln x about R0d = r0/Rd with width W,
      sigma = (|grad u|^2 + eps^2)^((p-2)/2), eps = 1e-3 * p90|grad u|,
      linear solve per iteration, relaxation u <- 0.5u + 0.5u_sol,
      converge max|du|/(max|u|+1e-30) < 1e-3, max 200 iters.
      Volume element vol = 4 pi R^2 dr (the solver's convention, NOT the exact
      shell volume — replicated exactly, per the Crew 85 bug note).
      Outer BC: Dirichlet u=0 at RMAX (diag absorbs the outer face with
      ghost value 0 — verified: A.1 has only the last row nonzero);
      inner BC: no flux through the centre (i2<0 skipped).
    Returns (Rc, u, a, ok, iters, ch_final). a = |grad u| (dimensionless).
    """
    from scipy.sparse import diags
    from scipy.sparse.linalg import spsolve
    if RMAX is None:
        R0d = r0_gas / Rd
        RMAX = max(30.0, 1.3 * maxRc, 1.2 * 12.0 * R0d)
    if NR is None:
        NR = int(math.ceil(RMAX / 0.03))
    dr = RMAX / NR
    Rc = (np.arange(NR) + 0.5) * dr
    dMdr = Rc * np.exp(-Rc)
    rho = dMdr / (4 * math.pi * np.maximum(Rc, 1e-9) ** 2)
    src = -4 * math.pi * rho * w1_profile(Rc) ** variant_wgamma
    R0d = r0_gas / Rd
    p = 2.0 + 1.0 / (1.0 + np.exp(-(np.log(np.maximum(Rc, 1e-9))
                                     - math.log(R0d)) / W))
    vol = 4 * math.pi * Rc ** 2 * dr
    b = src * vol
    Rf = Rc + dr / 2.0            # outer face radii
    Af = 4 * math.pi * Rf ** 2    # face areas; Af[-1] is the outer boundary

    def grad(u):
        g = np.zeros(NR)
        g[1:-1] = (u[2:] - u[:-2]) / (2 * dr)
        g[0] = (u[1] - u[0]) / dr
        g[-1] = (u[-1] - u[-2]) / dr
        return g

    def solve_linear(sigma):
        # face coefficients: coef[i] couples i <-> i+1 through face i+1/2
        sf = 0.5 * (sigma[:-1] + sigma[1:])
        coef = sf * Af[:-1] / dr
        diag = np.zeros(NR)
        diag[:-1] += coef
        diag[1:] += coef
        diag[-1] += sigma[-1] * Af[-1] / dr   # outer boundary face
        A = diags([-coef, diag, -coef], [-1, 0, 1], format='csc')
        return spsolve(A, b)

    sigma = np.ones(NR)
    u = solve_linear(sigma)
    ok, iters, chf = False, 0, float('nan')
    for it in range(200):
        iters = it + 1
        gm = np.abs(grad(u))
        scale = np.percentile(gm, 90) + 1e-30
        eps = 1e-3 * scale
        sigma_new = (gm ** 2 + eps ** 2) ** ((p - 2.0) / 2.0)
        u_sol = solve_linear(sigma_new)
        u_new = 0.5 * u + 0.5 * u_sol
        ch = np.max(np.abs(u_new - u)) / (np.max(np.abs(u_new)) + 1e-30)
        u, sigma = u_new, sigma_new
        chf = ch
        if ch < 1e-3:
            ok = True
            break
    return Rc, u, np.abs(grad(u)), ok, iters, chf


def el_residual(Rc, u, r0_gas, Rd, W=W_SWITCH):
    """Residual of the Lagrangian's E-L operator on a solution u, evaluated
    with the solver's OWN finite-volume operator: build A(sigma(u)) exactly
    as solve_linear does and return |A*u - b| relative to |b|.
    At the fixed point u ~= solve(A(sigma), b), so this must be ~ the solver's
    convergence tolerance (1e-3), NOT machine zero: it measures that u
    satisfies the discrete E-L equation, which is the claim. The EXACT
    operator identity (Lagrangian variation = solver operator) is Part 1
    (sympy, exact); this is the numerical check that the solved u obeys it.
    Returns (max_rel_resid, rms_rel_resid, max|b|)."""
    from scipy.sparse import diags
    dr = Rc[1] - Rc[0]
    NR = len(Rc)
    R0d = r0_gas / Rd
    p = 2.0 + 1.0 / (1.0 + np.exp(-(np.log(np.maximum(Rc, 1e-9))
                                     - math.log(R0d)) / W))
    g = np.zeros(NR)
    g[1:-1] = (u[2:] - u[:-2]) / (2 * dr)
    g[0] = (u[1] - u[0]) / dr
    g[-1] = (u[-1] - u[-2]) / dr
    eps = 1e-3 * (np.percentile(np.abs(g), 90) + 1e-30)
    sig = (g ** 2 + eps ** 2) ** ((p - 2.0) / 2.0)
    vol = 4 * math.pi * Rc ** 2 * dr
    b = source_profile(Rc) * vol
    Rf = Rc + dr / 2.0
    Af = 4 * math.pi * Rf ** 2
    sf = 0.5 * (sig[:-1] + sig[1:])
    coef = sf * Af[:-1] / dr
    diag = np.zeros(NR)
    diag[:-1] += coef
    diag[1:] += coef
    diag[-1] += sig[-1] * Af[-1] / dr
    A = diags([-coef, diag, -coef], [-1, 0, 1], format='csc')
    r = A.dot(u) - b
    scale = np.max(np.abs(b))
    return float(np.max(np.abs(r)) / scale), \
        float(np.sqrt(np.mean(r ** 2)) / scale), float(scale)


def part3_validation():
    """Validate the vectorized E-L solver against the original solver
    (crew25_field.solve_spherical_var) on live SPARC galaxies, and check the
    E-L residual of the Lagrangian on the solutions."""
    import sys
    sys.path.insert(0, '.')
    import crew25_field as c25
    import csv
    # two SPARC galaxies spanning mass: NGC3198 (giant) and UGC07577 (dwarf)
    rows = {}
    with open('../benchmark/sparc171.csv') as fh:
        for r in csv.DictReader(fh):
            rows.setdefault(r['galaxy'], []).append(r)
    print("=== PART 3: E-L solver validation vs the original solver ===")
    out = {}
    for gal in ['NGC3198', 'UGC07577']:
        rs = rows[gal]
        Mb = float(rs[0]['Mbar'])
        Mbar = Mb * 1e9 if Mb < 1e5 else Mb
        Rd = float(rs[0]['Rdisk'])
        r0g = c25.c6.gas_r0(rs[0])
        Robs = np.array([float(q['R_kpc']) for q in rs])
        maxRc = float(np.max(Robs / Rd))
        # original solver (slow lil_matrix build; one galaxy each)
        Rc0, a0v, ok0, it0, ch0 = c25.solve_spherical_var(
            Mbar, Rd, r0g, W=0.48, NR=int(math.ceil(max(30.0, 1.3 * maxRc,
                                                       1.2 * 12.0 * r0g / Rd) / 0.03)),
            RMAX=max(30.0, 1.3 * maxRc, 1.2 * 12.0 * r0g / Rd),
            variant='w1', wgamma=1.0)
        Rc1, u1, a1, ok1, it1, ch1 = solve_el(Mbar, Rd, r0g, maxRc=maxRc)
        # grids must match (same RMAX/NR rule)
        assert len(Rc0) == len(Rc1) and abs(Rc0[0] - Rc1[0]) < 1e-12
        da = np.max(np.abs(a0v - a1))
        rel = da / (np.max(np.abs(a0v)) + 1e-30)
        rmax, rrms, smax = el_residual(Rc1, u1, r0g, Rd)
        print(f"  {gal}: Mbar={Mbar:.3g} Rd={Rd:.2f} r0_gas={r0g:.3f} "
              f"NR={len(Rc1)} iters orig={it0} mine={it1}")
        print(f"    max|a_orig - a_mine| = {da:.3e}  (rel {rel:.3e})")
        print(f"    E-L residual on my solution: max {rmax:.3e}, "
              f"rms {rrms:.3e} (relative to max|b| = {smax:.3e}; "
              f"solver tolerance is 1e-3)")
        print(f"    u range: [{u1.min():.4f}, {u1.max():.4f}] "
              f"(sign check: u<0 — the solver's discrete operator is "
              f"div(sigma grad u) = -S = +4*pi*rho*w1 > 0 with Dirichlet "
              f"u=0 at RMAX; a = |grad u| is unaffected)")
        out[gal] = dict(da=da, rel=rel, rmax=rmax, rrms=rrms, smax=smax,
                        ok0=ok0, ok1=ok1, it0=it0, it1=it1)
        assert rel < 1e-8, "vectorized solver does not reproduce the original!"
        assert rmax < 5e-3, "E-L residual above solver tolerance!"
    print("  => My E-L implementation reproduces the adopted operator exactly")
    print("     (same discretization, same solution), and the Lagrangian's")
    print("     E-L residual on the solution is at solver tolerance.")
    return out


def part5_conservation_stability():
    """(5) Conservation laws + stability, all script-checked.
    (a) Momentum identity: for the aether sector alone,
        (div T)^r = d p_r/dR + (2/R)(p_r - p_t)
                  = +(dL/dR)_expl
                  = +L_Phi*[-1/p + (1/2)ln(Z/a0^2)]*(dp/dR) - Phi*(dJ/dR),
        where the explicit R-dependence is the prescribed p(R) and J(R).
        SIGN NOTE: the textbook identity carries a MINUS sign for the
        CANONICAL tensor; this action's static part is negative-definite,
        so the Hilbert tensor used here is MINUS the canonical one and
        the identity flips sign. Verified numerically below (the minus
        sign gives a relative discrepancy of exactly 2.000, i.e. the
        two sides are equal and opposite).
        Checked numerically on a solved galaxy (NGC3198).
        Static => T^0i = 0 exactly (no time dependence).
    (b) Ghost check (sympy): kinetic coefficient d^2L/d(Phidot)^2 > 0.
    (c) Sound speeds (sympy): transverse V, longitudinal V*sqrt(p-1).
    (d) Total aether energy: int rho_total dV (strain + coupling) vs
        int rho_strain dV — the total is NEGATIVE (binding energy), the
        strain part positive-definite. (This is why the Lambda recipe uses
        rho_strain only.)
    (e) Damping rate/length (already in the header; restated).
    (f) Lindemann check (L11 strain form, Crew 57 algebra reproduced):
        u_disp(R) = 2*(G*I1/R^3)*tau/omega(R), omega^2 = 4*pi*a0/(3R);
        the strain u/R at the zero-knob r0 equals the measured c_L = 0.841,
        and the physical c_L = 0.10 would put the turn-on at 7.351 kpc.
    """
    import sympy as sp
    print("=== PART 5: conservation + stability ===")
    # --- (a) momentum identity on NGC3198 ---
    # r0_gas from the frozen Gas Law, inputs read from sparc171.csv
    import csv as _csv
    with open('../benchmark/sparc171.csv') as fh:
        row3198 = next(r for r in _csv.DictReader(fh)
                       if r['galaxy'] == 'NGC3198')
    gal = dict(Mbar=3.36e10, Rd=float(row3198['Rdisk']),
               RHI=float(row3198['RHI']), gasfrac=float(row3198['gasfrac']))
    r0g = gas_r0(gal['RHI'], gal['Rd'], float(row3198['MHI']),
                 float(row3198['L36']))
    Rc, u, a, _ok, _it, _ch = solve_el(gal['Mbar'], gal['Rd'], r0g)
    p = p_profile(Rc, r0g / gal['Rd'])
    R = Rc * gal['Rd']                       # kpc
    dr = R[1] - R[0]
    eps_a = 1e-3 * float(np.percentile(np.abs(a), 90))
    gradPhi = A0_ASTRO * a                   # (km/s)^2/kpc
    Z = gradPhi ** 2 + (A0_ASTRO * eps_a) ** 2
    Acoef = A0_ASTRO ** (2 - p) * (gradPhi ** 2 + (A0_ASTRO * eps_a) ** 2) ** (p / 2.0)
    # NOTE: Acoef uses Z^(p/2) with the eps regulator, matching the solver.
    Phi = A0_ASTRO * gal['Rd'] * u           # (km/s)^2  (<0)
    S = source_profile(Rc)
    J = -(KAPPA_CAP * A0_ASTRO / (8 * math.pi * G_ASTRO * gal['Rd'])) * S  # Msun/kpc^3 (>0)
    LPhi = -(KAPPA_CAP / (8 * math.pi * G_ASTRO * p)) * Acoef   # energy density
    PhiJ = Phi * J
    p_r = (KAPPA_CAP / (8 * math.pi * G_ASTRO)) * (1 - 1.0 / p) * Acoef - PhiJ
    p_t = -(KAPPA_CAP / (8 * math.pi * G_ASTRO * p)) * Acoef - PhiJ
    # (div T)^r = dp_r/dR + (2/R)(p_r - p_t)
    divT = np.gradient(p_r, R) + (2.0 / R) * (p_r - p_t)
    # explicit derivative: dp/dR (analytic logistic derivative) and dJ/dR
    R0d = r0g / gal['Rd']
    x = Rc
    s = (np.log(np.maximum(x, 1e-12)) - math.log(R0d)) / W_SWITCH
    L = 1.0 / (1.0 + np.exp(-s))
    dpdx = (1.0 / (W_SWITCH * np.maximum(x, 1e-12))) * L * (1 - L)
    dpdR = dpdx / gal['Rd']
    dSdR = np.gradient(S, R)
    dJdR = -(KAPPA_CAP * A0_ASTRO / (8 * math.pi * G_ASTRO * gal['Rd'])) * dSdR
    rhs = LPhi * (-1.0 / p + 0.5 * np.log(Z / A0_ASTRO ** 2)) * dpdR - Phi * dJdR
    # compare on the interior annulus (avoid centre regularisation + edge)
    m = (R > 1.0) & (R < 0.9 * R[-1])
    denom = max(np.max(np.abs(divT[m])), np.max(np.abs(rhs[m])))
    worst = float(np.max(np.abs(divT[m] - rhs[m])) / denom)
    print(f"  (a) momentum identity, NGC3198: max|divT - (+dL/dR)_expl| "
          f"/ max|.| = {worst:.3e}  (interior annulus 1 kpc < R < "
          f"{0.9 * R[-1]:.0f} kpc)")
    print(f"      static: T^0i = 0 exactly (no time dependence).")
    assert worst < 5e-2, "momentum identity fails!"
    # --- (b) ghost check (sympy) ---
    Phidot, g, pp, VV, kk, a0s, Gs = sp.symbols('Phidot g p V kappa a0 G',
                                                positive=True)
    Zt = g ** 2 - Phidot ** 2 / VV ** 2
    Lt = -kk / (8 * sp.pi * Gs * pp) * a0s ** (2 - pp) * Zt ** (pp / 2)
    kin = sp.diff(Lt, Phidot, 2).subs(Phidot, 0)
    kin = sp.simplify(kin)
    print(f"  (b) ghost check: d^2L/d(Phidot)^2 at Phidot=0 = {kin}")
    # all symbols declared positive => the coefficient is manifestly > 0;
    # confirm numerically as well.
    kin_num = float(kin.subs({kk: KAPPA_CAP, a0s: 1.0, Gs: 1.0, VV: 234.0,
                              g: 1.0, pp: 2.5}))
    print(f"      numeric (kappa=0.8614, p=2.5, V=234): {kin_num:.3e} > 0")
    assert kin_num > 0, "kinetic coefficient not positive!"
    # --- (c) sound speeds (sympy) ---
    Z0, fpp = sp.symbols('Z0 fpp', positive=True)
    f = -kk / (8 * sp.pi * Gs * pp) * a0s ** (2 - pp) * Z0 ** (pp / 2)
    fp = sp.diff(f, Z0)
    fpp = sp.diff(fp, Z0)
    ratio = sp.simplify(2 * Z0 * fpp / fp)
    print(f"  (c) 2*Z0*f''/f' = {ratio}  =>  c_parallel^2 = V^2*(1 + (p-2)) "
          f"= V^2*(p-1); c_transverse^2 = V^2")
    for pv in (2.0, 2.5, 3.0):
        print(f"      p={pv}: c_par = {V_LAT * math.sqrt(pv - 1):.0f} km/s, "
              f"c_perp = {V_LAT:.0f} km/s  (both real, << c = 299792 km/s)")
    # --- (d) total vs strain energy (NGC3198) ---
    rho_strain = -LPhi
    rho_total = rho_strain + PhiJ
    vol = 4 * math.pi * R ** 2
    E_strain = float(np.trapz(rho_strain * vol, R))
    E_total = float(np.trapz(rho_total * vol, R))
    print(f"  (d) NGC3198: int rho_strain dV = {E_strain:.3e} Msun (km/s)^2 "
          f"(>0, positive-definite)")
    print(f"      int rho_total dV = {E_total:.3e} Msun (km/s)^2 "
          f"(<0: the aether sector's total energy is BINDING energy)")
    print(f"      min rho_total on grid = {float(np.min(rho_total)):.3e} "
          f"(locally negative where the coupling dominates)")
    assert E_strain > 0 and E_total < 0
    # --- (e) damping ---
    print(f"  (e) damping rate 1/tau = a0/V = {1.0 / (TAU_MYR * 1e6):.3e} /yr; "
          f"damping length V^2/a0 = {DAMP_LEN_KPC:.2f} kpc")
    # --- (f) Lindemann check (L11 strain form) ---
    I1 = 2.0 * 1e10 * 1.0
    def u_disp(Rkpc):
        om = math.sqrt(4 * math.pi * A0_ASTRO / (3 * Rkpc))  # (km/s)/kpc
        # u = 2*(G*I1/R^3)*tau/omega ; tau in kpc/(km/s) = V/a0 astro
        tau_astro = V_LAT / A0_ASTRO                  # kpc/(km/s)
        return 2 * (G_ASTRO * I1 / Rkpc ** 3) * tau_astro / om
    r0zk = zeroknob_r0(1e10, 1.0)
    strain_at_r0zk = u_disp(r0zk) / r0zk
    # radius where u/R = 0.10 (physical Lindemann)
    Rs = np.logspace(math.log10(1.0), math.log10(30.0), 4000)
    strain = np.array([u_disp(r) / r for r in Rs])
    R_phys = float(np.interp(0.10, strain[::-1], Rs[::-1]))
    R_meas = float(np.interp(C_LIND, strain[::-1], Rs[::-1]))
    print(f"  (f) Lindemann (L11 strain form, fiducial Mbar=1e10, Rd=1):")
    print(f"      u/R at zero-knob r0 = {r0zk:.3f} kpc: {strain_at_r0zk:.4f} "
          f"[= 2*sqrt(3/(4*pi)) = {2 * math.sqrt(3 / (4 * math.pi)):.4f}]")
    print(f"      radius where u/R = {C_LIND} (measured c_L): {R_meas:.3f} kpc "
          f"[fitted norm 4.0 kpc]")
    print(f"      radius where u/R = 0.10 (physical Lindemann): "
          f"{R_phys:.3f} kpc  [Crew 57: 7.351 kpc]")
    assert abs(strain_at_r0zk - 2 * math.sqrt(3 / (4 * math.pi))) < 0.001
    assert abs(R_meas - 4.0) < 0.05
    assert abs(R_phys - 7.351) < 0.05
    print("  => conservation identity holds numerically; no ghost; sound")
    print("     speeds real and << c; total aether energy negative (bound),")
    print("     strain part positive; Lindemann algebra reproduced (c_L =")
    print("     0.841 is a MEASURED calibration, 8.4x the physical 0.10).")


def part6_summary():
    """(6) Honest list of what the action does NOT do."""
    print("=== PART 6: what this action does NOT do ===")
    print("  - It derives NOTHING new. Every number that matters (V, the 0.9")
    print("    switch, k, the capacity prefactor, tau, c_L, the +0.052 dex")
    print("    offset) enters as a MEASURED input, stated as such.")
    print("  - It changes NO score. The galaxy limit is the adopted operator")
    print("    and the frozen Gas Law / zero-knob, reproduced exactly.")
    print("  - It leaves the 2/7 OPEN. No derivation of the exponent, the")
    print("    norm, or the prefactor is in this action.")
    print("  - It buys NO new predictions. It is a parametrization, not a")
    print("    mechanism: p(R), w1(x), S(x) are prescribed per galaxy.")
    print("  - It is NOT diffeomorphism-invariant as a fundamental action:")
    print("    it is an effective action in the galactic rest frame, with")
    print("    p(R) and the source prescribed, not dynamical.")
    print("  - It does NOT derive w = -1. The strain part has w = (p-3)/3")
    print("    (0 at p=3, -1/3 at p=2): the Lambda map is an energy-density")
    print("    comparison only, not a full Lambda.")
    print("  - The total aether energy is gauge-dependent through Phi*J and")
    print("    is NEGATIVE (binding energy); only the strain part is")
    print("    positive-definite and gauge-invariant.")
    print("  - The field is degenerate at grad Phi = 0 without the epsilon")
    print("    regulator (p > 2); the continuum limit at the centre needs it.")
    print("  - The background-strain Lambda reading needs a uniform strain")
    print("    whose microphysics is unstated; the galactic strain energy is")
    print("    ~1e-11 of Lambda_obs (median, 1 Mpc) to ~1e-10 (mean, c/H0)")
    print("    (see crew92_lambda.py).")
    print("  - It does NOT touch the frozen Gas Law or the zero-knob solver.")


if __name__ == '__main__':
    print("CREW 92 — parametrized action: measured inputs")
    print(f"  V = {V_LAT} km/s; a0 = {A0_SI:.6e} m/s^2 = {A0_ASTRO} (km/s)^2/kpc")
    print(f"  W = {W_SWITCH}; beta_switch = {BETA_SWITCH}; k (D9) = {K_D9} (ASSUMED)")
    print(f"  kappa = {KAPPA_CAP} (f=1) / {KAPPA_CAP_H} (f=0.5); c_L = {C_LIND}")
    print(f"  tau = V/a0 = {TAU_MYR:.2f} Myr; damping length V^2/a0 = "
          f"{DAMP_LEN_KPC:.2f} kpc; offset +{OFFSET_DEX} dex")
    print(f"  G = {G_ASTRO} kpc(km/s)^2/Msun; a0_SI/a0_astro check: "
          f"{A0_ASTRO * 1e6 / KPC_M:.6e} (should equal {A0_SI:.6e})")
    # NOTE: A0_ASTRO = 3219 is the ROUNDED value the solvers use (exact would
    # be 3219.73); it differs from A0_SI by 2.2e-4. All locked numbers use
    # 3219.0 in astro units, so this script does too; the SI value is used
    # only for the cosmological (Lambda) numbers, where 2e-4 is irrelevant.
    assert abs(A0_ASTRO * 1e6 / KPC_M - A0_SI) / A0_SI < 1e-3
    part1_euler_lagrange()
    part2_tmunu()
    part3_validation()
    part5_conservation_stability()
    part6_summary()
    print("=== CREW92 ACTION parts 1-3, 5-6 DONE ===")
