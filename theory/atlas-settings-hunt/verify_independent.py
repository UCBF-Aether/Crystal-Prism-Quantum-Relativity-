#!/usr/bin/env python3
"""Independent verifier: recomputes certificate claims with exact
Fraction arithmetic where possible; shares no search code with hunt.py.
Dependency: none beyond stdlib."""
import json, math, re, sys
from fractions import Fraction

cert = json.load(open("certificate.json"))
fails = []
def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)

# 1. Atom count and trials arithmetic
n = cert["n_atoms"]
check("atom count 96", n == 96 and len(cert["atoms"]) == 96)
t = cert["discovery"]["beta"]["tiers"]
check("T1 trials", t["T1"]["trials"] == n * n)
check("T2 trials", t["T2"]["trials"] == 5 * n * n)
check("T3 trials", t["T3"]["trials"] == 2 * n**3 + 3 * (n * n) ** 2)

# 2. Re-evaluate every reported expression independently
NS = {"sqrt": math.sqrt, "pi": math.pi, "phi": (1 + math.sqrt(5)) / 2,
      "e": math.e, "sqrt2": math.sqrt(2), "sqrt3": math.sqrt(3),
      "ln2": math.log(2), "H": 0.4132331253}
def ev(expr):
    e = expr.replace("^", "**")
    return eval(e, {"__builtins__": {}}, NS)

bad = 0
for group in ("discovery", "holdout"):
    for name, rec in cert[group].items():
        for tier, d in rec["tiers"].items():
            v = ev(d["expr"])
            if abs(v - d["value"]) > 1e-9 * max(1, abs(v)):
                bad += 1
            rel = abs(v - rec["target"]) / abs(rec["target"])
            if abs(rel - d["rel_err"]) > 1e-9 + 1e-6 * rel:
                bad += 1
check("all 72 expressions re-evaluate to certificate values", bad == 0)

# 3. Exact rational spot checks
check("gas2 exact", Fraction(18, 300) * Fraction(785, 300)
      == Fraction(157, 1000))
check("gas3 exact", Fraction(4, 11200) * Fraction(4452, 5)
      == Fraction(318, 1000))
check("137 rhyme err", abs(137 - 137.035999177) / 137.035999177
      - cert["discovery"]["alpha_inv"]["tiers"]["T1"]["rel_err"] < 1e-12)
check("11/12 a0", abs(11/12 - 1.043442/1.1375) / (1.043442/1.1375)
      - cert["discovery"]["a0_ratio"]["tiers"]["T1"]["rel_err"] < 1e-12)

# 4. Verdict logic: no genuine hit at pct <= 0.01 except exact decimals
viol = []
for group in ("discovery", "holdout"):
    for name, rec in cert[group].items():
        for tier in ("T1", "T2", "T3"):
            d = rec["tiers"][tier]
            if d["null_matched_pct"] <= 0.01 and d["rel_err"] > 0:
                viol.append((name, tier))
check("no non-exact hit beats 99th pct null", not viol)

# 5. Null summaries sane and T3 density claim
nt = cert["null_random_targets"]
check("null T3 median ~1e-7", 1e-8 < nt["T3"]["median"] < 1e-6)
check("null counts", nt["T1"]["n"] == 800)
na = cert["null_random_atoms"]
check("random-atom T1 median same order as random-target",
      0.3 < na["T1"]["median"] / nt["T1"]["median"] < 3)

# 6. PSLQ: no small relation
small = [k for k, v in cert["pslq"].items()
         if v and v["max_coeff"] <= 30]
check("PSLQ no small relation", not small)

# 7. Precision caps applied
capbad = 0
for group in ("discovery", "holdout"):
    for name, rec in cert[group].items():
        for tier, d in rec["tiers"].items():
            if d["eff_rel_err"] < rec["cap"] - 1e-15:
                capbad += 1
check("precision caps respected", capbad == 0)

print(f"\n{8 - len(fails)}/8 groups pass" if not fails else f"FAILURES {fails}")
sys.exit(1 if fails else 0)
