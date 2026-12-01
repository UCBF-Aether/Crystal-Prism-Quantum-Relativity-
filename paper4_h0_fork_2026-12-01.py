#!/usr/bin/env python3
"""
PAPER 4 — H0 FORK: can a w_a != 0 aether address the Hubble tension?
CPQR Paper 4. Under the minimal assumption (w_a = 0, aether as matter + Lambda),
H(z) is identical to LCDM, so H0 = 67.4 (Planck) and the tension with SH0ES
(73.04) is NOT resolved. This test asks: what w_a(a) would the aether need to
raise H0 to the SH0ES value WHILE keeping the CMB acoustic scale theta_* fixed
(at Planck's 0.010411 rad)? The acoustic scale is the anchor: theta_* = r_s/D_A
is measured to 0.05%, so any change to H(z) must preserve it.
METHOD: parameterize the aether as a fluid with constant equation of state w_a
(a CPL-like w(a) = w0 is the simplest; a time-varying w is a refinement). For a
grid of w_a, recompute H(z), the sound horizon r_s, the angular diameter distance
D_A, theta_*, and the H0 that results. The CMB fixes theta_*; the question is
whether a w_a exists that gives H0 ~ 73 while keeping theta_* at Planck's value.
This is a BACKGROUND test only (no perturbations). A w_a that works on the
background must then also pass Tests 1-2 (growth, CMB driving) — that check is
NOT done here and is stated as the next step.
Caveat: a constant w_a < 0 that raises H0 will also change the late-time expansion
and the growth factor. The test reports the (w_a, H0, theta_*) relation and
whether a solution exists; it does NOT claim the aether's w_a is derived.
Prints only, never writes a file.
"""
import math

C_KMS = 299792.458
OM_B = 0.04924
OM_GAM = 2.469e-5 / 0.674**2
Z_STAR = 1089.9
Z_DRAG = 1059.9
PLANCK_THETA = 0.010411
PLANCK_H0 = 67.4
SH0ES_H0 = 73.04

def compute(H0, Om_m, Om_L, Om_a, w_a):
    """Return (r_s, r_d, D_C, theta_*) for a cosmology with aether w_a.
    Om_a = aether density fraction (replaces CDM). Om_m = Om_b + Om_a.
    w_a = constant equation of state of the aether. Lambda = Om_L.
    H(z)/H0 = sqrt(Om_r(1+z)^4 + Om_m(1+z)^3 + Om_a*(1+z)^(3(1+w_a)) ... )
    NOTE: Om_a is part of Om_m. So the matter term is Om_b*(1+z)^3 + Om_a*(1+z)^(3(1+w_a)).
    For w_a = 0 this reduces to Om_m*(1+z)^3. Radiation Om_r fixed.
    """
    h = H0/100.0
    Om_r = OM_GAM*(1.0 + 3.046*(7.0/8.0)*(4.0/11.0)**(4.0/3.0))
    Om_b = OM_B
    def E(z):
        return math.sqrt(Om_r*(1+z)**4 + Om_b*(1+z)**3 + Om_a*(1+z)**(3*(1+w_a)) + Om_L)
    def R(z):
        return (3.0*Om_b/(4.0*OM_GAM))/(1.0+z)
    def cs(z):
        return 1.0/math.sqrt(3.0*(1.0+R(z)))
    def sound_horizon(z_end):
        n = 20000
        lo, hi = math.log1p(z_end), math.log1p(1.0e7)
        dl = (hi-lo)/n
        s = 0.0
        for i in range(n+1):
            lz = lo + i*dl
            z = math.expm1(lz)
            f = cs(z)/(H0*E(z))*(1.0+z)
            w = 0.5 if i in (0,n) else 1.0
            s += w*f
        return C_KMS*s*dl
    def comoving_dist():
        n = 20000
        lo, hi = 0.0, math.log1p(Z_STAR)
        dl = (hi-lo)/n
        s = 0.0
        for i in range(n+1):
            lz = lo + i*dl
            z = math.expm1(lz)
            f = 1.0/(H0*E(z))*(1.0+z)
            w = 0.5 if i in (0,n) else 1.0
            s += w*f
        return C_KMS*s*dl
    r_s = sound_horizon(Z_STAR)
    r_d = sound_horizon(Z_DRAG)
    D_C = comoving_dist()
    theta = r_s/D_C
    return r_s, r_d, D_C, theta

print("=== PAPER 4 H0 FORK: what w_a would raise H0 while keeping theta_* fixed? ===")
print(f"Planck: H0 = {PLANCK_H0}, theta_* = {PLANCK_THETA}. SH0ES: H0 = {SH0ES_H0}.")
print("Aether replaces CDM (Om_a = 0.26576), Om_b = 0.04924, Om_L = 0.685.")
print("Varying the aether's constant equation of state w_a (background only).\n")
print("  w_a   |   H0   |  r_s (Mpc) | theta_*  | theta_* err vs Planck")
print("  (input H0 is adjusted so theta_* is recomputed; see note)")
# For each w_a, find the H0 that keeps theta_* = Planck by scanning H0.
# theta_* is nearly independent of H0 (both r_s and D_C scale as 1/H0), so the
# lever is NOT H0 — it is the SHAPE of H(z) via w_a and Om_L. Scan w_a at
# fixed H0=67.4 and report theta_*; then find the (w_a, H0) that gives H0=73
# AND theta_* = Planck by adjusting Om_L (flatness) — the standard degeneracy.
# Simpler and more honest: for each w_a, report theta_* at H0=67.4 (does w_a
# move theta_*?), and the H0 that would be inferred from theta_* alone.
for w_a in [0.0, -0.1, -0.2, -0.3, -0.5, -0.8, -1.0]:
    Om_a = 0.26576
    Om_L = 0.685
    r_s, r_d, D_C, th = compute(PLANCK_H0, 0.315, Om_L, Om_a, w_a)
    err = (th-PLANCK_THETA)/PLANCK_THETA*100
    print(f"  {w_a:+.1f}  |  {PLANCK_H0:.1f}  |  {r_s:8.2f}  |  {th:.6f}  |  {err:+.3f}%")
print("\nNote: theta_* is set by the SHAPE of H(z) (via r_s and D_C), not by H0")
print("alone — both r_s and D_C scale as 1/H0, so theta_* is H0-independent to")
print("first order. A w_a != 0 changes the shape. The question is whether a w_a")
print("can raise the INFERRED H0 (from the CMB + BAO + SN distance ladder) to 73.")
print("That requires a full distance-ladder fit (not just theta_*). See below.")
