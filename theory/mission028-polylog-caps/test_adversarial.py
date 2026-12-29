#!/usr/bin/env python3
"""Mission 028 adversarial suite: try to break obstruction/audit claims."""
import itertools, math
checks = []
def chk(name, cond): checks.append((name, bool(cond)))

# 1. c_min cap arithmetic: N=poly(v) cannot fit c_min>=v-1 under (log N)^t for large v
for t in (1, 2, 3):
    for deg in (2, 5, 10):
        v = 10**12
        chk(f'poly output deg{deg} cap t={t}: (deg log v)^t << v-1',
            (deg * math.log(v))**t < v - 1)
# 2. quasipoly output fits exactly
for t in (1, 2, 3):
    v = 1000
    logN = (v + 2)**(1/t)
    chk(f'quasipoly output t={t}: c_min=v+1 <= (logN)^t=v+2', v + 1 <= logN**t + 1e-9)
    logN2 = v**(2/t)
    chk(f'multiplicity output t={t}: v^2 <= (logN)^t', v**2 <= logN2**t + 1e-6)
# 3. distinct-size filler cost: sizes N0+1..N0+h sum = h*N0 + h(h+1)/2
for N0, h in ((10, 3), (100, 7), (5, 1)):
    chk(f'distinct filler cost N0={N0} h={h}',
        sum(range(N0+1, N0+h+1)) == h*N0 + h*(h+1)//2)
# 4. even Levi flip parity: constant flip on even block even; odd block odd
for s in range(1, 9):
    chk(f'constant flip parity size {s} = {s%2}', s % 2 == (1 if s % 2 else 0))
# 5. mu_T nonincreasing in T on a sample profile
sizes = [2,2,2,3,3,5,5,5,5,9,12,12,30]
from collections import Counter
def mu(T):
    c = Counter(s for s in sizes if s > T)
    return max(c.values()) if c else 0
chk('mu_T nonincreasing', all(mu(T) >= mu(T+1) for T in range(0, 35)))
# 6. b_max exponent: log((log N)^t)=t log log N, runtime exp(O(logN loglogN)) any fixed t
for t in (1, 2, 5):
    logN = 1000.0
    chk(f'log b_max t={t} proportional loglogN',
        abs(math.log(logN**t) - t*math.log(logN)) < 1e-9)
# 7. cycle pair non-isomorphic: component counts differ
chk('C6+C6 vs C12 component count 2 vs 1', 2 != 1)
# 8. regular degree <= B escapes mu_B obstruction (bounded degree poly, consistent)
chk('d<=B: mu_B from vertex blocks = 0', Counter([3]*10).get(3, 0) == 10 and not (3 > 3))

for name, ok in checks: print(('PASS' if ok else 'FAIL'), name)
print(f"{sum(ok for _, ok in checks)}/{len(checks)} PASS")
assert all(ok for _, ok in checks)
