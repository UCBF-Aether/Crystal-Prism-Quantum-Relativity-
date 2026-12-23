# Independent verify: Q(sqrt5) keys, reversed seed search, natural-order
# stabilizer recursion. Imports nothing from exact_common.
from fractions import Fraction as F
import itertools
from collections import Counter, deque
from functools import cmp_to_key

roots = [s for s in itertools.product((1, -1), repeat=8)
         if sum(x < 0 for x in s) % 2 == 0]
for i, j in itertools.combinations(range(8), 2):
    for si, sj in itertools.product((2, -2), repeat=2):
        v = [0]*8; v[i] = si; v[j] = sj; roots.append(tuple(v))
idx = {r: i for i, r in enumerate(roots)}
assert len(roots) == len(idx) == 240
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
G = [[dot(a, b) for b in roots] for a in roots]

# Numerator x+phi*y = (x+y/2) + (y/2)*sqrt5, exact Fraction pair.
def pkey(r):
    out = []
    for k in range(3):
        x, y = F(r[k], 2), F(r[k+4], 2)
        out.append((x + y/2, y/2))
    return tuple(out)
def r2(r):  # S/(2+phi), 2+phi=(5+sqrt5)/2, inverse factor (5-sqrt5)/10
    A = B = F(0)
    for p, q in pkey(r):
        A += p*p + 5*q*q; B += 2*p*q
    return ((5*A - 5*B)/10, (5*B - A)/10)
def sign(A, B):
    if B == 0: return (A > 0) - (A < 0)
    if A == 0: return (B > 0) - (B < 0)
    if (A > 0) == (B > 0): return 1 if A > 0 else -1
    c = (A*A > 5*B*B) - (A*A < 5*B*B)
    return c if A > 0 else -c
shells = sorted({r2(r) for r in roots},
                key=cmp_to_key(lambda p, q: sign(p[0]-q[0], p[1]-q[1])))
sh = [shells.index(r2(r)) for r in roots]
def sig(idxs):
    occ = [0]*len(shells)
    for i in idxs: occ[sh[i]] += 1
    return tuple(occ), len({pkey(roots[i]) for i in idxs})
assert len(shells) == 12
assert len({pkey(r) for r in roots} | {((F(0), F(0)),)*3}) == 137
print("verify shells/positions:", len(shells), 137,
      "shell counts:", [sh.count(i) for i in range(12)])

neg = lambda i: idx[tuple(-x for x in roots[i])]
add = lambda i, j: idx[tuple(a+b for a, b in zip(roots[i], roots[j]))]
seen, sigs = set(), Counter()
for i in range(240):
    for j in range(240):
        if G[i][j] != -4: continue
        six = frozenset((i, neg(i), j, neg(j), add(i, j), neg(add(i, j))))
        if six in seen: continue
        seen.add(six)
        e6 = [k for k in range(240) if G[k][i] == G[k][j] == 0]
        assert len(e6) == 72; sigs[sig(e6)] += 1
posdist = Counter()
for (occ, pos), c in sigs.items(): posdist[pos] += c
assert len(seen) == 1120 and len(sigs) == 45
assert dict(posdist) == {35: 80, 51: 512, 64: 120, 72: 408}
assert sigs[((4,4,0,0,12,0,24,12,0,4,12,0), 35)] == 4
print("verify E6: 1120 A2, 45 signatures, posdist", dict(sorted(posdist.items())))

def refl(v, r):
    d = G[v][r]
    return idx[tuple(roots[v][t] - d*roots[r][t]//4 for t in range(8))]
a, b = idx[(2,2,0,0,0,0,0,0)], idx[(-2,0,2,0,0,0,0,0)]
e6 = [k for k in range(240) if G[k][a] == G[k][b] == 0]
edges = {(0,1),(0,2),(0,3),(3,4)}; chosen = []
def bt(n):  # reversed candidate order vs exact_d5.py
    if n == 5: return list(chosen)
    for c in reversed(e6):
        if c not in chosen and all(
                G[c][chosen[m]] == (-4 if (min(m,n),max(m,n)) in edges else 0)
                for m in range(n)):
            chosen.append(c); out = bt(n+1)
            if out: return out
            chosen.pop()
simple = bt(0); seed, dq = set(simple), deque(simple)
while dq:
    v = dq.popleft()
    for s in simple:
        w = refl(v, s)
        if w not in seed: seed.add(w); dq.append(w)
assert len(seed) == 40
seen, dq = {frozenset(seed)}, deque([frozenset(seed)])
while dq:
    u = dq.popleft()
    for r in e6:
        img = frozenset(refl(i, r) for i in u)
        if img not in seen: seen.add(img); dq.append(img)
dist, dsigs = Counter(), Counter()
for S in seen:
    occ, pos = sig(sorted(S)); dist[pos] += 1; dsigs[occ] += 1
assert len(seen) == 27 and dict(dist) == {17:6, 19:1, 27:16, 34:4}
assert len(dsigs) == 8 and sorted(dsigs.values()) == [1,2,2,3,3,4,6,6]
assert dsigs[(4,0,0,0,0,0,24,0,0,0,12,0)] == 1
print("verify D5: 27, posdist", dict(sorted(dist.items())),
      "8 signatures, unique 19 signature count 1")

basis = [(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0),(-2,2,0,0,0,0,0,0),
         (0,-2,2,0,0,0,0,0),(0,0,-2,2,0,0,0,0),(0,0,0,-2,2,0,0,0),
         (0,0,0,0,-2,2,0,0),(0,0,0,0,0,-2,2,0)]
bidx = [idx[x] for x in basis]
# Coordinates by generic exact linear solve per root (Gram system).
def solve(mat, rhs):
    M = [row[:] + [rhs[i]] for i, row in enumerate(mat)]
    for c in range(8):
        p = next(r for r in range(c, 8) if M[r][c]); M[c], M[p] = M[p], M[c]
        M[c] = [x/M[c][c] for x in M[c]]
        for r in range(8):
            if r != c and M[r][c]:
                M[r] = [x - M[r][c]*y for x, y in zip(M[r], M[c])]
    return [M[i][8] for i in range(8)]
GramB = [[F(G[bidx[i]][bidx[j]], 4) for j in range(8)] for i in range(8)]
coords = []
for v in range(240):
    c = solve(GramB, [F(G[v][bidx[j]], 4) for j in range(8)])
    assert all(x.denominator == 1 for x in c); coords.append([int(x) for x in c])
assign, used, count = [-1]*8, set(), 0
def dfs(k):  # natural basis order, unlike exact_stabilizer.py
    global count
    if k == 8:
        ok = True
        for v in range(240):
            img = tuple(sum(coords[v][i]*roots[assign[i]][t]
                            for i in range(8)) for t in range(8))
            j = idx.get(img)
            if j is None or sh[j] != sh[v]: ok = False; break
        count += ok; return
    for cand in range(240):
        if cand in used or sh[cand] != sh[bidx[k]]: continue
        if any(G[cand][assign[m]] != G[bidx[k]][bidx[m]] for m in range(k)):
            continue
        assign[k] = cand; used.add(cand); dfs(k+1)
        used.remove(cand); assign[k] = -1
dfs(0)
assert count == 192
print("verify stabilizer: 192")
print("ALL EXACT CHECKS PASS")
