#!/usr/bin/env python3
"""Inverse symbolic search for the CPQR magic numbers.
Targets: G-factor 0.966535, its reciprocal 1.0346237, tilt amplitude 0.66.
Method: generate a large library of simple expressions from named base
constants and report the closest matches with relative errors.
Numerology warning is built in: the script prints how many expressions
were tried, so a 0.01% hit from ~1e5 tries is expected by chance.
"""
import math, itertools

phi = (1 + math.sqrt(5)) / 2
BASE = {
    "pi": math.pi, "e": math.e, "phi": phi, "sqrt2": math.sqrt(2),
    "sqrt3": math.sqrt(3), "sqrt5": math.sqrt(5), "ln2": math.log(2),
    "gamma_E": 0.5772156649, "1/137.036": 1/137.035999084,
    "alpha_EM": 1/137.035999084, "mp/me": 1836.15267343,
    "mmu/me": 206.7682830, "mtau/me": 3477.15,
    "Koide2/3": 2/3, "1/3": 1/3, "2/3": 2/3, "3/4": 3/4, "4/5": 4/5,
    "5/6": 5/6, "7/8": 7/8, "9/10": 9/10, "29/30": 29/30,
    "Omega_b": 0.0493, "Omega_m": 0.315, "Omega_L": 0.685,
    "sin60": math.sin(math.radians(60)), "cos36": math.cos(math.radians(36)),
    "sin54": math.sin(math.radians(54)), "sqrt(phi)": math.sqrt(phi),
    "phi^2": phi**2, "1/phi": 1/phi, "1/phi^2": 1/phi**2,
    "pi/4": math.pi/4, "pi/3": math.pi/3, "2pi/3": 2*math.pi/3,
    "zeta3": 1.2020569, "1/e": 1/math.e, "1-1/e": 1-1/math.e,
    "sqrt(1-1/e)": math.sqrt(1-1/math.e),
}
TARGETS = {
    "G-factor 0.966535": 0.966535,
    "1/G-factor 1.0346237": 1/0.966535,
    "tilt amp 0.66": 0.66,
    "alpha 1.0441": 1.0441,
    "tilt amp EXACT SPARC 0.6685": 0.6685,
    "tilt amp EXACT PROBES 0.6698": 0.6698,
    "tilt amp mean 0.66915": (0.6685+0.6698)/2,
}

# generate expressions: base values + unary transforms + binary combos + a few 3-term forms
exprs = {}  # value -> description (keep first/shortest)
def add(val, desc):
    if val is None or not (0.01 < val < 100) or math.isnan(val) or math.isinf(val):
        return
    if val not in exprs:
        exprs[val] = desc

for name, v in BASE.items():
    add(v, name)
    add(1/v, f"1/({name})")
    add(1-v, f"1-({name})")
    add(v**2, f"({name})^2")
    add(math.sqrt(v) if v > 0 else None, f"sqrt({name})")

names = list(BASE)
for a, b in itertools.permutations(names, 2):
    va, vb = BASE[a], BASE[b]
    add(va+vb, f"{a}+{b}")
    add(va-vb, f"{a}-{b}")
    add(va*vb, f"{a}*{b}")
    add(va/vb, f"{a}/{b}")
    add(va**2/vb, f"{a}^2/{b}")
    add(va/(vb+1), f"{a}/({b}+1)")
    add(1-va/vb, f"1-{a}/{b}")
    add((va+vb)/2, f"({a}+{b})/2")
# a few three-term forms
for a, b, c in itertools.permutations(names, 3):
    va, vb, vc = BASE[a], BASE[b], BASE[c]
    add(va*vb/vc, f"{a}*{b}/{c}")
    add((va-vb)/vc, f"({a}-{b})/{c}")

print(f"expressions tried: {len(exprs):,}")
vals = sorted(exprs)
for tname, t in TARGETS.items():
    best = []
    for v in vals:
        err = abs(v - t) / t * 100
        best.append((err, v, exprs[v]))
    best.sort()
    print(f"\n=== {tname} (target {t}) ===")
    for err, v, desc in best[:8]:
        print(f"  {desc:38s} = {v:.7f}   err {err:.4f}%")
