#!/usr/bin/env python3
import itertools, collections, json, pathlib, random
P=pathlib.Path(__file__).parent; rng=random.Random(6090); checks=[]
def hist(A,k):
    x=[0]*(1<<k)
    for a in A:x[a]=1
    out=[]
    for d in range(1<<k):
        vecs=[]
        for a in A:
            b=a^d
            if b not in A or a==b: continue
            vecs.append(tuple(x[a^e]+x[b^e]-2*(e==0)-2*(e==d) for e in range(1<<k)))
        out.append(tuple(sorted(vecs)))
    return tuple(out)
def margins(A,k): return tuple(sum((a>>i)&1 for a in A) for i in range(k))
# 1 exhaustive k=3 half zero non-flip collisions
for k,exp in [(3,119)]:
    groups=collections.defaultdict(set); total=0
    for mask in range(1<<(1<<k)):
        A=tuple(a for a in range(1<<k) if mask>>a&1); N=len(A)
        if N<2: continue
        m=margins(A,k)
        if not any(2*mi==N for mi in m): continue
        total+=1; canon=min(tuple(sorted(a^s for a in A)) for s in range(1<<k))
        groups[(m,hist(set(A),k))].add(canon)
    checks.append((f'k{k} half tables {total}={exp}',total==exp))
    checks.append((f'k{k} zero collisions',all(len(v)==1 for v in groups.values())))
# 2 delta-parity example
xR=[3,2,1,2,1,2,2,1]
hat=[sum(((-1)**bin(c&a).count('1'))*xR[a] for a in range(8)) for c in range(8)]
checks.append(('delta example spectrum',hat==[14,0,2,0,2,0,2,4]))
checks.append(('delta example c=1',all(xR[a]-xR[a^1]==((-1)**bin(a).count('1')) for a in range(8))))
# 3 H-flip preserves margins+Hist random half tables k=5 (construct pairs)
ok=0
for _ in range(200):
    A=set(rng.sample(range(32),16))
    # force coord0 half by swaps
    for _ in range(100):
        m=margins(A,5)
        if m[0]==8: break
        a=rng.choice([a for a in A if (a&1)==(m[0]>8)]); b=rng.choice([b for b in range(32) if b not in A and (b&1)!=(m[0]>8)])
        A.remove(a);A.add(b)
    if margins(A,5)[0]!=8: continue
    B={a^1 for a in A}
    if margins(A,5)==margins(B,5) and hist(A,5)==hist(B,5): ok+=1
checks.append((f'H-flip invariance {ok} cases',ok>=50))
# 4 summary counts
s=json.loads((P/'search/SUMMARY020.json').read_text())
checks.append(('summary k4 zero',s['stage0_verify_k3_k4']['k4']['nonconjugate_collisions']==0))
checks.append(('summary k5 exhaustive zero',all(v['collisions']==0 for v in s['stage1_k5_exhaustive']['cases'].values())))
checks.append(('summary anneal zero best48',s['stage3_anneal']['collisions']==0 and s['stage3_anneal']['best_exact_hist_dist']==48))
checks.append(('structured capped disclosed',s['stage2_structured_k5_k7']['k5']['hist_check_completed']==False))
for name,ok_ in checks: print(('PASS' if ok_ else 'FAIL'),name)
print(f"{sum(o for _,o in checks)}/{len(checks)} PASS")
raise SystemExit(0 if all(o for _,o in checks) else 1)
