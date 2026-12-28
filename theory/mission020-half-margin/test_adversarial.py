#!/usr/bin/env python3
import random, pathlib
rng=random.Random(2020); checks=[]
def hist(A,k):
    x=[0]*(1<<k)
    for a in A:x[a]=1
    return tuple(tuple(sorted(tuple(x[a^e]+x[(a^d)^e]-2*(e==0)-2*(e==d) for e in range(1<<k)) for a in A if (a^d) in A and a!=(a^d))) for d in range(1<<k))
# quadratic pairings equal margins/fiber sizes Hist differs (theory verify item)
k=5
A={a for a in range(32) if (((a&1)*((a>>1)&1))^(((a>>2)&1)*((a>>3)&1)))==1}
B={a for a in range(32) if (((a&1)*((a>>2)&1))^(((a>>1)&1)*((a>>3)&1)))==1}
m=lambda S:tuple(sum((a>>i)&1 for a in S) for i in range(k))
checks.append(('quad margins equal half-ish',m(A)==m(B)==(8,8,8,8,6)))
checks.append(('quad Hist differs',hist(A,k)!=hist(B,k)))
checks.append(('quad fiber sizes equal',[len(f) for f in hist(A,k)]==[len(f) for f in hist(B,k)]))
# random equal-margin half pairs Hist differs (sanity, not proof)
diff=0; tot=0
for _ in range(60):
    A=set(rng.sample([a for a in range(32) if a&1],8))|set(rng.sample([a for a in range(32) if not a&1],8))
    B=set(rng.sample([a for a in range(32) if a&1],8))|set(rng.sample([a for a in range(32) if not a&1],8))
    tot+=1; diff+=hist(A,k)!=hist(B,k)
checks.append((f'random half pairs Hist differ {diff}/{tot}',tot>0 and diff==tot))
for n,o in checks: print(('PASS' if o else 'FAIL'),n)
print(f"{sum(o for _,o in checks)}/{len(checks)} PASS")
raise SystemExit(0 if all(o for _,o in checks) else 1)
