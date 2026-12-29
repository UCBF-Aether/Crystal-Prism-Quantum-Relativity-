#!/usr/bin/env python3
"""Mission 022 independent verifier (exact integer/Fraction arithmetic).
Reconstructs critical identities from scratch: D4 root system, Weyl group,
frame invariant over W-orbit of fixed simple basis, Hist reconstruction from
one frame encoding via inverse Cartan, outer-fused A3 pair in D4 (Hist equal,
Frame differs), random subsystem tuples Frame equality iff W-equivalence,
CE1/CE2/CE3 partition layer failures (brute force atoms/roots)."""
import collections, itertools, random
from fractions import Fraction
PASS=[]
def check(name,cond):
    PASS.append((name,bool(cond))); print(('PASS' if cond else 'FAIL'),name)
# ---------- D4 roots, W (even signed perms), Aut (all signed perms)
roots=sorted({tuple(si if t==i else sj if t==j else 0 for t in range(4))
  for i in range(4) for j in range(4) if i!=j for si in (1,-1) for sj in (1,-1)})
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
check('D4 roots=24, norm2',len(roots)==24 and all(dot(r,r)==2 for r in roots))
def transforms(even):
    return [(p,s) for p in itertools.permutations(range(4))
            for s in itertools.product([1,-1],repeat=4)
            if not even or s.count(-1)%2==0]
W,AUT=transforms(True),transforms(False)
apply=lambda t,v:tuple(t[1][i]*v[t[0][i]] for i in range(4))
check('|W(D4)|=192 |Aut|=384',len(W)==192 and len(AUT)==384)
alpha0=[(1,-1,0,0),(0,1,-1,0),(0,0,1,-1),(0,0,1,1)]  # simple basis D4
G=[[dot(a,b) for b in alpha0] for a in alpha0]
check('alpha0 Gram = D4 Cartan',G==[[2,-1,0,0],[-1,2,-1,-1],[0,-1,2,0],[0,-1,0,2]])
# inverse Cartan exact
def inv(M):
    n=len(M); A=[[Fraction(M[i][j]) for j in range(n)]+[Fraction(i==j) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv=next(r for r in range(c,n) if A[r][c]); A[c],A[piv]=A[piv],A[c]
        A[c]=[x/A[c][c] for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]: A[r]=[x-A[r][c]*y for x,y in zip(A[r],A[c])]
    return [row[n:] for row in A]
Ginv=inv(G)
check('G*Ginv=I exact',all(sum(G[i][t]*Ginv[t][j] for t in range(4))==(i==j) for i in range(4) for j in range(4)))
# frame encoding of colored roots (colors dict root->pattern int)
def encoding(colors,basis):
    return tuple(sorted((colors[rho],tuple(dot(rho,a) for a in basis)) for rho in roots))
def frame(colors):
    return tuple(sorted(encoding(colors,[apply(w,a) for a in alpha0]) for w in W))
def hist(colors,k):
    h=collections.defaultdict(list)
    for rho in roots:
        vec=[0]*(1<<k)
        for sig in roots:
            if dot(rho,sig)==1: vec[colors[sig]]+=1
        h[colors[rho]].append(tuple(vec))
    return tuple(tuple(sorted(h[c])) for c in range(1<<k))
def hist_from_encoding(enc,k):
    # reconstruct Gram graph: (rho,sig)=u^T Ginv v exact
    items=list(enc); h=collections.defaultdict(list)
    for c,u in items:
        vec=[0]*(1<<k)
        for c2,v in items:
            g=sum(u[i]*Ginv[i][j]*v[j] for i in range(4) for j in range(4))
            assert g.denominator==1
            if g==1: vec[c2]+=1
        h[c].append(tuple(vec))
    return tuple(tuple(sorted(h[c])) for c in range(1<<k))
# subsystems: A3_a = ei-ej roots; A3_b = triality image under odd sign flip e4->-e4 composed? 
# outer tau: flip sign of e4 (odd) maps A3_a to roots ei-ej (i,j<4), ei+e4, -ei-e4? compute set
tau=(tuple(range(4)),(1,1,1,-1))
A3a={r for r in roots if r[3]==0 or (sorted(map(abs,r))==[0,0,1,1] and False)}
A3a={tuple((1 if t==i else -1 if t==j else 0) for t in range(4)) for i in range(4) for j in range(4) if i!=j}
# ei-ej has entries +1,-1: 12 roots
check('A3a 12 roots',len(A3a)==12)
A3b={apply(tau,r) for r in A3a}
col=lambda S:{r:(1 if r in S else 0) for r in roots}
check('outer pair Hist equal (Aut-invariant layer fails W-separation)',hist(col(A3a),1)==hist(col(A3b),1))
check('outer pair not W-conjugate',all({apply(w,r) for r in A3a}!=A3b for w in W))
check('outer pair Frame differs (J_Phi separates)',frame(col(A3a))!=frame(col(A3b)))
check('Hist reconstructed from one frame encoding exact',
      hist_from_encoding(encoding(col(A3a),alpha0),1)==hist(col(A3a),1))
# random closed subsystems: closure of random root subset under reflections? use subsystem generated:
def closure(seed):
    S=set(seed)
    changed=True
    while changed:
        changed=False
        for a in list(S):
            for b in list(S):
                # reflection s_a(b)=b-(a,b)a ; sum/diff if root
                for cand in [tuple(b[i]-dot(a,b)*a[i] for i in range(4)),
                             tuple(a[i]+b[i] for i in range(4)),
                             tuple(a[i]-b[i] for i in range(4))]:
                    if cand in roots and cand not in S: S.add(cand); changed=True
        for a in list(S):
            if tuple(-x for x in a) not in S: S.add(tuple(-x for x in a)); changed=True
    return S
rng=random.Random(6092)
def rand_tuple(k):
    return [closure(rng.sample(roots,rng.choice([1,2,3]))) for _ in range(k)]
def colors_of(tup):
    return {r:sum((r in tup[j])<<j for j in range(len(tup))) for r in roots}
def w_equiv(t1,t2):
    return any(all({apply(w,r) for r in t1[j]}==t2[j] for j in range(len(t1))) for w in W)
ok=True; trials=0; eq=0
for trial in range(14):
    k=rng.choice([1,2,3]); t1=rand_tuple(k)
    if trial%2==0:
        w=rng.choice(W); t2=[{apply(w,r) for r in S} for S in t1]
    else:
        t2=rand_tuple(k)
    fe=frame(colors_of(t1))==frame(colors_of(t2)); we=w_equiv(t1,t2)
    trials+=1; eq+=we
    if fe!=we: ok=False; print('mismatch',trial,fe,we)
check(f'random D4 subsystem tuples Frame iff W-equiv ({trials} trials,{eq} equiv)',ok)
# W-invariance + Aut non-invariance sanity
t=rand_tuple(2); w=rng.choice(W)
check('Frame W-invariant',frame(colors_of(t))==frame(colors_of([{apply(w,r) for r in S} for S in t])))
# ---------- CE1/CE2/CE3 brute partition layers
def layers(x,k):
    atoms=[]
    for a in range(1<<k): atoms+=[a]*x[a]
    N=len(atoms); colr=lambda u,v:(~(atoms[u]^atoms[v]))&((1<<k)-1)
    histd=collections.defaultdict(list); B=collections.Counter();E=collections.Counter();sizes=collections.Counter()
    for u in range(N):
        for v in range(N):
            if u==v: continue
            c=colr(u,v); h=[0]*(1<<k)
            for q in range(N):
                if q in (u,v): continue
                h[colr(u,q)]+=1; h[colr(q,v)]+=1
            histd[c].append(tuple(h)); sizes[c]+=1; E[c]+=sum(t*t for t in h)
            for cc in range(1<<k): B[(c,cc)]+=h[cc]
    return sizes,E,B,tuple(tuple(sorted(histd[c])) for c in range(1<<k))
CE1x=[2,1,0,0,0,0,0,0,1,2,1,2,0,2,1,0];CE1y=[2,0,0,1,0,0,0,0,1,2,1,2,1,2,0,0]
CE2x=[4,2,2,2,2,2,2,0];CE2y=[3,3,3,1,3,1,1,1]
for name,x,y,k in [('CE1',CE1x,CE1y,4),('CE2',CE2x,CE2y,3)]:
    sx,Ex,Bx,hx=layers(x,k); sy,Ey,By,hy=layers(y,k)
    check(name+' E equal, Hist differ (E fails, Hist sees)',Ex==Ey and hx!=hy)
    if name=='CE2': check('CE2 B,E,sizes equal (hybrid H fails)',Bx==By and sx==sy)
bw=lambda vals:[vals[bin(a).count('1')] for a in range(16)]
x3,y3=bw([6,3,4,1,2]),bw([4,5,2,3,0])
sx,Ex,Bx,hx=layers(x3,4); sy,Ey,By,hy=layers(y3,4)
xhat=lambda x:[sum(((-1)**bin(c&a).count('1'))*x[a] for a in range(16)) for c in range(16)]
hxh,hyh=xhat(x3),xhat(y3)
tri=lambda h:tuple(h[c]*h[p]*h[q]*h[c^p^q] for c in range(16) for p in range(16) for q in range(16))
check('CE3 sizes/B/E/trispectrum equal, Hist differ (Triple fails)',sx==sy and Bx==By and Ex==Ey and tri(hxh)==tri(hyh) and hx!=hy)
print(f"{sum(v for _,v in PASS)}/{len(PASS)} PASS")
assert all(v for _,v in PASS)
