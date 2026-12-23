#!/usr/bin/env python3
"""Crew 5952 verify. Geometry head reused from crew5941_check.py; direct sums, seed 777."""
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

# ---- Crew 5952 independent verify: fresh seed 777, direct root sums ----
from fractions import Fraction as Fr
def coeffs(E1, E2):
    return ((E1+4*E2)/2, -(E1+16*E2)/24, (E1+64*E2)/720)
print("stable", coeffs(Fr(1), Fr(-1,4)), "signflipped", coeffs(Fr(-1), Fr(1,4)))
assert coeffs(Fr(1), Fr(-1,4)) == (Fr(0), Fr(1,8), Fr(-1,48))
assert coeffs(Fr(-1), Fr(1,4)) == (Fr(0), Fr(-1,8), Fr(1,48))
# Taylor check by finite differences / series at small x
for x in [0.01, 0.05]:
    f = np.cos(x) - 0.25*np.cos(2*x)
    print("fstar series resid x", x, f - (0.75 - x**4/8 + x**6/48))
rng = np.random.default_rng(777); N = 10000
Hh = rng.normal(size=(N,3)); Hh /= np.linalg.norm(Hh, axis=1, keepdims=True)
G_row = Hh @ P
CU = [0,1,2,3,7]
V = rng.normal(size=(N,5)); V /= np.linalg.norm(V, axis=1, keepdims=True)
G_cu = np.zeros((N,8)); G_cu[:,CU] = V
def direct(G, func):
    # explicit per-candidate root sums, no shared score matrix
    sd = np.empty((len(G), len(D5s))); sa = np.empty((len(G), len(subs)))
    for i, S in enumerate(D5s):
        sd[:,i] = func(G @ R[sorted(S)].T).sum(axis=1)
    for i, S in enumerate(subs):
        sa[:,i] = func(G @ R[sorted(S)].T).sum(axis=1)
    return sd, sa
def rep(sd, sa):
    d = sd[:,u_idx] < np.delete(sd, u_idx, axis=1).min(axis=1) - 1e-9
    mask = np.ones(sa.shape[1], bool); mask[rep_idx] = False
    a = sa[:,rep_idx].min(axis=1) < sa[:,mask].min(axis=1) - 1e-9
    j = d & a
    return {"D5_enrich": float(d.mean()*27), "A2_enrich": float(a.mean()*280),
            "joint_enrich": float(j.mean()/((1/27)*(4/1120))),
            "joint_count": int(j.sum())}
for name, G in [("rowP", G_row), ("CplusU", G_cu)]:
    sd, sa = direct(G, lambda x: np.cos(x) - 0.25*np.cos(2*x))
    print(name, "fstar_min", rep(sd, sa))
    sd, sa = direct(G, lambda x: -np.abs(x)**3)
    print(name, "absx3_max_as_min", rep(sd, sa))
print("VERIFY_DONE")
