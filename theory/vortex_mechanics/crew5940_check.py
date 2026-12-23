#!/usr/bin/env python3
"""Crew 5940: C+U support derivation — mechanism exact + narrowing.
Geometry reused from Crew 5918/5920/5935/5938 constructions (credited).
Writes crew5940_summary.json beside itself."""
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

# blocks, 0-indexed: C={0,1,2} Phi={4,5,6} U={3,7}
BLOCKS = {"C": [0,1,2], "Phi": [4,5,6], "U": [3,7]}
UNIONS = {}
for r in (1, 2):
    for combo in itertools.combinations(BLOCKS, r):
        UNIONS["+".join(combo)] = sorted(sum((BLOCKS[c] for c in combo), []))
assert len(UNIONS) == 6

def block_energies(S):
    X = R[list(S)]
    return {b: float((X[:, cols]**2).sum()) for b, cols in BLOCKS.items()}

# ---- Q1a rep A2 ----
rep_be = block_energies(ours)
a2_be = [block_energies(S) for S in subs]
a2_EC = np.array([b["C"] for b in a2_be])
n_EC6 = int((np.abs(a2_EC - 6) < 1e-9).sum())
rep_orbit_be = [block_energies(subs[i]) for i in rep_idx]
# E4 identity check, random g
rng = np.random.default_rng(5940)
Xa = R[list(ours)]
# orthonormal basis of rep plane
Qa, _ = np.linalg.qr(np.array([r0, r1]).T)
err_id = 0.0; bound_ok = True
for _ in range(2000):
    g = rng.normal(size=8); g /= np.linalg.norm(g)
    e4 = float(((Xa @ g)**4).sum())
    err_id = max(err_id, abs(e4 - 9*np.linalg.norm(Qa.T @ g)**4))
    bound_ok &= e4 <= 9*np.linalg.norm(g[BLOCKS["C"]])**4 + 1e-12

# ---- Q1b unique D5 block energies ----
d5_be = [block_energies(S) for S in D5s]
d5_ranks = {}
for b in BLOCKS:
    vals = np.array([x[b] for x in d5_be])
    d5_ranks[b] = {"unique_value": float(vals[u_idx]),
                   "rank_desc": int(1 + (vals > vals[u_idx] + 1e-9).sum()),
                   "rank_asc": int(1 + (vals < vals[u_idx] - 1e-9).sum()),
                   "min": float(vals.min()), "max": float(vals.max()),
                   "mean": float(vals.mean()),
                   "n_at_unique_value": int((np.abs(vals-vals[u_idx])<1e-9).sum())}
# also A2 block-energy ranks for rep
a2_ranks = {}
for b in BLOCKS:
    vals = np.array([x[b] for x in a2_be])
    a2_ranks[b] = {"rep_value": rep_be[b],
                   "rank_desc": int(1 + (vals > rep_be[b] + 1e-9).sum()),
                   "n_at_rep_value": int((np.abs(vals-rep_be[b])<1e-9).sum()),
                   "min": float(vals.min()), "max": float(vals.max())}

# ---- Q1c span anatomy ----
def span_basis(S):
    X = R[list(S)]
    U_, sv, _ = np.linalg.svd(X.T, full_matrices=False)
    return U_[:, sv > 1e-9]
Bd5 = span_basis(D5s[u_idx]); Ba2 = span_basis(ours)
def proj_energy(B, cols):
    # sum of squared projections of orthonormal basis onto coordinate subspace
    return float((B[cols, :]**2).sum())
span_anat = {}
for name, B in (("uniqueD5_span", Bd5), ("repA2_plane", Ba2)):
    span_anat[name] = {"dim": int(B.shape[1]),
        "block_proj_energy": {b: proj_energy(B, c) for b, c in BLOCKS.items()},
        "union_proj_energy": {u: proj_energy(B, c) for u, c in UNIONS.items()}}

# ---- Q1d expected E4 per union ----
def exp_E4(S, cols):
    dd = len(cols)
    X = R[list(S)][:, cols]
    return float(3.0/(dd*(dd+2)) * (np.linalg.norm(X, axis=1)**4).sum())
exp_table = {}
for uname, cols in UNIONS.items():
    d5e = np.array([exp_E4(S, cols) for S in D5s])
    a2e = np.array([exp_E4(S, cols) for S in subs])
    exp_table[uname] = {
        "dim": len(cols),
        "D5_unique_expE4": float(d5e[u_idx]),
        "D5_unique_rank_desc": int(1 + (d5e > d5e[u_idx] + 1e-12).sum()),
        "D5_mean": float(d5e.mean()), "D5_max": float(d5e.max()),
        "A2_rep_expE4": float(a2e[sub_index[ours]]),
        "A2_rep_rank_desc": int(1 + (a2e > a2e[sub_index[ours]] + 1e-12).sum()),
        "A2_mean": float(a2e.mean()), "A2_max": float(a2e.max()),
        "A2_n_at_max": int((np.abs(a2e - a2e.max()) < 1e-12).sum())}

# ---- Q2 G obstruction ----
Ccols, Phicols = BLOCKS["C"], BLOCKS["Phi"]
action_equal = all(np.array_equal(M[np.ix_(Ccols, Ccols)],
                                  M[np.ix_(Phicols, Phicols)]) for M in mats)
def g_invariant(cols):
    cs = set(cols)
    for M in mats:
        img = {int(np.where(M[:, j] != 0)[0][0]) for j in cols}
        if img != cs: return False
    return True
union_inv = {u: g_invariant(c) for u, c in UNIONS.items()}
transversals = []
for choice in itertools.product([0, 1], repeat=3):
    cols = sorted([a + 4*choice[a] for a in range(3)] + BLOCKS["U"])
    transversals.append(cols)
trans_inv = [c for c in transversals if g_invariant(c)]

# ---- Q3 P weights ----
w = np.array([float(np.linalg.norm(P[:, i])**2) for i in range(8)])
w_block = {b: sorted({round(float(w[i]), 12) for i in c}) for b, c in BLOCKS.items()}
level_sets = {"lower": [], "upper": []}
for uname, cols in UNIONS.items():
    rest = [i for i in range(8) if i not in cols]
    if max(w[cols]) < min(w[rest]) - 1e-12: level_sets["lower"].append(uname)
    if min(w[cols]) > max(w[rest]) + 1e-12: level_sets["upper"].append(uname)
mean_proj = {}
for uname, cols in UNIONS.items():
    Pi = np.zeros((8, 8)); Pi[cols, cols] = 1.0
    mean_proj[uname] = float(np.trace(P @ Pi @ P.T) / len(cols))

# ---- Q4 potentials: analytic extremizers + numeric sphere search ----
# V1=sum w_i g_i^2: max = max-w coords, min = min-w coords (eigenvalues of diag)
# V2=sum w_i g_i^4: max concentrates on max w_i; min = 0 on w_i=0 coords
# V3=sum_pair (pair energy)^2, groups {0,4},{1,5},{2,6},{3,7}:
#   max: all energy in one group; min: energy 1/4 per group (support generic all)
groups = [[0,4],[1,5],[2,6],[3,7]]
def V1(g): return float((w * g**2).sum())
def V2(g): return float((w * g**4).sum())
def V3(g): return float(sum((g[gr]**2).sum()**2 for gr in groups))
pot = {}
G = rng.normal(size=(200000, 8)); G /= np.linalg.norm(G, axis=1, keepdims=True)
for name, V in (("V1_w_quad", V1), ("V2_w_quartic", V2), ("V3_pair_quartic", V3)):
    vals = np.array([V(g) for g in G[::20]])  # 10000 samples, sanity bounds only
    pot[name] = {"sample_min": float(vals.min()), "sample_max": float(vals.max())}
pot["analytic"] = {
    "V1_max_value": float(w.max()), "V1_max_coords": [int(i) for i in np.where(np.abs(w-w.max())<1e-12)[0]],
    "V1_min_value": float(w.min()), "V1_min_coords": [int(i) for i in np.where(np.abs(w-w.min())<1e-12)[0]],
    "V2_max_value": float(w.max()), "V2_min_value": 0.0,
    "V2_min_coords": [int(i) for i in np.where(np.abs(w)<1e-12)[0]],
    "V3_max_value": 1.0, "V3_min_value": 0.25}

# ---- Q5 minimal projection ranking ----
trans_mean_proj = []
for cols in transversals:
    Pi = np.zeros((8, 8)); Pi[cols, cols] = 1.0
    trans_mean_proj.append({"cols_1indexed": [c+1 for c in cols],
                            "mean_proj": float(np.trace(P @ Pi @ P.T)/len(cols)),
                            "g_invariant": g_invariant(cols)})
trans_mean_proj.sort(key=lambda x: x["mean_proj"])

summary = {
    "crew": 5940, "date": "2026-12-23",
    "unique_d5_index": int(u_idx), "rep_a2_index": int(sub_index[ours]),
    "Q1a_repA2_block_energies": rep_be,
    "Q1a_rep_orbit_block_energies": rep_orbit_be,
    "Q1a_n_A2_with_EC6": n_EC6,
    "Q1a_E4_identity_err": err_id, "Q1a_bound_9gC4_ok": bool(bound_ok),
    "Q1b_uniqueD5_block_energy_ranks": d5_ranks,
    "Q1b_uniqueD5_block_energies": d5_be[u_idx],
    "Q1b_repA2_block_energy_ranks": a2_ranks,
    "Q1c_span_anatomy": span_anat,
    "Q1d_expected_E4": exp_table,
    "Q2_G_action_C_equals_Phi": bool(action_equal),
    "Q2_union_G_invariant": union_inv,
    "Q2_n_transversals": len(transversals),
    "Q2_G_invariant_transversals_1indexed": [[c+1 for c in t] for t in trans_inv],
    "Q3_w_by_block": w_block, "Q3_level_sets": level_sets,
    "Q3_mean_proj_energy": mean_proj,
    "Q4_potentials": pot,
    "Q5_transversal_mean_proj_ranked": trans_mean_proj,
    "Q5_union_mean_proj_ranked": sorted(mean_proj.items(), key=lambda kv: kv[1]),
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "crew5940_summary.json")
with open(out, "w") as f: json.dump(summary, f, indent=1)
print(json.dumps(summary, indent=1))
