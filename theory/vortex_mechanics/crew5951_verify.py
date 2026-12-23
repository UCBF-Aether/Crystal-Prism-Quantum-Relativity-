#!/usr/bin/env python3
"""Crew 5951 candidate-local fixed norm. Geometry head verbatim 5942."""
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



# independent verify seed 777 N=4000 (prereg)
rng=np.random.default_rng(777); N=4000
Hh=rng.normal(size=(N,3)); Hh/=np.linalg.norm(Hh,axis=1,keepdims=True); Grow=Hh@P
V=rng.normal(size=(N,5)); V/=np.linalg.norm(V,axis=1,keepdims=True)
Gcu=np.zeros((N,8)); Gcu[:,[0,1,2,3,7]]=V
for name,G in [("rowP",Grow),("CplusU",Gcu)]:
 Qd,Fd,Hd=scores(G)["D5"]; qu=Qd[:,u_idx]; qcomp=((G@R.T)**2).sum(1)-qu
 e0=strict(Fd/Qd**2,[u_idx]).mean()*27
 ec=strict(Qd/(Qd+qcomp[:,None])+Fd/(Qd+qcomp[:,None])**2,[u_idx]).mean()*27
 # parallelogram direct, unique only
 g,h=G[:1000],G[1000:2000]; med={}
 for p in (2,4,6):
  def Np(X): return (np.abs(X@R[sorted(D5s[u_idx])].T)**p).sum(1)**(1/p)
  den=2*Np(g)**2+2*Np(h)**2; med[p]=float(np.median(np.abs(Np(g+h)**2+Np(g-h)**2-den)/den))
 print(name,"enrich_Qb0",round(float(e0),3),"enrich_Qb_complement",round(float(ec),3),
       "Qunique_mean",round(float(qu.mean()),4),"Qcomp_mean",round(float(qcomp.mean()),4),
       "para_median",{p:round(v,8) for p,v in med.items()})
print("VERIFY DONE")
