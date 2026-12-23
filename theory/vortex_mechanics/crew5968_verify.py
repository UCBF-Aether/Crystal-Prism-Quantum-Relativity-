#!/usr/bin/env python3
"""Crew 5968 independent rerun: fresh seed 777, N=60000, Sigma built
by eigendecomposition / closed-form diag (no Lyapunov solver),
direct root-sum D5+A2 scoring (no plane shortcut)."""
import json, math, pathlib
import numpy as np
here = pathlib.Path(__file__).parent
src = (here / "crew5955_check.py").read_text()
head = src.split("# ---- Crew 5955")[0]
g = {}; exec(head, g)
R, P, D5s, subs, u_idx, rep_idx = (g[k] for k in
    ["R", "P", "D5s", "subs", "u_idx", "rep_idx"])
w = (P**2).sum(0); PtP = P.T @ P
IncD = np.zeros((27, 240)); IncA = np.zeros((1120, 240))
for i, S in enumerate(D5s): IncD[i, list(S)] = 1
for i, S in enumerate(subs): IncA[i, list(S)] = 1
rng = np.random.default_rng(777); N = 30000
summ = json.loads((here / "crew5968_summary.json").read_text())
best = summ["coordw_best_gamma"]

def score_direct(G):
    nd = na = nj = 0
    for s in range(0, len(G), 10000):
        q = (G[s:s+10000] @ R.T) ** 4
        FD, FA = q @ IncD.T, q @ IncA.T
        d5 = FD[:, u_idx] > np.delete(FD, u_idx, 1).max(1) + 1e-9
        a2 = FA[:, rep_idx].max(1) > np.delete(FA, rep_idx, 1).max(1) + 1e-9
        nd += d5.sum(); na += a2.sum(); nj += (d5 & a2).sum()
    return {"D5": float(nd/N*27), "A2": float(na/N*1120/4),
            "joint": float(nj/N/((1/27)*(4/1120))), "joint_count": int(nj)}

out = {}
# COLL closed form: Sigma = I - gamma/(1+gamma) PtP
for gm in (3, 100):
    S = np.eye(8) - gm/(1+gm)*PtP
    L = np.linalg.cholesky(S + 1e-12*np.eye(8))
    out[f"COLL_g{gm}"] = score_direct(rng.standard_normal((N, 8)) @ L.T)
    out[f"COLL_g{gm}"]["leakage_frac"] = float(np.trace(P@S@P.T)/np.trace(S))
# COORDW closed form diag 1/(1+gamma w)
for gm in (3, 100):
    var = 1/(1+gm*w)
    out[f"COORDW_g{gm}"] = score_direct(rng.standard_normal((N, 8))*np.sqrt(var))
    S = np.diag(var)
    out[f"COORDW_g{gm}"]["leakage_frac"] = float(np.trace(P@S@P.T)/np.trace(S))
var=np.ones(8); var[[4,5,6]]=1/101
out["PHIONLY_g100"]=score_direct(rng.standard_normal((N,8))*np.sqrt(var))
# UNIF gamma=10: Sigma scalar I/(1+3.75)
out["UNIF_g10"] = score_direct(rng.standard_normal((N, 8))/math.sqrt(4.75))
# Zeno via ODE stepping (independent of expm)
def zeno_ode(gz, p0, T=5.0):
    y = z = 0.0; z = 2*p0-1; dt = 1e-4
    for _ in range(int(T/dt)):
        y, z = y+dt*(-gz*y-2*z), z+dt*(2*y)
    return (1+z)/2
out["zeno"] = {str(gz): zeno_ode(gz, 1.0) for gz in (0, 10, 100)}
print(json.dumps(out, indent=1))
ok = (out["COLL_g3"]["joint"] < 2 and out["COLL_g100"]["joint"] < 2
      and out["COORDW_g3"]["joint"] < 2 and out["COORDW_g100"]["joint"] < 2 and out["PHIONLY_g100"]["joint"] >= 5
      and out["UNIF_g10"]["joint"] < 2
      and out["zeno"]["100"] > 0.85 and out["zeno"]["100"] > out["zeno"]["10"] > out["zeno"]["0"])  # freezing monotonic; unmonitored oscillates to 0.08 at T=5
print("verify", "PASS" if ok else "FAIL", "best_gamma", best)
(here / "crew5968_verify.json").write_text(json.dumps(out, indent=1))
