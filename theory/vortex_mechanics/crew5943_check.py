#!/usr/bin/env python3
"""Crew 5943 E2 cancellation. Geometry head reused 5918/5920/5935 via 5941."""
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

# ---- Crew 5943 tests C1-C5 (prereg crew5943_prereg.md) ----
def scores(G):
    pr2 = (G @ R.T) ** 2
    out = {}
    for name, idx in [("D5", D5_idx), ("A2", A2_idx)]:
        Q = np.empty((len(G), len(idx))); F = np.empty_like(Q)
        for s in range(0, len(G), 2000):
            v = pr2[s:s+2000]
            Q[s:s+2000] = v[:, idx].sum(axis=2)
            F[s:s+2000] = (v**2)[:, idx].sum(axis=2)
        out[name] = (Q, F)
    return out
def strict_mask(sc, target):
    tmax = sc[:, target].max(axis=1)
    mask = np.ones(sc.shape[1], bool); mask[target] = False
    return tmax > sc[:, mask].max(axis=1) + 1e-9
def quad_forms(coords, idxarr):
    X = coords[idxarr]
    return np.einsum('ski,skj->sij', X, X)
def defect(Q):
    d = Q.shape[1]
    dev = Q - (np.trace(Q, axis1=1, axis2=2)/d)[:, None, None]*np.eye(d)
    return np.linalg.norm(dev.reshape(len(Q), -1), axis=1)

rng = np.random.default_rng(5943); N = 20000
Hh = rng.normal(size=(N, 3)); Hh /= np.linalg.norm(Hh, axis=1, keepdims=True)
G_row = Hh @ P
CU = [0, 1, 2, 3, 7]
V = rng.normal(size=(N, 5)); V /= np.linalg.norm(V, axis=1, keepdims=True)
G_cu = np.zeros((N, 8)); G_cu[:, CU] = V
spaces = {"rowP": (G_row, proj, 3), "CplusU": (G_cu, R[:, CU], 5)}
res = {"N": N, "seed": 5943, "unique_D5": int(u_idx), "rep_A2": rep_idx}
data = {}
for name, (G, coords, d) in spaces.items():
    sc = scores(G)
    Qd = quad_forms(coords, D5_idx); Qa = quad_forms(coords, A2_idx)
    data[name] = dict(sc=sc, Qd=Qd, Qa=Qa, d=d, coords=coords)
    res[name] = {
        "D5_trace_unique": float(np.trace(Qd[u_idx])),
        "D5_trace_rank_desc": int((np.trace(Qd,axis1=1,axis2=2) > np.trace(Qd[u_idx])+1e-9).sum())+1,
        "D5_trace_min_max_mean": [float(np.trace(Qd,axis1=1,axis2=2).min()),
            float(np.trace(Qd,axis1=1,axis2=2).max()), float(np.trace(Qd,axis1=1,axis2=2).mean())],
        "D5_defect_unique": float(defect(Qd)[u_idx]),
        "D5_defect_rank_asc": int((defect(Qd) < defect(Qd)[u_idx]-1e-9).sum())+1,
        "D5_defect_sorted_first4": [float(x) for x in np.sort(defect(Qd))[:4]],
        "A2_defect_rep": float(defect(Qa)[rep_idx[0]]),
        "A2_defect_rank_asc": int((defect(Qa) < defect(Qa)[rep_idx[0]]-1e-9).sum())+1,
        "A2_defect_n_below_rep": int((defect(Qa) < defect(Qa)[rep_idx[0]]-1e-9).sum()),
        "A2_defect_min": float(defect(Qa).min()),
        "pureE4_D5_prob": float(strict_mask(sc["D5"][1], [u_idx]).mean()),
        "pureE4_A2_prob": float(strict_mask(sc["A2"][1], rep_idx).mean()),
        "pureE4_joint_prob": float((strict_mask(sc["D5"][1],[u_idx]) &
                                    strict_mask(sc["A2"][1],rep_idx)).mean()),
        "pureE2_D5_prob": float(strict_mask(sc["D5"][0], [u_idx]).mean()),
    }
print("spaces", json.dumps(res, indent=1))

# C1 universal subtraction: ordering invariant
c1 = {}
for name in spaces:
    Q2, F4 = data[name]["sc"]["D5"]
    base = [strict_mask(Q2 + lam*F4, [u_idx]) for lam in (0.0, 0.134, 0.286, 1.0)]
    sub = [strict_mask(Q2 - 11.577708764 + lam*F4, [u_idx]) for lam in (0.0, 0.134, 0.286, 1.0)]
    c1[name] = {"winner_masks_identical": bool(all((a == b).all() for a, b in zip(base, sub))),
                "D5_probs_lambda_0_.134_.286_1": [float(x.mean()) for x in base]}
res["C1_universal_subtraction"] = c1
print("C1", c1)

# C2 deviatoric subtraction
lams = [0.0, 0.01, 0.03, 0.1, 0.134, 0.286, 1.0, 3.0, 10.0, 100.0]
c2 = {}
for name in spaces:
    d = data[name]["d"]
    out = {}
    for key, Qm, target in [("D5", data[name]["Qd"], [u_idx]),
                            ("A2", data[name]["Qa"], rep_idx)]:
        s2, s4 = data[name]["sc"][key]
        s2dev = s2 - (np.trace(Qm, axis1=1, axis2=2)/d)[None, :]
        out[key+"_s2dev_pure_prob"] = float(strict_mask(s2dev, target).mean())
        out[key+"_neg_s2dev_pure_prob"] = float(strict_mask(-s2dev, target).mean())
        out[key+"_mixed_probs"] = {str(l): float(strict_mask(s2dev + l*s4, target).mean())
                                   for l in lams}
        out[key+"_baseline_mixed_probs"] = {str(l): float(strict_mask(s2 + l*s4, target).mean())
                                            for l in lams}
    # joint C+U / row
    jd, ja = [], []
    for l in lams:
        md = strict_mask(data[name]["sc"]["D5"][0] - (np.trace(data[name]["Qd"],axis1=1,axis2=2)/d)[None,:]
                         + l*data[name]["sc"]["D5"][1], [u_idx])
        ma = strict_mask(data[name]["sc"]["A2"][0] - (np.trace(data[name]["Qa"],axis1=1,axis2=2)/d)[None,:]
                         + l*data[name]["sc"]["A2"][1], rep_idx)
        jd.append(float((md & ma).mean()))
    out["joint_dev_mixed_probs"] = {str(l): p for l, p in zip(lams, jd)}
    c2[name] = out
res["C2_deviatoric"] = c2
print("C2", json.dumps(c2, indent=1))
# lambda_c row D5 by log-interp on finer grid, dev vs baseline
fine = np.logspace(-3, 2, 101)
def lambda_c(s2eff, s4, target_prob):
    probs = np.array([strict_mask(s2eff + l*s4, [u_idx]).mean() for l in fine])
    hit = np.where(probs >= target_prob)[0]
    return float(fine[hit[0]]) if len(hit) else None
s2, s4 = data["rowP"]["sc"]["D5"]
s2dev = s2 - (np.trace(data["rowP"]["Qd"], axis1=1, axis2=2)/3)[None, :]
res["C2_lambda_c_row_D5"] = {
    "dev_1x": lambda_c(s2dev, s4, 1/27), "dev_2x": lambda_c(s2dev, s4, 2/27),
    "baseline_1x": lambda_c(s2, s4, 1/27), "baseline_2x": lambda_c(s2, s4, 2/27)}
print("C2 lambda_c", res["C2_lambda_c_row_D5"])

# C3 complement cancellation
tot2 = ((G_row @ R.T)**2).sum(axis=1)
tot4 = ((G_row @ R.T)**4).sum(axis=1)
# F=G=1-cos: total over S + complement, per S, random subset of h
sub_h = G_row[:200]
cosall = np.cos(sub_h @ R.T)
totF = (1 - cosall).sum(axis=1)
devs = []
for S in D5s:
    m = np.zeros(240, bool); m[list(S)] = True
    devs.append(np.abs((1-cosall[:, m]).sum(axis=1) + (1-cosall[:, ~m]).sum(axis=1) - totF).max())
res["C3_complement"] = {
    "total_score2_row_min_max": [float(tot2.min()), float(tot2.max())],
    "total_score4_row_min_max": [float(tot4.min()), float(tot4.max())],
    "FG_josephson_total_max_dev_over_S": float(max(devs)),
    "tuning_bound_abs_a2_minus_b2_lambda_eff_ge_0.286": float((1/24)/0.286),
    "tuning_bound_lambda_eff_ge_3": float((1/24)/3.0),
    "josephson_a2": 0.5,
    "bound_as_frac_of_a2_0.286": float(((1/24)/0.286)/0.5),
    "bound_as_frac_of_a2_3": float(((1/24)/3.0)/0.5)}
print("C3", res["C3_complement"])

# C4 isotropy penalty mu*defect (S-constant bias) vs E4
c4 = {}
for name in spaces:
    dd, da = defect(data[name]["Qd"]), defect(data[name]["Qa"])
    out = {}
    for mu in (0.1, 1.0, 10.0, 100.0):
        md = strict_mask(data[name]["sc"]["D5"][1] - mu*dd[None, :], [u_idx])
        ma = strict_mask(data[name]["sc"]["A2"][1] - mu*da[None, :], rep_idx)
        out[str(mu)] = {"D5": float(md.mean()), "A2": float(ma.mean()),
                        "joint": float((md & ma).mean())}
    c4[name] = out
res["C4_isotropy_penalty_E4_minus_mu_defect"] = c4
print("C4", json.dumps(c4, indent=1))

# C5a rotational averaging ranks
c5a = {}
for name in spaces:
    d = data[name]["d"]; coords = data[name]["coords"]
    r2 = np.linalg.norm(coords, axis=1)**2
    out = {}
    for key, idx, target in [("D5", D5_idx, [u_idx]), ("A2", A2_idx, rep_idx)]:
        m2 = r2[idx].sum(axis=1); m4 = (r2[idx]**2).sum(axis=1)
        avg2, avg4 = m2/d, 3*m4/(d*(d+2))
        out[key] = {}
        for lam in (0.0, 0.286, 1.0):
            val = avg2 + lam*avg4; tv = val[target[0]]
            out[key][str(lam)] = {"target_val": float(tv),
                "rank_desc": int((val > tv+1e-9).sum())+1,
                "n_above": int((val > tv+1e-9).sum()), "max": float(val.max())}
        out[key]["pure_avg4"] = {"target_val": float(avg4[target[0]]),
            "rank_desc": int((avg4 > avg4[target[0]]+1e-9).sum())+1,
            "n_above": int((avg4 > avg4[target[0]]+1e-9).sum())}
    c5a[name] = out
res["C5a_rotational_averaging"] = c5a
print("C5a", json.dumps(c5a, indent=1))

# C5b integrating out ker(P)
_, _, Vt = np.linalg.svd(P); ker = Vt[3:]
kerproj = R @ ker.T
w_ker = np.linalg.norm(kerproj, axis=1)**2
X = proj[D5_idx]
Qprime = np.array([ (proj[list(S)]*w_ker[list(S)][:, None]).T @ proj[list(S)] for S in D5s])
c5b = {"Qprime_u_eigs": [float(x) for x in np.linalg.eigvalsh(Qprime[u_idx])],
       "Qprime_u_defect": float(defect(Qprime)[u_idx]),
       "Q_u_defect": float(defect(data["rowP"]["Qd"])[u_idx]),
       "t_star_min_defect_Qu_plus_t_Qprimeu": 0.0,
       "note": "dev(Q_u)=0 exactly, so defect(Qu+tQ'u)=|t|defect(Q'u), min at t=0"}
for t in (-1.0, -0.1, 0.0, 0.1, 1.0):
    A = data["rowP"]["Qd"] + t*Qprime
    sc = np.einsum('ni,sij,nj->ns', Hh, A, Hh)
    c5b[f"pure_quad_D5_prob_t_{t}"] = float(strict_mask(sc, [u_idx]).mean())
    c5b[f"max_competitor_eig_t_{t}"] = float(max(np.linalg.eigvalsh(A[s]).max()
                                                 for s in range(27) if s != u_idx))
    c5b[f"c_u_trace_over_3_t_{t}"] = float(np.trace(A[u_idx])/3)
for sig2 in (0.1, 1.0):
    wr = np.exp(-sig2*w_ker/2)
    Qw = np.array([ (proj[list(S)]*wr[list(S)][:, None]).T @ proj[list(S)] for S in D5s])
    sc = np.einsum('ni,sij,nj->ns', Hh, Qw, Hh)
    c5b[f"josephson_weighted_sig2_{sig2}"] = {
        "Qw_u_defect": float(defect(Qw)[u_idx]),
        "Qw_u_eigs": [float(x) for x in np.linalg.eigvalsh(Qw[u_idx])],
        "pure_quad_D5_prob": float(strict_mask(sc, [u_idx]).mean()),
        "max_competitor_eig": float(max(np.linalg.eigvalsh(Qw[s]).max()
                                        for s in range(27) if s != u_idx)),
        "c_u": float(np.trace(Qw[u_idx])/3)}
res["C5b_ker_integration"] = c5b
print("C5b", json.dumps(c5b, indent=1))

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "crew5943_summary.json"), "w") as f:
    json.dump(res, f, indent=1)
print("DONE")
