#!/usr/bin/env python3
"""Crew 5961 independent verify: Bessel by power series, circulant by numpy eig,
fold relations by exact fractions. Compares against crew5961_summary.json."""
import json, math
from fractions import Fraction
import numpy as np

MU, TAU = 206.768, 3477.44
S = json.load(open("/home/hatch/workspace/theory/vortex_mechanics/crew5961_summary.json"))
ok = []

def bessel_series(n, x, terms=80):
    return sum(((-1)**k) * (x/2)**(2*k+n) / (math.factorial(k)*math.factorial(k+n))
               for k in range(terms))

# R4 best candidate recomputed by series
best = S["R4"]["best_joint"]; a = best["a"]
mu = (bessel_series(1, a)/bessel_series(2, a))**2
tau = (bessel_series(0, a)/bessel_series(2, a))**2
ok.append(("R4 best mu", abs(mu - best["mu_e"]) < 1e-9*mu))
ok.append(("R4 best tau", abs(tau - best["tau_e"]) < 1e-9*tau))
# R4 zero hits rechecked over full discrete set by series
hits = 0
for label, cand in S["R4"]["all"].items():
    aa = cand["a"]; p = 2 if label.endswith("squared") else 1
    m = abs(bessel_series(1, aa)/bessel_series(2, aa))**p
    t = abs(bessel_series(0, aa)/bessel_series(2, aa))**p
    hits += abs(m/MU-1) < 0.01 and abs(t/TAU-1) < 0.01
ok.append(("R4 zero hits", hits == 0))
# R3 positivity by series at a=2.5, n>=3
ok.append(("R3 J_n(2.5)>0 n=3..12",
           all(bessel_series(n, 2.5) > 0 for n in range(3, 13))))
# R2 circulant exact-fit params via numpy eig of circulant matrix
phi = math.radians(S["R2"]["exact_fit_params"]["phi_deg"])
ra = S["R2"]["exact_fit_params"]["r_over_a"]
b = ra*complex(math.cos(phi), math.sin(phi))  # a=1, |b|=r
C = np.array([[1, b, np.conj(b)], [np.conj(b), 1, b], [b, np.conj(b), 1]])
ev = sorted(np.linalg.eigvalsh(C).real)
ok.append(("R2 circulant ratios", abs(ev[1]/ev[0]-MU) < 1e-6*MU
           and abs(ev[2]/ev[0]-TAU) < 1e-6*TAU))
# R5 relations exact
ok.append(("R5 exp pred=3", Fraction(30-12, 18-12) == 3))
ok.append(("R5 obs ln ratio", abs(math.log(TAU)/math.log(MU)
                                  - S["R5"]["observed_ln_ratio"]) < 1e-12))
ok.append(("R1 lcm/gcd", math.lcm(12, 18, 30) == 180 and math.gcd(12, 18, 30) == 6))
for name, passed in ok:
    print(("PASS" if passed else "FAIL"), name)
print("ALL PASS" if all(p for _, p in ok) else "FAILURES PRESENT")
