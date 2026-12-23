#!/usr/bin/env python3
"""Crew 5953 independent verify: fresh seed 777, N=1000, V1+V2,
direct root-sum scoring (explicit loops over candidate sets)."""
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
radius = np.round(np.linalg.norm(R @ P.T, axis=1), 4)
shells = sorted(set(radius.tolist()))
r0 = np.array([1.,1,0,0,0,0,0,0]); r1 = np.array([-1.,0,1,0,0,0,0,0])
e6idx = list(np.where((np.abs(R@r0) < 1e-9) & (np.abs(R@r1) < 1e-9))[0])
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
perms = [np.array([index[tuple(np.round(v-(v@R[i])*R[i], 6))] for v in R]) for i in e6idx]
seen = {seed}; dq = deque([seed])
while dq:
    u = dq.popleft()
    for p in perms:
        img = frozenset(int(p[i]) for i in u)
        if img not in seen: seen.add(img); dq.append(img)
D5s = sorted(seen, key=lambda s: sorted(s)); assert len(D5s) == 27
def sig(S):
    m = np.isin(np.arange(240), list(S))
    return tuple(int(((radius == s) & m).sum()) for s in shells)
sigs = Counter(sig(S) for S in D5s)
u_idx = [i for i, S in enumerate(D5s) if sigs[sig(S)] == 1][0]
subs = set()
for i in range(240):
    for j in range(240):
        if abs(R[i] @ R[j] + 1) > 1e-9: continue
        six = [R[i], -R[i], R[j], -R[j], R[i]+R[j], -(R[i]+R[j])]
        subs.add(frozenset(index[tuple(np.round(v, 6))] for v in six))
subs = sorted(subs, key=lambda s: sorted(s)); assert len(subs) == 1120
ours = frozenset(index[tuple(np.round(v, 6))]
                 for v in [r0, -r0, r1, -r1, r0+r1, -(r0+r1)])
# rep orbit via direct block anatomy: A2s with all energy in C and plane in C
rep_idx = [i for i, S in enumerate(subs)
           if abs((R[list(S)][:, [0,1,2]]**2).sum() - 12) < 1e-9]
print("unique_d5", u_idx, "rep_candidates_allC", rep_idx)
IncD = np.zeros((27,240)); IncA = np.zeros((1120,240))
for i,S in enumerate(D5s): IncD[i,list(S)] = 1
for i,S in enumerate(subs): IncA[i,list(S)] = 1

from scipy import sparse as _sp
IncD = _sp.csr_matrix(IncD); IncA = _sp.csr_matrix(IncA)
def anneal(G, per_root):
    for beta in np.geomspace(1, 200, 40):
        for _ in range(3):
            proj = G @ R.T; c = np.zeros_like(proj)
            for Inc, sz in ((IncD,40),(IncA,6)):
                f = np.asarray(proj**4 @ Inc.T) / (sz if per_root else 1)
                z = np.exp(beta*(f-f.max(1,keepdims=True))); p = z/z.sum(1,keepdims=True)
                c += np.asarray(p @ Inc) / (sz if per_root else 1)
            gr = 4*((proj**3)*c) @ R
            gr -= (gr*G).sum(1,keepdims=True)*G
            G = G + 0.05*gr/np.linalg.norm(gr,axis=1,keepdims=True)
            G /= np.linalg.norm(G,axis=1,keepdims=True)
    return G

def direct_score(G):
    # direct root sums via gathered indices, E6 only + block fractions
    idxD = np.array([sorted(S) for S in D5s]); idxA = np.array([sorted(S) for S in subs])
    proj = G @ R.T
    FD = (proj[:, idxD]**6).sum(2); FA = (proj[:, idxA]**6).sum(2)
    jd = ja = jj = 0
    for a, b in zip(FD, FA):
        dw = a[u_idx] > max(v for i,v in enumerate(a) if i != u_idx) + 1e-9
        aw = max(b[i] for i in rep_idx) > max(v for i,v in enumerate(b) if i not in rep_idx) + 1e-9
        jd += dw; ja += aw; jj += dw and aw
    n = len(G); base = (1/27)*(4/1120)
    fr = {"C": float(np.median((G[:,[0,1,2]]**2).sum(1))),
          "Phi": float(np.median((G[:,[4,5,6]]**2).sum(1))),
          "U": float(np.median((G[:,[3,7]]**2).sum(1)))}
    return {"N": n, "D5_enrich_E6": float(jd/n*27), "A2_enrich_E6": float(ja/n*280),
            "joint_count_E6": int(jj), "joint_enrich_E6": float((jj/n)/base),
            "block_frac_median": fr}

out = {}
for name, per_root in (("V1", True), ("V2", False)):
    rng = np.random.default_rng(777)
    G = rng.normal(size=(1000,8)); G /= np.linalg.norm(G,axis=1,keepdims=True)
    out[name] = direct_score(anneal(G, per_root))
print(json.dumps(out, indent=1))

# Obstruction check: Weyl (root-reflection) orbit sizes of targets
refl = [np.array([index[tuple(np.round(v-(v@R[i])*R[i], 6))] for v in R]) for i in range(240)]
def orbit(cands, start):
    pos = {s: i for i, s in enumerate(cands)}; seen = {start}; dq = deque([start])
    while dq:
        u = dq.popleft()
        for p in refl:
            img = frozenset(int(p[i]) for i in u)
            if img in pos and img not in seen: seen.add(img); dq.append(img)
    return len(seen)
print("weyl_orbit_uniqueD5", orbit(D5s, D5s[u_idx]), "of", len(D5s))
print("weyl_orbit_repA2", orbit(subs, ours), "of", len(subs))
refl_e6 = [np.array([index[tuple(np.round(v-(v@R[i])*R[i], 6))] for v in R]) for i in e6idx]
def orbit2(cands, start, perms):
    pos = {s: i for i, s in enumerate(cands)}; seen = {start}; dq = deque([start])
    while dq:
        u = dq.popleft()
        for p in perms:
            img = frozenset(int(p[i]) for i in u)
            if img in pos and img not in seen: seen.add(img); dq.append(img)
    return len(seen)
print("e6weyl_orbit_uniqueD5", orbit2(D5s, D5s[u_idx], refl_e6), "of", len(D5s))
print("e6weyl_orbit_repA2", orbit2(subs, ours, refl_e6), "of", len(subs))
