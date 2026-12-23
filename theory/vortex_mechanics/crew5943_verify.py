#!/usr/bin/env python3
"""Crew 5943 independent verify, seed 777, direct root sums."""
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
rng = np.random.default_rng(777); N = 20000
def strict_mask(sc, target):
    tmax = sc[:, target].max(axis=1)
    mask = np.ones(sc.shape[1], bool); mask[target] = False
    return tmax > sc[:, mask].max(axis=1) + 1e-9
def direct(G, idx):
    pr2 = (G @ R.T)**2
    return pr2[:, idx].sum(axis=2), (pr2**2)[:, idx].sum(axis=2)
def qforms(coords, idx):
    X = coords[idx]; return np.einsum('ski,skj->sij', X, X)
def defect(Q):
    d = Q.shape[1]
    dev = Q - (np.trace(Q,axis1=1,axis2=2)/d)[:,None,None]*np.eye(d)
    return np.linalg.norm(dev.reshape(len(Q),-1), axis=1)
Hh = rng.normal(size=(N,3)); Hh /= np.linalg.norm(Hh,axis=1,keepdims=True)
Grow = Hh @ P
V = rng.normal(size=(N,5)); V /= np.linalg.norm(V,axis=1,keepdims=True)
CU=[0,1,2,3,7]; Gcu=np.zeros((N,8)); Gcu[:,CU]=V
out={}
# totals exact
out["total2_row_range"]=[float(((Grow@R.T)**2).sum(1).min()),float(((Grow@R.T)**2).sum(1).max())]
out["total4_row_range"]=[float(((Grow@R.T)**4).sum(1).min()),float(((Grow@R.T)**4).sum(1).max())]
for name,G,coords,d in [("rowP",Grow,proj,3),("CplusU",Gcu,R[:,CU],5)]:
    s2d,s4d = direct(G,D5_idx); s2a,s4a = direct(G,A2_idx)
    Qd,Qa = qforms(coords,D5_idx), qforms(coords,A2_idx)
    dev_d = s2d-(np.trace(Qd,axis1=1,axis2=2)/d)[None,:]
    dev_a = s2a-(np.trace(Qa,axis1=1,axis2=2)/d)[None,:]
    out[name]={
      "D5_defect_u":float(defect(Qd)[u_idx]),"D5_defect_rank":int((defect(Qd)<defect(Qd)[u_idx]-1e-9).sum())+1,
      "D5_defect_second":float(np.sort(defect(Qd))[1]),
      "A2_defect_rep_rank":int((defect(Qa)<defect(Qa)[rep_idx[0]]-1e-9).sum())+1,
      "C1_identical":bool((strict_mask(s2d+0.286*s4d,[u_idx])==
                           strict_mask(s2d-11.577708764+0.286*s4d,[u_idx])).all()),
      "dev_pure_D5":float(strict_mask(dev_d,[u_idx]).mean()),
      "dev_pure_A2":float(strict_mask(dev_a,rep_idx).mean()),
      "dev_pure_joint":float((strict_mask(dev_d,[u_idx])&strict_mask(dev_a,rep_idx)).mean()),
      "dev_mixed_D5_lam0.286":float(strict_mask(dev_d+0.286*s4d,[u_idx]).mean()),
      "dev_mixed_D5_lam10":float(strict_mask(dev_d+10*s4d,[u_idx]).mean()),
      "baseline_mixed_joint_lam0.286":float((strict_mask(s2d+0.286*s4d,[u_idx])&
                                             strict_mask(s2a+0.286*s4a,rep_idx)).mean()),
      "dev_mixed_joint_lam0.286":float((strict_mask(dev_d+0.286*s4d,[u_idx])&
                                        strict_mask(dev_a+0.286*s4a,rep_idx)).mean()),
      "pureE4_joint":float((strict_mask(s4d,[u_idx])&strict_mask(s4a,rep_idx)).mean()),
      "C4_mu1_D5":float(strict_mask(s4d-1.0*defect(Qd)[None,:],[u_idx]).mean())}
# Q' isotropy direct
_,_,Vt=np.linalg.svd(P); ker=Vt[3:]
w=np.linalg.norm(R@ker.T,axis=1)**2
Qp=np.array([(proj[list(S)]*w[list(S)][:,None]).T@proj[list(S)] for S in D5s])
out["Qprime_u_eigs"]=[float(x) for x in np.linalg.eigvalsh(Qp[u_idx])]
out["Qprime_u_defect"]=float(defect(Qp)[u_idx])
print(json.dumps(out,indent=1)); print("DONE")
