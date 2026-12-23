#!/usr/bin/env python3
"""Crew 5968 observer boundary dynamics. Geometry/score head reused
from crew5955_check.py (stated input, prereg)."""
import json, math, pathlib
import numpy as np
from scipy.linalg import solve_continuous_lyapunov
here = pathlib.Path(__file__).parent
src = (here / "crew5955_check.py").read_text()
head = src.split("res = {}")[0]
g = {}; exec(head, g)
P, w, PtP, score = g["P"], g["w"], g["PtP"], g["score"]
rng = np.random.default_rng(5968); N = 200000
g["rng"] = rng  # gauss_cov closure uses module-global rng in exec dict? rebind below

def sample(Sigma, n=N):
    L = np.linalg.cholesky(Sigma + 1e-12*np.eye(8))
    return rng.standard_normal((n, 8)) @ L.T

def steady(M):
    A = np.eye(8) + M
    return solve_continuous_lyapunov(A, 2*np.eye(8))

def run(name, M, gamma):
    S = steady(M)
    r = score(sample(S))
    r.update(gamma=gamma, leakage_frac=float(np.trace(P@S@P.T)/np.trace(S)),
             var_diag=np.diag(S).round(6).tolist(),
             eigs=np.linalg.eigvalsh(S).round(6).tolist())
    print(name, gamma, "joint %.3f D5 %.3f A2 %.3f leak %.4f" %
          (r["joint_enrich"], r["D5_enrich"], r["A2_enrich"], r["leakage_frac"]))
    return r

res = {}
gammas = [0, 0.3, 1, 3, 10, 30, 100]
models = {
 "COLL": lambda gm: gm*PtP,
 "COORDW": lambda gm: gm*np.diag(w),
 "REV": lambda gm: gm*0.6*np.diag(1-w),
 "UNIF": lambda gm: gm*0.375*np.eye(8),
}
for name, f in models.items():
    for gm in gammas:
        if name in ("REV", "UNIF") and gm not in (1, 10, 100):
            continue
        res[f"{name}_g{gm}"] = run(name, f(gm), gm)
for a in (0.25, 0.5, 0.75):
    for gm in (3, 10, 30):
        res[f"MIX_a{a}_g{gm}"] = run(f"MIX{a}", gm*(a*PtP+(1-a)*np.diag(w)), gm)

# exact COLL leakage formula check: row eig 1/(1+gamma), ker 1
coll_exact = {str(gm): 3/(1+gm)/(3/(1+gm)+5) for gm in gammas}
gamma_leak05 = None
for gm in np.linspace(0, 200, 20001):
    if 3/(1+gm)/(3/(1+gm)+5) < 0.05:
        gamma_leak05 = float(gm); break

# Zeno 2-state: H=Omega sigma_x, dephasing gamma_z (L=sqrt(gz/2) sigma_z)
# Bloch: dx=-gz x ; dy=-gz y-2 Om z ; dz=2 Om y ; z=p_min-p_maj... p=(1+z)/2
def zeno(gz, p0, T=5.0, Om=1.0):
    # exact via matrix exp of 3x3 generator
    from scipy.linalg import expm
    A = np.array([[-gz, 0, 0], [0, -gz, -2*Om], [0, 2*Om, 0]])
    v = expm(A*T) @ np.array([0, 0, 2*p0-1])
    return float((1+v[2])/2)
zeno_res = {str(gz): {str(p0): zeno(gz, p0) for p0 in (0, 0.5, 1)}
            for gz in (0, 0.3, 1, 3, 10, 30, 100)}
print("zeno", json.dumps(zeno_res))
print("coll leakage exact", coll_exact, "gamma_leak<0.05:", gamma_leak05)

coll_j = [res[f"COLL_g{gm}"]["joint_enrich"] for gm in gammas]
coord = {gm: res[f"COORDW_g{gm}"]["joint_enrich"] for gm in gammas}
best_gm = max(coord, key=coord.get)
ctrl_j = [v["joint_enrich"] for k, v in res.items()
          if k.startswith(("REV", "UNIF"))]
mix_window = {k: [v["joint_enrich"], v["leakage_frac"]] for k, v in res.items()
              if k.startswith("MIX") and v["joint_enrich"] >= 10
              and v["leakage_frac"] < 0.05}
grade = ("SOLVED" if max(coll_j) >= 10 else
         "PARTIAL" if (max(coll_j) < 2 and coord[best_gm] >= 10
                       and max(ctrl_j) < 2) else "NOT SOLVED")
out = {"crew": 5968, "date": "2026-12-23", "N": N, "seed": 5968,
       "w": w.tolist(), "models": res, "coll_leakage_exact": coll_exact,
       "gamma_coll_leakage_lt_0.05": gamma_leak05,
       "zeno_pT5": zeno_res, "zeno_steady_p_symmetric": 0.5,
       "coordw_best_gamma": best_gm, "coordw_best_joint": coord[best_gm],
       "coll_max_joint": max(coll_j), "control_max_joint": max(ctrl_j),
       "mix_joint10_and_leak05_window": mix_window, "grade": grade,
       "ledger": "84 (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED) unchanged"}
(here / "crew5968_summary.json").write_text(json.dumps(out, indent=1))
print("grade", grade, "best COORDW", best_gm, coord[best_gm],
      "COLL max", max(coll_j), "ctrl max", max(ctrl_j), "mix window", mix_window)
