#!/usr/bin/env python3
"""Crew 5962 charge from driven alternatives. See crew5962_prereg.md."""
import json, math
from fractions import Fraction as F
from itertools import combinations, product

W=[(0,0,0,1,1,0,0,0),(0,0,0,1,-1,0,0,0),(0,0,0,0,0,1,1,0),(0,0,0,0,0,1,-1,0)]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
# E8 roots: integer +-1+-1 (112) + half-integer even # minus (128)
roots=[]
for i,j in combinations(range(8),2):
    for si,sj in product([1,-1],repeat=2):
        r=[F(0)]*8; r[i]=F(si); r[j]=F(sj); roots.append(tuple(r))
for signs in product([1,-1],repeat=8):
    if sum(1 for s in signs if s<0)%2==0:
        roots.append(tuple(F(s,2) for s in signs))
assert len(roots)==240 and all(dot(r,r)==2 for r in roots)
# root covariance
cov=[[sum(r[i]*r[j] for r in roots) for j in range(8)] for i in range(8)]
assert all(cov[i][j]==(60 if i==j else 0) for i in range(8) for j in range(8))

grams=[[dot(a,b) for b in W] for a in W]
t=[[dot(r,w) for r in roots] for w in W]  # t[i][root]
mean=lambda xs:sum(xs)/len(xs)
def stats(weights):
    # weights: Fractions over w_i
    wbar=[sum(weights[i]*W[i][k] for i in range(4)) for k in range(8)]
    tbar=[sum(weights[i]*t[i][n] for i in range(4)) for n in range(240)]
    var=[sum(weights[i]*(t[i][n]-tbar[n])**2 for i in range(4)) for n in range(240)]
    r=dot(wbar,wbar)/2
    sin2=F(3,1)/(5+3*r)
    return dict(weights=[str(x) for x in weights],wbar=[str(x) for x in wbar],
        norm2_wbar=str(dot(wbar,wbar)),r=str(r),r_f=float(r),
        mean_tbar2=str(mean([x*x for x in tbar])),mean_var_t=str(mean(var)),
        rms_dY=math.sqrt(float(mean(var))),rms_dQ=math.sqrt(float(mean(var)))/2,
        frac_tbar_not_in_SM=sum(1 for x in tbar if x not in (F(-1),F(0),F(1)))/240,
        frac_var_pos=sum(1 for x in var if x>0)/240,
        sin2_GUT=str(sin2),sin2_f=float(sin2),
        TrYbar2_per16=str(8*r+F(16,3)),
        sideband_frac=float((F(40,3)-(8*r+F(16,3)))/F(40,3)),
        alpha_inv_from_Wyler=137.03608245*float(F(3,8)/sin2))

cases={
 "single_w1":stats([F(1),0,0,0]),
 "pair_p05":stats([F(1,2),F(1,2),0,0]),
 "pair_w1w3_p05":stats([F(1,2),0,F(1,2),0]),
 "all4_equal":stats([F(1,4)]*4),
 "triple_equal":stats([F(1,3),F(1,3),F(1,3),0]),
}
duty={}
for p in [0,0.01,0.05,0.1,0.25,0.5]:
    pf=F(p).limit_denominator(1000)
    s=stats([pf,1-pf,0,0]); duty[str(p)]={k:s[k] for k in
        ("r_f","sin2_f","alpha_inv_from_Wyler","rms_dY","sideband_frac","frac_tbar_not_in_SM")}
# duty tolerance alpha within 1%: sin2<=1.01*3/8 (alpha^-1>=0.99*baseline equiv check both)
# alpha_inv ratio = (3/8)/sin2 in [0.99,1.01]; sin2>=3/8 always here so binding sin2<=(3/8)/0.99
r_needed=float((F(3,1)/(F(3,8)/F(99,100))-5)/3)
# r=1-2p(1-p) -> minority p=(1-sqrt(2r-1))/2
p_tol=(1-math.sqrt(2*r_needed-1))/2
r_for_target=float((F(3,1)/F(23122,100000)-5)/3)
# A-trace sensitivity: Tr(t1t2)=c in [-8,8], pair TrYbar2=(8+8+2c)/4+16/3
sens={}
for c in [-8,-4,0,4,8]:
    tr=F(16+2*c,4)+F(16,3); sin2=1/(1+(tr/4)/2)
    sens[str(c)]=dict(TrYbar2=str(tr),sin2=float(sin2))
hbarc_MeV_fm=197.3269804; a_fm=1.372937
out=dict(crew=5962,date="2026-12-23",n_roots=len(roots),gram_W=grams,
  mean_t2=[str(mean([x*x for x in ti])) for ti in t],
  mean_t1t2=str(mean([t[0][n]*t[1][n] for n in range(240)])),
  mean_diff2_pair=str(mean([(t[0][n]-t[1][n])**2 for n in range(240)])),
  cases=cases,duty_scan=duty,
  sin2_target=0.23122,r_needed_for_target=r_for_target,
  reachable_sin2_convex=[float(F(3,8)),float(F(12,23))],
  alpha_target_inv=137.036,wyler_inv=137.03608245,
  duty_minority_tol_alpha_1pct=p_tol,r_tol=r_needed,
  A_trace_sensitivity=sens,
  sideband_hbarOmega_MeV=math.pi*hbarc_MeV_fm/a_fm,
  first_harmonic_dY_amp_factor=2/math.pi,
  kapitza_linear_correction=0.0,
  grade="PARTIAL (exact no-go + bounds); NOT SOLVED for sin2/alpha derivation",
  ledger="84 unchanged (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED)")
print(json.dumps(out,indent=1))
json.dump(out,open(__file__.replace("_check.py","_summary.json"),"w"),indent=1)
