#!/usr/bin/env python3
"""Crew 5937 FORM SELECTION. Geometry reused from 5918/5920/5935 (credited).
Tests F1-F6 of crew5937_prereg.md. Writes crew5937_summary.json."""
import itertools, json, math, os
from collections import Counter, deque
import numpy as np
from scipy.optimize import linprog

phi=(1+math.sqrt(5))/2
roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (1,-1):
        for sj in (1,-1):
            v=np.zeros(8); v[i]=si; v[j]=sj; roots.append(v)
for signs in itertools.product([.5,-.5],repeat=8):
    if sum(1 for s in signs if s<0)%2==0: roots.append(np.array(signs))
R=np.array(roots); assert len(R)==240
index={tuple(np.round(v,6)):i for i,v in enumerate(R)}
d=math.sqrt(2+phi)
P=np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],[0,0,1,0,0,0,phi,0]])/d
proj=R@P.T; radius=np.round(np.linalg.norm(proj,axis=1),4)
shells=sorted(set(radius.tolist()))
r0=np.array([1.,1,0,0,0,0,0,0]); r1=np.array([-1.,0,1,0,0,0,0,0])
e6idx=list(np.where((np.abs(R@r0)<1e-9)&(np.abs(R@r1)<1e-9))[0]); assert len(e6idx)==72
def closure(simple):
    S=set(tuple(np.round(v,6)) for v in simple); ch=True
    while ch:
        ch=False
        for v in list(S):
            vv=np.array(v)
            for s in simple:
                k=tuple(np.round(vv-(vv@s)*s,6))
                if k not in S: S.add(k); ch=True
    return frozenset(index[k] for k in S)
rng0=np.random.default_rng(1); seed=None
while seed is None:
    idx=rng0.choice(e6idx,5,replace=False); Gg=R[idx]@R[idx].T
    off=(np.abs(Gg+1)<1e-9)
    if off.sum()!=8 or tuple(sorted(off.sum(axis=1)))!=(1,1,1,2,3): continue
    S=closure(R[idx])
    if len(S)==40: seed=S
perms=[np.array([index[tuple(np.round(v-(v@R[i])*R[i],6))] for v in R]) for i in e6idx]
seen={seed}; dq=deque([seed])
while dq:
    u=dq.popleft()
    for p in perms:
        img=frozenset(int(p[i]) for i in u)
        if img not in seen: seen.add(img); dq.append(img)
D5s=sorted(seen,key=lambda s:sorted(s)); assert len(D5s)==27
def sig(S):
    m=np.isin(np.arange(240),list(S))
    return tuple(int(((radius==s)&m).sum()) for s in shells)
sigs=Counter(sig(S) for S in D5s)
u_idx=[i for i,S in enumerate(D5s) if sigs[sig(S)]==1][0]
D5_idx=np.array([sorted(S) for S in D5s])
# A2s + rep orbit (5918)
subs=set()
for i in range(240):
    for j in range(240):
        if abs(R[i]@R[j]+1)>1e-9: continue
        six=[R[i],-R[i],R[j],-R[j],R[i]+R[j],-(R[i]+R[j])]
        subs.add(frozenset(index[tuple(np.round(v,6))] for v in six))
subs=sorted(subs,key=lambda s:sorted(s)); assert len(subs)==1120
ours=frozenset(index[tuple(np.round(v,6))] for v in [r0,-r0,r1,-r1,r0+r1,-(r0+r1)])
mats=[]
for sigma in itertools.permutations(range(3)):
    for swap in (0,1):
        for eps in itertools.product([1,-1],repeat=4):
            M=np.zeros((8,8),dtype=int)
            for a in range(3):
                M[sigma[a],a]=eps[a+1]; M[sigma[a]+4,a+4]=eps[a+1]
            if swap: M[7,3]=eps[0]; M[3,7]=eps[0]
            else: M[3,3]=eps[0]; M[7,7]=eps[0]
            mats.append(M)
rep_orbit={frozenset(int(np.array([index[tuple(np.round(v,6))] for v in R@M.T])[i]) for i in ours) for M in mats}
sub_index={s:i for i,s in enumerate(subs)}
rep_idx=sorted(sub_index[s] for s in rep_orbit); assert len(rep_idx)==4
A2_idx=np.array([sorted(s) for s in subs])
print("unique D5",u_idx,"sig",sig(D5s[u_idx]),"rep A2 orbit",rep_idx)

# bases row(P) (P rows orthonormal? check) and ker(P)
print("P P^T err",float(np.abs(P@P.T-np.eye(3)).max()))
_,_,Vt=np.linalg.svd(P); ker=Vt[3:]  # 5x8
assert np.abs(P@ker.T).max()<1e-12

def strict_win_prob(scores,target):
    # scores n x nsets; target list; strict: a target strictly beats all non-target
    # (for single target: beats all others). Ties -> not strict.
    tmax=scores[:,target].max(axis=1)
    mask=np.ones(scores.shape[1],bool); mask[target]=False
    omax=scores[:,mask].max(axis=1)
    return float((tmax>omax+1e-9).mean()), int((tmax>omax+1e-9).sum())

# ---- F4 moments ----
pr2=np.linalg.norm(proj,axis=1)**2
kerproj=R@ker.T; kr2=np.linalg.norm(kerproj,axis=1)**2
mom={}
for name,rr,dim in [("row",pr2,3),("ker",kr2,5)]:
    m2=np.array([rr[list(S)].sum() for S in D5s])          # sum |.|^2
    m4=np.array([(rr[list(S)]**2).sum() for S in D5s])    # sum |.|^4
    # sphere means: E score2 = m2/dim ; E score4 = 3*m4/(dim*(dim+2))
    for lab,m in [("sum_r2",m2),("sum_r4",m4)]:
        rank=int((m>m[u_idx]+1e-9).sum())+1
        mom[f"{name}_{lab}"]={"unique":float(m[u_idx]),"rank_of_27_desc":rank,
            "max":float(m.max()),"min":float(m.min()),"mean":float(m.mean()),
            "unique_over_mean":float(m[u_idx]/m.mean())}
    mom[f"{name}_sphere_mean_score2_unique"]=float(m2[u_idx]/dim)
    mom[f"{name}_sphere_mean_score4_unique"]=float(3*m4[u_idx]/(dim*(dim+2)))
    mom[f"{name}_sphere_mean_score2_max"]=float(m2.max()/dim)
    mom[f"{name}_sphere_mean_score4_max"]=float(3*m4.max()/(dim*(dim+2)))
print("F4 moments",json.dumps(mom,indent=1))

# ---- F3 quadratic impossibility LP ----
def quad_forms(coords,idxarr):
    # coords: 240 x dim projected roots; Q_S = sum x x^T
    X=coords[idxarr]  # nsets x k x dim
    return np.einsum('ski,skj->sij',X,X)
def lp_separable(Q,target):
    # exists symmetric A: Tr(A(Q_t-Q_s))>=1 all s!=t (single target)
    dim=Q.shape[1]; pairs=[(i,j) for i in range(dim) for j in range(i,dim)]
    def vec(M): return np.array([M[i,j]*(1 if i==j else 2) for i,j in pairs])
    A_ub=np.array([-vec(Q[target]-Q[s]) for s in range(len(Q)) if s!=target])
    res=linprog(c=np.zeros(len(pairs)),A_ub=A_ub,b_ub=-np.ones(len(A_ub)),
                bounds=[(None,None)]*len(pairs),method="highs")
    return bool(res.success), res.message
lp={}
for name,coords in [("row",proj),("ker",kerproj),("R8",R)]:
    Q=quad_forms(coords,D5_idx)
    ok,msg=lp_separable(Q,u_idx); lp[name]={"separable_by_any_quadratic":ok,"msg":msg}
    # convex domination check: Q_u in convex hull of others? LP weights
    print("F3 LP",name,ok)
# quartic tensor norm rank (row): ||T_S||_F^2 = sum_{r,s}(x_r.x_s)^4
tn=[]
for S in D5s:
    X=proj[list(S)]; G=X@X.T; tn.append(float((G**4).sum()))
tn=np.array(tn)
quartic_norm={"unique":float(tn[u_idx]),"rank_desc":int((tn>tn[u_idx]+1e-9).sum())+1,
              "max":float(tn.max()),"mean":float(tn.mean())}
print("quartic tensor norm",quartic_norm)
# dual certificate for row infeasibility: weights w>=0, sum w=1,
# sum_s w_s Q_s - Q_u PSD  (Farkas dual of separation LP)
Qrow=quad_forms(proj,D5_idx); dim=3
pairs=[(i,j) for i in range(dim) for j in range(i,dim)]
def vec(M): return np.array([M[i,j]*(1 if i==j else 2) for i,j in pairs])
others=[s for s in range(27) if s!=u_idx]
# Farkas: separation infeasible iff Q_u in convex hull of competitor Q_s.
# Solve directly: w>=0, sum w=1, sum_s w_s Q_s = Q_u (6 symmetric entries).
A_eq=np.vstack([np.array([vec(Qrow[s]) for s in others]).T,np.ones(len(others))])
b_eq=np.concatenate([vec(Qrow[u_idx]),[1.0]])
res=linprog(c=np.zeros(len(others)),A_eq=A_eq,b_eq=b_eq,
            bounds=[(0,None)]*len(others),method="highs")
assert res.success, res.message
w=np.array(res.x)
Qmix=sum(wi*Qrow[s] for wi,s in zip(w,others))
eig=np.linalg.eigvalsh(Qmix-Qrow[u_idx])
dual_cert={"weights":{str(s):float(wi) for wi,s in zip(w,others) if wi>1e-6},
  "min_eig_Qmix_minus_Qu":float(eig[0]),"eigs":[float(x) for x in eig]}
print("dual cert",dual_cert)
# exploratory (post-prereg, labelled): anisotropy/kurtosis of projected roots
kurt=[]
for S in D5s:
    X=proj[list(S)]; Q=X.T@X; ev=np.linalg.eigvalsh(Q)
    kurt.append({"eigQ_max":float(ev[-1]),"eigQ_min":float(ev[0])})
kurt_u=kurt[u_idx]
kurt_rank_max=int(sum(1 for k in kurt if k["eigQ_max"]>kurt_u["eigQ_max"]+1e-9))+1
print("exploratory eigQ unique",kurt_u,"rank max eig",kurt_rank_max)

# ---- MC samples row(P) ----
rng=np.random.default_rng(5937); N=20000
H=rng.normal(size=(N,3)); H/=np.linalg.norm(H,axis=1,keepdims=True)
G=H@P  # in row(P), unit
pr=G@R.T; prsq=pr**2
def gather_scores(vals,idxarr,chunk=2000):
    out=[]
    for s in range(0,len(vals),chunk):
        out.append(vals[s:s+chunk][:,idxarr].sum(axis=2))
    return np.vstack(out)
S2=gather_scores(prsq,D5_idx); S4=gather_scores(prsq**2,D5_idx)
base={"E2":strict_win_prob(S2,[u_idx]),"E4":strict_win_prob(S4,[u_idx])}
print("row MC base",base)

# ---- F1 lambda scan ----
lam_grid=[0,0.01,0.03,0.1,0.2,0.3,0.5,0.7,1,1.5,2,3,5,10,100]
lam_scan={}
for lam in lam_grid:
    p,c=strict_win_prob(S2+lam*S4,[u_idx]); lam_scan[str(lam)]={"prob":p,"enrichment":p*27}
print("F1 lambda scan",lam_scan)
def crossing(thr):
    # bisection on empirical prob (monotone-ish; verify on grid first)
    lo,hi=0.0,100.0
    for _ in range(40):
        mid=(lo+hi)/2; p,_=strict_win_prob(S2+mid*S4,[u_idx])
        if p*27<thr: lo=mid
        else: hi=mid
    return (lo+hi)/2
lam_c={str(t):crossing(t) for t in (1.0,2.0)}
print("lambda crossings enrich 1x/2x",lam_c)
# canonical e4/e5 lambda_c exact
def unit(v): v=np.array(v,float); return v/np.linalg.norm(v)
canon={"e1":unit([1,0,0,0,0,0,0,0]),"e5":unit([0,0,0,0,1,0,0,0]),
       "e4":unit([0,0,0,1,0,0,0,0]),"P_row1":unit(P[0]),
       "w":unit([1,1,1,0,phi,phi,phi,0])}
canon_res={}
for name,g in canon.items():
    x=(R[list(D5s[u_idx])]@g); s2u=float((x**2).sum()); s4u=float((x**4).sum())
    lc=0.0; ties2=ties4=0; all2=[];all4=[]
    for S in D5s:
        y=R[list(S)]@g; a=float((y**2).sum()); b=float((y**4).sum()); all2.append(a);all4.append(b)
    all2=np.array(all2);all4=np.array(all4)
    for s in range(27):
        if s==u_idx: continue
        if all4[u_idx]>all4[s]+1e-12:
            lc=max(lc,(all2[s]-all2[u_idx])/(all4[u_idx]-all4[s]))
        elif all2[s]>=all2[u_idx]-1e-12:
            lc=float('inf')
    canon_res[name]={"score2_unique":s2u,"score4_unique":s4u,
        "E2_winner_set":int((all2>all2.max()-1e-9).sum()),
        "E4_winner_set":int((all4>all4.max()-1e-9).sum()),
        "unique_E2_rank_desc":int((all2>all2[u_idx]+1e-9).sum())+1,
        "lambda_c_strict_select":lc}
print("canon",json.dumps(canon_res,indent=1))
# F2 span determines S? distinct spans among 27 (projector distance)
spans=[]
for S in D5s:
    _,_,vt=np.linalg.svd(R[list(S)]); B=vt[:5]; spans.append(B.T@B)
mind=min(float(np.linalg.norm(spans[i]-spans[j])) for i in range(27) for j in range(i))
span_info={"min_projector_distance_distinct_D5":mind,"distinct_spans":27 if mind>1e-6 else None}
print(span_info)

# ---- F5/F6 resummations ----
forms={"log":lambda a,x:np.log1p(a*x),"sqrt":lambda a,x:np.sqrt(1+a*x),
       "sat":lambda a,x:1-np.exp(-a*x)}
a_grid=[0.01,0.1,0.3,1,3,10,30,100,1000]
f5={}
for fname,f in forms.items():
    f5[fname]={}
    for a in a_grid:
        sc=gather_scores(f(a,prsq),D5_idx)
        p,c=strict_win_prob(sc,[u_idx])
        # A2 control on first 5000 samples
        sca=gather_scores(f(a,prsq[:5000]),A2_idx,chunk=500)
        pa,ca=strict_win_prob(sca,rep_idx)
        f5[fname][str(a)]={"D5_prob":p,"D5_enrich":p*27,"A2_orbit_prob":pa,"A2_wins_of_5000":ca}
    print("F5",fname,f5[fname])
# A2 base E2/E4 row
a2base={}
for lab,vals in [("E2",prsq[:5000]),("E4",prsq[:5000]**2)]:
    sca=gather_scores(vals,A2_idx,chunk=500); a2base[lab]=strict_win_prob(sca,rep_idx)
print("A2 base row",a2base)
# ker MC E2/E4 sanity (moment sign check)
Hk=rng.normal(size=(N,5)); Hk/=np.linalg.norm(Hk,axis=1,keepdims=True)
Gk=Hk@ker; pk=(Gk@R.T)**2
ker_base={"E2":strict_win_prob(gather_scores(pk,D5_idx),[u_idx]),
          "E4":strict_win_prob(gather_scores(pk**2,D5_idx),[u_idx])}
print("ker base",ker_base)

summary={"crew":5937,"unique_D5":u_idx,"sig":list(sig(D5s[u_idx])),
 "novelty":{"CPQR-SOLVED":{"5935":0,"5937":0,"form_selection":0,"coupling_form":1,"rowP":0,"quartic":27},
            "STATUS":{"5935":0,"5937":0,"form_selection":0,"coupling_form":3,"rowP":0,"quartic":9}},
 "F4_moments":mom,"F3_LP_quadratic_separable":lp,"quartic_tensor_norm_row":quartic_norm,
 "F3_dual_certificate_row":dual_cert,
 "exploratory_eigQ_unique":kurt_u,"exploratory_eigQ_max_rank":kurt_rank_max,
 "row_MC_N":N,"row_base_E2_E4":{k:{"prob":v[0],"wins":v[1],"enrich":v[0]*27} for k,v in base.items()},
 "ker_base_E2_E4":{k:{"prob":v[0],"wins":v[1],"enrich":v[0]*27} for k,v in ker_base.items()},
 "F1_lambda_scan":lam_scan,"F1_lambda_crossings":lam_c,
 "canon":canon_res,"F2_span":span_info,"F5_forms":f5,
 "F6_A2_base_row":{k:{"prob":v[0],"wins_of_5000":v[1]} for k,v in a2base.items()},
 "grade":"PARTIAL (see build md)","ledger":"84 unchanged"}
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"crew5937_summary.json")
json.dump(summary,open(out,"w"),indent=1)
print("wrote",out)
