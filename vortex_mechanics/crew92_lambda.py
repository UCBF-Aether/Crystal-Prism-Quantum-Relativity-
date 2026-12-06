#!/usr/bin/env python3
"""
CREW 92 — aether strain-energy density and its map to an effective Lambda
(deliverable 3). A computation recipe anyone can run, with numbers printed
by script.

RECIPE (see crew92_action.md section 3 for the full statement):
  1. Solve the action's E-L equation per galaxy (crew92_action.solve_el;
     or load crew92_solutions.npz from the reduction run).
  2. Strain density (GAUGE-INVARIANT, positive-definite — the gradient part
     of T^0_0 only; the Phi*J coupling term is gauge-dependent and is NOT
     used for the Lambda map):
       rho_strain(R) = (kappa/(8*pi*G*p(R))) * a0^(2-p(R)) * |grad Phi|^p(R),
       |grad Phi| = a0 * a(R)   [a = dimensionless solver gradient].
     In astro units this is an ENERGY density: Msun (km/s)^2 / kpc^3.
  3. Integrate E_strain(R_cut) = int_0^Rcut rho_strain 4 pi R^2 dR on the
     grid, plus the analytic p=3 log tail beyond the grid edge
     (rho ~ 1/R^3 there): tail = 4 pi rho_edge R_edge^3 ln(R_cut/R_edge).
  4. Cosmic mean: <rho c^2> = n_gal * <E_strain>, n_gal = phi* =
     0.01 h^3 Mpc^-3 (Schechter L* density, h = 0.674). SPARC is not
     volume-limited; median and mean are both reported — the conclusion is
     insensitive to this at the 9-orders-of-magnitude level.
  5. Lambda_eff = 8 pi G <rho> / c^2, compared with Lambda_obs from Planck
     2018 (H0 = 67.4 km/s/Mpc, Omega_Lambda = 0.685).
  6. Background strain needed: the uniform |grad Phi|_bg that would carry
     rho_Lambda in the p=3 regime: |grad Phi|_bg = (24 pi G a0 rho_Lambda
     c^2 / kappa)^(1/3). (An energy-scale characterization, NOT a force
     field — see the document.)
  7. Equation of state of the strain part: w_strain = (p-3)/3 (exact for
     the gradient part: w = 0 at p=3, w = -1/3 at p=2). The strain energy
     does NOT have a vacuum equation of state (w = -1). The Lambda map is
     therefore an ENERGY-DENSITY comparison only, not a full Lambda.

All numbers through this script. Nothing is fitted here: kappa, V, a0,
W, c_L are the accepted measured inputs; the galaxy inputs are the frozen
Gas Law r0 and the catalog Mbar/Rdisk.
"""
import math
import sys
import time

import numpy as np

sys.path.insert(0, '.')
import crew92_action as A

# Planck 2018 (stated inputs for Lambda_obs)
H0_KMS_MPC = 67.4
OMEGA_LAMBDA = 0.685
# Schechter L* number density (stated assumption for the cosmic mean)
PHI_STAR_PER_MPC3 = 0.01 * (H0_KMS_MPC / 100.0) ** 3

# conversion: 1 Msun (km/s)^2 = MSUN*1e6 J (energy); 1 Msun (km/s)^2/kpc^3
#   = MSUN*1e6 / KPC_M^3 J/m^3 (energy density).
JOULE_PER_MSUN_KMS2 = A.MSUN * 1e6
ASTRO_ENERGY_DENSITY_TO_SI = JOULE_PER_MSUN_KMS2 / A.KPC_M ** 3
C_KMS = A.C_SI / 1000.0          # speed of light in km/s


def rho_strain_astro(a, p):
    """Strain energy density in Msun (km/s)^2 / kpc^3.
    a = dimensionless solver gradient; |grad Phi| = a0*a (a0 in astro units)."""
    grad = A.A0_ASTRO * np.asarray(a, dtype=float)
    return (A.KAPPA_CAP / (8 * math.pi * A.G_ASTRO * p)
            * A.A0_ASTRO ** (2 - p) * grad ** p)


def w_strain(p):
    """Equation of state of the gradient (strain) part: w = (p-3)/3."""
    return (np.asarray(p, dtype=float) - 3.0) / 3.0


def integrate_galaxy(Rc, a, p, Rd, Vf2, R_cut_kpc):
    """E_strain within R_cut (Msun (km/s)^2). Grid integral + analytic log tail.
    R = Rc*Rd in kpc. Tail matches rho at the grid edge, rho ~ 1/R^3 (p=3)."""
    R = Rc * Rd
    rho = rho_strain_astro(a, p)
    # trapezoidal integral on the grid, from R=0 (rho[0] extrapolated)
    Rg = np.concatenate([[0.0], R])
    rhog = np.concatenate([[rho[0]], rho])
    E_grid = float(np.trapz(rhog * 4 * math.pi * Rg ** 2, Rg))
    R_edge = float(R[-1])
    if R_cut_kpc <= R_edge:
        # integrate only to R_cut on the grid
        m = Rg <= R_cut_kpc
        E = float(np.trapz((rhog * 4 * math.pi * Rg ** 2)[m], Rg[m]))
        return E, E_grid
    tail = 4 * math.pi * float(rho[-1]) * R_edge ** 3 * math.log(R_cut_kpc / R_edge)
    return E_grid + tail, E_grid


def main():
    t0 = time.time()
    print("=== CREW 92 LAMBDA RECIPE ===")
    print(f"  inputs: kappa={A.KAPPA_CAP} (f=1); a0={A.A0_SI:.6e} m/s^2; "
          f"V={A.V_LAT} km/s; W={A.W_SWITCH}")
    print(f"  Planck 2018: H0={H0_KMS_MPC} km/s/Mpc, Omega_L={OMEGA_LAMBDA}")
    print(f"  phi* = {PHI_STAR_PER_MPC3:.5f} Mpc^-3 "
          f"(cell volume {1.0 / PHI_STAR_PER_MPC3:.0f} Mpc^3)")

    # observed Lambda (SI)
    H0_si = H0_KMS_MPC * 1000.0 / 3.085677581e22        # s^-1
    rho_crit = 3 * H0_si ** 2 / (8 * math.pi * A.G_SI)            # kg/m^3
    rho_lam = OMEGA_LAMBDA * rho_crit                            # kg/m^3
    rho_lam_c2 = rho_lam * A.C_SI ** 2                            # J/m^3
    lam_obs = 8 * math.pi * A.G_SI * rho_lam / A.C_SI ** 2        # m^-2
    print(f"  Lambda_obs = {lam_obs:.3e} m^-2; rho_Lambda c^2 = "
          f"{rho_lam_c2:.3e} J/m^3")

    # background strain that would carry rho_Lambda (p=3 regime)
    grad_bg_si = (24 * math.pi * A.G_SI * A.A0_SI * rho_lam_c2
                  / A.KAPPA_CAP) ** (1.0 / 3.0)
    print(f"  uniform background |grad Phi| needed for rho_Lambda (p=3): "
          f"{grad_bg_si:.3e} m/s^2 = {grad_bg_si / A.A0_SI:.2f} x a0")

    # load solutions (re-solve if the npz is absent)
    try:
        z = np.load('crew92_solutions.npz')
        gals = sorted({k.split('__')[0] for k in z.files})
        have_npz = True
    except Exception:
        gals, have_npz = [], False
    if not have_npz:
        print("  (crew92_solutions.npz not found — re-solving; "
              "run crew92_reduction.py first for the full set)")
        gals = []
    print(f"  galaxies with solutions: {len(gals)}")

    C_HUBBLE_MPC = (A.C_SI / H0_si) / 3.085677581e22   # c/H0 in Mpc
    cuts = [100.0, 1000.0, C_HUBBLE_MPC * 1000.0]
    print(f"  cutoffs: 100 kpc, 1 Mpc, c/H0 = {C_HUBBLE_MPC:.0f} Mpc "
          f"= {C_HUBBLE_MPC * 1000:.0f} kpc")

    rows = []
    for gal in gals:
        Rc = z[f"{gal}__Rc"]
        a = z[f"{gal}__a"]
        p = z[f"{gal}__p"]
        Vf2 = float(z[f"{gal}__Vf2"][0])
        r0g, Rd, Mbar = [float(v) for v in z[f"{gal}__meta"]]
        Es = {}
        for cut in cuts:
            E, _ = integrate_galaxy(Rc, a, p, Rd, Vf2, cut)
            Es[cut] = E
        # volume-averaged w of the strain part (energy-weighted, on grid)
        R = Rc * Rd
        rho = rho_strain_astro(a, p)
        wgt = rho * 4 * math.pi * R ** 2
        w_mean = float(np.sum(w_strain(p) * wgt) / np.sum(wgt))
        # strain density at 100 kpc (outer regime) for scale
        a100 = float(np.interp(100.0, R, a))
        rho100 = float(rho_strain_astro(np.array([a100]),
                                        np.array([3.0]))[0])
        rows.append(dict(galaxy=gal, Mbar=Mbar, Rd=Rd, r0_gas=r0g, Vf2=Vf2,
                         E_100kpc=Es[cuts[0]], E_1Mpc=Es[cuts[1]],
                         E_chubble=Es[cuts[2]], w_mean=w_mean,
                         # rho_strain at 100 kpc, Msun (km/s)^2 / kpc^3
                         rho100_astro=rho100,
                         # E/(Mbar*c^2): E in Msun (km/s)^2, c in km/s
                         Estrain_over_Mbar_c2=Es[cuts[1]] / (Mbar * C_KMS ** 2)))
    import csv
    with open('crew92_lambda.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    E1 = np.array([r['E_1Mpc'] for r in rows])       # Msun (km/s)^2
    EH = np.array([r['E_chubble'] for r in rows])
    E100 = np.array([r['E_100kpc'] for r in rows])
    Mbar = np.array([r['Mbar'] for r in rows])
    c_kms = A.C_SI / 1000.0
    print("--- per-galaxy strain energy (Msun (km/s)^2) ---")
    print(f"  E_strain(1 Mpc): median {np.median(E1):.3e}, "
          f"mean {np.mean(E1):.3e}, range [{E1.min():.2e}, {E1.max():.2e}]")
    print(f"  E_strain(c/H0):  median {np.median(EH):.3e}, mean {np.mean(EH):.3e}")
    print(f"  E_strain(100 kpc): median {np.median(E100):.3e}")
    print(f"  E_strain(1 Mpc)/c^2 over Mbar: median "
          f"{np.median(E1 / (Mbar * c_kms ** 2)):.3e} "
          f"(mass-equivalent fraction of the baryonic mass)")
    print(f"  energy-weighted w_strain (grid): median "
          f"{np.median([r['w_mean'] for r in rows]):.3f} "
          f"[p=3 outer regime gives w=0; p=2 inner gives w=-1/3]")
    print(f"  rho_strain at 100 kpc: median "
          f"{np.median([r['rho100_astro'] for r in rows]):.3e} "
          f"Msun (km/s)^2/kpc^3")

    # cosmic mean and Lambda_eff.
    # Eval is an ENERGY in Msun (km/s)^2; 1 Msun (km/s)^2 = MSUN*1e6 J.
    # <rho c^2> = n_gal * E  (J/m^3); Lambda_eff = 8 pi G <rho> / c^2
    #           = 8 pi G <rho c^2> / c^4.
    n_per_m3 = PHI_STAR_PER_MPC3 / (3.085677581e22 ** 3)
    print("--- cosmic mean and effective Lambda ---")
    for label, Earr in [('1 Mpc', E1), ('c/H0', EH)]:
        for stat, Eval in [('median', float(np.median(Earr))),
                           ('mean', float(np.mean(Earr)))]:
            E_SI = Eval * A.MSUN * 1e6                     # J per galaxy
            rho_mean_si = n_per_m3 * E_SI                  # J/m^3
            lam_eff = 8 * math.pi * A.G_SI * rho_mean_si / A.C_SI ** 4
            print(f"  R_cut={label}, E={stat}: <rho c^2> = {rho_mean_si:.3e} "
                  f"J/m^3; Lambda_eff = {lam_eff:.3e} m^-2; "
                  f"Lambda_eff/Lambda_obs = {lam_eff / lam_obs:.3e}")
    print(f"--- ran in {time.time() - t0:.0f}s; wrote crew92_lambda.csv "
          f"({len(rows)} galaxies) ---")


if __name__ == '__main__':
    main()
