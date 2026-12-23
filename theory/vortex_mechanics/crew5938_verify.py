#!/usr/bin/env python3
"""Crew 5938 independent rerun: fresh seed, direct root sums, separate path.
Geometry construction copied from 5935/5938 (credited); scoring/stats rewritten."""
import itertools, math
from collections import Counter, deque
import numpy as np
phi=(1+math.sqrt(5))/2; roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (1,-1):
        for sj in (1,-1):
            v=np.zeros(8); v[i]=si; v[j]=sj; roots.append(v)
for s in itertools.product([.5,-.5],repeat=8):
    if sum(x<0 for x in s)%2==0: roots.append(np.array(s))
R=np.array(roots); index={tuple(np.round(v,6)):i for i,v in enumerate(R)}
d=math.sqrt(2+phi)
P=np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],[0,0,1,0,0,0,phi,0]])/d
radius=np.round(np.linalg.norm(R@P.T,axis=1),4); shells=sorted(set(radius.tolist()))
r0=np.array([1.,1,0,0,0,0,0,0]); r1=np.array([-1.,0,1,0,0,0,0,0])
e6=[i for i in range(240) if abs(R[i]@r0)<1e-9 and abs(R[i]@r1)<1e-9]
def closure(simple):
    S={tuple(np.round(v,6)) for v in simple}; ch=True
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
    idx=rng0.choice(e6,5,replace=False); Gg=R[idx]@R[idx].T
    off=np.abs(Gg+1)<1e-9
    if off.sum()!=8 or tuple(sorted(off.sum(1)))!=(1,1,1,2,3): continue
    S=closure(R[idx])
    if len(S)==40: seed=S
perms=[np.array([index[tuple(np.round(v-(v@R[i])*R[i],6))] for v in R]) for i in e6]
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
cnt=Counter(sig(S) for S in D5s)
u=[i for i,S in enumerate(D5s) if cnt[sig(S)]==1][0]
subs=set()
for i in range(240):
    for j in range(240):
        if abs(R[i]@R[j]+1)>1e-9: continue
        subs.add(frozenset(index[tuple(np.round(v,6))] for v in
                 [R[i],-R[i],R[j],-R[j],R[i]+R[j],-(R[i]+R[j])]))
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
gp=[np.array([index[tuple(np.round(v,6))] for v in R@M.T]) for M in mats]
si={s:i for i,s in enumerate(subs)}
rep=sorted(si[s] for s in {frozenset(int(p[i]) for i in ours) for p in gp})
assert len(rep)==4
comp=[ [i for i in range(240) if all(abs(R[i]@R[k])<1e-9 for k in S)] for S in subs]
assert all(len(c)==72 for c in comp)

def direct(G, sets, power):
    # per-set direct root sums, chunked over samples (separate path from check)
    pr=G@R.T; out=np.empty((len(G),len(sets)))
    for a,S in enumerate(sets):
        x=pr[:,list(S)]
        out[:,a]=np.sum(np.abs(x)**power,axis=1) if power==1 else np.sum(x**power,axis=1)
    return out
def strict_prob(sc, target):
    top=sc.max(1); tie=sc>(top-1e-9)[:,None]
    return float(np.mean((tie.sum(1)==1)&(tie[:,target].sum(1)==1))), tie
rng=np.random.default_rng(777)
# identities on random g, random A2s: E2=6m^2, E4=9 m^4
G=rng.normal(size=(200,8)); G/=np.linalg.norm(G,axis=1,keepdims=True)
err2=err4=0.0
for S in subs[::37]:
    _,_,Vt=np.linalg.svd(R[list(S)]); m2=np.sum((G@Vt[:2].T)**2,axis=1)
    pr=G@R[list(S)].T
    err2=max(err2,np.abs(np.sum(pr**2,1)-6*m2).max())
    err4=max(err4,np.abs(np.sum(pr**4,1)-9*m2**2).max())
print(f"identity err E2={err2:.2e} E4={err4:.2e} (E4 ordering = E2 ordering for A2)")
def sample(cols,n):
    G=rng.normal(size=(n,len(cols)))@np.eye(8)[cols]
    return G/np.linalg.norm(G,axis=1,keepdims=True)
# C+U joint E6, N=6000 direct
G=sample([0,1,2,3,7],6000)
d5=direct(G,D5s,6); a2=direct(G,subs,6)
pd_,td=strict_prob(d5,[u]); pa,ta=strict_prob(a2,rep)
joint=float(np.mean((td.sum(1)==1)&td[:,u]&(ta.sum(1)==1)&(ta[:,rep].sum(1)==1)))
print(f"C+U E6 fresh: D5 {pd_:.5f} A2 {pa:.5f} joint {joint:.5f} "
      f"(5938: D5 0.26045 A2 0.08915 joint 0.00560)")
G=sample([0,1,2],3000); pa,_=strict_prob(direct(G,subs,6),rep)
print(f"C E6 fresh: A2 {pa:.5f} (5938: 1.00000)")
G=sample([3,7],3000); pd_,_=strict_prob(direct(G,D5s,4),[u])
print(f"U E4 fresh: D5 {pd_:.5f} (5938: 1.00000)")
G=rng.normal(size=(4000,3))@P; G/=np.linalg.norm(G,axis=1,keepdims=True)
pa,_=strict_prob(direct(G,[set(c) for c in comp],4),rep)
print(f"rowP compE4 fresh: A2 {pa:.5f} (5938: 0.00670, enrich 1.88x <2x bar)")
print("verify done")
