import json, math
from scipy.special import jv
MU,TAU,AINV=206.768,3477.44,137.036
ALPHA=1/AINV
out={"crew":5959,"date":"2026-12-23","targets":{"mu_e":MU,"tau_e":TAU,"alpha_inv":AINV}}
# R1 counts
out["R1"]={
 "untruncated":"infinite (n in Z); eps+n*Omega are replicas of ONE Floquet state, quasienergy mod Omega",
 "truncated_signed":{str(N):2*N+1 for N in range(4)},
 "paired_pm_classes_truncated":{str(N):N+1 for N in range(4)},
 "with_A2_bit_signed_Nmax1":2*3,"with_A2_bit_paired_Nmax1":2*2,
 "spatial_harmonics_driven_f":[1,2],
 "note":"3 signed sidebands iff Nmax=1 inserted; 3 paired classes iff Nmax=2; bit multiplies to 6 signed / 4 paired at Nmax=1"}
# R2 weights
r2={}
for a in [0.1,0.3,0.5,1.0]:
    w={n:float(jv(n,a)**2) for n in range(0,8)}
    tot=w[0]+2*sum(w[n] for n in range(1,8))
    tail=1-(w[0]+2*w[1])
    r2[str(a)]={"w0":w[0],"w1_each":w[1],"w2_each":w[2],"sum_|n|<=7":tot,"tail_outside_|n|<=1":tail}
out["R2_bessel_weights"]=r2
out["R2_note"]="a>0: J_n(a)!=0 generically all n, tail>0; a=0: only n=0 (1 sideband). Exactly 3 nonzero never."
# R4 mass formulas
add_pred_tau=2*MU-1
# fit Delta/m0 to tau: (1+2d)=TAU -> mu=1+d
d_tau=(TAU-1)/2; mu_from_tau=1+d_tau
geo_pred_tau=MU**2
out["R4"]={
 "additive_tau_pred_from_mu":add_pred_tau,"additive_tau_rel_err":add_pred_tau/TAU-1,
 "additive_mu_pred_from_tau":mu_from_tau,"additive_mu_rel_err":mu_from_tau/MU-1,
 "geometric_tau_pred_from_mu":geo_pred_tau,"geometric_tau_rel_err":geo_pred_tau/TAU-1,
 "observed_step_ratio_tau_mu_over_mu_e":(TAU/MU)/MU}
# Bessel scan (grants fitted a)
def scan(power):
    best=None; hits=0
    N=200000
    for i in range(1,N+1):
        a=10*i/N
        j0,j1,j2=jv(0,a),jv(1,a),jv(2,a)
        if abs(j2)<1e-12: continue
        mu=(j1/j2)**power; tau=(j0/j2)**power
        if mu<=0 or tau<=0: continue
        err=max(abs(math.log(mu/MU)),abs(math.log(tau/TAU)))
        if abs(mu/MU-1)<=0.01 and abs(tau/TAU-1)<=0.01: hits+=1
        if best is None or err<best[0]: best=(err,a,mu,tau)
    return {"best_max_log_err":best[0],"a_best":best[1],"mu_e_best":best[2],"tau_e_best":best[3],
            "mu_rel_err":best[2]/MU-1,"tau_rel_err":best[3]/TAU-1,"grid_hits_both_1pct":hits}
out["R4"]["bessel_linear_scan_a_0_10"]=scan(1)
out["R4"]["bessel_squared_scan_a_0_10"]=scan(2)
# small-a asymptotics check
a=1e-3
out["R4"]["bessel_small_a_tau_over_mu2"]=(jv(0,a)/jv(2,a))/(jv(1,a)/jv(2,a))**2
# R5 alpha candidates
cands={}
for s in [0.1,0.3,0.5,1.0]:
    cands[f"A_eff_s{s}"]=s*s/4; cands[f"E2_eff_s{s}"]=0.25+s*s/8
    cands[f"basin_s{s}"]=s; cands[f"depth_s{s}"]=s**4/8
    for n in range(3): cands[f"w{n}_a{s}"]=float(jv(n,s)**2)
cands["kappa_star"]=0.45402316686684574
rel={k:abs(v/ALPHA-1) for k,v in cands.items()}
best=min(rel,key=rel.get)
out["R5_alpha"]={"alpha":ALPHA,"n_candidates":len(cands),"best":best,"best_value":cands[best],
 "best_rel_err":rel[best],"any_within_1pct":any(v<=0.01 for v in rel.values()),
 "invariance":"no alpha/charge in 5951 functional or 5954 drive equations; d(output)/d(alpha)=0 identically"}
out["bars"]={"exactly3_derived":False,"mu_tau_1pct":False,"alpha_1pct":False,"grade":"PARTIAL",
 "ledger":"84 unchanged, not edited"}
print(json.dumps(out,indent=1))
with open("crew5959_summary.json","w") as f: json.dump(out,f,indent=1)
