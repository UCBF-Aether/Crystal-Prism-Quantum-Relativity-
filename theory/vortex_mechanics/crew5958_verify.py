#!/usr/bin/env python3
"""Crew 5958 verify: fresh seed 777, direct root-sum E6 scoring.
Geometry head reused from crew5940_check.py (credited there)."""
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

# direct E6 root-sum scoring, seed 777
D5_inc = np.zeros((27,240)); A2_inc = np.zeros((1120,240))
for a,S in enumerate(D5s): D5_inc[a,list(S)]=1.0
for a,S in enumerate(subs): A2_inc[a,list(S)]=1.0
rep_mask=np.zeros(1120,bool); rep_mask[rep_idx]=True
base=(1/27)*(4/1120); rng=np.random.default_rng(777)
for name,cols,ms in [("minority",UNIONS["C+U"],[0,0.02,0.05]),
                     ("majority",UNIONS["Phi+U"],[0])]:
    for m in ms:
        cov=np.full(8,m/8.0); cov[cols]+=(1-m)/5.0
        g=rng.normal(size=(6000,8))*np.sqrt(cov)
        g/=np.linalg.norm(g,axis=1,keepdims=True)
        p6=(g@R.T)**6
        d5=p6@D5_inc.T; a2=p6@A2_inc.T
        dw=d5[:,u_idx]>np.delete(d5,u_idx,axis=1).max(axis=1)+1e-12
        aw=a2[:,rep_mask].max(axis=1)>a2[:,~rep_mask].max(axis=1)+1e-12
        j=dw&aw
        print(name,"m=%.2f D5 %.2fx A2 %.2fx joint %d %.2fx repA2max %.2e"%(
            m,dw.mean()*27,aw.mean()/(4/1120),j.sum(),j.mean()/base,
            a2[:,rep_mask].max()))
