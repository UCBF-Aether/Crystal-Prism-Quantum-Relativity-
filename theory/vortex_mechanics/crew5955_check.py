#!/usr/bin/env python3
"""Crew 5955: P-breaking as observation/measurement.
Geometry reused from Crew 5918/5920/5935/5938 constructions (credited).
Writes crew5953_summary.json beside itself. """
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

# ---- Crew 5955: projection as observation/measurement ----
# Geometry above reused 5918/5920/5935/5940 via 5953 head (credited).
BLOCKS = {"C": [0,1,2], "Phi": [4,5,6], "U": [3,7]}
IncD = np.zeros((27,240)); IncA = np.zeros((1120,240))
for i,S in enumerate(D5s): IncD[i,list(S)] = 1
for i,S in enumerate(subs): IncA[i,list(S)] = 1
BASE_JOINT = (1/27)*(4/1120)
N = 200000  # raised from prereg 40000: joint counts at 40k were 1-5 (noise); bars/models unchanged
rng = np.random.default_rng(5955)

w = (P**2).sum(0)                       # ||P e_i||^2
PtP = P.T @ P
ker_cov = np.eye(8) - PtP               # projector onto ker(P), dim 5
exact = {
 "w": w.tolist(),
 "diag_ker_cov_minus_1mw_max": float(np.abs(np.diag(ker_cov)-(1-w)).max()),
 "ker_eigs": sorted(np.linalg.eigvalsh(ker_cov).round(9).tolist()),
 "pair_corr_exactP": [float(ker_cov[i,i+4]/math.sqrt(ker_cov[i,i]*ker_cov[i+4,i+4])) for i in range(3)],
 "unobs_var_total": float((1-w).sum()),
 "unobs_var_CplusU_share": float((1-w)[[0,1,2,3,7]].sum()/(1-w).sum()),
 "minority_set": [int(i) for i in range(8) if w[i] < 0.5],
}
# principal overlap: ker projector vs Phi+U coordinate projector; row vs C
def overlap(A,B): return float(np.trace(A@B))
PhiU = np.diag([0,0,0,1,1,1,1,1.]); Cproj = np.diag([1,1,1,0,0,0,0,0.])
exact["trace_ker_x_PhiU"] = overlap(ker_cov, PhiU)   # max 5 if ker=Phi+U
exact["trace_row_x_C"] = overlap(PtP, Cproj)          # max 3 if row=C

# A2 E4 score = 9*||Pi_plane g||^4 exactly (6 roots, 60deg, |r|=sqrt2); plane bases:
A2U=[];A2V=[]
for S in subs:
    idx=sorted(S); u=R[idx[0]]/math.sqrt(2)
    v=None
    for j in idx[1:]:
        cand=R[j]-(R[j]@u)*u
        if np.linalg.norm(cand)>0.5: v=cand/np.linalg.norm(cand); break
    A2U.append(u);A2V.append(v)
A2U=np.array(A2U);A2V=np.array(A2V)
def score(G):
    nd=na=nj=0; fr={b:0.0 for b in BLOCKS}
    for s0 in range(0,len(G),20000):
        g=G[s0:s0+20000]; q=(g@R.T)**4
        FD=q@IncD.T; FA=9*((g@A2U.T)**2+(g@A2V.T)**2)**2
        d5=FD[:,u_idx]>np.delete(FD,u_idx,axis=1).max(1)+1e-9
        a2=FA[:,rep_idx].max(1)>np.delete(FA,rep_idx,axis=1).max(1)+1e-9
        nd+=d5.sum(); na+=a2.sum(); nj+=(d5&a2).sum()
        for b,c in BLOCKS.items(): fr[b]+=float(((g[:,c]**2).sum(1)/(g**2).sum(1)).sum())
    n=len(G)
    return {"D5_enrich":float(nd/n*27),"A2_enrich":float(na/n*1120/4),
            "joint_enrich":float(nj/n/BASE_JOINT),"joint_count":int(nj),
            "block_energy_frac_mean":{b:fr[b]/n for b in BLOCKS}}
def gauss_cov(cov, n=N):
    L = np.linalg.cholesky(cov + 1e-12*np.eye(8))
    return rng.standard_normal((n,8)) @ L.T

res = {}
res["A_isotropic"] = score(rng.standard_normal((N,8)))
# B exact-P pinning: a*u_row + sqrt(1-a^2)*z_ker ; z_ker cov = ker_cov (isotropic in ker, E|z|^2=5; rescale /sqrt5), u_row cov PtP/3
for a in (0.0,0.3,0.6,0.9):
    z = gauss_cov(ker_cov)/math.sqrt(5)
    u = gauss_cov(PtP)/math.sqrt(3)
    res[f"B_exactP_a{a}"] = score(a*u + math.sqrt(1-a*a)*z)
res["C_coord_dephased_var1mw"] = score(rng.standard_normal((N,8))*np.sqrt(1-w))
res["D_majority_var_w"] = score(rng.standard_normal((N,8))*np.sqrt(w+0.01))
res["E_row_only"] = score(gauss_cov(PtP))
perm = [4,5,6,3,0,1,2,7]   # swap C<->Phi variances, U fixed
res["F_shuffled_w"] = score(rng.standard_normal((N,8))*np.sqrt((1-w)[perm]))
for rho in (0.0,0.25,0.5,0.75,0.9,1.0):
    cov = (1-rho)*np.diag(1-w) + rho*ker_cov
    res[f"G_rho{rho}"] = score(gauss_cov(cov))
# H Born postselection on |Px|^2/|g|^2 bands, isotropic
G = rng.standard_normal((400000,8)); G /= np.linalg.norm(G,axis=1,keepdims=True)
frac = ((G@P.T)**2).sum(1)
for name,lo,hi in (("bottom_decile",0,np.quantile(frac,0.1)),
                   ("middle",np.quantile(frac,0.45),np.quantile(frac,0.55)),
                   ("top_decile",np.quantile(frac,0.9),1.01)):
    sel = G[(frac>=lo)&(frac<hi)][:N]
    r = score(sel); r["frac_P_range"] = [float(lo),float(hi)]; r["n"] = int(len(sel))
    res[f"H_{name}"] = r

# EXPLORATORY (post-prereg, labelled): repeated-dephasing strength sweep
# var_i=(1-w_i)^k ; k=1 is model C. Does a strength window exist before U-collapse?
for k in (1.5,2.0,2.5,3.0,4.0,6.0):
    res[f"K_exploratory_pow{k}"] = score(rng.standard_normal((N,8))*np.sqrt((1-w)**k))
out = {"crew":5955,"N":N,"seed":5955,"exact":exact,"models":res,
       "ledger":"84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED), unchanged, not edited"}
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here,"crew5955_summary.json"),"w") as f: json.dump(out,f,indent=1)
print(json.dumps(out,indent=1))
