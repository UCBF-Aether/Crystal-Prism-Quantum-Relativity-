#!/usr/bin/env python3
"""Crew 5956 alternative linear states: canon implication + mass/alpha.
Geometry head as 5951 (D5 part only). Prereg crew5956_prereg.md."""
import itertools, json, math
from collections import Counter, deque
import numpy as np

phi=(1+math.sqrt(5))/2; roots=[]
for i,j in itertools.combinations(range(8),2):
 for si in (1,-1):
  for sj in (1,-1):
   v=np.zeros(8); v[i]=si; v[j]=sj; roots.append(v)
for signs in itertools.product([0.5,-0.5],repeat=8):
 if sum(1 for s in signs if s<0)%2==0: roots.append(np.array(signs))
R=np.array(roots); assert len(R)==240
index={tuple(np.round(v,6)):i for i,v in enumerate(R)}
d=math.sqrt(2+phi)
P=np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],
            [0,0,1,0,0,0,phi,0]])/d
proj=R@P.T; radius=np.round(np.linalg.norm(proj,axis=1),4)
shells=sorted(set(radius.tolist()))
r0=np.array([1.,1,0,0,0,0,0,0]); r1=np.array([-1.,0,1,0,0,0,0,0])
e6idx=list(np.where((np.abs(R@r0)<1e-9)&(np.abs(R@r1)<1e-9))[0])
assert len(e6idx)==72
def closure(simple):
 S={tuple(np.round(v,6)) for v in simple}; changed=True
 while changed:
  changed=False
  for v in list(S):
   vv=np.array(v)
   for s in simple:
    k=tuple(np.round(vv-(vv@s)*s,6))
    if k not in S: S.add(k); changed=True
 return frozenset(index[k] for k in S)
rng0=np.random.default_rng(1); seed=None
while seed is None:
 idx=rng0.choice(e6idx,5,replace=False); Gg=R[idx]@R[idx].T
 off=(np.abs(Gg+1)<1e-9)
 if off.sum()!=8 or tuple(sorted(off.sum(axis=1)))!=(1,1,1,2,3): continue
 S=closure(R[idx])
 if len(S)==40: seed=S
perms=[np.array([index[tuple(np.round(v-(v@R[i])*R[i],6))] for v in R])
       for i in e6idx]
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
u=[i for i,S in enumerate(D5s) if sigs[sig(S)]==1]; assert len(u)==1; u=u[0]

# T2 Gram of normalised root-incidence candidate states |S>/sqrt(40)
A=np.zeros((27,240))
for i,S in enumerate(D5s): A[i,sorted(S)]=1/math.sqrt(40)
G=A@A.T; off=G[~np.eye(27,dtype=bool)]
eig=np.linalg.eigvalsh(G)
inter=np.array([[len(D5s[i]&D5s[j]) for j in range(27)] for i in range(27)])
off_inter=inter[~np.eye(27,dtype=bool)]
# T1 norm accounting
equal_c=np.ones(27)/math.sqrt(27)
super_norm2=float(equal_c@G@equal_c)   # =1 iff orthogonal
# T4 invariance numeric: F/Q^2 under g->lambda g (unique D5)
rng=np.random.default_rng(5956); N=2000
g=rng.normal(size=(N,8)); g/=np.linalg.norm(g,axis=1,keepdims=True)
def fq2(gv):
 pr2=(gv@R.T)**2; idx=sorted(D5s[u])
 Q=pr2[:,idx].sum(1); F=(pr2**2)[:,idx].sum(1); return F/Q**2
base=fq2(g); scaled={str(l):float(np.max(np.abs(fq2(l*g)-base)))
                     for l in (0.01,0.5,2.0,100.0)}
# T5 generations / alpha families (free-parameter spans)
ratios={"mu_e":206.7682830,"tau_e":3477.228280}
k_needed={k:math.log(v) for k,v in ratios.items()}
alpha=1/137.035999084
out={
 "crew":5956,"date":"2026-12-23","unique_D5":int(u),
 "T1_norm":{"n_alternatives":27,"per_alternative_total_norm2":27.0,
   "superposition_total_norm2":1.0,"equal_amplitude_weight_each":1/27,
   "equal_superposition_incidence_norm2":super_norm2,
   "orthogonal_would_give":1.0},
 "T2_gram":{"intersection_offdiag_min_mean_max":
   [int(off_inter.min()),float(off_inter.mean()),int(off_inter.max())],
   "gram_offdiag_min_mean_max":[float(off.min()),float(off.mean()),float(off.max())],
   "gram_eig_min_max":[float(eig.min()),float(eig.max())],
   "gram_rank":int(np.linalg.matrix_rank(G)),
   "orthogonality_defect_mean_abs_offdiag":float(np.abs(off).mean())},
 "T3_canon":{"statistical_vacuum":"Crew123/125 v3.0/v3.1: states counted by E8, partition function/equation of state, phases; one global counting norm, no per-alternative norm on disk",
   "supersolid":"STATUS: supersolid routes both dead 2026-12-04; primer FCC supersolid conceptual, one coherent order parameter; no candidate-sector norm",
   "global_norm_consequence_given_5951":{"Qb0_enrich_rowP":7.32,
     "Qb_complement_enrich_rowP":0.139},
   "extra_axiom_needed":"superselection / decoherence-to-mixture / measurement-conditionalisation (none in canon grep: superselection 0/0, POVM 0/0)"},
 "T4_invariance":{"max_abs_FoverQ2_change_under_lambda":scaled,
   "d_enrich_d_alpha":0.0,"d_enrich_d_mass_scale":0.0,
   "d_enrich_d_absB":0.0,"note":"sign(B) only; magnitude, rho, lambda, alpha, mass scale all free with postulate fixed"},
 "T5_generations":{"classes_no_bit":1,"classes_with_A2_projection_bit":[1,26],
   "n_classes_with_bit":2,"observed_ratios":ratios,
   "log_ratio_k_needed_if_ratio_exp_k":k_needed,
   "ratio_span_as_free_k_varies":"(1,inf) each; distinct k per ratio = extra inputs",
   "alpha_observed":alpha,"alpha_determined":False},
 "bars":{"H1_canon_implies_postulate":False,
   "extra_axiom_exactly_identified":True,
   "H2_generation_or_alpha_bar_met":False,
   "H2_nogo_quantified":True,"grade":"PARTIAL",
   "solved_not_met":"postulate is new axiom (superselection/decoherence/conditionalisation), candidates non-orthogonal, B<0 input, mass/alpha/scale undetermined by invariance+degeneracy"},
 "ledger":"84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED) unchanged, not edited"}
print(json.dumps(out,indent=1))
with open("crew5956_summary.json","w") as f: json.dump(out,f,indent=1)
