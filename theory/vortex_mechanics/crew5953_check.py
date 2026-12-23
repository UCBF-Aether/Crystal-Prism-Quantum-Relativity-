#!/usr/bin/env python3
"""Crew 5953: joint selection without bit — co-evolutionary annealing.
Geometry reused from Crew 5918/5920/5935/5938 constructions (credited).
Writes crew5953_summary.json beside itself. Step 0.05 = normalised tangent step length (rad)."""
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

# ---- Crew 5953 dynamics
BLOCKS = {"C": [0,1,2], "Phi": [4,5,6], "U": [3,7]}  # 0-indexed, as 5940 (geometry above reused 5918/5920/5935/5940) ----
IncD = np.zeros((27, 240)); IncA = np.zeros((1120, 240))
for i, S in enumerate(D5s): IncD[i, list(S)] = 1
for i, S in enumerate(subs): IncA[i, list(S)] = 1
assert (IncD.sum(1) == 40).all() and (IncA.sum(1) == 6).all()
from scipy import sparse as _sp
IncD = _sp.csr_matrix(IncD); IncA = _sp.csr_matrix(IncA)  # same math, sparse speed
BASE_JOINT = (1/27) * (4/1120)

def grad_L(G, beta, per_root=True, families=("D5", "A2")):
    proj = G @ R.T; p4 = proj**4; c = np.zeros_like(proj)
    if "D5" in families:
        f = np.asarray(p4 @ IncD.T); f = f/40 if per_root else f
        z = np.exp(beta*(f - f.max(1, keepdims=True))); p = z/z.sum(1, keepdims=True)
        c += np.asarray(p @ IncD) / (40 if per_root else 1)
    if "A2" in families:
        f = np.asarray(p4 @ IncA.T); f = f/6 if per_root else f
        z = np.exp(beta*(f - f.max(1, keepdims=True))); p = z/z.sum(1, keepdims=True)
        c += np.asarray(p @ IncA) / (6 if per_root else 1)
    return 4 * ((proj**3) * c) @ R

def anneal(G, betas, per_root=True, families=("D5", "A2"), sign=+1, steps=3, eta=0.05):
    G = G.copy()
    for beta in betas:
        for _ in range(steps):
            gr = sign * grad_L(G, beta, per_root, families)
            gr = gr - (gr*G).sum(1, keepdims=True)*G
            n = np.linalg.norm(gr, axis=1, keepdims=True); n[n == 0] = 1
            G = G + eta * gr/n
            G /= np.linalg.norm(G, axis=1, keepdims=True)
    return G

def score(G):
    proj = G @ R.T; out = {}
    for name, pw in (("E4", 4), ("E6", 6)):
        q = proj**pw
        FD = np.asarray(q @ IncD.T); FA = np.asarray(q @ IncA.T)
        d5win = (FD[:, u_idx] > np.delete(FD, u_idx, axis=1).max(1) + 1e-9)
        repmax = FA[:, rep_idx].max(1)
        nonrep = np.delete(FA, rep_idx, axis=1).max(1)
        a2win = repmax > nonrep + 1e-9
        joint = d5win & a2win
        out[name] = {"D5_prob": float(d5win.mean()), "D5_enrich": float(d5win.mean()*27),
                     "A2_prob": float(a2win.mean()), "A2_enrich": float(a2win.mean()*1120/4),
                     "joint_prob": float(joint.mean()), "joint_count": int(joint.sum()),
                     "joint_enrich": float(joint.mean()/BASE_JOINT)}
    fr = {b: (G[:, cols]**2).sum(1) for b, cols in BLOCKS.items()}
    out["block_frac_median"] = {b: float(np.median(v)) for b, v in fr.items()}
    out["block_frac_mean"] = {b: float(v.mean()) for b, v in fr.items()}
    out["minority_support_frac"] = float(((fr["Phi"] < 0.10) & (fr["C"] > 0.10) & (fr["U"] > 0.05)).mean())
    out["phi_lt_0.1_frac"] = float((fr["Phi"] < 0.10).mean())
    return out

def run_variant(N, seed, **kw):
    rng = np.random.default_rng(seed)
    G0 = rng.normal(size=(N, 8)); G0 /= np.linalg.norm(G0, axis=1, keepdims=True)
    betas = np.geomspace(1, 200, 40)
    G = anneal(G0, betas, **kw)
    return G, score(G)

summary = {"crew": 5953, "date": "2026-12-23", "unique_d5": int(u_idx),
           "rep_a2": [int(i) for i in rep_idx], "base_joint": BASE_JOINT}
G1, s1 = run_variant(4000, 5953, per_root=True)
summary["V1_per_root_both"] = s1
_, summary["V2_raw_both"] = run_variant(2000, 5953, per_root=False)
_, summary["V3_D5_only"] = run_variant(2000, 5953, per_root=True, families=("D5",))
_, summary["V4_A2_only"] = run_variant(2000, 5953, per_root=True, families=("A2",))
_, summary["V5_sign_flip"] = run_variant(2000, 5953, per_root=True, sign=-1)
# initial isotropic control (same starts as V1, no dynamics)
rng = np.random.default_rng(5953); G0 = rng.normal(size=(4000, 8))
G0 /= np.linalg.norm(G0, axis=1, keepdims=True)
summary["V0_isotropic_control"] = score(G0)
# hysteresis: beta down then up from V1 final
Gh = anneal(G1, np.geomspace(200, 1, 40), per_root=True)
Gh = anneal(Gh, np.geomspace(1, 200, 40), per_root=True)
summary["V1_hysteresis_second_pass"] = score(Gh)
# stability: 0.1 rad perturbation, re-anneal at beta=200
rng = np.random.default_rng(5954); T = rng.normal(size=G1.shape)
T -= (T*G1).sum(1, keepdims=True)*G1; T /= np.linalg.norm(T, axis=1, keepdims=True)
Gp = np.cos(0.1)*G1 + np.sin(0.1)*T
Gs = anneal(Gp, [200.0], per_root=True, steps=30)
summary["V1_stability_perturbed"] = score(Gs)

v1, v2, v3, v4, v5 = (summary[k] for k in
    ("V1_per_root_both", "V2_raw_both", "V3_D5_only", "V4_A2_only", "V5_sign_flip"))
controls_opp = (v3["block_frac_median"]["Phi"] > v3["block_frac_median"]["C"] and
                v4["block_frac_median"]["C"] > v4["block_frac_median"]["Phi"])
solved = (v1["E6"]["joint_enrich"] >= 10 and v2["E6"]["joint_enrich"] >= 10 and
          v1["minority_support_frac"] >= 0.5 and v2["minority_support_frac"] >= 0.5 and
          v1["block_frac_median"]["Phi"] < 0.10 and v2["block_frac_median"]["Phi"] < 0.10 and
          controls_opp and v5["E6"]["joint_enrich"] < 2)
partial = (controls_opp and max(v1["E6"]["joint_enrich"], v2["E6"]["joint_enrich"]) >= 5 and
           min(v1["block_frac_median"]["Phi"], v2["block_frac_median"]["Phi"]) < 0.25)
summary["controls_opposite"] = bool(controls_opp)
summary["grade"] = "SOLVED" if solved else ("PARTIAL" if partial else "NOT SOLVED")
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "crew5953_summary.json"), "w") as fh:
    json.dump(summary, fh, indent=1)
print(json.dumps(summary, indent=1))
print("GRADE", summary["grade"])
