#!/usr/bin/env python3
"""Crew 5961: sideband cutoff (folds 12/18/30, triality x Kapitza) + mass map. No fitting."""
import json, math
from math import gcd
from functools import reduce
from scipy.special import jv

MU, TAU = 206.768, 3477.44
out = {"crew": 5961, "date": "2026-12-23",
       "targets": {"mu_e": MU, "tau_e": TAU, "tau_mu": TAU/MU}}

# R1 fold identification
hs = [12, 18, 30]
lcm = reduce(lambda a, b: a*b//gcd(a, b), hs)
out["R1"] = {
    "classes_mod_h": {str(h): h for h in hs},
    "classes_simultaneous_mod_lcm": lcm,
    "classes_common_mod_gcd": reduce(gcd, hs),
    "classes_mod_3_triality_quotient": 3,
    "tower_per_mod3_sector": "infinite (n=3k+r, k in Z)",
    "staircase_counts": {"exceptional_E_only": 3, "E3_to_E8": 6,
                         "all_exceptional_G2F4E6E7E8": 5},
    "exponent_counts_ranks": [6, 7, 8],
    "note": "mod-h gives 12/18/30/180/6 classes, never 3; mod-3 gives 3 sectors "
            "only by inserting triality order, each sector an infinite tower; "
            "'3 steps' requires choosing exceptional-E list (excl. G2,F4,E3-E5) by hand",
}

# R2 symmetry patterns (exact eigenvalue structure, numeric instances)
import numpy as np
# (i) S3-invariant: aI + b(J-I) -> eigenvalues a+2b, a-b, a-b (1+2 at best; fully
#     triality-invariant function of the three 8s is degenerate by 5959/e-mu theorem)
# (ii) S2 axis: diag(x,y,y) -> 1+2
# (iii) chiral A2: m0 I + d * antisym generator -> m0, m0+d, m0-d arithmetic
arith_mu_pred = (TAU + 1) / 2
# Z3-circulant Hermitian (triality-cyclic, chiral): eig a+2r cos(phi+2pi k/3).
# Invariants: a=mean, sum(dev^2)=6r^2, prod(dev)=2r^3 cos(3phi).
vals = [1.0, MU, TAU]; a_mean = sum(vals)/3; dev = [v - a_mean for v in vals]
r_fit = math.sqrt(sum(d*d for d in dev)/6)
cos3phi = dev[0]*dev[1]*dev[2]/(2*r_fit**3)
phi_fit = math.acos(cos3phi)/3
special = {}
for name, ph in [("0", 0.0), ("pi/6", math.pi/6), ("pi/4", math.pi/4),
                 ("pi/3", math.pi/3), ("pi/2", math.pi/2),
                 ("2pi/12", 2*math.pi/12), ("2pi/18", 2*math.pi/18),
                 ("2pi/30", 2*math.pi/30)]:
    best = None
    for i in range(1, 200000):
        ra = i/200000*0.999
        ev = sorted(1 + 2*ra*math.cos(ph + 2*math.pi*k/3) for k in range(3))
        if ev[0] <= 0:
            continue
        mu_p, tau_p = ev[1]/ev[0], ev[2]/ev[0]
        if best is None or abs(math.log(mu_p/MU)) < best[0]:
            best = (abs(math.log(mu_p/MU)), ra, mu_p, tau_p)
    special[name] = {"r_over_a_fitted_to_mu": best[1], "tau_pred": best[3],
                     "tau_rel_err": best[3]/TAU - 1}
out["R2"] = {
    "S3_or_Z3_plus_T": "1+2 pattern (b real: eig a+2b, a-b, a-b); pair degenerate",
    "S2_axis": "1+2 pattern diag(x,y,y); one pair exactly degenerate",
    "chiral_Z3_circulant": "eig a+2r cos(phi+2pi k/3); phi=pi/2 arithmetic, "
                           "phi=0 is 1+2; general phi splits all three",
    "exact_fit_params": {"r_over_a": r_fit/a_mean, "phi_deg": math.degrees(phi_fit),
                         "note": "2 params (r/a, phi) fit 2 ratios exactly = zero "
                                 "prediction; neither value is fold/triality-discrete"},
    "special_phi_fit_r_to_mu": special,
    "arith_mu_pred_from_e_tau": arith_mu_pred,
    "arith_mu_rel_err": arith_mu_pred/MU - 1,
    "observed_step_ratio": (TAU/MU)/(MU),
    "note": "symmetry fixes pattern class only; splitting magnitudes/phase are "
            "drive inputs CPQR does not fix (5954 kappa/s give no phi, no r/a)",
}

# R3 Bessel truncation theorem numeric check: J_n(a) > 0 for n >= max(1, ceil(a))
r3 = {}
for a in [0.1, 0.5, 1.0, 2.5, 5.0, 10.0]:
    n0 = max(1, math.ceil(a))
    vals = [float(jv(n, a)) for n in range(n0, n0 + 30)]
    r3[str(a)] = {"n_start": n0, "all_positive_next30": all(v > 0 for v in vals),
                  "min_J_in_window": min(vals)}
out["R3"] = {"grid": r3,
             "theorem": "j_{n,1} > n (first zero), so J_n(a)>0 for all n>=a, n>=1: "
                        "infinitely many nonzero sidebands for every a>0; a=0 gives 1. "
                        "Exactly-3-nonzero impossible for all a."}

# R4 discrete-amplitude mass map, no scan/fit
A = {"kappa*": 0.45402316687, "s0.1": 0.1, "s0.3": 0.3, "s0.5": 0.5, "s1.0": 1.0,
     "18/12": 18/12, "30/18": 30/18, "30/12": 30/12, "12/18": 12/18,
     "12/30": 12/30, "18/30": 18/30, "(30-18)/12": 1.0,
     "6/12": 0.5, "6/18": 6/18, "6/30": 0.2}
r4, hits = {}, []
for name, a in A.items():
    j0, j1, j2 = (float(jv(n, a)) for n in (0, 1, 2))
    for variant, (mu, tau) in {"linear": (abs(j1/j2), abs(j0/j2)),
                               "squared": ((j1/j2)**2, (j0/j2)**2)}.items():
        e_mu, e_tau = mu/MU - 1, tau/TAU - 1
        r4[f"{name}|{variant}"] = {"a": a, "mu_e": mu, "tau_e": tau,
                                   "mu_rel_err": e_mu, "tau_rel_err": e_tau}
        if abs(e_mu) < 0.01 and abs(e_tau) < 0.01:
            hits.append(f"{name}|{variant}")
best = min(r4.items(), key=lambda kv: max(abs(math.log(kv[1]["mu_e"]/MU)),
                                          abs(math.log(kv[1]["tau_e"]/TAU))))
out["R4"] = {"n_candidates": len(r4), "hits_both_1pct": hits,
             "best_joint": {"label": best[0], **best[1]}, "all": r4}

# R5 fold-energy families, parameter-free relations
obs_ln = math.log(TAU)/math.log(MU)
obs_add = (TAU - 1)/(MU - 1)
r5 = {"observed_ln_ratio": obs_ln, "observed_additive_ratio": obs_add,
      "exp_family_pred_ln_ratio": (30-12)/(18-12),
      "power_family_pred_ln_ratio": math.log(30/12)/math.log(18/12),
      "additive_family_pred_ratio": (30-12)/(18-12),
      "h_power": {}}
for p in (1, 2, 3, 4):
    mu, tau = (18/12)**p, (30/12)**p
    r5["h_power"][str(p)] = {"mu_e": mu, "tau_e": tau,
                             "mu_rel_err": mu/MU-1, "tau_rel_err": tau/TAU-1}
out["R5"] = r5

# R6 sideband-energy, fold-fixed spacing
r6, hits6 = {}, []
for h in hs:
    for p in (1, 2):
        for form, (mu, tau) in {
                "1+n*h": ((1+h)**p, (1+2*h)**p),
                "1+n/h": ((1+1/h)**p, (1+2/h)**p)}.items():
            key = f"h{h}|p{p}|{form}"
            r6[key] = {"mu_e": mu, "tau_e": tau,
                       "mu_rel_err": mu/MU-1, "tau_rel_err": tau/TAU-1}
            if abs(mu/MU-1) < 0.01 and abs(tau/TAU-1) < 0.01:
                hits6.append(key)
out["R6"] = {"hits_both_1pct": hits6, "all": r6}

out["bars"] = {"exactly3_derived": False, "mu_tau_1pct": bool(hits or hits6),
               "grade": "PARTIAL", "ledger": "84 unchanged, not edited"}
with open("/home/hatch/workspace/theory/vortex_mechanics/crew5961_summary.json", "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps({k: out[k] for k in ("R1", "R2", "R5", "bars")}, indent=1))
print("R3 all positive:", all(v["all_positive_next30"] for v in r3.values()))
print("R4 candidates", len(r4), "hits", hits, "best", best[0],
      "mu_err %.3f%% tau_err %.3f%%" % (100*best[1]["mu_rel_err"], 100*best[1]["tau_rel_err"]))
print("R6 hits", hits6)
