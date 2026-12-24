# Crew 5980 exact: 27 D5 subsystems vs 27 weight lines. Fractions only.
import sys, itertools as it
from collections import Counter, deque, defaultdict
from fractions import Fraction as F
sys.path.insert(0, '/home/hatch/workspace/theory/staircase-data')
from exact_common import roots, GRAM, signature, reflect, index, proj_key

a, b = index[(2,2,0,0,0,0,0,0)], index[(-2,0,2,0,0,0,0,0)]
e6 = [k for k in range(240) if GRAM[k][a] == GRAM[k][b] == 0]
assert len(e6) == 72
# seed D5 exactly as exact_d5.py
adj = ["01110","10000","10000","10001","00010"]; chosen = []
def bt(n):
    if n == 5: return list(chosen)
    for c in e6:
        if c not in chosen and all(GRAM[c][chosen[m]] ==
                (-4 if adj[n][m] == "1" else 0) for m in range(n)):
            chosen.append(c); out = bt(n+1)
            if out: return out
            chosen.pop()
simple = bt(0)
def bfs(start, step):
    seen, dq = {start}, deque([start])
    while dq:
        for w in step(dq.popleft()):
            if w not in seen: seen.add(w); dq.append(w)
    return seen
seed = bfs(simple[0], lambda v: [reflect(v,s) for s in simple])
assert len(seed) == 40
D5s = sorted(bfs(frozenset(seed), lambda u: [frozenset(reflect(i,r) for i in u) for r in e6]),
             key=lambda s: sorted(s))
assert len(D5s) == 27 and all(len(s) == 40 for s in D5s)
print("D5 subsystems", len(D5s), "positions", dict(sorted(Counter(signature(sorted(s))[1] for s in D5s).items())))

def nullspace(rows):  # exact rational nullspace of integer rows (8 cols)
    M = [[F(x) for x in r] for r in rows]; piv = []; r0 = 0
    for c in range(8):
        p = next((i for i in range(r0, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r0], M[p] = M[p], M[r0]
        d = M[r0][c]; M[r0] = [x/d for x in M[r0]]
        for i in range(len(M)):
            if i != r0 and M[i][c] != 0:
                f = M[i][c]; M[i] = [x - f*y for x, y in zip(M[i], M[r0])]
        piv.append(c); r0 += 1
    free = [c for c in range(8) if c not in piv]; out = []
    for fc in free:
        v = [F(0)]*8; v[fc] = F(1)
        for i, pc in enumerate(piv): v[pc] = -M[i][fc]
        out.append(tuple(v))
    return out

# H1 complement direction: orthogonal to D5 roots + A2 roots a,b
dirs = []
for S in D5s:
    ns = nullspace([roots[i] for i in sorted(S)] + [roots[a], roots[b]])
    assert len(ns) == 1, len(ns)
    dirs.append(ns[0])
def dot(u, v): return sum(x*y for x, y in zip(u, v))
# canonical line key: scale to primitive integer tuple, sign canonical
def line_key(v):
    from math import gcd
    den = 1
    for x in v: den = den*x.denominator//gcd(den, x.denominator)
    w = [int(x*den) for x in v]; g = 0
    for x in w: g = gcd(g, abs(x))
    w = tuple(x//g for x in w)
    if next(x for x in w if x) < 0: w = tuple(-x for x in w)
    return w
lines = [line_key(v) for v in dirs]
print("H1 distinct complement lines", len(set(lines)), "of 27")
# minuscule pairing: dot(dir, root)/|dir|^2 ratios in {0,+-c}; check scaled: 2<w,alpha>/<alpha,alpha>
pairvals = Counter()
for v in dirs:
    vals = {dot(v, tuple(F(x,2) for x in roots[k])) for k in e6}  # roots/2 = actual roots
    pairvals[tuple(sorted(vals))] += 1
print("H1 pairing value sets (dir . actual E6 root):", {str(k): v for k, v in pairvals.items()})
# normalize dirs to weight scale: w = dir * t s.t. max pairing =1 ; check |w|^2
ws = []
for v in dirs:
    mx = max(abs(dot(v, tuple(F(x,2) for x in roots[k]))) for k in e6)
    ws.append(tuple(x/mx for x in v))
print("H1 |w|^2 values", Counter(dot(w, w) for w in ws))
print("H1 pairing counts per w", Counter(tuple(sorted(Counter(
    dot(w, tuple(F(x,2) for x in roots[k])) for k in e6).items())) for w in ws))

# H2 pairs
pairmap = defaultdict(Counter); ipdist = Counter(); interdist = Counter()
for i, j in it.combinations(range(27), 2):
    ip = dot(ws[i], ws[j]); inter = len(D5s[i] & D5s[j])
    pairmap[ip*ip][inter] += 1; ipdist[ip] += 1; interdist[inter] += 1
print("H2 signed inner products (canonical sign) ", dict(sorted(ipdist.items())))
print("H2 |intersection| dist", dict(sorted(interdist.items())))
print("H2 squared-ip -> intersection sizes", {str(k): dict(v) for k, v in sorted(pairmap.items())})
print("H2 deterministic:", all(len(v) == 1 for v in pairmap.values()))

# H3 cubic triples: sign choices s_i w_i+s_j w_j+s_k w_k=0
cubic = []
for i, j, k in it.combinations(range(27), 3):
    for sj, sk in it.product((1,-1), repeat=2):
        if all(ws[i][t] + sj*ws[j][t] + sk*ws[k][t] == 0 for t in range(8)):
            cubic.append((i, j, k, sj, sk))
trip_inter = Counter(len(D5s[i] & D5s[j] & D5s[k]) for i, j, k, _, _ in cubic)
all_trip_inter = Counter(len(D5s[i] & D5s[j] & D5s[k]) for i, j, k in it.combinations(range(27), 3))
print("H3 cubic sign-triples (lines, first sign +)", len(cubic))
print("H3 cubic triple-intersection sizes", dict(trip_inter))
print("H3 all triple-intersection sizes", dict(sorted(all_trip_inter.items())))
# each line in how many cubic triples
print("H3 cubic triples per line", Counter(Counter(x for t in cubic for x in t[:3]).values()))

# H4 unique 19-pos
pos = [signature(sorted(s))[1] for s in D5s]
u = pos.index(19)
print("H4 unique 19-pos index", u, "line", lines[u], "w", ws[u])
print("H4 its signed ips to others", dict(sorted(Counter(dot(ws[u], ws[j]) for j in range(27) if j != u).items())))
# projection-relative: P coords of w (x_k + phi x_{k+4}); report |coeffs| pattern vs others
def pcoeff(w): return tuple((w[k], w[k+4]) for k in range(3))
print("H4 P-coeffs unique", pcoeff(ws[u]))
print("H4 sum |P coeffs| dist", dict(sorted(Counter(sum(abs(x) for pair in pcoeff(w) for x in pair) for w in ws).items())))
print("H4 unique sum|P|", sum(abs(x) for pair in pcoeff(ws[u]) for x in pair))
# complement (perpendicular) energy: coords 3,7
print("H4 perp |w3|+|w7| dist", dict(sorted(Counter(abs(w[3])+abs(w[7]) for w in ws).items())),
      "unique", abs(ws[u][3])+abs(ws[u][7]))

# H5 adjacency classes by squared ip, exact commute check
classes = sorted(pairmap.keys())
mats = []
for c in classes:
    mats.append([[1 if i != j and dot(ws[i], ws[j])**2 == c else 0 for j in range(27)] for i in range(27)])
def mm(A, B): return [[sum(A[i][k]*B[k][j] for k in range(27)) for j in range(27)] for i in range(27)]
print("H5 classes", [str(c) for c in classes], "degrees", [sum(m[0]) for m in mats],
      "all commute", all(mm(mats[i], mats[j]) == mm(mats[j], mats[i])
                         for i in range(len(mats)) for j in range(len(mats))))
# stabilizer: permutations of D5s induced by E6 root reflections; orbit/stabilizer sizes
def perm_of(r):
    m = {s: i for i, s in enumerate(D5s)}
    return tuple(m[frozenset(reflect(i, r) for i in s)] for s in D5s)
perms = [perm_of(r) for r in e6]
print("H5 reflection perms distinct", len(set(perms)), "fixed D5s per reflection",
      Counter(sum(1 for i in range(27) if p[i] == i) for p in perms))
# Casimir note: Sym2 dims exact
print("Casimir dims Sym2(27)=", 27*28//2, "=27+351?", 27+351, "E7 Sym2(56)=", 56*57//2, 133+1463)
print("ALL EXACT CHECKS DONE")
