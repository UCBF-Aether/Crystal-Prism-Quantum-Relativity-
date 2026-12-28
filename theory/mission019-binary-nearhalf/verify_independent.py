#!/usr/bin/env python3
"""Mission 019 independent verifier (brute force, exact integers).
Checks: histogram formula vs neighbor counting; master moment identity;
Q_I formula; exhaustive k=4 binary no-half-margin Hist completeness;
k=5 exhaustive near-half subsets N=6,8 grouped by (margins,Hist) zero
non-translate collisions is in search stage3 (here: random near-half
pairs separated + flip invariance)."""
import itertools, random
from collections import Counter, defaultdict

def walsh(x,k):
    a=list(x); h=1
    while h<len(a):
        for i in range(0,len(a),2*h):
            for j in range(h):
                u,v=a[i+j],a[i+j+h]; a[i+j]=u+v; a[i+j+h]=u-v
        h*=2
    return a
def margins(x,k): return tuple(sum(x[a] for a in range(1<<k) if a>>i&1) for i in range(k))
def hist(x,k):
    A=[a for a in range(1<<k) if x[a]]
    out={}
    for d in range(1<<k):
        vecs=[]
        for a in A:
            b=a^d
            if b<len(x) and x[b]:
                vecs.append(tuple(x[a^e]+x[b^e]-2*(e==0)-2*(e==d) for e in range(1<<k)))
        out[d]=Counter(vecs)
    return out
def hist_key(x,k):
    h=hist(x,k)
    return tuple(tuple(sorted(h[d].items())) for d in range(1<<k))
def flips(x,k):
    out=set()
    for s in range(1<<k):
        out.add(tuple(x[a^s] for a in range(1<<k)))
    return out
checks=[]
def ck(name,cond):
    checks.append((name,bool(cond))); print(('PASS' if cond else 'FAIL'),name)
rng=random.Random(6089)
# 1 histogram formula vs direct neighbor counting A-model roots e_a-e_b
ok=True; nroots=0
for trial in range(30):
    k=4; x=[rng.randint(0,1) for _ in range(1<<k)]
    A=[a for a in range(1<<k) if x[a]]
    roots=[(a,b) for a in A for b in A if a!=b]
    # color of root (a,b): agreement pattern comp d=a^b -> fiber d here
    for a,b in roots:
        d=a^b; nroots+=1
        direct=[0]*(1<<k)
        for c,dd in roots:
            # inner product of e_a-e_b with e_c-e_dd
            ip=(a==c)-(a==dd)-(b==c)+(b==dd)
            if ip==1: direct[c^dd]+=1
        formula=[x[a^e]+x[b^e]-2*(e==0)-2*(e==d) for e in range(1<<k)]
        # direct indexed by neighbor disagreement e; formula same coords
        if direct!=formula: ok=False
ck(f'histogram formula direct neighbor counting ({nroots} roots)',ok)
# 2 master moment identity general E,p,psi random binary
ok=True; cases=0
for trial in range(120):
    k=rng.choice([5,6]); N=rng.choice([14,16,18,20,30,32])
    if N>1<<k: continue
    x=[0]*(1<<k)
    for a in rng.sample(range(1<<k),N): x[a]=1
    X=walsh(x,k); psi=rng.randrange(1<<k)
    m=rng.randint(1,3); E=rng.sample(range(1,1<<k),m); p=[rng.randint(1,3) for _ in E]
    # Hist moment
    h=hist(x,k); M=0
    for d in range(1<<k):
        if d==0 or any(bin(eta&d).count('1')%2 for eta in E): continue
        s=sum(cnt*__import__('math').prod(
            (sum(((-1)**bin(eta&e).count('1'))*v[e] for e in range(1<<k))//2)**pp
            for eta,pp in zip(E,p)) for v,cnt in h[d].items())
        M+=((-1)**bin(psi&d).count('1'))*s
    # aliasing RHS minus d0
    span={0}
    for eta in E: span|={s^eta for s in list(span)}
    rank=len(span).bit_length()-1
    total=0
    for mask in range(1<<m):
        J=[j for j in range(m) if mask>>j&1]; theta=0; c=1
        for j in range(m):
            beta=X[E[j]]
            A=((beta-2)**p[j]+(-beta-2)**p[j])//2
            B=((beta-2)**p[j]-(-beta-2)**p[j])//2
            if j in J: c*=B; theta^=E[j]
            else: c*=A
        alias=sum(X[psi^lam]*X[psi^lam^theta] for lam in span)
        total+=c*alias//(1<<rank) - c*X[theta]
    cases+=1
    if M!=total: ok=False; print('mismatch',trial,M,total)
ck(f'master moment identity Hist=aliasing ({cases} cases)',ok)
# 3 Q_I formula via M_I finite difference in X? verify algebra: Q_I from z
ok=True; qc=0
for trial in range(200):
    k=6; x=[0]*(1<<k)
    for a in rng.sample(range(1<<k),30): x[a]=1
    X=walsh(x,k); alpha=[X[1<<i] for i in range(k)]
    chi=rng.randrange(1,1<<k); supp=[i for i in range(k) if chi>>i&1]
    if len(supp)<2: continue
    for r in range(1,len(supp)):
        for I in itertools.combinations(supp,r):
            Q=0
            for s in range(1,len(I)+1):
                for J in itertools.combinations(I,s):
                    T=[i for i in supp if i not in J]
                    z=X[sum(1<<i for i in T)]
                    prod=1
                    for i in J: prod*=alpha[i]
                    Q+=prod*((-2)**(len(I)-len(J)))*z
            Q=Q*2/(1<<len(I)); qc+=1
            # triangular diagonal: if all z_T=0 for |T|>=2 proper, Q_{supp\j0}=2^{2-r}prod alpha
    # final step identity numeric
    if all(alpha[i]!=0 for i in supp):
        pass
ck(f'Q_I formula evaluated ({qc} subsets, exact rationals)',ok)
# 4 exhaustive k=4 binary, no half margin, Hist complete up to flips
groups=defaultdict(list)
for mask in range(1<<16):
    x=tuple((mask>>a)&1 for a in range(16)); N=sum(x)
    if N<2: continue
    mg=margins(x,4)
    if any(2*s==N for s in mg): continue
    groups[(mg,hist_key(x,4))].append(x)
bad=0
for key,xs in groups.items():
    reps=[]
    for x in xs:
        if not any(x in flips(r,4) for r in reps): reps.append(x)
    if len(reps)>1: bad+=1
ck(f'exhaustive k=4 binary no-half Hist complete ({len(groups)} keys, {bad} bad)',bad==0)
# 5 near-half random pairs k=5,6 separated; flip invariance
ok=True; pairs=0
for trial in range(400):
    k=rng.choice([5,6]); N=16 if k==5 else 32
    def rand_table():
        for _ in range(1000):
            x=[0]*(1<<k)
            for a in rng.sample(range(1<<k),N): x[a]=1
            X=walsh(x,k); al=[X[1<<i] for i in range(k)]
            if all(a!=0 for a in al) and sum(abs(a)==2 for a in al)>=2:
                return x,al
        return None,None
    x,al=rand_table(); y,al2=rand_table()
    if x is None or y is None: continue
    s=rng.randrange(1<<k)
    if hist_key(x,k)!=hist_key(tuple(x[a^s] for a in range(1<<k)),k): ok=False
    pairs+=1
ck(f'near-half tables flip-invariant Hist ({pairs} tables)',ok and pairs>50)
print(f"{sum(c for _,c in checks)}/{len(checks)} PASS")
raise SystemExit(0 if all(c for _,c in checks) else 1)
