#!/usr/bin/env python3
"""Crew 5998B: Lorentz invariance from statistical-vacuum RG.
Stdlib only, deterministic. alpha = disformal cone splitting (5993C R5),
xi=sqrt(1+alpha), target alpha<2.22e-15 (GW170817 anchored), alpha_UV=1/3.
"""
import math

ALPHA_UV = 1/3
ALPHA_TGT = 2.22e-15
HBARC_EV_M = 1.973269804e-7      # eV*m
E_PLANCK_EV = 1.2209e28
E_GW_EV = 4.135667696e-15 * 100  # h*100Hz in eV

print("== 1. Operator dimensions: suppression (E/M)^(d-4) ==")
# LV operators: d=3 relevant, d=4 marginal (cone splitting alpha, SME c_munu,
# gravity s_munu / TEGR epsilon_perp), d>=5 irrelevant.
for a, label in [(1.616e-35, "Planck a"), (1e-26, "5991C bound a=1e-26m")]:
    M = HBARC_EV_M / a
    print(f"  {label}: M = {M:.3e} eV")
    for E, elab in [(E_GW_EV, "GW 100Hz"), (1e6, "photon 1MeV"), (1e9, "1GeV")]:
        row = "  ".join(f"d={d}:{(E/M)**(d-4):.2e}" for d in (3, 4, 5, 6, 8))
        print(f"    E={elab:12s} {row}")
print("  d=4 suppression is exactly 1 at every E, M: alpha is marginal.")
print("  Cubic symmetry forbids d=4 spatial anisotropy (only c_xx=c_yy=c_zz")
print("  = sector speed), first anisotropy is d=6 ~(ka)^2 (5994C R1).")
print("  But sector-vs-sector speed difference IS a d=4 cubic singlet:")
print("  no symmetry in premises forbids it.")

print("\n== 2. RG flow dalpha/dl = -gamma*alpha + s (l = ln(M/E), IR) ==")
need = math.log(ALPHA_UV / ALPHA_TGT)
print(f"  ln(alpha_UV/alpha_tgt) = {need:.2f} e-folds of suppression needed")
for M, lab in [(E_PLANCK_EV, "Planck->GW"), (HBARC_EV_M/1e-26, "a=1e-26m->GW"),
               (E_PLANCK_EV, "Planck->1MeV")]:
    E = E_GW_EV if "GW" in lab else 1e6
    lever = math.log(M / E)
    print(f"  {lab}: lever l={lever:.1f}, gamma_min = {need/lever:.3f}")
lever = math.log(E_PLANCK_EV / E_GW_EV)
for gamma in (0.0, 0.001, 0.01, 0.1, 0.35, 1.0):
    a_ir = ALPHA_UV * math.exp(-gamma * lever)
    print(f"  gamma={gamma:<6} alpha_IR={a_ir:.3e}  {'PASS' if a_ir < ALPHA_TGT else 'FAIL'}")
print("  Free harmonic statistical vacuum (thermo step 2): gamma=0 exactly")
print("  (free-field speeds do not run), alpha_IR = 1/3. FAIL.")

print("\n== 3. Loop-size gamma: what coupling would gamma>=0.35 need? ==")
# Generic perturbative anomalous dimension gamma ~ N g^2/(16 pi^2).
for N in (1, 3, 12, 72, 240):
    g = math.sqrt(0.35 * 16 * math.pi**2 / N)
    print(f"  N={N:<4} g_min = {g:.2f}   (g^2/4pi = {g*g/(4*math.pi):.3f})")
for name, g in [("alpha_em: g^2=4pi/137", math.sqrt(4*math.pi/137)),
                ("g=1", 1.0), ("g=3 (strong)", 3.0)]:
    gam = g*g / (16 * math.pi**2)
    print(f"  {name}: gamma={gam:.4f}, alpha_IR={ALPHA_UV*math.exp(-gam*lever):.3e}")
print("  Perturbative couplings give gamma << 0.35 unless N*g^2 is large;")
print("  no bridge premise supplies N, g, or even the sign of gamma.")

print("\n== 4. Fixed points of dalpha/dl = -gamma*alpha + s + b*alpha^2 ==")
# s = explicit LV source (other sectors / lattice). alpha*=s/gamma (b=0).
for gamma, s in [(0.35, 0.0), (0.35, 1e-16), (0.35, 1e-12), (1.0, 1e-12), (0.0, 1e-12)]:
    if gamma == 0:
        print(f"  gamma=0, s={s:.0e}: no fixed point, alpha grows linearly in l")
    else:
        astar = s / gamma
        print(f"  gamma={gamma}, s={s:.0e}: alpha*={astar:.3e} "
              f"{'PASS' if astar < ALPHA_TGT else 'FAIL'} (stable iff gamma>0)")
print(f"  Bound: s < gamma*alpha_tgt = {0.35*ALPHA_TGT:.2e} needed at gamma=0.35.")
print("  Exact alpha*=0 requires s=0 exactly: a symmetry statement,")
print("  not an RG output. Cubic symmetry gives s=0 for d=4 anisotropy")
print("  but NOT for sector speed splitting (cubic singlet, sec.1).")

print("\n== 5. Exact LI at finite scale is impossible by RG flow alone ==")
print("  If s=0, alpha=0 is a solution of the beta ODE. By uniqueness of")
print("  ODE solutions (smooth beta), alpha(l0)!=0 cannot reach alpha=0")
print("  at any finite l; it can only approach as l->inf (E->0).")
for gamma in (0.35, 1.0, 5.0):
    print(f"  gamma={gamma}: alpha(l={lever:.0f}) = {ALPHA_UV*math.exp(-gamma*lever):.3e} > 0")
print("  => RG can bound alpha, never derive exact alpha=0 at finite E.")
print("  Exact LI needs alpha_UV=0 (symmetry/FP) -- the premise itself.")

print("\n== 6. LI fixed point with LV operator dimension Delta = 4+y ==")
print("  If flow reaches a Lorentz-invariant FP where the LV operator is")
print("  irrelevant (y>0): alpha(E) = alpha_UV (E/M)^y.")
for M, lab, E in [(E_PLANCK_EV, "Planck->GW", E_GW_EV),
                  (HBARC_EV_M/1e-26, "a-bound->GW", E_GW_EV),
                  (E_PLANCK_EV, "Planck->MeV", 1e6)]:
    y_min = need / math.log(M / E)
    print(f"  {lab}: y_min = {y_min:.3f}  (Delta > {4+y_min:.3f})")
print("  At Gaussian FP y=0 exactly (marginal). y>0 needs interacting FP")
print("  with anomalous dimension eta_LV = y; no premise supplies it.")
print("  Note y_min = gamma_min of sec.2: same condition, FP language.")

print("\n== 7. Multi-sector mixing: cone-difference diffusion ==")
# alpha_i = sector cone offsets; dalpha/dl = -kappa * L * alpha + s,
# L = graph Laplacian of inter-sector couplings. Common shift = LI (zero
# eigenvalue, unphysical); differences decay iff kappa>0.
# 2 sectors: difference delta obeys ddelta/dl = -2 kappa delta.
for kappa in (0.0, 0.01, 0.1, 0.175, 0.5):
    d_ir = ALPHA_UV * math.exp(-2 * kappa * lever)
    print(f"  kappa={kappa:<6} delta_IR={d_ir:.3e} {'PASS' if d_ir < ALPHA_TGT else 'FAIL'}")
print("  kappa_min = 0.175 sustained over full lever. kappa=0 = decoupled")
print("  sectors (5994C R4 countermodel, premises as stated). kappa<0")
print("  (repulsive mixing) makes splitting GROW in IR: also satisfies")
print("  every premise -- sign of kappa is not derived. Thermalisation")
print("  intuition suggests kappa>0; intuition is not a derivation, and")
print("  known LV models exist with both signs of running.")

print("\n== 8. TEGR epsilon_perp under RG (5997B) ==")
print("  Torsion coefficient deviations are d=4 (SME gravity s_munu class):")
print("  marginal, same flow equation, same gamma_min, same s=0 problem.")
print("  RG does not select the TEGR ray (12,-16,-1); at best it shrinks")
print("  distance to a ray that must already be the FP. Circular.")
eps = 0.01
for gamma in (0.0, 0.1, 0.35):
    print(f"  eps_UV={eps}, gamma={gamma}: eps_IR={eps*math.exp(-gamma*lever):.3e}")

print("\n== 9. Countermodels (all satisfy bridge premises) ==")
print("  M1 free vacuum: gamma=0, alpha=1/3 forever (thermo step 2 literal).")
print("  M2 weak coupling: gamma=0.006 (g=1), alpha_IR~0.19. FAIL bound.")
print("  M3 repulsive mixing kappa<0: alpha grows to O(1) in IR.")
print("  M4 source s=1e-12, gamma=0.35: alpha*=2.9e-12. FAIL bound.")
print("  M5 strong FP y=1, s=0: alpha_IR=1.1e-41 PASS -- but y,s posited.")
print("  Premises do not distinguish M1-M5: gamma/y/kappa/s are settings.")

print("\nDONE")
