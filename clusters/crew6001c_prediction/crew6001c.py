#!/usr/bin/env python3
"""Verify CPQR prediction packet (Crew 6001C). Stdlib only, deterministic.

Checks: JSON structure/values, kappa=1+gamma, Sun-limb deflection,
SHA-256 hashes vs SHA256SUMS.txt, grading logic on synthetic cases.
Exit 0 = all pass, 1 = failure. Survival logic never proves exact zero.
"""
import hashlib, json, math, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
# If run from crew folder copy, fall back to theory/prediction
if not (HERE / "prediction.json").exists():
    alt = HERE.parents[1] / "prediction"
    if (alt / "prediction.json").exists():
        HERE = alt

fails = []
def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok:
        fails.append(name)

data = json.loads((HERE / "prediction.json").read_text())
check("label-not-solved", "NOT SOLVED" in data["label"], data["label"][:60])
check("frozen-date", data["frozen_date"] == "2026-12-26")
preds = {p["id"]: p for p in data["predictions"]}
check("three-predictions", set(preds) == {"P1-pure-TT", "P2-zero-birefringence", "P3-kappa-conditional"})
check("P1-zero", preds["P1-pure-TT"]["value"] == 0)
check("P2-zero", preds["P2-zero-birefringence"]["value"] == 0)
kappa = preds["P3-kappa-conditional"]["value"]
check("P3-kappa-2", kappa == 2)
gamma = kappa - 1  # kappa = 1 + gamma (Crew 5994A)
check("kappa-1-plus-gamma", gamma == 1, f"gamma={gamma}")

# Sun-limb deflection theta = 2*kappa*GM/(b c^2) with kappa=2 -> 4GM/(bc^2)
G, M, b, c = 6.67430e-11, 1.98847e30, 6.9634e8, 299792458.0
theta_arcsec = math.degrees(2 * kappa * G * M / (b * c**2)) * 3600
check("sun-limb-1.7496", abs(theta_arcsec - 1.7496) < 0.002, f"{theta_arcsec:.4f} arcsec")
# Countermodel cones named in packet
check("composite-xi", abs(math.sqrt(3/4) - 0.866025) < 1e-6, f"{math.sqrt(3/4):.6f}")
check("disformal-xi", abs(2/math.sqrt(3) - 1.154701) < 1e-6, f"{2/math.sqrt(3):.6f}")

# Hashes
sums = {}
for line in (HERE / "SHA256SUMS.txt").read_text().splitlines():
    if line.strip():
        h, name = line.split()
        sums[name] = h
for name in ["prediction.json", "README.md", "GRADING.md"]:
    actual = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
    check(f"sha256-{name}", sums.get(name) == actual, actual[:16] + "...")

# Grading logic (synthetic): mirrors GRADING.md bars
def grade_p1(sigma, frac, replicated, upper95=None):
    if sigma >= 5 and replicated and frac > 0.001:
        return "FALSIFIED"
    if upper95 is not None and upper95 < 0.01 and sigma < 5:
        return "SURVIVED"
    return "INCONCLUSIVE"

def grade_p3(gamma_minus1, sigma):
    if sigma >= 5 and abs(gamma_minus1) > 1e-6:
        return "FALSIFIED"
    return "SURVIVED" if sigma < 5 else "INCONCLUSIVE"

check("grade-P1-kill", grade_p1(6, 0.05, True) == "FALSIFIED")
check("grade-P1-survive", grade_p1(0, 0, False, upper95=0.005) == "SURVIVED")
check("grade-P1-weak", grade_p1(3, 0.05, True) == "INCONCLUSIVE")
check("grade-P3-kill", grade_p3(5e-6, 6) == "FALSIFIED")
check("grade-P3-cassini-like", grade_p3(2.1e-5, 0.9) == "SURVIVED")

print("ALL PASS" if not fails else f"FAILURES: {fails}")
sys.exit(1 if fails else 0)
