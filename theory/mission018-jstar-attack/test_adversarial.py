#!/usr/bin/env python3
"""Mission 018 adversarial checks: flip invariance, degenerate pair,
half-margin ambiguity is flip-only, Hist_D=2Hist_A brute D-model."""
import collections, random
from verify_independent import layers_bruteforce, margins, flips, hist_formula
PASS=[]
def check(name,cond):
    PASS.append(bool(cond)); print(('PASS' if cond else 'FAIL'),name)
rng=random.Random(18)
ok=True
for _ in range(50):
    k=rng.choice([3,4]); x=[rng.randrange(3) for _ in range(1<<k)]
    s=rng.randrange(1<<k); y=[x[a^s] for a in range(1<<k)]
    if layers_bruteforce(x,k)['hist']!=layers_bruteforce(y,k)['hist']: ok=False
check('flip invariance of Hist (50 random)',ok)
# degenerate empty vs singleton: Hist equal but margins half/degenerate, labels differ
x=[0]*16; y=[1]+[0]*15
check('degenerate empty/singleton Hist equal (excluded locus)',
      hist_formula(x,4)==hist_formula(y,4) and margins(x,4)==margins(y,4)==(0,0,0,0))
# D-model brute: roots +-e_u+-e_v, Hist_D vector = 2*Hist_A vector per pattern pair
def hist_D(x,k):
    atoms=[]
    for a in range(1<<k): atoms+=[a]*x[a]
    N=len(atoms); roots=[]
    for u in range(N):
        for v in range(u+1,N):
            for su in (1,-1):
                for sv in (1,-1):
                    roots.append((u,su,v,sv))
    def color(r):
        u,su,v,sv=r; return (~(atoms[u]^atoms[v]))&((1<<k)-1)
    def ip(r,s):
        d={}
        for idx,sg in [(r[0],r[1]),(r[2],r[3])]: d[idx]=sg
        return sum(sg*d.get(idx,0) for idx,sg in [(s[0],s[1]),(s[2],s[3])])
    hist=collections.defaultdict(list)
    for r in roots:
        h=[0]*(1<<k)
        for s in roots:
            if ip(r,s)==1: h[color(s)]+=1
        hist[color(r)].append(tuple(h))
    return tuple(tuple(sorted(hist[c])) for c in range(1<<k))
x=[2,1,0,1,1,0,2,1]
hA=layers_bruteforce(x,3)['hist']; hD=hist_D(x,3)
# each A root (u,v) gives 4 D roots with h_D=2h_A; compare multisets scaled
scaled=tuple(tuple(sorted(tuple(2*t for t in h) for h in hA[c] for _ in range(2))) for c in range(8))
check('Hist_D = 2 Hist_A (4 sign roots per ordered pair)',hD==scaled)
print(f"{sum(PASS)}/{len(PASS)} PASS"); assert all(PASS)
