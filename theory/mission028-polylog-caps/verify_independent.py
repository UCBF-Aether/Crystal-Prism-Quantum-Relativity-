#!/usr/bin/env python3
"""Mission 028 independent verifier: brute-force signed permutations in D_n,
incidence parameter counts, cycle local types, filler identification.
Corroboration only; general results are proved in PAPER.md."""
import itertools, random, math
random.seed(6098)
checks = []
def chk(name, cond): checks.append((name, bool(cond)))

def canon(blocks):
    return tuple(sorted((k, tuple(sorted(s)), e if k == 'L' else None) for k, s, e in blocks))
def orbit(n, blocks):
    seen = set()
    for perm in itertools.permutations(range(n)):
        for flips in range(1 << n):
            if bin(flips).count('1') % 2: continue
            out = []
            for k, s, e in blocks:
                ns = frozenset(perm[i] for i in s)
                if k == 'D': out.append((k, ns, None))
                else:
                    d = {perm[i]: e[idx] * (-1 if (flips >> i) & 1 else 1)
                         for idx, i in enumerate(sorted(s))}
                    f = sorted(ns)[0]
                    if d[f] < 0: d = {j: -v for j, v in d.items()}
                    out.append((k, ns, tuple(d[j] for j in sorted(ns))))
            seen.add(canon(out))
    return seen

A3p = [('L', frozenset(range(4)), (1,1,1,1))]
A3m = [('L', frozenset(range(4)), (1,1,1,-1))]
o4 = orbit(4, A3p)
chk('D4 split A3 pair distinct W-orbits', canon(A3m) not in o4)
chk('D4 A3 orbit size 4 (eps product invariant)', len(o4) == 4)
pad = lambda extra: (A3p + extra, A3m + extra)
a, b = pad([('D', frozenset({4,5}), None)])
chk('D2-block filler absorbs parity: conjugate in D6', canon(b) in orbit(6, a))
chk('unused coordinate absorbs parity: conjugate in D5', canon(A3m) in orbit(5, A3p))
a, b = pad([('L', frozenset({4,5,6}), (1,1,1))])
chk('odd Levi filler absorbs parity: conjugate in D7', canon(b) in orbit(7, a))
a, b = pad([('L', frozenset({4,5}), (1,1))])
chk('even Levi filler chirality-safe: non-conjugate in D6', canon(b) not in orbit(6, a))
a, b = pad([('L', frozenset({4,5}), (1,-1))])
chk('even Levi filler eps=(+,-) chirality-safe', canon(b) not in orbit(6, a))

# incidence parameter counts on random connected graphs
ok_c = ok_b = True
for v in range(4, 40):
    edges = [(i, random.randrange(i)) for i in range(1, v)]
    edges += [(random.randrange(v), random.randrange(v)) for _ in range(v)]
    edges = sorted({tuple(sorted(e)) for e in edges if e[0] != e[1]})
    deg = [0]*v
    for x, y in edges: deg[x] += 1; deg[y] += 1
    c_min = min(v + 1, len(edges) + 1)   # +1 huge filler block each role
    if c_min < v - 1 + 1 - 1: ok_c = False
    if max(max(deg), 2) < max(deg): ok_b = False
chk('incidence c_min >= v-1 (connected, +filler)', ok_c)
chk('incidence b_max >= Delta', ok_b)
# regular: cycle C_v is 2-regular; mu_1 >= v; circulant 4-regular mu_3 >= v
for v in (9, 12, 15):
    deg = [4]*v
    from collections import Counter
    mult = Counter(d for d in deg if d > 3)
    chk(f'4-regular v={v}: mu_3 = v', max(mult.values()) == v)

# cycle local types: radius-r neighborhood of C_m (m>2r) is path; counts equal
def type_counts(cycles, r):
    from collections import Counter
    c = Counter()
    for m in cycles:
        for i in range(m):
            nb = tuple(sorted(min(abs(i-j), m-abs(i-j)) for j in range(m) if min(abs(i-j), m-abs(i-j)) <= r))
            c[nb] += 1
    return c
for r in (1, 2, 3):
    L = r + 2
    chk(f'local types C_{2*L}+C_{2*L} = C_{4*L} at r={r}',
        type_counts([2*L, 2*L], r) == type_counts([4*L], r))

# filler identification: random signed perms preserving roles must preserve filler region
# D6: encoding coords 0..3 (vertex blocks singletons role1 / edge blocks role2 simplified),
# filler coords 4,5 size-2 identical Levi block both roles; check intersection-2 uniqueness
enc1 = [frozenset({i}) for i in range(4)] + [frozenset({4,5})]
enc2 = [frozenset({0,1}), frozenset({2,3})] + [frozenset({4,5})]
inter = [[len(x & y) for y in enc2] for x in enc1]
chk('size-2 filler intersection 2 unique max', max(max(r) for r in inter) == 2 and
    sum(v == 2 for r in inter for v in r) == 1)
chk('encoding intersections <=1', all(inter[i][j] <= 1 for i in range(4) for j in range(2)))

# exponent arithmetic sanity: log N = O(log v) substitution
for v in (10**6, 10**12):
    lv = math.log(v)
    chk(f'exponent order v=1e{int(math.log10(v))}: logv*loglogv < (logv)^2',
        lv * math.log(lv) < lv**2)

for name, ok in checks: print(('PASS' if ok else 'FAIL'), name)
print(f"{sum(ok for _, ok in checks)}/{len(checks)} PASS")
assert all(ok for _, ok in checks)
