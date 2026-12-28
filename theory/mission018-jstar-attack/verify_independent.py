#!/usr/bin/env python3
"""Mission 018 independent verifier: brute-force partition layers from
atoms/roots (no shared code with search arms), CE1/CE2/CE3, recovery
theorem, binary k=4 exhaustive, results-file consistency."""
import collections, itertools, json, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
PASS = []
def check(name, cond):
    PASS.append((name, bool(cond)))
    print(('PASS' if cond else 'FAIL'), name)

def layers_bruteforce(x, k):
    # atoms with patterns; A-model roots ordered pairs u!=v
    atoms = []
    for a in range(1 << k):
        atoms += [a] * x[a]
    N = len(atoms)
    def color(u, v):
        return (~(atoms[u] ^ atoms[v])) & ((1 << k) - 1)
    hist = collections.defaultdict(list)
    B = collections.Counter(); E = collections.Counter(); sizes = collections.Counter()
    for u in range(N):
        for v in range(N):
            if u == v: continue
            c = color(u, v)
            h = [0] * (1 << k)
            for q in range(N):
                if q == u or q == v: continue
                h[color(u, q)] += 1
                h[color(q, v)] += 1
            hist[c].append(tuple(h)); sizes[c] += 1
            E[c] += sum(t * t for t in h)
            for cc in range(1 << k): B[(c, cc)] += h[cc]
    return {'sizes': tuple(sizes[c] for c in range(1 << k)),
            'E': tuple(E[c] for c in range(1 << k)),
            'B': tuple(B[(c, cc)] for c in range(1 << k) for cc in range(1 << k)),
            'hist': tuple(tuple(sorted(hist[c])) for c in range(1 << k))}

def margins(x, k):
    return tuple(sum(x[a] for a in range(1 << k) if a >> i & 1) for i in range(k))

def flips(x, k):
    return [tuple(x[a ^ s] for a in range(1 << k)) for s in range(1 << k)]

# CE1/CE2
CE1x=[2,1,0,0,0,0,0,0,1,2,1,2,0,2,1,0]; CE1y=[2,0,0,1,0,0,0,0,1,2,1,2,1,2,0,0]
CE2x=[4,2,2,2,2,2,2,0]; CE2y=[3,3,3,1,3,1,1,1]
for name,x,y,k in [('CE1',CE1x,CE1y,4),('CE2',CE2x,CE2y,3)]:
    Lx,Ly=layers_bruteforce(x,k),layers_bruteforce(y,k)
    check(name+' margins equal', margins(x,k)==margins(y,k))
    check(name+' E equal', Lx['E']==Ly['E'])
    check(name+' Hist differ', Lx['hist']!=Ly['hist'])
# CE3 by weight
def by_weight(vals,k):
    return [vals[bin(a).count('1')] for a in range(1<<k)]
x3,y3=by_weight([6,3,4,1,2],4),by_weight([4,5,2,3,0],4)
Lx,Ly=layers_bruteforce(x3,4),layers_bruteforce(y3,4)
check('CE3 margins (20,20,20,20)', margins(x3,4)==(20,)*4==margins(y3,4))
check('CE3 sizes/B/E equal', Lx['sizes']==Ly['sizes'] and Lx['B']==Ly['B'] and Lx['E']==Ly['E'])
check('CE3 Hist differ', Lx['hist']!=Ly['hist'])
def xhat(x,k):
    return [sum(((-1)**bin(c&a).count('1'))*x[a] for a in range(1<<k)) for c in range(1<<k)]
hx,hy=xhat(x3,4),xhat(y3,4)
check('CE3 |xhat| equal, sign flip only at 1111',
      all(abs(a)==abs(b) for a,b in zip(hx,hy)) and hx[15]==-hy[15] and
      all(hx[c]==hy[c] for c in range(15)))
tri=lambda h: tuple(h[c]*h[p]*h[q]*h[c^p^q] for c in range(16) for p in range(16) for q in range(16))
check('CE3 trispectrum equal', tri(hx)==tri(hy))
# Recovery theorem: random non-binary tables, d=0 fiber reveals translate
rng=random.Random(6088); ok=True
for trial in range(200):
    k=rng.choice([3,4,5]); x=[rng.randrange(4) for _ in range(1<<k)]
    if max(x)<2: x[rng.randrange(1<<k)]=2
    L=layers_bruteforce(x,k)
    top=L['hist'][(1<<k)-1]
    if not top: ok=False; break
    # histogram vector in neighbor-color coords; convert: h_diff(e)=h_color(~e)
    recs=set()
    for h in top:
        rec=tuple((h[(~e)&((1<<k)-1)]+ (4 if e==0 else 0))//2 for e in range(1<<k))
        recs.add(rec)
    # each rec is T_a x for some a: rec[e]=x[a^e]
    if not all(any(all(rec[e]==x[a^e] for e in range(1<<k)) for a in range(1<<k)) for rec in recs):
        ok=False; break
check('Recovery: d=0 histogram vectors are translates of x (200 random)', ok)
# Binary k=4 exhaustive Hist completeness (formula layers, exact codes)
def hist_formula(x,k):
    ncol=1<<k; hist=[[] for _ in range(ncol)]
    for a in range(ncol):
        for b in range(ncol):
            w=x[a]*(x[b]-1) if a==b else x[a]*x[b]
            if not w: continue
            d=a^b; col=(~d)&(ncol-1)
            h=[0]*ncol
            for e in range(ncol):
                h[(~e)&(ncol-1)]=x[a^e]+x[b^e]-2*(e==0)-2*(e==d)
            hist[col].extend([tuple(h)]*w)
    return tuple(tuple(sorted(h)) for h in hist)
seen={}; dup=0; total=0
for bits in range(1<<16):
    x=[(bits>>a)&1 for a in range(16)]
    m=margins(x,4); N=sum(x)
    if any(2*mi==N for mi in m): continue
    total+=1
    key=(m,hist_formula(x,4))
    if key in seen: dup+=1
    seen[key]=bits
check(f'Binary k=4 exhaustive no-half: {total} tables, {len(seen)} distinct, dup {dup}',
      total==36864 and dup==0)
# Results consistency
r=json.load(open(HERE/'search/partition018_results.json'))
st=r['stages']
check('partition results: k4/k5 stages zero collisions',
      all(len(st[s].get('collisions',[]))==0 for s in st))
d=json.load(open(HERE/'search/detector018_results.json'))
check('detector results: 190 outer pairs, 0 chirality-zero',
      sum(c.get('outer_pairs',0) for c in d)==190 and
      sum(c.get('chirality_zero',0) for c in d)==0)
root=json.load(open(HERE/'search/root018_fast_results.json'))
check('root sampling E6/E7: zero nonconjugate Hist collisions',
      all(len(c['nonconjugate'])==0 for c in root) and
      sum(c['trials'] for c in root)==21000)
print(f"{sum(p for _,p in PASS)}/{len(PASS)} PASS")
assert all(p for _,p in PASS)
