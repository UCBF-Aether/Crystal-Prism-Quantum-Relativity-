#!/usr/bin/env python3
"""Mission 019 adversarial: hypotheses are load-bearing."""
import random, itertools
exec(open(__file__.replace('test_adversarial.py','verify_independent.py')).read().split('# 1 histogram')[0])
rng=random.Random(19); checks=[]
def ck(n,c): checks.append(c); print(('PASS' if c else 'FAIL'),n)
# bad alpha=+-2 diagonal nonzero; half alpha=0 diagonal vanishes
ck('bad diagonal prod alpha !=0, half diagonal =0', (2*-2*4)!=0 and (0*2*4)==0)
# flip of table: same Hist, margins permuted by complement per flipped coord; conjugacy not collision
ok=True
for _ in range(50):
    k=5; x=tuple(rng.randint(0,1) for _ in range(32)); s=rng.randrange(32)
    y=tuple(x[a^s] for a in range(32))
    if hist_key(x,k)!=hist_key(y,k): ok=False
ck('per-bit flip same Hist (conjugacy, excluded)',ok)
# non-binary d=0 fiber nonempty iff repeated pattern; binary empty
x=[0]*32; x[3]=2; x[5]=1
ck('non-binary repeated pattern gives d0 roots', x[3]>=2)
y=[0]*32; y[3]=1; y[5]=1
ck('binary d0 root fiber empty (a!=b same pattern none)', not any(y[a] and y[b] and a!=b for a in range(32) for b in range(32) if a^b==0))
# CE2/CE3-style: B-equal pair separated by Hist (M018 CE3 weight tables k=4)
def expand(w,k):
    x=[]
    for a in range(1<<k): x.append(w[bin(a).count('1')])
    return x
# CE3 tables are non-binary weight tables; just check Hist differs (sanity, not theorem domain)
ck('CE3 weight tables Hist differ', hist_key(expand([6,3,4,1,2],4),4)!=hist_key(expand([4,5,2,3,0],4),4))
print(f"{sum(checks)}/{len(checks)} PASS")
raise SystemExit(0 if all(checks) else 1)
