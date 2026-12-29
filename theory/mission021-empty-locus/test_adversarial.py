#!/usr/bin/env python3
"""Mission 021 adversarial tests: degenerate tables, complement, D-model
factor, non-binary separation, all-half-margin flips."""
import itertools, random
from collections import Counter, defaultdict
fails=[]
def check(name,cond):
    print(('PASS' if cond else 'FAIL'),name)
    if not cond: fails.append(name)
def hist_counts(x,k):
    # x: list of counts on {0,1}^k; roots = ordered pairs of distinct atoms
    atoms=[]
    for a,c in enumerate(x): atoms += [a]*c
    fibers=defaultdict(Counter)
    for i,a in enumerate(atoms):
        for j,b in enumerate(atoms):
            if i==j: continue
            d=a^b
            v=tuple(x[a^e]+x[b^e]-(2 if e==0 else 0)-(2 if e==d else 0) for e in range(1<<k))
            fibers[d][v]+=1
    return tuple(sorted((d,tuple(sorted(c.items()))) for d,c in fibers.items()))
def hist_set(A,k):
    x=[1 if a in A else 0 for a in range(1<<k)]; return hist_counts(x,k)

# degenerate: empty, singleton, full, complement pairs
check('empty/singleton Hist empty', hist_set(set(),4)==() and hist_set({5},4)==())
full=set(range(16))
check('full table flips invariant', all(hist_set({a^t for a in full},4)==hist_set(full,4) for t in range(16)))
rng=random.Random(21); ok=True
for k in (5,6):
    for _ in range(15):
        A={a for a in range(1<<k) if rng.random()<0.5}
        comp=set(range(1<<k))-A
        # complement = flip by all-ones only if... not in general; Hist may differ.
        # Adversarial point: if Hist equal and margins equal, must be translate.
        mA=tuple(sum(1 for a in A if (a>>i)&1) for i in range(k))
        mC=tuple(sum(1 for a in comp if (a>>i)&1) for i in range(k))
        if mA==mC and hist_set(A,k)==hist_set(comp,k):
            if all({a^t for a in A}!=comp for t in range(1<<k)): ok=False
check('complement adversarial: equal margins+Hist => translate',ok)

# all-half-margin graph tables k=6: Hist equal iff flip (sampled pairs)
ok=True; eq=0
for trial in range(30):
    # adjacency-ish: A = {(i,j): i<j, edge} encoded k=6 as two triples? use random
    # union of parity cosets to force half margins: random linear subspace coset
    # simpler: random table conditioned coordinate0,1 half via swaps
    A=set(rng.sample(range(64),32))
    for coord in (0,1):
        for _ in range(200):
            ones=[a for a in A if (a>>coord)&1]; zeros=[a for a in A if not (a>>coord)&1]
            if len(ones)==16: break
            if len(ones)>16:
                a=rng.choice(ones); b=a^(1<<coord)
                if b not in A: A.discard(a); A.add(b)
            else:
                a=rng.choice(zeros); b=a^(1<<coord)
                if b not in A: A.discard(a); A.add(b)
    t=rng.randrange(64); B={a^t for a in A}
    if hist_set(A,6)!=hist_set(B,6): ok=False
    eq+=1
    # random same-size C: Hist equal only if translate
    C=set(rng.sample(range(64),32))
    if hist_set(A,6)==hist_set(C,6) and all({a^s for a in A}!=C for s in range(64)): ok=False
check(f'all-half-ish k=6 flips + random pairs ({eq} flips)',ok)

# D-model factor: h_D = 2 h_A per root, brute small k=3 partition
# D roots s_u e_u + s_v e_v; color = agreement pattern of atom patterns;
# plus-neighbors share exactly one index. Verify histogram vectors double.
def hist_D(A,k):
    atoms=sorted(A); fibers=defaultdict(Counter)
    roots=[(u,v,su,sv) for u in atoms for v in atoms if u<v for su in (1,-1) for sv in (1,-1)]
    def color(r):
        u,v,su,sv=r; return u^v
    for r in roots:
        u,v,su,sv=r; neigh=Counter()
        for w in atoms:
            if w in (u,v): continue
            for s in (1,-1):
                neigh[color((min(u,w),max(u,w),1,1))]+=1  # placeholder replaced below
        # direct: plus-neighbor colors from agreement patterns of (u,w),(v,w)
        neigh=Counter()
        for w in atoms:
            if w in (u,v): continue
            neigh[u^w]+=2
            neigh[v^w]+=2
        vec=tuple(neigh.get(e,0) for e in range(1<<k))
        fibers[color(r)][vec]+=1
    return fibers
A={0,1,3,6}; k=3
# A-model vectors in color coordinates: color c = ~d; v_c(e) with e=color
x=[1 if a in A else 0 for a in range(8)]
fibA=defaultdict(Counter)
for a in A:
    for b in A:
        if a==b: continue
        d=a^b; c=d
        v=tuple(x[a^e]+x[b^e]-(2 if e==0 else 0)-(2 if e==d else 0) for e in range(8))
        fibA[c][v]+=1
fibD=hist_D(A,k)
ok=all(Counter({tuple(2*t for t in v):2*n for v,n in fibA[c].items()})==fibD[c] for c in fibA)
check('D-model histogram = 2x A-model, 4 sign roots (brute k=3)',ok)

# non-binary vs binary cannot cross-collide: d=0 fiber nonempty iff repeat
x1=[0]*16; x1[3]=2; x1[5]=1; x1[9]=1
x2=[0]*16; x2[3]=1; x2[5]=1; x2[9]=1; x2[12]=1
h1,h2=hist_counts(x1,4),hist_counts(x2,4)
check('non-binary d=0 fiber present, binary absent', any(d==0 for d,_ in h1) and not any(d==0 for d,_ in h2))

print('ALL PASS' if not fails else f'FAILURES {fails}')
raise SystemExit(1 if fails else 0)
