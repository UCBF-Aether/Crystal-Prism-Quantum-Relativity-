#!/usr/bin/env python3
"""Crew 5941 sign selection. Geometry head reused from crew5938_check.py (5918/5920/5935).
S4 derivation: E/x=rQ-bFx+cHx^2, b,c>0. Condensation E*=0 with dE/dx=0
gives x=bF/(2cH), r_c=b^2F^2/(4cHQ): first to condense on cooling (r falling)
maximises F^2/(HQ). Spinodal (heating): disc 4b^2F^2-12rQcH>=0,
r_sp=b^2F^2/(3cHQ): last to melt, same criterion."""
import itertools, json, math, os
from collections import Counter, deque
import numpy as np

phi = (1 + math.sqrt(5)) / 2
roots = []
for i, j in itertools.combinations(range(8), 2):
    for si in (1, -1):
        for sj in (1, -1):
            v = np.zeros(8); v[i] = si; v[j] = sj; roots.append(v)
for signs in itertools.product([0.5, -0.5], repeat=8):
    if sum(1 for s in signs if s < 0) % 2 == 0:
        roots.append(np.array(signs))
R = np.array(roots); assert len(R) == 240
index = {tuple(np.round(v, 6)): i for i, v in enumerate(R)}
d = math.sqrt(2 + phi)
P = np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],
              [0,0,1,0,0,0,phi,0]]) / d
proj = R @ P.T
radius = np.round(np.linalg.norm(proj, axis=1), 4)
shells = sorted(set(radius.tolist()))
r0 = np.array([1.,1,0,0,0,0,0,0]); r1 = np.array([-1.,0,1,0,0,0,0,0])
e6mask = (np.abs(R@r0) < 1e-9) & (np.abs(R@r1) < 1e-9)
e6idx = list(np.where(e6mask)[0]); assert len(e6idx) == 72
# representative E6 projected positions (35-position check, 5919)
e6pos = len({tuple(np.round(p, 6)) for p in proj[e6idx]})
assert e6pos == 35, e6pos

def closure(simple):
    S = set(tuple(np.round(v, 6)) for v in simple); changed = True
    while changed:
        changed = False
        for v in list(S):
            vv = np.array(v)
            for s in simple:
                w = vv - (vv@s)*s; k = tuple(np.round(w, 6))
                if k not in S: S.add(k); changed = True
    return frozenset(index[k] for k in S)
rng0 = np.random.default_rng(1); seed = None
while seed is None:
    idx = rng0.choice(e6idx, 5, replace=False); Gg = R[idx] @ R[idx].T
    off = (np.abs(Gg + 1) < 1e-9)
    if off.sum() != 8 or tuple(sorted(off.sum(axis=1))) != (1,1,1,2,3): continue
    S = closure(R[idx])
    if len(S) == 40: seed = S
perms_e6 = [np.array([index[tuple(np.round(v-(v@R[i])*R[i], 6))] for v in R])
            for i in e6idx]
seen = {seed}; dq = deque([seed])
while dq:
    u = dq.popleft()
    for p in perms_e6:
        img = frozenset(int(p[i]) for i in u)
        if img not in seen: seen.add(img); dq.append(img)
D5s = sorted(seen, key=lambda s: sorted(s)); assert len(D5s) == 27
def sig(S):
    m = np.isin(np.arange(240), list(S))
    return tuple(int(((radius == s) & m).sum()) for s in shells)
sigs = Counter(sig(S) for S in D5s)
u_idx = [i for i, S in enumerate(D5s) if sigs[sig(S)] == 1]
assert len(u_idx) == 1; u_idx = u_idx[0]

subs = set()
for i in range(240):
    for j in range(240):
        if abs(R[i] @ R[j] + 1) > 1e-9: continue
        six = [R[i], -R[i], R[j], -R[j], R[i]+R[j], -(R[i]+R[j])]
        subs.add(frozenset(index[tuple(np.round(v, 6))] for v in six))
subs = sorted(subs, key=lambda s: sorted(s)); assert len(subs) == 1120
ours = frozenset(index[tuple(np.round(v, 6))]
                 for v in [r0, -r0, r1, -r1, r0+r1, -(r0+r1)])
mats = []
for sigma in itertools.permutations(range(3)):
    for swap in (0, 1):
        for eps in itertools.product([1, -1], repeat=4):
            M = np.zeros((8, 8), dtype=int)
            for a in range(3):
                M[sigma[a], a] = eps[a+1]; M[sigma[a]+4, a+4] = eps[a+1]
            if swap: M[7, 3] = eps[0]; M[3, 7] = eps[0]
            else: M[3, 3] = eps[0]; M[7, 7] = eps[0]
            mats.append(M)
assert len(mats) == 192
gperms = [np.array([index[tuple(np.round(v, 6))] for v in R @ M.T]) for M in mats]
sub_index = {s: i for i, s in enumerate(subs)}
rep_orbit = {frozenset(int(p[i]) for i in ours) for p in gperms}
assert len(rep_orbit) == 4
rep_idx = sorted(sub_index[s] for s in rep_orbit)
rep_self = sub_index[ours]

D5_idx = np.array([sorted(S) for S in D5s])
A2_idx = np.array([sorted(S) for S in subs])
print("unique D5", u_idx, "rep A2 orbit", rep_idx)

def scores(G):
    """G: N x 8 unit. Return dict of (D5,A2) Q,F,H arrays."""
    pr2 = (G @ R.T) ** 2
    out = {}
    for name, idx in [("D5", D5_idx), ("A2", A2_idx)]:
        Q = np.empty((len(G), len(idx))); F = np.empty_like(Q); H = np.empty_like(Q)
        for s in range(0, len(G), 2000):
            v = pr2[s:s+2000]
            Q[s:s+2000] = v[:, idx].sum(axis=2)
            F[s:s+2000] = (v**2)[:, idx].sum(axis=2)
            H[s:s+2000] = (v**3)[:, idx].sum(axis=2)
        out[name] = (Q, F, H)
    return out

def strict(scores_arr, target):
    tmax = scores_arr[:, target].max(axis=1)
    mask = np.ones(scores_arr.shape[1], bool); mask[target] = False
    omax = scores_arr[:, mask].max(axis=1)
    return tmax > omax + 1e-9

def report(sc_d5, sc_a2):
    d = strict(sc_d5, [u_idx]); a = strict(sc_a2, rep_idx); j = d & a
    return {"D5_prob": float(d.mean()), "D5_enrich": float(d.mean()*27),
            "A2_prob": float(a.mean()), "A2_enrich": float(a.mean()*1120/4),
            "joint_prob": float(j.mean()), "joint_count": int(j.sum()),
            "joint_enrich_vs_indep_uniform": float(j.mean()/((1/27)*(4/1120)))}

rng = np.random.default_rng(5941); N = 20000
Hh = rng.normal(size=(N, 3)); Hh /= np.linalg.norm(Hh, axis=1, keepdims=True)
G_row = Hh @ P
CU = [0, 1, 2, 3, 7]  # C={1,2,3} U={4,8} 1-based
V = rng.normal(size=(N, 5)); V /= np.linalg.norm(V, axis=1, keepdims=True)
G_cu = np.zeros((N, 8)); G_cu[:, CU] = V
dists = {"rowP": scores(G_row), "CplusU": scores(G_cu)}

res = {"N": N, "seed": 5941, "unique_D5": int(u_idx), "rep_A2": rep_idx}

# S1 sign table numeric: E(t) at t=100, g=e5, unique D5 Q,F,H
e5 = np.zeros(8); e5[4] = 1.0
qfh = scores(e5[None, :])["D5"]
Q0, F0, H0 = (float(qfh[k][0, u_idx]) for k in range(3))
s1 = {"Q_F_H_unique_e5": [Q0, F0, H0]}
for lab, (A, B, C) in {"A<0,B>0,C=0 (Landau)": (-1, 1, 0),
                       "A<0,B<0,C=0 (selecting, no sextic)": (-1, -1, 0),
                       "A<0,B<0,C>0 (selecting+sextic)": (-1, -1, 1),
                       "A>0,B<0,C>0 (first-order)": (1, -1, 1),
                       "A>0,B>0,C=0 (disordered)": (1, 1, 0)}.items():
    s1[lab] = {f"E_t{t}": float(A*Q0*t**2 + B*F0*t**4 + C*H0*t**6)
               for t in (1, 10, 100)}
res["S1_sign_table"] = s1; print("S1", json.dumps(s1, indent=1))

# S2/S3/S4 criteria per distribution
for dname, sc in dists.items():
    (Qd, Fd, Hd), (Qa, Fa, Ha) = sc["D5"], sc["A2"]
    crit = {}
    for lam in [-3, -1, -0.286, -0.134, 0, 0.134, 0.286, 1, 3]:
        crit[f"lambda={lam}"] = report(Qd + lam*Fd, Qa + lam*Fa)
    def ratio(num, den):
        return np.divide(num, den, out=np.zeros_like(num), where=den > 1e-14)
    crit["Landau_Q2_over_F (B>0)"] = report(ratio(Qd**2, Fd), ratio(Qa**2, Fa))
    crit["sextic_limit_F3_over_H2"] = report(ratio(Fd**3, Hd**2), ratio(Fa**3, Ha**2))
    crit["first_order_F2_over_HQ"] = report(ratio(Fd**2, Hd*Qd), ratio(Fa**2, Ha*Qa))
    # A2 ratios: Q=6m2,F=9m4 exact; H/m6=(60+6cos6theta)/32 angle-dependent
    m2 = Qa / 6.0; sel = m2 > 1e-9
    crit["A2_ratio_constancy"] = {
        "Q2F_std": float((Qa[sel]**2/Fa[sel]).std()),
        "F2HQ_std": float((Fa[sel]**2/(Ha[sel]*Qa[sel])).std()),
        "F3H2_std": float((Fa[sel]**3/Ha[sel]**2).std()),
        "H_over_m6_mean": float((Ha[sel]/m2[sel]**3).mean()),
        "F2HQ_mean": float((Fa[sel]**2/(Ha[sel]*Qa[sel])).mean())}
    # S3 gamma scan: E=-Qx-Fx^2+gamma H x^3 minimised over x (score=-E*)
    gam = {}
    for gamma in [0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30, 100]:
        def negE(Q, F, H):
            x = np.divide(2*F + np.sqrt(4*F**2 + 12*gamma*H*Q), 6*gamma*H,
                          out=np.zeros_like(Q), where=H > 1e-14)
            return -(-Q*x - F*x**2 + gamma*H*x**3), x
        sd, xd = negE(Qd, Fd, Hd); sa, _ = negE(Qa, Fa, Ha)
        r = report(sd, sa)
        lu = xd[:, u_idx]  # lambda_eff = x* (a4/a2=1)
        r["lambda_eff_unique_median"] = float(np.median(lu))
        r["lambda_eff_unique_q10_q90"] = [float(np.quantile(lu, .1)),
                                          float(np.quantile(lu, .9))]
        gam[str(gamma)] = r
    crit["gamma_scan"] = gam
    res[dname] = crit
    print(dname, json.dumps(crit, indent=1))

# S5 local stability of F_u on row(P) S^2
X = proj[sorted(D5s[u_idx])]  # 40 x 3 projected roots
def Fu(h): return float(((X @ h)**4).sum())
def gradFu(h):
    c = X @ h; return 4 * (X * (c**3)[:, None]).sum(axis=0)
def tang_eigs(h):
    c = X @ h
    Hess = 12 * (X * (c**2)[:, None]).T @ X
    lam = h @ gradFu(h)  # =4F
    M = Hess - lam * np.eye(3)
    # tangent basis
    a = np.array([1., 0, 0]) if abs(h[0]) < 0.9 else np.array([0., 1, 0])
    t1 = a - (a @ h) * h; t1 /= np.linalg.norm(t1); t2 = np.cross(h, t1)
    T = np.vstack([t1, t2])
    return sorted(np.linalg.eigvalsh(T @ M @ T.T).tolist())
# grid + projected gradient refinement for max/min
best = {}
for mode in ["max", "min"]:
    cand = []
    rng5 = np.random.default_rng(5941)
    starts = rng5.normal(size=(2000, 3)); starts /= np.linalg.norm(starts, axis=1, keepdims=True)
    ends = []
    for h in starts:
        for _ in range(200):
            g = gradFu(h); g = g - (g @ h) * h
            step = 0.02 if mode == "max" else -0.02
            h = h + step * g; h /= np.linalg.norm(h)
        ends.append(h)
    ends = np.array(ends); vals = np.array([Fu(h) for h in ends])
    i = int(np.argmax(vals) if mode == "max" else np.argmin(vals))
    # basin: fraction ending within 1e-3 of extremal value (same sign class)
    basin = float((np.abs(vals - vals[i]) < 1e-3).mean())
    # distinct endpoint values clustered
    clusters = Counter(np.round(vals, 3).tolist())
    best[mode] = {"F_extremum": float(vals[i]), "h": ends[i].tolist(),
                  "tangent_hessian_eigs_of_F": tang_eigs(ends[i]),
                  "basin_frac_at_extremal_value": basin,
                  "endpoint_value_clusters_top": clusters.most_common(6)}
res["S5_Fu_rowP"] = best; print("S5", json.dumps(best, indent=1))

# S6 canonical e4/e5 vs sign
canon = {}
for name, gi in [("e4", 3), ("e5", 4)]:
    g = np.zeros(8); g[gi] = 1.0
    sc = scores(g[None, :]); (Qd, Fd, Hd), (Qa, Fa, Ha) = sc["D5"], sc["A2"]
    canon[name] = {}
    for lam in [-1, -0.286, 0.286, 1]:
        sd = (Qd + lam*Fd)[0]; sa = (Qa + lam*Fa)[0]
        canon[name][f"lambda={lam}"] = {
            "D5_unique_score": float(sd[u_idx]), "D5_max": float(sd.max()),
            "D5_unique_strict_win": bool(sd[u_idx] > np.delete(sd, u_idx).max() + 1e-9),
            "A2_rep_max_score": float(sa[rep_idx].max()), "A2_max": float(sa.max()),
            "A2_rep_strict_win": bool(sa[rep_idx].max() >
                np.delete(sa, rep_idx).max() + 1e-9)}
res["S6_canonical"] = canon; print("S6", json.dumps(canon, indent=1))

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "crew5941_summary.json"), "w") as f:
    json.dump(res, f, indent=1)
print("DONE")
