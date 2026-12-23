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


# ---- Crew 5951 tests (prereg crew5951_prereg.md) ----
res={"crew":5951,"date":"2026-12-23","unique_D5":int(u_idx),"rep_A2":rep_idx,
 "novelty_grep":{"CPQR-SOLVED.md":{"candidate-local":0,"parallelogram":5,"rayleigh quotient":3,"conditional normal":0,"alternative sector":0,"trial state":0,"born rule":0,"state normali":0,"crew5951":0,"fixed norm":1},
 "STATUS.md":{"candidate-local":0,"parallelogram":3,"rayleigh quotient":0,"conditional normal":0,"alternative sector":0,"trial state":0,"born rule":0,"state normali":0,"crew5951":0,"fixed norm":1}}}
# T1 overlap
mult=np.zeros(240,int)
for S in D5s:
 for i in S: mult[i]+=1
inter=[len(D5s[u_idx]&S) for j,S in enumerate(D5s) if j!=u_idx]
allinter=[len(a&b) for i,a in enumerate(D5s) for b in D5s[i+1:]]
res["T1_overlap"]={"D5_size":len(D5s[u_idx]),"n_D5":len(D5s),"union_roots":int((mult>0).sum()),
 "multiplicity_min_mean_max":[int(mult.min()),float(mult.mean()),int(mult.max())],
 "multiplicity_hist":{str(k):int((mult==k).sum()) for k in sorted(set(mult.tolist()))},
 "unique_vs_other_intersection_min_mean_max":[int(min(inter)),float(np.mean(inter)),int(max(inter))],
 "all_pair_intersection_mean":float(np.mean(allinter)),
 "simultaneous_sum_roots":int(mult.sum()),"partition":bool(mult.max()<=1)}
print("T1",res["T1_overlap"])

def enrich(sc_d5):
 d=strict(sc_d5,[u_idx]); return float(d.mean()*27), float(d.mean())
def make(seed,N):
 rng=np.random.default_rng(seed)
 Hh=rng.normal(size=(N,3)); Hh/=np.linalg.norm(Hh,axis=1,keepdims=True)
 G_row=Hh@P; CU=[0,1,2,3,7]
 V=rng.normal(size=(N,5)); V/=np.linalg.norm(V,axis=1,keepdims=True)
 G_cu=np.zeros((N,8)); G_cu[:,CU]=V
 return {"rowP":(G_row,scores(G_row)),"CplusU":(G_cu,scores(G_cu))}
dists=make(5951,20000)

# T2 parallelogram, Np on D5 candidates
rng=np.random.default_rng(5952)
def para(Ggen,n=2000):
 # pairs g,h from same distribution generator rows
 idx=rng.integers(0,len(Ggen),size=(n,2)); g=Ggen[idx[:,0]]; h=Ggen[idx[:,1]]
 out={}
 for p in (2,4,6):
  def Np(X):
   v=np.abs(X@R.T)**p
   return (v[:,D5_idx].sum(axis=2))**(1.0/p)
  ng,nh,npl,nmi=Np(g),Np(h),Np(g+h),Np(g-h)
  den=2*ng**2+2*nh**2
  defect=np.abs(npl**2+nmi**2-den)/den
  out[str(p)]={"unique_median":float(np.median(defect[:,u_idx])),"unique_max":float(defect[:,u_idx].max()),
               "allD5_median":float(np.median(defect)),"allD5_mean":float(defect.mean())}
 return out

for dname,(G,sc) in dists.items():
 (Qd,Fd,Hd),(Qa,Fa,Ha)=sc["D5"],sc["A2"]
 qu=Qd[:,u_idx]
 qall=((G@R.T)**2).sum(axis=1); qcomp=qall-qu
 c_iso=float(np.mean(Fd[:,u_idx]/qu**2))
 out={"Q_unique_mean_std":[float(qu.mean()),float(qu.std())],
      "Q_all240_mean_std":[float(qall.mean()),float(qall.std())],
      "Q_complement_mean_std":[float(qcomp.mean()),float(qcomp.std())],
      "per_root_Q_unique_over_40":float(qu.mean()/40),
      "c_iso_FoverQ2_unique_mean":c_iso,
      "T2_parallelogram":para(G)}
 # T3 thresholds
 grid=[0,0.1,0.3,1,2,3,5,7,10,15,20,30,50,100]
 def scan(score_fn):
  rows={}
  for qb in grid: rows[str(qb)]=enrich(score_fn(qb))[0]
  thr={}
  xs=np.array(grid,float); ys=np.array([rows[str(q)] for q in grid])
  for target in (5,2,1):
   thr[str(target)]=None
   for i in range(len(xs)-1):
    if ys[i]>=target>=ys[i+1] and ys[i]>ys[i+1]:
     thr[str(target)]=float(xs[i]+(ys[i]-target)*(xs[i+1]-xs[i])/(ys[i]-ys[i+1])); break
  return rows,thr
 rows,thr=scan(lambda qb: Qd/(Qd+qb)+Fd/(Qd+qb)**2)
 out["T3_Qb_scan_enrich"]=rows; out["T3_Qb_thresholds"]=thr
 rows2,thr2=scan(lambda qb: (Fd+c_iso*qb**2)/(Qd+qb)**2)
 out["T3_fullbg_Qb_scan_enrich"]=rows2; out["T3_fullbg_Qb_thresholds"]=thr2
 # T4 contrast: Qb=0 vs complement (per-sample qb)
 out["T4_enrich_Qb0"]=enrich(Fd/Qd**2)[0]
 out["T4_enrich_Qb_complement_persample"]=enrich(Qd/(Qd+qcomp[:,None])+Fd/(Qd+qcomp[:,None])**2)[0]
 out["T4_enrich_Qb_complement_mean_const"]=enrich(Qd/(Qd+qcomp.mean())+Fd/(Qd+qcomp.mean())**2)[0]
 if thr["2"]: out["T3_threshold2_root_equivalents"]=thr["2"]/(qu.mean()/40)
 res[dname]=out; print(dname,json.dumps(out,indent=1))

res["T4_audit"]={"alternatives_each_normalised_rho_simultaneous_sum":"27*rho vs rho if shared",
 "canon_status":"added postulate: no candidate-local/conditional-normalisation/trial-state hit in CPQR-SOLVED.md or STATUS.md (grep in prereg); candidates-as-alternative-linear-states not derived from canon on disk",
 "sign_B":"B<0 still input (5942), not addressed here",
 "mass_alpha_scale_number":None}
# grade per prereg PARTIAL bars
i_ok=all(res[d]["T2_parallelogram"]["2"]["unique_max"]<1e-10 and res[d]["T2_parallelogram"]["4"]["unique_median"]>1e-3 and res[d]["T2_parallelogram"]["6"]["unique_median"]>1e-3 for d in dists)
ii_ok=res["T1_overlap"]["multiplicity_min_mean_max"][1]>1 and not res["T1_overlap"]["partition"] and all(res[d]["T4_enrich_Qb0"]>=2 for d in dists)
iii_ok=all(res[d]["Q_complement_mean_std"][0]>(res[d]["T3_Qb_thresholds"]["2"] or 1e99) and res[d]["T4_enrich_Qb_complement_persample"]<2 for d in dists)
res["bars"]={"i_p2_unique_inner_product":bool(i_ok),"ii_overlap_per_alternative_Qb0_ge2x":bool(ii_ok),
 "iii_complement_exceeds_threshold_kills":bool(iii_ok),
 "grade":"PARTIAL" if (i_ok and ii_ok and iii_ok) else "NOT SOLVED",
 "solved_not_met":"alternative-state postulate not in canon; B<0 input; no mass/alpha/scale"}
print("BARS",res["bars"])
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"crew5951_summary.json"),"w") as fh:
 json.dump(res,fh,indent=1)
print("DONE")
