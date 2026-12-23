#!/usr/bin/env python3
"""Crew 5941 independent verify: fresh seed 777, direct root sums (no gather).
Geometry head reused from crew5938_check.py lines 4-91 via exec of that slice."""
import json, math
import numpy as np
src = open(__file__.replace("crew5941_verify.py", "crew5938_check.py")).read().splitlines()
exec("\n".join(src[4:91]))
D5_list = [sorted(S) for S in D5s]; A2_list = [sorted(S) for S in subs]

def qfh(g, idx_list):
    c2 = (R @ g) ** 2
    return np.array([[c2[idx].sum(), (c2**2)[idx].sum(), (c2**3)[idx].sum()]
                     for idx in idx_list])

def strict1(vals, target):
    return vals[target] > np.delete(vals, target).max() + 1e-9

rng = np.random.default_rng(777); N = 4000
counts = {k: [0, 0, 0] for k in
          ["row_lam-0.286", "row_Landau", "row_gamma1", "cu_firstorder",
           "cu_lam-3", "cu_Landau"]}
for i in range(N):
    h = rng.normal(size=3); h /= np.linalg.norm(h); grow = h @ P
    v = rng.normal(size=5); v /= np.linalg.norm(v)
    gcu = np.zeros(8); gcu[[0, 1, 2, 3, 7]] = v
    for g, keys in [(grow, ["row_lam-0.286", "row_Landau", "row_gamma1"]),
                    (gcu, ["cu_firstorder", "cu_lam-3", "cu_Landau"])]:
        d = qfh(g, D5_list); a = qfh(g, A2_list)
        def crit(arr, kind):
            Q, F, H = arr[:, 0], arr[:, 1], arr[:, 2]
            if kind == "lam-0.286": return Q - 0.286 * F
            if kind == "lam-3": return Q - 3 * F
            if kind == "Landau": return np.divide(Q**2, F, out=np.zeros_like(Q), where=F > 1e-14)
            if kind == "firstorder": return np.divide(F**2, H * Q, out=np.zeros_like(Q), where=H * Q > 1e-14)
            if kind == "gamma1":
                x = np.divide(2*F + np.sqrt(4*F**2 + 12*H*Q), 6*H,
                              out=np.zeros_like(Q), where=H > 1e-14)
                return -(-Q*x - F*x**2 + H*x**3)
        kindmap = {"row_lam-0.286": "lam-0.286", "row_Landau": "Landau",
                   "row_gamma1": "gamma1", "cu_firstorder": "firstorder",
                   "cu_lam-3": "lam-3", "cu_Landau": "Landau"}
        for k in keys:
            sd, sa = crit(d, kindmap[k]), crit(a, kindmap[k])
            dw = strict1(sd, u_idx)
            aw = sa[rep_idx].max() > np.delete(sa, rep_idx).max() + 1e-9
            counts[k][0] += dw; counts[k][1] += aw; counts[k][2] += dw and aw
out = {k: {"D5_prob": c[0]/N, "D5_enrich": c[0]/N*27, "A2_prob": c[1]/N,
           "joint_prob": c[2]/N} for k, c in counts.items()}
# S5 extrema direct
X = proj[sorted(D5s[u_idx])]
out["Fu_axis"] = float(((X @ np.array([1., 0, 0]))**4).sum())
out["Fu_bodydiag"] = float(((X @ (np.array([1., 1, 1])/math.sqrt(3)))**4).sum())
out["Fu_ratio"] = out["Fu_axis"] / out["Fu_bodydiag"]
print(json.dumps(out, indent=1))
