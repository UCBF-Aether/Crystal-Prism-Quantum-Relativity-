#!/usr/bin/env python3
"""Crew 6063 generator: E6 centralizer association scheme.
Roots by the standard construction (x2 scaled): 112 roots
(+-2,+-2,0^6 permutations) + 128 roots (+-1^8, even # of minus).
A2 subsystems from root pairs with dot=-4, reflection closure.
E6 centralizer = roots orthogonal to the whole A2. Relations by
intersection size; intersection numbers by exact integer matrix
products (float64 BLAS, values <1120 so exact, rounded+asserted).
Weyl simples found algorithmically from a generic height vector.
"""
import json, hashlib
from itertools import combinations, product
from collections import Counter
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
dot = lambda a, b: sum(x*y for x, y in zip(a, b))

roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0]*8; v[i] = si; v[j] = sj; roots.append(tuple(v))
for signs in product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0:
        roots.append(signs)
roots = sorted(set(roots)); assert len(roots) == 240
idx = {r: i for i, r in enumerate(roots)}

def closure(simples):
    seen = set(simples); stack = list(simples)
    while stack:
        x = stack.pop()
        for s in simples:
            y = tuple(x[t] - (dot(x, s)//4)*s[t] for t in range(8))
            if y not in seen:
                seen.add(y); stack.append(y)
    return frozenset(seen)

a2_sets = {}
for a, b in combinations(roots, 2):
    if dot(a, b) == -4:
        s = closure([a, b])
        if len(s) == 6 and s not in a2_sets:
            a2_sets[s] = (a, b)
assert len(a2_sets) == 1120, len(a2_sets)

verts = []  # (a2 simples, e6 root index frozenset)
seen_e6 = set()
for s, simples in a2_sets.items():
    e6 = frozenset(i for i, r in enumerate(roots)
                   if all(dot(r, t) == 0 for t in s))
    assert len(e6) == 72
    assert e6 not in seen_e6; seen_e6.add(e6)
    verts.append((simples, e6))
verts.sort(key=lambda ve: sorted(ve[1]))
n = len(verts); assert n == 1120

size_to_rel = {72: 0, 40: 1, 24: 2, 20: 3, 12: 4}
rel = np.zeros((n, n), dtype=np.int8)
inter_census = Counter()
for x in range(n):
    ex = verts[x][1]
    for y in range(n):
        s = len(ex & verts[y][1]); inter_census[s] += 1
        rel[x, y] = size_to_rel[s]
valencies = [int((rel[0] == k).sum()) for k in range(5)]
assert all([int((rel[x] == k).sum()) for k in range(5)] == valencies
           for x in range(n))

A = [(rel == k).astype(np.float64) for k in range(5)]
# p[k][i][j]: for (x,y) in Rk, #{z: (x,z) in Ri, (z,y) in Rj}
p = [[[None]*5 for _ in range(5)] for _ in range(5)]
for i in range(5):
    for j in range(5):
        M = A[i] @ A[j]
        Mr = np.rint(M)
        assert np.abs(M - Mr).max() < 1e-6
        for k in range(5):
            vals = Mr[rel == k]
            assert (vals == vals.flat[0]).all(), (i, j, k)
            p[k][i][j] = int(vals.flat[0])

# Weyl simples: positive roots wrt generic height, indecomposable ones
h = (1, 2, 4, 8, 16, 32, 64, 128)
pos = [r for r in roots if dot(r, h) > 0]
assert len(pos) == 120
posset = set(pos)
simples = []
for r in pos:
    if not any(tuple(r[t]-q[t] for t in range(8)) in posset
               for q in pos if q != r):
        simples.append(r)
assert len(simples) == 8, simples
# order simples so Gram is a path with one branch: use graph structure
adj = {s: [t for t in simples if t != s and dot(s, t) == -4]
       for s in simples}
assert sorted(len(v) for v in adj.values()) == [1, 1, 1, 2, 2, 2, 2, 3]

def reflect_perm(s):
    return [idx[tuple(r[t] - (dot(r, s)//4)*s[t] for t in range(8))]
            for r in roots]
perms = [reflect_perm(s) for s in simples]
e6_index = {ve[1]: i for i, ve in enumerate(verts)}
vperm = []
for perm in perms:
    vp = []
    for _, e6 in verts:
        vp.append(e6_index[frozenset(perm[i] for i in e6)])
    vperm.append(vp)

def orbit(start, gens):
    seen = {start}; stack = [start]
    while stack:
        cur = stack.pop()
        for g in gens:
            nxt = g(cur)
            if nxt not in seen:
                seen.add(nxt); stack.append(nxt)
    return seen

v_orbit = len(orbit(0, [lambda x, vp=vp: vp[x] for vp in vperm]))
pair_orbits = []
for k in range(1, 5):
    y0 = int(np.argmax(rel[0] == k))
    gens = [lambda pr, vp=vp: (vp[pr[0]], vp[pr[1]]) for vp in vperm]
    pair_orbits.append(len(orbit((0, y0), gens)))

eigen = [[1, 81, 270, 648, 120], [1, 33, 30, -24, -40],
         [1, 21, -30, -12, 20], [1, -3, -6, 12, -4],
         [1, -3, 18, -24, 8]]
mult = [1, 35, 84, 700, 300]
# exact algebra checks: sum_j p^k_ij P[t][j] = P[t][i] P[t][k]
for t in range(5):
    for i in range(5):
        for j in range(5):
            assert sum(p[k][i][j]*eigen[t][k] for k in range(5)) == \
                eigen[t][i]*eigen[t][j], (t, i, j)
for i in range(5):
    for j in range(5):
        assert sum(mult[t]*eigen[t][i]*eigen[t][j] for t in range(5)) == \
            (n*valencies[i] if i == j else 0), (i, j)
assert sum(mult) == n

cert = {
    "crew": 6063,
    "source": "pasted external claim (ChatGPT text relayed by Cory), "
              "independently verified by this package; the 1,120 count "
              "is Douglass-Pfeiffer-Roehrle 2013, Table 5; Totaro's "
              "theorem concerns splitting degree dividing 2880 and is "
              "not cited for the flag count",
    "roots_x2": [list(r) for r in roots],
    "a2_simples_per_vertex": [[list(a), list(b)] for (a, b), _ in verts],
    "e6_simples_weyl": [list(s) for s in simples],
    "intersection_size_census": {str(k): inter_census[k]
                                 for k in sorted(inter_census)},
    "relation_sizes": [72, 40, 24, 20, 12],
    "relation_names": ["I", "D5", "D4", "A4", "A2+A2"],
    "valencies": valencies,
    "pair_counts": [v*n for v in valencies],
    "intersection_numbers_p[k][i][j]": p,
    "vertex_orbit": v_orbit,
    "pair_orbits": pair_orbits,
    "eigenmatrix": eigen,
    "multiplicities": mult,
}
out = HERE / "certificate.json"
out.write_text(json.dumps(cert, separators=(",", ":")) + "\n")
(HERE / "manifest.sha256").write_text(
    hashlib.sha256(out.read_bytes()).hexdigest() + "  certificate.json\n")
print("valencies", valencies)
print("pair_counts", cert["pair_counts"])
print("inter_census", dict(sorted(inter_census.items())))
for k in range(5):
    print(f"p^({k}) =", p[k])
print("vertex_orbit", v_orbit, "pair_orbits", pair_orbits)
print("certificate bytes", out.stat().st_size)
print("ALL GENERATOR ASSERTIONS PASS")
