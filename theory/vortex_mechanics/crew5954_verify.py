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


# Independent verify: seed 777, N=10000, direct sums, Omega=7 Floquet,
# corrected H2a sign (sign-flipped target R=E2eff/E1eff=-1/4, A=0 iff
# J0(a)=J0(2a); prereg H2a wrote R=+1/4, inconsistent with sign flip).
from scipy.special import j0
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
rng=np.random.default_rng(777); N=10000
Hh=rng.normal(size=(N,3)); Hh/=np.linalg.norm(Hh,axis=1,keepdims=True)
G=Hh@P; CU=[0,1,2,3,7]
V=rng.normal(size=(N,5)); V/=np.linalg.norm(V,axis=1,keepdims=True)
Gc=np.zeros((N,8)); Gc[:,CU]=V
def score(G,s):
    X=G@R.T; Y=np.cos(X)-0.25*np.cos(2*X)+(s*s/4)*np.sin(X)**2
    sd=Y[:,D5_idx].sum(2); sa=Y[:,A2_idx].sum(2)
    def sm(S,tg):
        t=S[:,tg].min(1); m=np.ones(S.shape[1],bool); m[tg]=False
        return t<S[:,m].min(1)-1e-9
    d=sm(sd,[u_idx]); a=sm(sa,rep_idx)
    return round(float(d.mean()*27),4), round(float(a.mean()*280),3), int((d&a).sum()), round(float((d&a).mean()/((1/27)*(4/1120))),2)
for s in [0.0,0.3,0.5,1.0]:
    print("verify rowP s",s,score(G,s),"CplusU",score(Gc,s))
def floq(kappa,Omega=7.0):
    delta=kappa*Omega**2; T=2*np.pi/Omega; cols=[]
    for y0 in ([1.,0.],[0.,1.]):
        sol=solve_ivp(lambda t,y:[y[1],-delta*np.cos(Omega*t)*y[0]],[0,T],y0,rtol=1e-11,atol=1e-13)
        cols.append(sol.y[:,-1])
    M=np.array(cols).T; return float(np.max(np.abs(np.linalg.eigvals(M)))), float(np.trace(M))
for k in [0.015,0.1,0.454,0.5,2.0]: print("verify floquet kappa",k,floq(k))
# ODE bounded/escape, Omega=20 delta=6
for q0 in [0.1,0.6]:
    sol=solve_ivp(lambda t,y:[y[1],np.sin(y[0])-0.5*np.sin(2*y[0])+6*np.cos(20*t)*np.sin(y[0])],
        [0,2*np.pi/20*200],[q0,0.],rtol=1e-10,atol=1e-12,max_step=2*np.pi/20/50,
        t_eval=np.linspace(0,2*np.pi/20*200,4000))
    print("verify ode q0",q0,"max|q|",float(np.max(np.abs(sol.y[0]))))
# corrected Bessel: A=0 nontrivial root J0(a)=J0(2a), both negative
a2=brentq(lambda a:j0(a)-j0(2*a),2.5,2.75)
print("corrected a** J0(a)=J0(2a):",a2,"J0=",float(j0(a2)),
      "E1eff",float(j0(a2)),"E2eff",float(-j0(2*a2)/4),
      "R",float(-j0(2*a2)/(4*j0(a2))),"a**/pi",a2/np.pi)
for lab,a in [("2pi/12",2*np.pi/12),("sum2pi/h",sum(2*np.pi/h for h in[12,18,30])),("pi/2",np.pi/2)]:
    print("cand",lab,"a",a,"R",float(-j0(2*a)/(4*j0(a))),"E1eff",float(j0(a)))
print("coxeter 12/(18+30)=",12/48,"menu count check in main script =3 (incl permutations)")
