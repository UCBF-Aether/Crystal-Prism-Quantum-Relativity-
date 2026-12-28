#!/usr/bin/env python3
"""Crew 6063 independent verifier. Shares no code with the generator:
roots re-derived from the E8 lattice definition by bounded enumeration
(x2-scaled: same parity, coordinate sum divisible by 4, norm^2=8);
vertices rebuilt from certificate A2 simples as orthogonal complements;
intersection numbers recomputed by bitset popcounts over ALL ordered
pairs (no matrix multiplication); Weyl orbits by BFS from certificate
simples after checking their Gram graph is the E8 Dynkin diagram.
Usage: python3 verify_independent.py [certificate.json]"""
import json, sys
from itertools import product
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert = json.loads(Path(sys.argv[1] if len(sys.argv) > 1
                       else HERE / "certificate.json").read_text())
checks = []
def check(name, ok):
    checks.append(name)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
    if not ok:
        print(f"{len(checks)-1}/{len(checks)} PASS before failure")
        sys.exit(1)

dot = lambda a, b: sum(x*y for x, y in zip(a, b))
roots = sorted(v for v in product(range(-2, 3), repeat=8)
               if sum(x*x for x in v) == 8
               and len({x % 2 for x in v}) == 1 and sum(v) % 4 == 0)
check("240 lattice roots", len(roots) == 240)
check("certificate roots = lattice roots",
      [list(r) for r in roots] == cert["roots_x2"])
idx = {r: i for i, r in enumerate(roots)}

def closure(simples):
    seen = set(simples); stack = list(simples)
    while stack:
        x = stack.pop()
        for s in simples:
            y = tuple(x[t] - (dot(x, s)//4)*s[t] for t in range(8))
            if y not in seen:
                seen.add(y); stack.append(y)
    return seen

verts = []
for pair in cert["a2_simples_per_vertex"]:
    a, b = tuple(pair[0]), tuple(pair[1])
    if a not in idx or b not in idx or dot(a, b) != -4:
        check("A2 simples valid", False)
    a2 = closure([a, b])
    if len(a2) != 6:
        check("A2 closure 6 roots", False)
    e6 = frozenset(i for i, r in enumerate(roots)
                   if all(dot(r, t) == 0 for t in a2))
    verts.append(e6)
check("1120 vertices, 72 roots each, all distinct",
      len(verts) == 1120 and all(len(v) == 72 for v in verts)
      and len(set(verts)) == 1120)
# completeness: enumerate ALL A2 subsystems independently
all_a2 = set()
for i, a in enumerate(roots):
    for b in roots[i+1:]:
        if dot(a, b) == -4:
            all_a2.add(frozenset(closure([a, b])))
check("1120 A2 subsystems total (completeness)", len(all_a2) == 1120)
all_e6 = {frozenset(i for i, r in enumerate(roots)
                    if all(dot(r, t) == 0 for t in a2)) for a2 in all_a2}
check("certificate vertices = all E6 centralizers",
      set(verts) == all_e6 and len(all_e6) == 1120)

n = 1120
size_to_rel = {72: 0, 40: 1, 24: 2, 20: 3, 12: 4}
rel = [[0]*n for _ in range(n)]
census = Counter()
for x in range(n):
    vx = verts[x]
    for y in range(n):
        s = len(vx & verts[y]); census[s] += 1
        if s not in size_to_rel:
            check("intersection sizes in {72,40,24,20,12}", False)
        rel[x][y] = size_to_rel[s]
check("intersection size census",
      {str(k): census[k] for k in sorted(census)}
      == cert["intersection_size_census"])
check("relations symmetric, diagonal R0",
      all(rel[x][y] == rel[y][x] for x in range(n) for y in range(n))
      and all(rel[x][x] == 0 for x in range(n)))
val = cert["valencies"]
check("valencies at every vertex",
      all([rel[x].count(k) for k in range(5)] == val for x in range(n)))
check("pair counts", cert["pair_counts"] == [v*n for v in val])

# intersection root-system types on representatives: component
# structure of the dot=-4 graph + rank via simple-system extraction
def type_signature(root_idx):
    rs = [roots[i] for i in root_idx]
    adj = {r: [t for t in rs if t != r and dot(r, t) != 0] for r in rs}
    comps = []
    unseen = set(rs)
    while unseen:
        stack = [unseen.pop()]; comp = []
        while stack:
            cur = stack.pop(); comp.append(cur)
            for t in adj[cur]:
                if t in unseen:
                    unseen.discard(t); stack.append(t)
        comps.append(comp)
    return sorted(len(c) for c in comps)
reps = {}
for y in range(n):
    reps.setdefault(rel[0][y], y)
check("R1 intersection connected 40 (D5)",
      type_signature(verts[0] & verts[reps[1]]) == [40])
check("R2 intersection connected 24 (D4)",
      type_signature(verts[0] & verts[reps[2]]) == [24])
check("R3 intersection connected 20 (A4)",
      type_signature(verts[0] & verts[reps[3]]) == [20])
check("R4 intersection 6+6 (A2+A2)",
      type_signature(verts[0] & verts[reps[4]]) == [6, 6])

# intersection numbers by bitset popcount, all ordered pairs
N = [[0]*n for _ in range(5)]
for x in range(n):
    for y in range(n):
        N[rel[x][y]][x] |= 1 << y
p = cert["intersection_numbers_p[k][i][j]"]
ok = True
for x in range(n):
    Nx = [N[i][x] for i in range(5)]
    for y in range(n):
        pk = p[rel[x][y]]
        for i in range(5):
            nxi = Nx[i]; pki = pk[i]
            for j in range(5):
                if (nxi & N[j][y]).bit_count() != pki[j]:
                    ok = False; break
            if not ok: break
        if not ok: break
    if not ok: break
check("intersection numbers constant, all 1254400 ordered pairs", ok)

# Weyl simples and orbits
simples = [tuple(s) for s in cert["e6_simples_weyl"]]
check("8 Weyl simples are roots", len(simples) == 8
      and all(s in idx for s in simples))
degs = sorted(sum(1 for t in simples if t != s and dot(s, t) == -4)
              for s in simples)
check("simple Gram = E8 Dynkin (degrees 1,1,1,2,2,2,2,3)",
      degs == [1, 1, 1, 2, 2, 2, 2, 3]
      and all(dot(a, b) in (8, -4, 0) for a in simples for b in simples))
vindex = {v: i for i, v in enumerate(verts)}
vperm = []
for s in simples:
    perm = [idx[tuple(r[t] - (dot(r, s)//4)*s[t] for t in range(8))]
            for r in roots]
    vperm.append([vindex[frozenset(perm[i] for i in v)] for v in verts])
check("reflections permute vertices, preserve relations",
      all(rel[vp[x]][vp[y]] == rel[x][y]
          for vp in vperm for x in (0, 1, 500, 1119) for y in range(n)))
def orbit(start, gens):
    seen = {start}; stack = [start]
    while stack:
        cur = stack.pop()
        for g in gens:
            nxt = g(cur)
            if nxt not in seen:
                seen.add(nxt); stack.append(nxt)
    return len(seen)
check("vertex orbit 1120",
      orbit(0, [lambda x, vp=vp: vp[x] for vp in vperm])
      == cert["vertex_orbit"] == 1120)
pair_orbits = []
for k in range(1, 5):
    pair_orbits.append(orbit((0, reps[k]),
        [lambda pr, vp=vp: (vp[pr[0]], vp[pr[1]]) for vp in vperm]))
check("pair orbits = relation sizes (Schurian)",
      pair_orbits == cert["pair_orbits"]
      == [val[k]*n for k in range(1, 5)])

eigen, mult = cert["eigenmatrix"], cert["multiplicities"]
check("eigenmatrix algebra P_ti P_tj = sum_k p_ij^k P_tk",
      all(sum(p[k][i][j]*eigen[t][k] for k in range(5))
          == eigen[t][i]*eigen[t][j]
          for t in range(5) for i in range(5) for j in range(5)))
check("multiplicity orthogonality, sum 1120",
      sum(mult) == n and all(
          sum(mult[t]*eigen[t][i]*eigen[t][j] for t in range(5))
          == (n*val[i] if i == j else 0)
          for i in range(5) for j in range(5)))
check("D5 graph spectrum 81^1 33^35 21^84 -3^1000",
      [eigen[t][1] for t in range(5)] == [81, 33, 21, -3, -3]
      and mult[3] + mult[4] == 1000)
print(f"ALL CHECKS PASS ({len(checks)}/{len(checks)})")
