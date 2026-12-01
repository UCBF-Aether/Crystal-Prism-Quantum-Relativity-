#!/usr/bin/env python3
"""
PAPER 5 PART 4 — TIME-VARYING w_a(a): can it resolve the Hubble tension?
CPQR Paper 5. Paper 4 ruled out a CONSTANT w_a (to |w_a| < 0.0002). Here we test
a TIME-VARYING w_a(a) that is 0 at recombination (preserving the CMB) and negative
at late times (boosting H0). Form: w_a(a) = w_0 * a^p, p = 2.
  At recombination (a ~ 0.001): w_a ~ w_0 * 1e-6 ~ 0. CMB preserved.
  At a = 1: w_a = w_0 (negative). Late-time acceleration from the aether.
The aether density: rho_a(a) = rho_a0 * a^(-3) * exp(-3*w_0*a^2/2) (from
  rho'/rho = -3(1+w)/a integrated for w = w_0*a^2).
H(a) = H0 * sqrt(Om_m*a^-3 + Om_L + Om_a * a^-3 * exp(-3*w_0*a^2/2) * ... )
  (here Om_a is the aether's present-day density fraction; the aether REPLACES
  CDM, so Om_a = 0.266 and there is no separate CDM. Om_L = 0.685 is kept.)
  NOTE: for w_0 < 0 the aether's density at a<1 is HIGHER than a^-3 scaling
  (it dilutes more slowly), so it contributes MORE to H at late times.
  But this also changes the distance to recombination. The test is whether
  theta_* (the acoustic scale) stays within 1% of Planck while H0 rises to ~73.
We scan w_0 from 0 to -1.5 and compute theta_* and the implied H0.
  H0 is NOT an input here; we fix the acoustic scale by requiring theta_* match
  Planck, then read off the H0 that results. (In practice we vary H0 and w_0
  and find the combination that keeps theta_* fixed and raises H0.)
  SIMPLIFICATION: we hold Omega_m, Omega_b, Omega_L fixed and vary H0 and w_0,
  computing theta_* for each pair. We report the (H0, w_0) pairs where theta_*
  is within 1% of Planck. If H0 ~ 73 appears, the tension is resolved.
The sound horizon r_s and angular diameter distance D_A are computed by
integrating H(a) (same machinery as Paper 4 Test 0, extended to time-varying w).
Prints only, never writes a file.
"""
import math

OM_M = 0.315
OM_B = 0.04924
OM_L = 0.685
OM_A = 0.266
OM_GAM = 2.469e-5/(0.674**2)
C_KMS = 299792.458
Z_STAR = 1089.9
THETA_STAR_PLANCK = 0.010411

def rho_a_factor(a, w0, p=2.0):
    # rho_a(a)/rho_a(1) = a^-3 * exp(-3*w0*a^p/p)
    return a**-3 * math.exp(-3.0*w0*(a**p)/p)

def E_of_a(a, H0, w0, p=2.0):
    # H(a)/H0, with the aether's time-varying w
    Om_m_a = OM_M  # baryons + aether, but aether has time-varying w
    # split: baryons (w=0) + aether (w=w0*a^p) + Lambda
    Om_b = OM_B
    Om_a = OM_A
    term_b = Om_b*a**-3
    term_a = Om_a*rho_a_factor(a, w0, p)
    term_L = OM_L
    term_r = OM_GAM*(1+3.046*(7.0/8.0)*(4.0/11.0)**(4.0/3.0))*a**-4
    return math.sqrt(term_b + term_a + term_L + term_r)

def theta_star(H0, w0, p=2.0):
    # sound horizon r_s (comoving) and comoving distance D_C to recombination
    H0_c = H0/C_KMS
    def H_c(a):
        return H0_c*E_of_a(a, H0, w0, p)
    # r_s = integral c_s/(a^2 H) da from 0 to a_*
    def cs(a):
        R = (3.0*OM_B/(4.0*OM_GAM))*a
        return 1.0/math.sqrt(3.0*(1.0+R))
    n = 4000
    a_star = 1.0/(1.0+Z_STAR)
    # r_s = int c_s/(a^2 H) da = int [c_s/(a*H_c)] dln a  (H_c in 1/Mpc, result in Mpc)
    lo, hi = math.log(1e-8), math.log(a_star)
    dlna = (hi-lo)/n
    s_rs = 0.0
    s_DC = 0.0
    for i in range(n+1):
        lna = lo + i*dlna
        a = math.exp(lna)
        f_rs = cs(a)/(a*H_c(a))
        w = 0.5 if i in (0, n) else 1.0
        s_rs += w*f_rs
    r_s = s_rs*dlna
    # D_C = int c/(a^2 H) da from a_star to 1 = int [1/(a*H_c)] dln a
    lo2, hi2 = math.log(a_star), math.log(1.0)
    dlna2 = (hi2-lo2)/n
    for i in range(n+1):
        lna = lo2 + i*dlna2
        a = math.exp(lna)
        f_DC = 1.0/(a*H_c(a))
        w = 0.5 if i in (0, n) else 1.0
        s_DC += w*f_DC
    D_C = s_DC*dlna2
    return r_s/D_C, r_s, D_C

print("=== PAPER 5 PART 4: TIME-VARYING w_a(a) = w_0 * a^2 — Hubble tension ===")
print("Scan w_0 and H0; report pairs where theta_* is within 1% of Planck (0.010411).")
print("If H0 ~ 73 appears with theta_* fixed, the tension is resolved.")
print()
print("  w_0    |  H0   |  theta_*  |  err vs Planck  |  verdict")
best = None
for w0 in [0.0, -0.3, -0.5, -0.7, -1.0, -1.3]:
    for H0 in [67.4, 70.0, 73.0]:
        th, rs, DC = theta_star(H0, w0)
        err = (th-THETA_STAR_PLANCK)/THETA_STAR_PLANCK*100.0
        ok = abs(err) < 1.0
        print(f"  {w0:5.1f}  | {H0:5.1f} | {th:.6f} | {err:+7.2f}% | {'PASS (<1%)' if ok else 'fail'}")
        if ok and H0 >= 72.0:
            best = (w0, H0, err)
print()
if best:
    print(f"RESOLVED: w_0 = {best[0]}, H0 = {best[1]} gives theta_* within {best[2]:+.2f}% of Planck.")
else:
    print("NOT RESOLVED by w_a(a) = w_0*a^2 in this scan: no (w_0, H0~73) pair keeps theta_* within 1%.")
print("NOTE: this holds Omega_m, Omega_b, Omega_L fixed. A full fit would vary them too.")
