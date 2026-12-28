#!/usr/bin/env python3
"""Independent verifier for the E8-E6 association scheme package.

Shares no code with generate_certificate.py:
  roots re-derived from the E8 lattice definition by bounded
  enumeration (x2-scaled: equal coordinate parity, coordinate sum
  divisible by 4, norm^2 = 8);
  vertices rebuilt from certificate A2 simples, completeness by
  enumerating every A2 subsystem independently;
  intersection numbers recounted by bitset popcounts over ALL
  ordered pairs (generator used representatives + orbitals);
  spectral/Krein/fusion claims checked by exact algebra
  identities from the certificate tables;
  Weyl orbitals by BFS from certificate simples after checking
  their Gram graph is the E8 Dynkin diagram.
Exact integer/rational arithmetic only; standard library only.
Usage: python3 verify_independent.py [certificate.json]
"""
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert_path = Path(sys.argv[1]) if len(sys.argv) > 1 else \
    HERE / "certificate.json"
cert = json.loads(cert_path.read_text())
checks = []


def check(name, ok):
    checks.append(name)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
    if not ok:
        print(f"{len(checks) - 1}/{len(checks)} PASS before failure")
        sys.exit(1)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


n = 1120
# ---- cheap algebra checks first (adversarial corruptions of the
# tables must fail here, before any exhaustive recount) ----
check("schema and relation names",
      cert.get("schema") == "e8-e6-association-scheme/1"
      and cert["relation_names"] == ["I(E6)", "D5", "D4", "A4", "A2+A2"]
      and cert["relation_sizes"] == [72, 40, 24, 20, 12])
val = cert["valencies"]
p = cert["intersection_numbers[k][i][j]"]
check("valencies sum to 1120, p^(0) diagonal",
      sum(val) == n and val[0] == 1
      and p[0] == [[val[i] if i == j else 0 for j in range(5)]
                   for i in range(5)])
check("pair counts = valency * 1120",
      cert["pair_counts_ordered"] == [v * n for v in val]
      and cert["pair_counts_unordered_distinct"]
      == [val[k] * n // 2 for k in range(1, 5)]
      and sum(cert["pair_counts_unordered_distinct"]) == 626640)
check("intersection-number identities (symmetry, row sums, "
      "triple counts)",
      all(p[k][i][j] == p[k][j][i]
          and p[k][i][0] == (1 if i == k else 0)
          for k in range(5) for i in range(5) for j in range(5))
      and all(sum(p[k][i][j] for j in range(5)) == val[i]
              for k in range(5) for i in range(5))
      and all(val[k] * p[k][i][j] == val[i] * p[i][k][j]
              for k in range(5) for i in range(5) for j in range(5))
      and all(sum(val[k] * p[k][i][j] for k in range(5))
              == val[i] * val[j]
              for i in range(5) for j in range(5)))
eigen = cert["eigenmatrix_P[i][t]"]
mult = cert["multiplicities"]
check("eigenmatrix algebra and orthogonality, multiplicities "
      "sum to 1120",
      sum(mult) == n and len({tuple(r) for r in eigen}) == 5
      and eigen[0] == val
      and all(sum(p[k][i][j] * eigen[t][k] for k in range(5))
              == eigen[t][i] * eigen[t][j]
              for t in range(5) for i in range(5) for j in range(5))
      and all(sum(mult[t] * eigen[t][i] * eigen[t][j]
                  for t in range(5))
              == (n * val[i] if i == j else 0)
              for i in range(5) for j in range(5)))
Q = [[Fraction(cert["second_eigenmatrix_Q[t][i]"][t][i])
      for i in range(5)] for t in range(5)]
check("second eigenmatrix Q[t][i] = m_i P[i][t] / v_t",
      all(Q[t][i] == Fraction(mult[i] * eigen[i][t], val[t])
          for t in range(5) for i in range(5)))


def solve_lin(A, b):
    M = [list(A[i]) + [b[i]] for i in range(5)]
    for c in range(5):
        piv = next((r for r in range(c, 5) if M[r][c]), None)
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        d = M[c][c]
        M[c] = [x / d for x in M[c]]
        for r in range(5):
            if r != c and M[r][c]:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][5] for i in range(5)]


krein_ok = True
for i in range(5):
    for j in range(5):
        q = solve_lin(Q, [Q[t][i] * Q[t][j] for t in range(5)])
        claimed = [Fraction(cert["krein_q[i][j][k]"][i][j][k])
                   for k in range(5)]
        if q != claimed or any(x < 0 for x in q):
            krein_ok = False
check("Krein parameters exact and nonnegative", krein_ok)
check("Krein zero pattern",
      cert["krein_zeros_nontrivial"] ==
      [[i, j, k] for i in range(5) for j in range(5)
       for k in range(5)
       if Fraction(cert["krein_q[i][j][k]"][i][j][k]) == 0
       and i != 0 and j != 0])


def partitions(s):
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for part in partitions(rest):
        yield [[first]] + part
        for i in range(len(part)):
            yield part[:i] + [sorted([first] + part[i])] + part[i + 1:]


valid = []
for part in partitions([1, 2, 3, 4]):
    blocks = [[0]] + part
    if all(len({sum(p[k][i][j] for i in B for j in C)
                for k in D}) == 1
           for B in blocks for C in blocks for D in blocks):
        valid.append(sorted(sorted(b) for b in part))
check("fusion classification (all 15 partitions)",
      sorted(valid) == sorted(cert["valid_fusions_of_R1_R2_R3_R4"])
      and cert["fusion_13_24"]["eigenmatrix"]
      == [[1, 729, 390], [1, 9, -10], [1, -27, 26]]
      and cert["fusion_13_24"]["multiplicities"] == [1, 819, 300])
check("D5 graph spectrum field",
      cert["d5_graph_spectrum"] == [[81, 1], [33, 35], [21, 84],
                                     [-3, 1000]]
      and [eigen[t][1] for t in range(5)] == [81, 33, 21, -3, -3]
      and mult[3] + mult[4] == 1000)
check("fusion blocks/valencies and automorphism arithmetic fields",
      cert["fusion_13_24"]["blocks"] == [[1, 3], [2, 4]]
      and cert["fusion_13_24"]["valencies"]
      == [val[1] + val[3], val[2] + val[4]]
      and cert["automorphism_scope"]["order_W_E8_imported"]
      == 696729600
      and cert["automorphism_scope"]
      ["point_stabilizer_order_in_W_E8"] == 696729600 // n)
check("orbital size fields consistent with pair counts",
      cert["vertex_orbit"] == n
      and cert["pair_orbits"] == cert["pair_counts_ordered"][1:])

# ---- roots from the lattice definition ----
roots = sorted(v for v in product(range(-2, 3), repeat=8)
               if dot(v, v) == 8
               and len({x % 2 for x in v}) == 1
               and sum(v) % 4 == 0)
check("240 lattice roots", len(roots) == 240)
check("certificate roots = lattice roots",
      [list(r) for r in roots] == cert["roots_x2"])
idx = {r: i for i, r in enumerate(roots)}


def closure(simples):
    seen = set(simples)
    stack = list(simples)
    while stack:
        x = stack.pop()
        for s in simples:
            c = dot(x, s) // 4
            y = tuple(x[t] - c * s[t] for t in range(8))
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return frozenset(seen)


verts = []
for pair in cert["a2_simples_per_vertex"]:
    a, b = tuple(pair[0]), tuple(pair[1])
    if a not in idx or b not in idx or dot(a, b) != -4:
        check("A2 simples valid", False)
    a2 = closure([a, b])
    if len(a2) != 6:
        check("A2 closure has 6 roots", False)
    verts.append(frozenset(
        i for i, r in enumerate(roots)
        if all(dot(r, t) == 0 for t in a2)))
check("1120 vertices, 72 roots each, all distinct",
      len(verts) == n and all(len(v) == 72 for v in verts)
      and len(set(verts)) == n)
all_a2 = set()
for i, a in enumerate(roots):
    for b in roots[i + 1:]:
        if dot(a, b) == -4:
            all_a2.add(frozenset(closure([a, b])))
check("1120 A2 subsystems total (completeness)", len(all_a2) == 1120)
all_e6 = {frozenset(i for i, r in enumerate(roots)
                    if all(dot(r, t) == 0 for t in a2))
          for a2 in all_a2}
check("certificate vertices = all E6 centralizers",
      set(verts) == all_e6 and len(all_e6) == n)

masks = []
for v in verts:
    m = 0
    for i in v:
        m |= 1 << i
    masks.append(m)
size_to_rel = {72: 0, 40: 1, 24: 2, 20: 3, 12: 4}
rel = [[0] * n for _ in range(n)]
census = Counter()
distinct = {s: set() for s in size_to_rel}
for x in range(n):
    for y in range(n):
        inter = masks[x] & masks[y]
        s = inter.bit_count()
        census[s] += 1
        if s not in size_to_rel:
            check("intersection sizes in {72,40,24,20,12}", False)
        rel[x][y] = size_to_rel[s]
        if x < y:
            distinct[s].add(inter)
distinct[72] = set(masks)
check("intersection size census (ordered)",
      {str(k): census[k] for k in sorted(census)}
      == cert["intersection_size_census_ordered"])
check("distinct intersection counts",
      all(len(distinct[s]) ==
          cert["distinct_intersections"][str(s)]["distinct_sets"]
          for s in size_to_rel))
check("relations symmetric, diagonal R0, valencies everywhere",
      all(rel[x][y] == rel[y][x] for x in range(n) for y in range(n))
      and all(rel[x][x] == 0 for x in range(n))
      and all([rel[x].count(k) for k in range(5)] == val
              for x in range(n)))

# representative type: components (adjacency-list BFS), exact rank,
# reflection closure. Every other intersection in the relation is
# W(E8)-conjugate to the representative (orbital check below), so
# representative type is the type of the whole relation; the
# generator additionally component-checked every distinct set.
reps = {}
for y in range(n):
    reps.setdefault(rel[0][y], y)


def component_sizes(root_idx):
    rs = [roots[i] for i in root_idx]
    unseen = set(rs)
    comps = []
    while unseen:
        stack = [unseen.pop()]
        size = 0
        while stack:
            cur = stack.pop()
            size += 1
            for t in list(unseen):
                if dot(cur, t) != 0:
                    unseen.discard(t)
                    stack.append(t)
        comps.append(size)
    return sorted(comps)


def rank_of(vecs):
    mat = [[Fraction(x) for x in v] for v in vecs]
    r = 0
    for c in range(8):
        piv = next((i for i in range(r, len(mat)) if mat[i][c]), None)
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        d = mat[r][c]
        mat[r] = [x / d for x in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c]:
                f = mat[i][c]
                mat[i] = [x - f * y for x, y in zip(mat[i], mat[r])]
        r += 1
    return r


type_ok = True
for k in range(5):
    inter = verts[0] & verts[reps[k]]
    members = [roots[i] for i in inter]
    if component_sizes(inter) != \
            cert["relation_component_sizes"][k]:
        type_ok = False
    if rank_of(members) != cert["relation_ranks"][k]:
        type_ok = False
    member_set = set(members)
    for a in members:
        for b in members:
            c = dot(b, a) // 4
            if tuple(b[t] - c * a[t] for t in range(8)) \
                    not in member_set:
                type_ok = False
check("representative intersection types E6/D5/D4/A4/A2+A2 "
      "(components, rank, reflection closure)", type_ok)

# D5 incidence by direct containment count
d5_sets = distinct[40]
contain = Counter()
for d in d5_sets:
    contain[sum(1 for mx in masks if d & mx == d)] += 1
per_vertex = Counter()
for x in range(n):
    per_vertex[sum(1 for d in d5_sets if d & masks[x] == d)] += 1
check("D5 incidence 7560 / 27 per E6 / 4 E6 per D5 / 30240 flags",
      len(d5_sets) == cert["d5_incidence"]["distinct_d5"] == 7560
      and contain == {cert["d5_incidence"]["e6_per_d5"]: 7560}
      and per_vertex == {cert["d5_incidence"]["d5_per_e6"]: n}
      and cert["d5_incidence"]["flags"] == 30240
      and cert["d5_incidence"]["d5_per_e6"] * n
      == cert["d5_incidence"]["flags"])

# primitivity: relation graphs connected (BFS)
nbr = [[0] * n for _ in range(5)]
for x in range(n):
    for y in range(n):
        nbr[rel[x][y]][x] |= 1 << y
connected = []
for t in range(1, 5):
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        m = nbr[t][x]
        while m:
            b = m & -m
            y = b.bit_length() - 1
            if y not in seen:
                seen.add(y)
                stack.append(y)
            m ^= b
    connected.append(len(seen) == n)
check("primitive: all nontrivial relation graphs connected",
      connected == [True] * 4
      and cert["primitive"] is True
      and cert["relation_graphs_connected"] == connected)

# Weyl simples, invariance, orbitals
simples = [tuple(s) for s in cert["weyl_simples"]]
check("8 Weyl simples are roots with E8 Dynkin Gram graph",
      len(simples) == 8 and all(s in idx for s in simples)
      and sorted(sum(1 for t in simples
                     if t != s and dot(s, t) == -4)
                 for s in simples) == [1, 1, 1, 2, 2, 2, 2, 3]
      and all(dot(a, b) in (8, -4, 0)
              for a in simples for b in simples))
vindex = {v: i for i, v in enumerate(verts)}
vperm = []
for s in simples:
    perm = []
    for r in roots:
        c = dot(r, s) // 4
        perm.append(idx[tuple(r[t] - c * s[t] for t in range(8))])
    vperm.append([vindex[frozenset(perm[i] for i in v)]
                  for v in verts])
check("reflections permute vertices and preserve relations",
      all(rel[vp[x]][vp[y]] == rel[x][y]
          for vp in vperm for x in (0, 1, 500, 1119)
          for y in range(n)))


def orbit(start, gens):
    seen = {start}
    stack = [start]
    while stack:
        cur = stack.pop()
        for g in gens:
            nxt = g(cur)
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return len(seen)


check("vertex orbit 1120 (transitive)",
      orbit(0, [lambda x, vp=vp: vp[x] for vp in vperm]) == n)
pair_orbits = [orbit((0, reps[k]),
                     [lambda pr, vp=vp: (vp[pr[0]], vp[pr[1]])
                      for vp in vperm])
               for k in range(1, 5)]
check("pair orbits = relation sizes (Schurian orbitals)",
      pair_orbits == cert["pair_orbits"])

# exhaustive intersection numbers: all ordered pairs, i <= j
# (the i > j counts follow from p symmetry checked above and
# count_{x,y}(i,j) = count_{y,x}(j,i))
ok = True
for x in range(n):
    Nx = nbr[0][x], nbr[1][x], nbr[2][x], nbr[3][x], nbr[4][x]
    row = rel[x]
    for y in range(n):
        pk = p[row[y]]
        for i in range(5):
            nxi = Nx[i]
            pki = pk[i]
            for j in range(i, 5):
                if (nxi & nbr[j][y]).bit_count() != pki[j]:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            break
    if not ok:
        break
check("intersection numbers constant, all 1254400 ordered pairs",
      ok)
print(f"ALL CHECKS PASS ({len(checks)}/{len(checks)})")
