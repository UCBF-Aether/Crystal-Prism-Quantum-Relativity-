#!/usr/bin/env python3
"""Crew 5966: E9/E10/E11 dynamics. Weight coords: alpha_i(x)=x_i,
B=A^{-1}, s_i(x)=x-x_i*A e_i, Toda V=sum exp(-q_i), grad_B flow dq/dt=A exp(-q)."""
import json, math
import numpy as np

def cartan(r):  # T_{2,3,r}: branch 0, arms lengths 1,2,r-1 beyond branch
    n = 2+3+r-2
    A = 2*np.eye(n, dtype=int); edges=[]
    prev=0; node=1
    for arm in (1,2,r-1):
        prev=0
        for _ in range(arm):
            edges.append((prev,node)); prev=node; node+=1
    for i,j in edges: A[i,j]=A[j,i]=-1
    return A

def bareiss_det(M):
    M=[row[:] for row in M.tolist()]; n=len(M); sign=1; prev=1
    for k in range(n-1):
        if M[k][k]==0:
            for i in range(k+1,n):
                if M[i][k]!=0: M[k],M[i]=M[i],M[k]; sign=-sign; break
            else: return 0
        for i in range(k+1,n):
            for j in range(k+1,n):
                M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])//prev
        prev=M[k][k]
        for i in range(k+1,n): M[i][k]=0
    return sign*M[n-1][n-1]

out={"crew":5966,"date":"2026-12-23","diagrams":{}}
alpha=1/137.035999084; L_target=math.sqrt(alpha)
for name,r in [("E8",5),("E9",6),("E10",7),("E11",8)]:
    A=cartan(r); ev=np.linalg.eigvalsh(A.astype(float))
    out["diagrams"][name]={"n":int(len(A)),"det_exact":int(bareiss_det(A)),
        "eig_min":float(ev[0]),"eig_max":float(ev[-1]),
        "n_pos":int((ev>1e-9).sum()),"n_zero":int((abs(ev)<=1e-9).sum()),
        "n_neg":int((ev<-1e-9).sum())}
    print(name, out["diagrams"][name])

# D2 affine null flow
A9=cartan(6).astype(float)
ev,vec=np.linalg.eigh(A9); delta=vec[:,0]
if delta.sum()<0: delta=-delta
delta=delta/delta.min()  # marks, min=1
marks=np.rint(delta).astype(int)
print("E9 marks",marks.tolist(),"sum",int(marks.sum()),"A@marks max",float(abs(A9@marks).max()))
h=int(marks.sum()); S=float((marks*np.log(marks)).sum())
# critical manifold: exp(-q)=c*marks, level k=marks.q => c=exp(-(k+S)/h)
# breaking proxy sqrt(c); k needed to hit sqrt(alpha): c=alpha
k_star=-h*math.log(alpha)-S
levels={str(k):{"c":math.exp(-(k+S)/h),"sqrt_c":math.exp(-(k+S)/(2*h))}
        for k in (-30,0,30,60)}
# gradient-flow conservation: d/dt marks.q = marks^T A exp(-q)=0; numeric check
rng=np.random.default_rng(5966); q=rng.normal(size=9)
cons=float(marks @ (A9@np.exp(-q)))
# transverse Hessian at critical pt (k=0): H=A diag(c*marks) A, PSD rank 8
c0=math.exp(-S/h); H=A9@np.diag(c0*marks)@A9; hev=np.linalg.eigvalsh(H)
out["E9_null"]={"marks":marks.tolist(),"h_sum_marks":h,"S_sum_d_log_d":S,
  "A_marks_max_abs":float(abs(A9@marks).max()),
  "level_conservation_deriv_abs":abs(cons),
  "critical_c_at_k0":c0,"sqrt_c_at_k0":math.sqrt(c0),
  "k_star_for_c_eq_alpha":k_star,"levels_scan":levels,
  "hessian_eig_min":float(hev[0]),"hessian_n_zero":int((abs(hev)<1e-10).sum()),
  "hessian_eig_max":float(hev[-1]),
  "critical_alpha_i_at_k0":(-np.log(c0*marks)).tolist()}
print("E9 c0",c0,"sqrt_c0",math.sqrt(c0),"k*",k_star,"cons",cons,"H eig",hev[0],hev[-1])

# Fixed-point existence: A y=0, y=exp(-q)>0. E8/E10/E11 invertible => none.
out["toda_fixed_point"]={n:("line (null)" if n=="E9" else "none: A invertible, y>0")
                         for n in ("E8","E9","E10","E11")}

# D3 hyperbolic Weyl-chamber flow: unfolded geodesic folded by reflections
def fold(A,x):
    x=x.copy(); cnt=0
    while x.min()<-1e-10 and cnt<200000:
        i=int(np.argmin(x)); x=x-x[i]*A[:,i]; cnt+=1
    return x,cnt
def chamber_flow(r,seed=5966,T=10.0):
    A=cartan(r).astype(float); B=np.linalg.inv(A); n=len(A)
    rho=np.ones(n); rho2=float(rho@B@rho); x0=rho/math.sqrt(-rho2)
    rng=np.random.default_rng(seed); v=rng.normal(size=n)
    v=v-(v@B@x0)/(x0@B@x0)*x0; v=v/math.sqrt(float(v@B@v))
    alphas=[]; folds_T=None; Berr=0.0
    for Tt in np.arange(0.5,T+1e-9,0.5):
        x=math.cosh(Tt)*x0+math.sinh(Tt)*v; xf,cnt=fold(A,x)
        alphas.append(xf); Berr=max(Berr,abs(float(xf@B@xf)+1))
        if abs(Tt-T)<1e-9: folds_T=cnt
    al=np.array(alphas)
    return {"rho2_B":rho2,"folds_by_T10":folds_T,"Bxx_err_max":Berr,
      "alpha_min_overall":float(al.min()),"alpha_max_overall":float(al.max()),
      "alpha_mean_t_std":float(al.mean(axis=1).std()),
      "alpha_mean_t_range":[float(al.mean(axis=1).min()),float(al.mean(axis=1).max())],
      "breaking_proxy_exp_neg_alpha_over2_range":[float(math.exp(-al.max()/2)),float(math.exp(-al.min()/2))],
      "alpha_needed_for_L_sqrt_alpha":float(-2*math.log(L_target))}
out["billiard"]={}
for name,r in [("E10",7),("E11",8)]:
    res=[chamber_flow(r,seed=5966+s) for s in range(5)]
    out["billiard"][name]={"rho2_B":res[0]["rho2_B"],
      "folds_by_T10":[x["folds_by_T10"] for x in res],
      "alpha_min_overall":[x["alpha_min_overall"] for x in res],
      "alpha_max_overall":[x["alpha_max_overall"] for x in res],
      "alpha_mean_t_std":[x["alpha_mean_t_std"] for x in res],
      "Bxx_err_max":max(x["Bxx_err_max"] for x in res),
      "alpha_needed_for_L":res[0]["alpha_needed_for_L_sqrt_alpha"]}
    print(name,out["billiard"][name])
# E8 control rho2>0
A8=cartan(5).astype(float); out["E8_rho2_B"]=float(np.ones(8)@np.linalg.inv(A8)@np.ones(8))
print("E8 rho2",out["E8_rho2_B"])

# D4 canonical-number scan (closed list) vs sqrt(alpha), alpha
cand={}
for name,r in [("E8",5),("E9",6),("E10",7),("E11",8)]:
    A=cartan(r); ev=np.linalg.eigvalsh(A.astype(float)); det=abs(bareiss_det(A))
    if det: cand[f"1/|det {name}|"]=1/det
    cand[f"eigmin/eigmax {name}"]=float(ev[0]/ev[-1]) if ev[0]>0 else float(abs(ev[0])/ev[-1])
cand["1/h_E9"]=1/h; cand["sqrt(1/h_E9)"]=math.sqrt(1/h)
cand["sqrt_c0_E9"]=math.sqrt(c0); cand["c0_E9"]=c0
cand["mark_ratio_min_max"]=float(marks.min()/marks.max())
scan={k:{"value":v,"rel_err_vs_sqrt_alpha":abs(v-L_target)/L_target,
         "rel_err_vs_alpha":abs(v-alpha)/alpha} for k,v in cand.items()}
out["canonical_scan"]={"sqrt_alpha":L_target,"alpha":alpha,"candidates":scan,
  "any_within_1pct_sqrt_alpha":any(s["rel_err_vs_sqrt_alpha"]<0.01 for s in scan.values()),
  "any_within_1pct_alpha":any(s["rel_err_vs_alpha"]<0.01 for s in scan.values())}
print(json.dumps(out["canonical_scan"],indent=1))
out["grade"]="PARTIAL"
out["ledger"]="84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED) unchanged"
json.dump(out,open("crew5966_summary.json","w"),indent=1)
print("GRADE PARTIAL (no-go anatomy); ledger unchanged")
