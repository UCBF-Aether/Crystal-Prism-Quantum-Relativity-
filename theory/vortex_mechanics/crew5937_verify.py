#!/usr/bin/env python3
"""Crew 5937 independent verification: fresh seed 777, direct root sums,
hull-certificate residual, isotropy of Q_unique. Reuses geometry
construction from crew5937_check.py by exec of its header only is
avoided; geometry rebuilt here compactly (same 5918/5920 method)."""
import itertools, json, math, os
from collections import Counter, deque
import numpy as np
phi=(1+math.sqrt(5))/2; roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (1,-1):
        for sj in (1,-1):
            v=np.zeros(8); v[i]=si; v[j]=sj; roots.append(v)
for s in itertools.product([.5,-.5],repeat=8):
    if sum(1 for x in s if x<0)%2==0: roots.append(np.array(s))
R=np.array(roots); index={tuple(np.round(v,6)):i for i,v in enumerate(R)}
d=math.sqrt(2+phi)
P=np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],[0,0,1,0,0,0,phi,0]])/d
radius=np.round(np.linalg.norm(R@P.T,axis=1),4); shells=sorted(set(radius.tolist()))
r0=np.array([1.,1,0,0,0,0,0,0]); r1=np.array([-1.,0,1,0,0,0,0,0])
e6=list(np.where((np.abs(R@r0)<1e-9)&(np.abs(R@r1)<1e-9))[0])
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
    idx=rng0.choice(e6,5,replace=False); Gg=R[idx]@R[idx].T; off=np.abs(Gg+1)<1e-9
    if off.sum()!=8 or tuple(sorted(off.sum(axis=1)))!=(1,1,1,2,3): continue
    S=closure(R[idx])
    if len(S)==40: seed=S
perms=[np.array([index[tuple(np.round(v-(v@R[i])*R[i],6))] for v in R]) for i in e6]
seen={seed}; dq=deque([seed])
while dq:
    u=dq.popleft()
    for p in perms:
        img=frozenset(int(p[i]) for i in u)
        if img not in seen: seen.add(img); dq.append(img)
D5s=sorted(seen,key=lambda s:sorted(s))
def sig(S):
    m=np.isin(np.arange(240),list(S)); return tuple(int(((radius==s)&m).sum()) for s in shells)
sigs=Counter(sig(S) for S in D5s); u=[i for i,S in enumerate(D5s) if sigs[sig(S)]==1][0]
proj=R@P.T
Q=[proj[list(S)].T@proj[list(S)] for S in D5s]
print("unique",u,"Q_u=\n",np.round(Q[u],9))
print("Q_u eigs",np.linalg.eigvalsh(Q[u]),"isotropy err",float(np.abs(Q[u]-np.trace(Q[u])/3*np.eye(3)).max()))
_,_,Vt=np.linalg.svd(P); ker=Vt[3:]; kp=R@ker.T
Qk=kp[list(D5s[u])].T@kp[list(D5s[u])]
print("ker Q_u eigs",np.linalg.eigvalsh(Qk))
summ=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"crew5937_summary.json")))
w=summ["F3_dual_certificate_row"]["weights"]
Qmix=sum(float(v)*Q[int(k)] for k,v in w.items())
print("hull cert weights",w,"residual",float(np.abs(Qmix-Q[u]).max()))
rng=np.random.default_rng(777); N=20000
H=rng.normal(size=(N,3)); H/=np.linalg.norm(H,axis=1,keepdims=True); G=H@P
wins={"E2":0,"E4":0,"lam0.3":0,"log_a1":0}
s4u_range=[1e9,-1e9]
for n in range(N):
    sc2=[];sc4=[];scl=[]
    for S in D5s:
        x=R[list(S)]@G[n]; sc2.append(float((x**2).sum())); sc4.append(float((x**4).sum()))
        scl.append(float(np.log1p(x**2).sum()))
    sc2=np.array(sc2);sc4=np.array(sc4);scl=np.array(scl)
    s4u_range=[min(s4u_range[0],sc4[u]),max(s4u_range[1],sc4[u])]
    for k,sc in [("E2",sc2),("E4",sc4),("lam0.3",sc2+0.3*sc4),("log_a1",scl)]:
        if sc[u]>np.delete(sc,u).max()+1e-9: wins[k]+=1
print("seed777 wins/N",wins,N,{k:v/N for k,v in wins.items()})
print("score4_unique range over samples",s4u_range,"score2_unique const",float(np.trace(Q[u])/3))
