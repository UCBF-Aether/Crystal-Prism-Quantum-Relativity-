#!/usr/bin/env python3
"""Crew 5952 B<0 + E2 cancellation together: Josephson stability-boundary
operating point. Geometry head (next ~90 lines) reused verbatim from
crew5941_check.py (5918/5920/5935 geometry); body below prereg
crew5952_prereg.md. E_S=sum_r f(g.r), minimise, |g|=t.
f=-E1 cos x -E2 cos2x: A=(E1+4E2)/2, B=-(E1+16E2)/24, C=(E1+64E2)/720.
"""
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


# ---- Crew 5954 body (prereg crew5954_prereg.md) ----
# Geometry head above reused from 5952 (5918/5920/5935).
from scipy.special import j0
from scipy.integrate import solve_ivp
res = {"crew": 5954, "date": "2026-12-23", "unique_D5": int(u_idx),
       "rep_A2": [int(i) for i in rep_idx]}

# H1a Kapitza coefficients (exact algebra check by series fit)
kap = {}
for s in [0.0, 0.1, 0.3, 0.5, 1.0]:  # s = delta/Omega
    alpha = s*s/4.0
    E2eff = 0.25 + s*s/8.0
    Aeff = (-1 + 4*E2eff)/2; Beff = -(-1 + 16*E2eff)/24
    # U_eff = f* + alpha*sin^2 x ; series coeff check numeric
    x = 1e-3
    U = lambda z: np.cos(z)-0.25*np.cos(2*z)+alpha*np.sin(z)**2
    A_num = (U(x)-2*U(0)+U(-x))/(2*x*x)
    kap[str(s)] = {"A_eff": Aeff, "B_eff": Beff, "E2_eff": E2eff,
                   "A_numeric": float(A_num), "basin_radius": s,
                   "well_depth": s**4/8.0, "ratio_E2eff": E2eff}
res["kapitza"] = kap; print("KAPITZA", json.dumps(kap, indent=1))

# H1b Floquet multipliers, linearised q''=-delta cos(Omega t) q
# monodromy over one period, RK45 tight; scan delta/Omega^2 = kappa
def floquet(delta, Omega):
    T = 2*np.pi/Omega
    def rhs(t, y): return [y[1], -delta*np.cos(Omega*t)*y[0]]
    cols = []
    for y0 in ([1.,0.],[0.,1.]):
        sol = solve_ivp(rhs, [0,T], y0, rtol=1e-11, atol=1e-13)
        cols.append(sol.y[:,-1])
    M = np.array(cols).T
    ev = np.linalg.eigvals(M)
    return float(np.max(np.abs(ev))), float(np.linalg.det(M)), float(np.trace(M))
fl = {}
for kappa in [0.01, 0.05, 0.1, 0.3, 0.5, 1.0, 2.0, 5.0]:
    # Omega=10 fixed, delta=kappa*Omega^2 ; s=delta/Omega=10*kappa
    mx, det, tr = floquet(kappa*100.0, 10.0)
    fl[str(kappa)] = {"max_abs_mult": mx, "det": det, "trace": tr,
                      "stable": bool(mx <= 1+1e-6)}
res["floquet_kappa_delta_over_Omega2"] = fl
print("FLOQUET", json.dumps(fl, indent=1))
# boundary bisection in kappa where |trace|=2
lo, hi = 0.01, 5.0
for _ in range(40):
    mid = (lo+hi)/2
    _,_,tr = floquet(mid*100.0, 10.0)
    if abs(tr) <= 2: lo = mid
    else: hi = mid
res["floquet_kappa_boundary"] = {"lo_stable": lo, "hi_unstable": hi,
    "trace_lo": floquet(lo*100.,10.)[2]}
print("BOUNDARY", res["floquet_kappa_boundary"])

# H1c direct nonlinear ODE q''=-f*'(q)+delta cos(Omega t) sin q
# f*'(x)=-sin x + (1/2) sin2x ; -f*'= sin x - .5 sin2x
def ode_run(delta, Omega, q0, periods=200):
    T = 2*np.pi/Omega*periods
    def rhs(t,y):
        return [y[1], np.sin(y[0])-0.5*np.sin(2*y[0])
                + delta*np.cos(Omega*t)*np.sin(y[0])]
    sol = solve_ivp(rhs,[0,T],[q0,0.],rtol=1e-10,atol=1e-12,
                    max_step=2*np.pi/Omega/50, dense_output=False,
                    t_eval=np.linspace(0,T,periods*20))
    return float(np.max(np.abs(sol.y[0]))), float(sol.y[0,-1])
ode = {}
# stable regime: Omega=20, s=delta/Omega=0.3 -> delta=6, kappa=0.015
for lab,(delta,Om,q0) in {
    "stable_s0.3_q0_0.1": (6.,20.,0.1),
    "stable_s0.3_q0_0.29_inside_basin0.3": (6.,20.,0.29),
    "stable_s0.3_q0_0.6_outside_basin": (6.,20.,0.6),
    "nodrive_q0_0.1": (0.,20.,0.1),
    "slow_kappa2_q0_0.1": (2.0,1.0,0.1)}.items():
    mx, end = ode_run(delta,Om,q0)
    ode[lab] = {"max_abs_q": mx, "q_end": end, "bounded_lt_1": bool(mx<1)}
res["ode"] = ode; print("ODE", json.dumps(ode, indent=1))

# H1d selection scoring with U_eff, row(P)+C+U, t=1, N=20000 seed 5954
rng = np.random.default_rng(5954); N = 20000
Hh = rng.normal(size=(N,3)); Hh/=np.linalg.norm(Hh,axis=1,keepdims=True)
G_row = Hh@P
CU=[0,1,2,3,7]; V=rng.normal(size=(N,5)); V/=np.linalg.norm(V,axis=1,keepdims=True)
G_cu=np.zeros((N,8)); G_cu[:,CU]=V
def cand(G, func):
    Y=func(G@R.T); return Y[:,D5_idx].sum(2), Y[:,A2_idx].sum(2)
def report_min(sd,sa):
    def sm(S,tg):
        t=S[:,tg].min(1); m=np.ones(S.shape[1],bool); m[tg]=False
        return t < S[:,m].min(1)-1e-9
    d=sm(sd,[u_idx]); a=sm(sa,rep_idx); j=d&a
    return {"D5_enrich":float(d.mean()*27),"D5_count":int(d.sum()),
            "A2_enrich":float(a.mean()*1120/4),"joint_count":int(j.sum()),
            "joint_enrich":float(j.mean()/((1/27)*(4/1120)))}
sel={}
for dname,G in [("rowP",G_row),("CplusU",G_cu)]:
    cell={}
    for s in [0.0,0.1,0.3,0.5,1.0,1.5]:
        alpha=s*s/4
        sd,sa=cand(G, lambda x,a=alpha: np.cos(x)-0.25*np.cos(2*x)+a*np.sin(x)**2)
        cell[f"Ueff_s{s}"]=report_min(sd,sa)
        # static-equivalent control: E1=-1,E2=E2eff (identical up to const)
        E2e=0.25+s*s/8
        sd,sa=cand(G, lambda x,e=E2e: np.cos(x)-e*np.cos(2*x))
        cell[f"static_s{s}"]=report_min(sd,sa)
    sel[dname]=cell; print("SEL",dname,json.dumps(cell,indent=1))
res["selection"]=sel

# H2a Bessel phase-modulated tick candidates
def R_of_a(a): return float(-j0(2*a)/(4*j0(a))) if abs(j0(a))>1e-12 else None
cands={}
for h in [12,18,30]:
    for lab,a in [(f"2pi/{h}",2*np.pi/h),(f"pi/{h}",np.pi/h),(f"4pi/{h}",4*np.pi/h)]:
        cands[lab]={"a":float(a),"R":R_of_a(a),"E1eff":float(j0(a)),
                    "E2eff":float(-j0(2*a)/4),
                    "rel_err_vs_0.25":abs(R_of_a(a)-0.25)/0.25}
for lab,a in [("pi/2",np.pi/2),("sum_2pi/h",sum(2*np.pi/h for h in[12,18,30])),
              ("sum_pi/h",sum(np.pi/h for h in[12,18,30]))]:
    cands[lab]={"a":float(a),"R":R_of_a(a),"E1eff":float(j0(a)),
                "E2eff":float(-j0(2*a)/4),
                "rel_err_vs_0.25":abs(R_of_a(a)-0.25)/0.25}
# fitted root a* of J0(a)+J0(2a)=0 in sign-flip window (diagnostic)
from scipy.optimize import brentq
astar=brentq(lambda a: j0(a)+j0(2*a), 1.3, 2.4)
res["H2a"]={"candidates":cands,"a_star_fitted":float(astar),
  "a_star_over_pi":float(astar/np.pi),"R_at_astar":R_of_a(astar),
  "E1eff_at_astar":float(j0(astar)),
  "best_candidate":min(cands,key=lambda k:cands[k]["rel_err_vs_0.25"])}
print("H2a",json.dumps(res["H2a"],indent=1))

# H2c Coxeter menu audit: simple expressions in 12,18,30 equal 1/4
from fractions import Fraction as Fr
vals={"12":Fr(12),"18":Fr(18),"30":Fr(30)}
exprs=[]
ks=list(vals)
for i in ks:
 for j in ks:
  if vals[i]+vals[j]: 
    if vals[i]/(vals[i]+vals[j])==Fr(1,4): exprs.append(f"{i}/({i}+{j})")
  if vals[i]-vals[j]>0 and (vals[i]-vals[j])/vals[j]==Fr(1,4):
    exprs.append(f"({i}-{j})/{j}")
for i in ks:
  s=sum(vals.values())
  if vals[i]/s==Fr(1,4): exprs.append(f"{i}/(12+18+30)")
  if vals[i]/(s-vals[i])==Fr(1,4): exprs.append(f"{i}/(sum-{i})")
  for j in ks:
    if (vals[j]-vals[i])>0 and (vals[j]-vals[i])/s==Fr(1,4):
        exprs.append(f"({j}-{i})/(12+18+30)")
    if vals[i]/(vals[j]+vals[i]+ (s-vals[i]-vals[j]))==Fr(1,4): pass
# pair-sum denominators: i/(j+k)
for i in ks:
 for j in ks:
  for k in ks:
    if vals[i]/(vals[j]+vals[k])==Fr(1,4): exprs.append(f"{i}/({j}+{k})")
exprs=sorted(set(exprs))
# H2d root-count ratios
roots_n={"D5":40,"E6":72,"E7":126,"E8":240}
rd={}
for k,v in roots_n.items():
    rd[k]={"v/240":v/240,"v/(sum)":v/sum(roots_n.values())}
res["H2cd"]={"coxeter_exprs_eq_quarter":exprs,"n_exprs":len(exprs),
             "root_ratios":rd}
print("H2cd",json.dumps(res["H2cd"],indent=1))

# grade per prereg
stable_ok = fl["0.01"]["stable"] and ode["stable_s0.3_q0_0.1"]["bounded_lt_1"]
sel_ok = sel["rowP"]["Ueff_s0.3"]["D5_enrich"]>=2
best=cands[res["H2a"]["best_candidate"]]
ratio_ok = best["rel_err_vs_0.25"]<=0.006 and best["E1eff"]<0<best["E2eff"]
res["grade_inputs"]={"stable_ok":bool(stable_ok),"sel_ok":bool(sel_ok),
  "ratio_derived":bool(ratio_ok),"best_candidate_rel_err":best["rel_err_vs_0.25"]}
res["grade"]=("SOLVED" if stable_ok and sel_ok and ratio_ok else
              "PARTIAL" if stable_ok and sel_ok else "NOT SOLVED")
print("GRADE",res["grade"],res["grade_inputs"])
with open(os.path.join(os.path.dirname(__file__),"crew5954_summary.json"),"w") as f:
    json.dump(res,f,indent=1)
