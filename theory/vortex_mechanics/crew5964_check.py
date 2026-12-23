#!/usr/bin/env python3
"""Crew 5964: triality-breaking field under driven selection (see prereg)."""
import json, math, pathlib
import numpy as np

OUT = pathlib.Path(__file__).parent
MU, TAU = 206.768, 3477.44
res = {"crew": 5964, "date": "2026-12-23",
       "targets": {"mu_e": MU, "tau_e": TAU, "tau_mu": TAU/MU}}

# R1: invariant ring / evenness. cos3theta is odd under Phi->-Phi
# (theta->theta+pi: cos(3theta+3pi)=-cos3theta); rho^2,rho^4 even;
# first even angular invariant (rho^3cos3theta)^2 ~ rho^6(1+cos6theta)/2.
ths = np.linspace(0, 2*np.pi, 200001)
res["R1"] = {
 "cos3_odd_max_err": float(np.max(np.abs(np.cos(3*(ths+np.pi))+np.cos(3*ths)))),
 "cos6_even_max_err": float(np.max(np.abs(np.cos(6*(ths+np.pi))-np.cos(6*ths)))),
 "gamma_from_even_selection": 0,
 "first_angular_term": "eta*rho^6*cos6theta",
}
def pattern(theta_deg):
    c = sorted(math.cos(math.radians(theta_deg+120*k)) for k in range(3))
    gaps = [c[1]-c[0], c[2]-c[1]]
    if min(gaps) < 1e-12: kind = "degenerate pair"
    elif abs(gaps[0]-gaps[1]) < 1e-12: kind = "arithmetic progression"
    else: kind = "generic"
    return {"theta_deg": theta_deg, "cos_sorted": c, "gaps": gaps, "kind": kind}
# eta>0 minima cos6th=-1: th=30+60k ; eta<0: th=0+60k (mod 120 shown)
res["R1"]["minima_eta_pos"] = [pattern(t) for t in (30, 90)]
res["R1"]["minima_eta_neg"] = [pattern(t) for t in (0, 60)]
res["R1"]["eta_zero"] = "theta flat/unselected (continuous free parameter)"

res["R1"]["mixed_cubic_sextic"] = {
 "V_theta": "g*cos3theta + eta*cos6theta, u=cos3theta, cos6=2u^2-1",
 "stationary": "sin3theta=0 (axis/degenerate) or u*=-g/(4eta)",
 "generic_theta_requires": "|g|<4eta and ratio g/eta as continuous input = fit; driven selection g=0 gives u*=0 (arithmetic, eta>0) or axis minima (eta<0)"}
# R2/R3
eps_cands = {"A_eff=1/24": 1/24, "s^2=1/6": 1/6, "1/4": 0.25,
             "E2_eff=13/48": 13/48, "s=1/sqrt6": 1/math.sqrt(6),
             "kappa*": 0.45402316687}
def ratios(theta_deg, eps, f):
    m = sorted(f(eps*math.cos(math.radians(theta_deg+120*k))) for k in range(3))
    return m[1]/m[0], m[2]/m[0]
maps = {"linear": lambda x: 1+x, "exp": math.exp, "inverse": lambda x: 1/(1+x)}
rows, hits = [], 0
for tname, thetas in [("eta>0", (30, 90)), ("eta<0", (0, 60))]:
    for th in thetas:
        for en, eps in eps_cands.items():
            for mn, f in maps.items():
                mu, tau = ratios(th, eps, f)
                ok = abs(mu/MU-1) <= 0.01 and abs(tau/TAU-1) <= 0.01
                hits += ok
                rows.append({"case": tname, "theta": th, "eps_name": en, "eps": eps,
                             "map": mn, "mu_e": mu, "tau_e": tau,
                             "mu_rel_err": mu/MU-1, "tau_rel_err": tau/TAU-1, "hit": ok})
best = max(rows, key=lambda r: r["tau_e"])
res["R2"] = {"n_candidates": len(rows), "hits_both_1pct": hits,
             "max_tau_e_candidate": best,
             "pattern_relations": {
               "arithmetic_mu_pred_from_e_tau": (1+TAU)/2,
               "arithmetic_mu_rel_err": ((1+TAU)/2)/MU-1,
               "geometric_mu_pred": math.sqrt(TAU),
               "geometric_mu_rel_err": math.sqrt(TAU)/MU-1,
               # inverse map arithmetic in 1/m: 1/mu=(1/e+1/tau)/2
               "harmonic_mu_pred": 2/(1+1/TAU),
               "harmonic_mu_rel_err": (2/(1+1/TAU))/MU-1}}
eps_max = max(eps_cands.values())
res["R3"] = {
 "eps_max_discrete": eps_max,
 "bound_linear_or_inverse_tau_e": (1+eps_max)/(1-eps_max),
 "bound_exp_tau_e": math.exp(2*eps_max),
 "eps_required_linear": (TAU-1)/(TAU+1),
 "eps_required_exp": math.log(TAU)/2,
 "eps_required_inverse": (TAU-1)/(TAU+1),
 "shortfall_factor_linear_eps": ((TAU-1)/(TAU+1))/eps_max,
 "shortfall_factor_exp_eps": (math.log(TAU)/2)/eps_max,
 "odds_misuse_control": {
   "ln7": math.log(7), "ln42.3": math.log(42.3),
   "exp_bound_ln42.3": math.exp(2*math.log(42.3)),
   "exp_bound_ln42.3_rel_err_vs_tau": math.exp(2*math.log(42.3))/TAU-1,
   "note": "odds over D5 alternatives, not field magnitude; even misused, exp bound misses; linear eps>1 gives negative mass eigenvalue"}}

# R4 orbit average: sum_k cos(theta+120k)=0 exactly (traceless cancels)
res["R4"] = {"orbit3_cos_sum_max_abs": float(max(
    abs(sum(math.cos(t+2*np.pi*k/3) for k in range(3))) for t in ths[::100])),
 "flat_theta": "unselected; discrete eps capped by R3 bound at any theta",
 "one_bit": "selects only among R1 discrete minima (degenerate/arithmetic)"}

# R5 sign rep
res["R5"] = {"eig_pattern": "a, a-b, a+b (arithmetic)",
 "arithmetic_mu_rel_err": ((1+TAU)/2)/MU-1,
 "squared_mu_pred": ((1+math.sqrt(TAU))/2)**2,
 "squared_mu_rel_err": ((1+math.sqrt(TAU))/2)**2/MU-1}

res["verdict"] = "PARTIAL (quantified no-go); NOT SOLVED for mass ratios"
res["ledger"] = "84 unchanged (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED), not edited"
(OUT/"crew5964_summary.json").write_text(json.dumps(res, indent=1)+"\n")
print(json.dumps(res, indent=1))
assert hits == 0 and res["R3"]["bound_exp_tau_e"] < 3
print("OK crew5964")
