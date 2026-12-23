#!/usr/bin/env python3
"""Independent verify Crew 5964: exact sympy + brute theta scan (no shared code)."""
import json, math, pathlib
import sympy as sp
th = sp.symbols('theta', real=True)
# parity exact
assert sp.simplify(sp.cos(3*(th+sp.pi)) + sp.cos(3*th)) == 0
assert sp.simplify(sp.cos(6*(th+sp.pi)) - sp.cos(6*th)) == 0
# exact cos patterns at minima
pat = lambda d: sorted([sp.nsimplify(sp.cos(sp.rad(d+120*k)), [sp.sqrt(3)]) for k in range(3)],
                       key=lambda x: float(x))
assert pat(0) == [sp.Rational(-1,2)]*2 + [1]
assert pat(60) == [-1] + [sp.Rational(1,2)]*2
assert pat(30) == [-sp.sqrt(3)/2, 0, sp.sqrt(3)/2]
assert pat(90) == [-sp.sqrt(3)/2, 0, sp.sqrt(3)/2]
# brute-force max tau/e over theta at eps_max, all maps
eps = 0.45402316687; best = {}
for name, f in [("linear", lambda x: 1+x), ("exp", math.exp), ("inverse", lambda x: 1/(1+x))]:
    m = 0
    for i in range(72001):
        t = 2*math.pi*i/72000
        v = sorted(f(eps*math.cos(t+2*math.pi*k/3)) for k in range(3))
        m = max(m, v[2]/v[0])
    best[name] = m
assert best["linear"] <= (1+eps)/(1-eps)+1e-9
assert best["exp"] <= math.exp(2*eps)+1e-9
assert best["inverse"] <= (1+eps)/(1-eps)+1e-9
# required eps algebra exact-ish
TAU = sp.Rational(347744, 100)
assert abs(float((TAU-1)/(TAU+1)) - 0.999425029610975) < 1e-12
s = json.loads((pathlib.Path(__file__).parent/"crew5964_summary.json").read_text())
assert s["R2"]["hits_both_1pct"] == 0 and s["R2"]["n_candidates"] == 72
assert abs(s["R3"]["bound_linear_or_inverse_tau_e"] - (1+eps)/(1-eps)) < 1e-12
print("brute max tau/e at eps_max:", best)
print("ALL PASS crew5964 verify")
