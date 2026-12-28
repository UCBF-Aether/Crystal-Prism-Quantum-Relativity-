#!/usr/bin/env python3
"""Generator: rank-5 (4-class) association scheme of the 1120 E6
centralizers in E8. Python standard library only; exact integer /
rational arithmetic only (no floats in any decision).

Route (independent of verify_independent.py):
  roots by the standard construction, scaled x2;
  A2 subsystems by reflection closure of root pairs with dot -4;
  E6 centralizer = roots orthogonal to the A2;
  relations by intersection type (components of every distinct
  intersection set + exact rank of representatives);
  intersection numbers from one representative pair per relation,
  constancy then forced by W(E8) pair-orbital transitivity
  (proved by BFS orbit computation below) -- the verifier
  instead recounts all 1,254,400 ordered pairs directly;
  eigenmatrix derived from the Bose-Mesner multiplication
  operators (characteristic polynomial, rational roots, exact
  nullspaces), multiplicities from orthogonality;
  second eigenmatrix, Krein parameters, fusions, primitivity
  computed exactly from the intersection algebra.

Source credit: construction and initial tables from a pasted
external claim (ChatGPT collaboration relayed by Cory Brent,
2026-12-27), first reproduced by Crew 6063. This generator
re-derives everything from the root system.
"""
import hashlib
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
dot = lambda a, b: sum(x * y for x, y in zip(a, b))

# ---------- E8 roots, standard construction, scaled x2 ----------
roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0] * 8
        v[i] = si
        v[j] = sj
        roots.append(tuple(v))
for signs in product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0:
        roots.append(signs)
roots = sorted(set(roots))
assert len(roots) == 240 and all(dot(r, r) == 8 for r in roots)
idx = {r: i for i, r in enumerate(roots)}


def reflect(x, s):
    c = dot(x, s) // 4
    return tuple(x[t] - c * s[t] for t in range(8))


def closure(simples):
    seen = set(simples)
    stack = list(simples)
    while stack:
        x = stack.pop()
        for s in simples:
            y = reflect(x, s)
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return frozenset(seen)


# ---------- A2 subsystems and E6 centralizers ----------
a2_sets = {}
for a, b in combinations(roots, 2):
    if dot(a, b) == -4:
        s = closure([a, b])
        if len(s) == 6 and s not in a2_sets:
            a2_sets[s] = (a, b)
assert len(a2_sets) == 1120, len(a2_sets)

verts = []          # (a2 simples, e6 root-index frozenset, bitmask)
seen_e6 = set()
for s, simples in a2_sets.items():
    e6 = frozenset(i for i, r in enumerate(roots)
                   if all(dot(r, t) == 0 for t in s))
    assert len(e6) == 72
    assert e6 not in seen_e6
    seen_e6.add(e6)
    mask = 0
    for i in e6:
        mask |= 1 << i
    verts.append((simples, e6, mask))
verts.sort(key=lambda ve: sorted(ve[1]))
n = len(verts)
assert n == 1120
masks = [v[2] for v in verts]

# ---------- relations by intersection ----------
size_to_rel = {72: 0, 40: 1, 24: 2, 20: 3, 12: 4}
rel = [[0] * n for _ in range(n)]
census = Counter()
distinct = {s: set() for s in size_to_rel}
for x in range(n):
    mx = masks[x]
    for y in range(n):
        inter = mx & masks[y]
        s = inter.bit_count()
        census[s] += 1
        rel[x][y] = size_to_rel[s]   # KeyError if a new size occurs
        if x < y:
            distinct[s].add(inter)
distinct[72] = set(masks)   # diagonal intersections
valencies = [rel[0].count(k) for k in range(5)]
assert all([rel[x].count(k) for k in range(5)] == valencies
           for x in range(n)), "valencies not constant"
assert all(rel[x][y] == rel[y][x] for x in range(n) for y in range(n))
pair_counts = [v * n for v in valencies]
unordered = [pair_counts[k] // 2 for k in range(1, 5)]
assert sum(unordered) == 626640

# ---------- type classification of every distinct intersection ----
# Non-orthogonality adjacency masks over root indices.
nonorth = []
for r in roots:
    m = 0
    for i, t in enumerate(roots):
        if dot(r, t) != 0:
            m |= 1 << i
    nonorth.append(m)


def component_sizes(mask):
    comps = []
    rest = mask
    while rest:
        seed = rest & -rest
        comp = seed
        frontier = seed
        while frontier:
            nxt = 0
            f = frontier
            while f:
                b = f & -f
                nxt |= nonorth[b.bit_length() - 1]
                f ^= b
            frontier = nxt & rest & ~comp
            comp |= frontier
        comps.append(comp.bit_count())
        rest &= ~comp
    return sorted(comps)


expected_components = {72: [72], 40: [40], 24: [24], 20: [20],
                       12: [6, 6]}
type_census = {}
for s, sets in distinct.items():
    cc = Counter(tuple(component_sizes(m)) for m in sets)
    assert cc == {tuple(expected_components[s]): len(sets)}, (s, cc)
    type_census[str(s)] = {"distinct_sets": len(sets),
                           "component_sizes": expected_components[s]}
# diagonal intersections are the vertices themselves
assert component_sizes(masks[0]) == [72]


def exact_rank(vecs):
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


# representative rank + reflection closure per relation.
# (All intersections in one relation are W(E8)-conjugate by the
# orbital computation below, so representative type = every type;
# component sizes above were checked for every distinct set.)
reps = {}
for y in range(n):
    reps.setdefault(rel[0][y], y)
rep_rank = {}
for k in range(5):
    inter = masks[0] & masks[reps[k]]
    members = [roots[i] for i in range(240) if inter >> i & 1]
    rep_rank[k] = exact_rank(members)
    member_set = set(members)
    for a in members:
        for b in members:
            assert reflect(b, a) in member_set, "not reflection-closed"
assert rep_rank == {0: 6, 1: 5, 2: 4, 3: 4, 4: 4}, rep_rank
# ADE identification: a simply laced root subsystem is determined
# here by (root count, component sizes, rank):
# 72/connected/rank6 = E6; 40/connected/rank5 = D5 (A5 has 30);
# 24/connected/rank4 = D4 (A4 has 20); 20/connected/rank4 = A4;
# 12 = 6+6, each rank2 = A2+A2.

# ---------- D5 incidence layer ----------
d5_sets = distinct[40]
assert len(d5_sets) == 7560
per_e6 = Counter()
for x in range(n):
    cnt = len({masks[x] & masks[y] for y in range(n)
               if rel[x][y] == 1})
    per_e6[cnt] += 1
assert per_e6 == {27: 1120}, per_e6
# endpoints of the R1 pairs realising each D5 intersection
d5_endpoints = {}
for x in range(n):
    for y in range(x + 1, n):
        if rel[x][y] == 1:
            d5_endpoints.setdefault(masks[x] & masks[y],
                                    set()).update((x, y))
assert set(d5_endpoints) == d5_sets
e6_per_d5 = Counter(len(s) for s in d5_endpoints.values())
assert e6_per_d5 == {4: 7560}, e6_per_d5
# every E6 containing a D5 is an endpoint of an R1 pair with that
# intersection: if D5 <= E and D5 <= F with E != F then
# E cap F contains D5, and sizes force E cap F = D5 or E = F.
d5_incidence = {"distinct_d5": 7560, "d5_per_e6": 27,
                "e6_per_d5": 4, "flags": 30240}
assert 1120 * 27 == 7560 * 4 == 30240

# ---------- Weyl group orbitals ----------
h = (1, 2, 4, 8, 16, 32, 64, 128)
pos = [r for r in roots if dot(r, h) > 0]
assert len(pos) == 120
posset = set(pos)
simples = [r for r in pos
           if not any(tuple(r[t] - q[t] for t in range(8)) in posset
                      for q in pos if q != r)]
assert len(simples) == 8
degs = sorted(sum(1 for t in simples if t != s and dot(s, t) == -4)
              for s in simples)
assert degs == [1, 1, 1, 2, 2, 2, 2, 3], degs  # E8 Dynkin diagram
assert all(dot(a, b) in (8, -4, 0) for a in simples for b in simples)

e6_index = {v[1]: i for i, v in enumerate(verts)}
vperm = []
for s in simples:
    perm = [idx[reflect(r, s)] for r in roots]
    assert sorted(perm) == list(range(240))
    vperm.append([e6_index[frozenset(perm[i] for i in v[1])]
                  for v in verts])
# reflections preserve relations (checked on all pairs for x=0 and
# a spread of x; full invariance follows from root geometry, and
# the verifier checks its own spread independently)
for vp in vperm:
    for x in (0, 1, 2, 500, 1119):
        assert all(rel[vp[x]][vp[y]] == rel[x][y] for y in range(n))


def vertex_orbit_size(start):
    seen = {start}
    stack = [start]
    while stack:
        cur = stack.pop()
        for vp in vperm:
            nxt = vp[cur]
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return len(seen)


def pair_orbit_size(x0, y0):
    start = x0 * n + y0
    seen = {start}
    stack = [start]
    while stack:
        cur = stack.pop()
        x, y = divmod(cur, n)
        for vp in vperm:
            nxt = vp[x] * n + vp[y]
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return len(seen)


vertex_orbit = vertex_orbit_size(0)
assert vertex_orbit == 1120
pair_orbits = [pair_orbit_size(0, reps[k]) for k in range(1, 5)]
assert pair_orbits == pair_counts[1:], pair_orbits
# Hence: each relation is one W(E8) orbital (Schurian), and
# intersection numbers are constant on each relation: if
# (x,y),(x',y') in R_k, some w in W(E8) sends (x,y) to (x',y'),
# bijecting the counted z's. The verifier recounts exhaustively.

# ---------- intersection numbers from representatives ----------
nbr = [[0] * n for _ in range(5)]   # nbr[i][x] = bitmask of R_i(x)
for x in range(n):
    for y in range(n):
        nbr[rel[x][y]][x] |= 1 << y
p = [[[None] * 5 for _ in range(5)] for _ in range(5)]
for k in range(5):
    x, y = 0, reps[k]
    for i in range(5):
        for j in range(5):
            p[k][i][j] = (nbr[i][x] & nbr[j][y]).bit_count()
# scheme axioms at the algebra level
for k in range(5):
    for i in range(5):
        assert p[k][i][0] == (1 if i == k else 0)
        assert p[k][0][i] == (1 if i == k else 0)
        for j in range(5):
            assert p[k][i][j] == p[k][j][i]              # commutativity
            assert valencies[k] * p[k][i][j] == \
                valencies[i] * p[i][k][j]                # triple count
for k in range(5):
    for i in range(5):
        assert sum(p[k][i][j] for j in range(5)) == valencies[i]
for i in range(5):
    for j in range(5):
        assert sum(valencies[k] * p[k][i][j] for k in range(5)) == \
            valencies[i] * valencies[j]

# ---------- eigenmatrix derived from multiplication operators ----
# L_i e_j = sum_k p^k_ij e_k. Simultaneous eigenvector v with
# v_0 = 1 satisfies v_t = P[row][t] (eigenvalue of A_t).
def mult_matrix(i):
    return [[Fraction(p[k][i][j]) for j in range(5)] for k in range(5)]


def mat_add(A, B, c=1):
    return [[A[i][j] + c * B[i][j] for j in range(5)] for i in range(5)]


def charpoly(M):
    """Faddeev-LeVerrier, exact. Returns coeffs c_0..c_5 of
    x^5 + c_1 x^4 + ... + c_5 (c_0 = 1)."""
    size = 5
    coeffs = [Fraction(1)]
    Mk = [[Fraction(0)] * size for _ in range(size)]
    for k in range(1, size + 1):
        AM = [[sum(M[i][t] * Mk[t][j] for t in range(size))
               for j in range(size)] for i in range(size)]
        for i in range(size):
            AM[i][i] += coeffs[-1]
        Mk = [[sum(M[i][t] * AM[t][j] for t in range(size))
               for j in range(size)] for i in range(size)]
        coeffs.append(-sum(Mk[i][i] for i in range(size)) / k)
        Mk = AM
    return coeffs


def rational_roots(coeffs):
    # integer coefficients expected; rational root theorem
    assert all(c.denominator == 1 for c in coeffs)
    a = [int(c) for c in coeffs]
    roots_found = []
    const = abs(a[-1])
    divs = [d for d in range(1, const + 1) if const % d == 0] or [0]
    for d in divs:
        for cand in (d, -d):
            if sum(a[i] * cand ** (5 - i) for i in range(6)) == 0:
                roots_found.append(cand)
    return roots_found


def nullvector(M, lam):
    A = [[M[i][j] - (lam if i == j else 0) for j in range(5)]
         for i in range(5)]
    where = [-1] * 5
    r = 0
    for c in range(5):
        piv = next((i for i in range(r, 5) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        d = A[r][c]
        A[r] = [x / d for x in A[r]]
        for i in range(5):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        where[c] = r
        r += 1
    free = [c for c in range(5) if where[c] == -1]
    assert len(free) == 1, ("eigenspace not 1-dim in algebra", free)
    v = [Fraction(0)] * 5
    v[free[0]] = Fraction(1)
    for c in range(5):
        if where[c] != -1:
            v[c] = -A[where[c]][free[0]]
    assert v[0] != 0
    return [x / v[0] for x in v]


L = mat_add(mult_matrix(1), mult_matrix(2), c=2)  # A1 + 2 A2
cp = charpoly(L)
eigvals = rational_roots(cp)
assert len(eigvals) == 5 and len(set(eigvals)) == 5, eigvals
eigen_rows = []
for lam in eigvals:
    v = nullvector(L, Fraction(lam))
    # v is proportional to the coefficients of the primitive
    # idempotent E_i: v_t / v_0 = Q[t][i] / Q[0][i]
    # = P[i][t] / v_t, since Q[t][i] = m_i P[i][t] / v_t and
    # P[i][0] = 1. Hence P[i][t] = v_t * valencies[t] (v_0 = 1).
    row = [v[t] * valencies[t] for t in range(5)]
    assert all(x.denominator == 1 for x in row), row
    eigen_rows.append([int(x) for x in row])
# multiplicities from sum_t P[i][t]^2 / v_t = n / m_i
mult = []
for row in eigen_rows:
    s = sum(Fraction(row[t] ** 2, valencies[t]) for t in range(5))
    mi = Fraction(n, 1) / s
    assert mi.denominator == 1 and mi > 0
    mult.append(int(mi))
# order: decreasing A1 eigenvalue, ties by increasing A4 eigenvalue
# (gives multiplicities 1, 35, 84, 700, 300 as in the directive)
order = sorted(range(5),
               key=lambda i: (-eigen_rows[i][1], eigen_rows[i][4]))
eigen = [eigen_rows[i] for i in order]
mult = [mult[i] for i in order]
assert sum(mult) == n
# algebra + orthogonality identities, exact
for t in range(5):
    for i in range(5):
        for j in range(5):
            assert sum(p[k][i][j] * eigen[t][k] for k in range(5)) == \
                eigen[t][i] * eigen[t][j]
for i in range(5):
    for j in range(5):
        assert sum(mult[t] * eigen[t][i] * eigen[t][j]
                   for t in range(5)) == (n * valencies[i] if i == j else 0)

# ---------- second eigenmatrix and Krein parameters ----------
Q = [[Fraction(mult[i] * eigen[i][t], valencies[t])
      for i in range(5)] for t in range(5)]


def solve_exact(A, b):
    A = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(5):
        piv = next(r for r in range(c, 5) if A[r][c])
        A[c], A[piv] = A[piv], A[c]
        d = A[c][c]
        A[c] = [x / d for x in A[c]]
        for r in range(5):
            if r != c and A[r][c]:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][5] for i in range(5)]


krein = [[[None] * 5 for _ in range(5)] for _ in range(5)]
for i in range(5):
    for j in range(5):
        q = solve_exact(Q, [Q[t][i] * Q[t][j] for t in range(5)])
        assert all(x >= 0 for x in q), ("Krein negativity", i, j, q)
        krein[i][j] = q
krein_zeros = [[i, j, k] for i in range(5) for j in range(5)
               for k in range(5) if krein[i][j][k] == 0
               and not (i == 0 or j == 0)]


def frac_str(x):
    return str(x.numerator) if x.denominator == 1 else \
        f"{x.numerator}/{x.denominator}"


# ---------- fusions ----------
def partitions(s):
    if not s:
        yield []
        return
    a, rest = s[0], s[1:]
    for part in partitions(rest):
        for i in range(len(part)):
            yield part[:i] + [[a] + part[i]] + part[i + 1:]
        yield [[a]] + part


valid_fusions = []
for part in partitions([1, 2, 3, 4]):
    blocks = [[0]] + [sorted(b) for b in part]
    ok = True
    for B in blocks:
        for C in blocks:
            for D in blocks:
                vals = {sum(p[k][i][j] for i in B for j in C)
                        for k in D}
                if len(vals) > 1:
                    ok = False
    if ok:
        valid_fusions.append(sorted(sorted(b) for b in part))
assert valid_fusions == [[[1, 2, 3, 4]], [[1, 3], [2, 4]],
                         [[1], [2], [3], [4]]], valid_fusions
# fusion eigenmatrix for {1,3}|{2,4}: merged columns of P,
# eigenspaces with equal merged rows coalesce
merged = {}
for i in range(5):
    key = (1, eigen[i][1] + eigen[i][3], eigen[i][2] + eigen[i][4])
    merged.setdefault(key, 0)
    merged[key] += mult[i]
fusion_eigen = sorted(merged.items(),
                      key=lambda kv: -kv[0][1])  # trivial row first
assert [list(k) for k, _ in fusion_eigen] == \
    [[1, 729, 390], [1, 9, -10], [1, -27, 26]]
assert [m for _, m in fusion_eigen] == [1, 819, 300]

# ---------- primitivity ----------
connected = []
for t in range(1, 5):
    # eigenvalue valency occurs only for trivial eigenspace
    assert [eigen[i][t] for i in range(5)].count(valencies[t]) == 1
    # direct BFS connectivity of relation graph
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
assert all(connected)
# no nontrivial equivalence union: block size would divide n and
# equal 1 + sum of valencies in the union
equiv_unions = []
for r in range(1, 16):
    s = [t for t in range(1, 5) if r >> (t - 1) & 1]
    block = 1 + sum(valencies[t] for t in s)
    if block < n and n % block == 0:
        equiv_unions.append(s)
assert equiv_unions == [], equiv_unions

cert = {
    "schema": "e8-e6-association-scheme/1",
    "title": "Rank-5 (4-class) association scheme of the 1120 E6 "
             "centralizers in E8",
    "author_programme": "Cory Brent, Crystal Prism Quantum Relativity",
    "source_credit": "Construction and initial tables: pasted "
                     "external claim (ChatGPT collaboration relayed "
                     "by Cory Brent, 2026-12-27), first reproduced "
                     "by Crew 6063; this package re-derives all "
                     "values. Literature audit in literature_review.md "
                     "corrects the earlier Totaro attribution (Totaro's "
                     "theorem concerns splitting degree dividing 2880; "
                     "the 1,120 count is Douglass-Pfeiffer-Roehrle 2013, "
                     "Table 5) and records a prior public TFPT statement.",
    "paper11_certificate_sha256":
        "01c106a8dc780e264cf957b0fd515b4c106850b327434e0153e9052f52ad6d18",
    "roots_x2": [list(r) for r in roots],
    "a2_simples_per_vertex": [[list(a), list(b)]
                              for (a, b), _, _ in verts],
    "weyl_simples": [list(s) for s in simples],
    "relation_names": ["I(E6)", "D5", "D4", "A4", "A2+A2"],
    "relation_sizes": [72, 40, 24, 20, 12],
    "relation_component_sizes": [[72], [40], [24], [20], [6, 6]],
    "relation_ranks": [rep_rank[k] for k in range(5)],
    "valencies": valencies,
    "pair_counts_ordered": pair_counts,
    "pair_counts_unordered_distinct": unordered,
    "intersection_size_census_ordered":
        {str(k): census[k] for k in sorted(census)},
    "distinct_intersections": type_census,
    "d5_incidence": d5_incidence,
    "intersection_numbers[k][i][j]": p,
    "vertex_orbit": vertex_orbit,
    "pair_orbits": pair_orbits,
    "eigenmatrix_P[i][t]": eigen,
    "multiplicities": mult,
    "second_eigenmatrix_Q[t][i]":
        [[frac_str(Q[t][i]) for i in range(5)] for t in range(5)],
    "krein_q[i][j][k]":
        [[[frac_str(krein[i][j][k]) for k in range(5)]
          for j in range(5)] for i in range(5)],
    "krein_zeros_nontrivial": krein_zeros,
    "valid_fusions_of_R1_R2_R3_R4": valid_fusions,
    "fusion_13_24": {
        "blocks": [[1, 3], [2, 4]],
        "valencies": [729, 390],
        "eigenmatrix": [list(k) for k, _ in fusion_eigen],
        "multiplicities": [m for _, m in fusion_eigen],
    },
    "primitive": True,
    "relation_graphs_connected": connected,
    "d5_graph_spectrum": [[81, 1], [33, 35], [21, 84], [-3, 1000]],
    "automorphism_scope": {
        "known_subgroup": "image of W(E8) acting on E6 centralizers",
        "order_W_E8_imported": 696729600,
        "point_stabilizer_order_in_W_E8": 696729600 // 1120,
        "kernel_contains": "{+I, -I}; -I fixes every root subsystem",
        "full_automorphism_group": "OPEN: not determined by this "
                                   "certificate; only the W(E8) "
                                   "subgroup and primitivity "
                                   "(point stabilizer maximal in "
                                   "W(E8)) are proved here",
    },
}
out = HERE / "certificate.json"
out.write_text(json.dumps(cert, separators=(",", ":")) + "\n")
digest = hashlib.sha256(out.read_bytes()).hexdigest()
(HERE / "manifest.sha256").write_text(digest + "  certificate.json\n")
print("valencies", valencies)
print("pair_counts_ordered", pair_counts)
print("distinct_intersections",
      {k: v["distinct_sets"] for k, v in type_census.items()})
print("d5_incidence", d5_incidence)
for k in range(5):
    print(f"P^({k}) =", p[k])
print("vertex_orbit", vertex_orbit, "pair_orbits", pair_orbits)
print("eigenmatrix", eigen)
print("multiplicities", mult)
print("krein_zeros_nontrivial", krein_zeros)
print("valid_fusions", valid_fusions)
print("primitive", True, "connected", connected)
print("certificate bytes", out.stat().st_size, "sha256", digest)
print("ALL GENERATOR ASSERTIONS PASS")
