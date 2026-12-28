#!/usr/bin/env python3
"""Independent verifier, Mission 002 A8 x E6 cross census.
Shares no code with generate_certificate.py. Roots by bounded lattice
enumeration; families rebuilt from certificate simples and re-closed,
completeness by orbit under all 240 root reflections (A8) and by
enumerating every A2 subsystem (E6); all 1,075,200 pairs recounted;
components by adjacency BFS; ranks by Fraction elimination; pair
orbits by BFS under a simple system found by backtracking search.
Never reads manifest.sha256. Usage: verify_independent.py [cert]"""
import json, sys
from itertools import product, combinations
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert = json.loads(Path(sys.argv[1] if len(sys.argv) > 1
                       else HERE / "certificate.json").read_text())
checks = []
def check(name, cond):
    checks.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)
    return cond

# roots: integer vectors, norm^2=8, uniform parity, coordinate sum %4==0
roots = []
for v in product(range(-2, 3), repeat=8):
    if sum(x * x for x in v) != 8: continue
    if len({x % 2 for x in v}) != 1: continue
    if sum(v) % 4 != 0: continue
    roots.append(v)
roots.sort()
check("240 roots by lattice enumeration", len(roots) == 240)
check("certificate roots match", [list(r) for r in roots] == cert["roots"])
idx = {r: i for i, r in enumerate(roots)}
dot = lambda a, b: sum(x * y for x, y in zip(a, b))

def refl(x, s):
    c = dot(x, s) // 4
    return tuple(x[t] - c * s[t] for t in range(8))

def close(simples):
    seen = set(simples); stack = list(simples)
    while stack:
        x = stack.pop()
        for s in simples:
            y = refl(x, s)
            if y not in seen:
                seen.add(y); stack.append(y)
    return frozenset(idx[r] for r in seen)

def mask(idxs):
    m = 0
    for i in idxs: m |= 1 << i
    return m

# A8 family from certificate simples, each re-closed
a8_masks = []
for simples in cert["a8_simples"]:
    s = [roots[i] for i in simples]
    # Dynkin A8 Gram check
    ok = all(dot(s[i], s[j]) == (8 if i == j else -4 if abs(i - j) == 1 else 0)
             for i in range(8) for j in range(8))
    assert ok
    a8_masks.append(mask(close(s)))
check("960 distinct A8, 72 roots each",
      len(set(a8_masks)) == 960 and {m.bit_count() for m in a8_masks} == {72})
# completeness: orbit of first under all 240 root reflections = family
perms240 = [tuple(idx[refl(r, a)] for r in roots) for a in roots]
tables240 = [bytes(p) + bytes(range(240, 256)) for p in perms240]
def mask_bytes(m):
    return bytes(i for i in range(240) if (m >> i) & 1)
start_b = mask_bytes(a8_masks[0])
seen_b = {start_b}; q = deque([start_b])
while q:
    cur = q.popleft()
    for t in tables240:
        nxt = bytes(sorted(cur.translate(t)))
        if nxt not in seen_b:
            seen_b.add(nxt); q.append(nxt)
check("A8 orbit under all 240 reflections = certificate family",
      {mask(b) for b in seen_b} == set(a8_masks))

# E6 family from certificate A2 simples
e6_masks = []
for simples in cert["e6_a2_simples"]:
    a, b = (roots[i] for i in simples)
    assert dot(a, b) == -4
    a2 = close([a, b]); assert len(a2) == 6
    e6_masks.append(mask(i for i, r in enumerate(roots)
                         if all(dot(r, roots[t]) == 0 for t in a2)))
check("1120 distinct E6, 72 roots each",
      len(set(e6_masks)) == 1120 and {m.bit_count() for m in e6_masks} == {72})
# completeness: enumerate every A2, centralizers = family
all_a2 = set()
for a, b in combinations(roots, 2):
    if dot(a, b) == -4:
        s = close([a, b])
        if len(s) == 6: all_a2.add(s)
all_e6 = {mask(i for i, r in enumerate(roots)
               if all(dot(r, roots[t]) == 0 for t in s)) for s in all_a2}
check("1120 A2 subsystems enumerated", len(all_a2) == 1120)
check("E6 centralizers of all A2 = certificate family", all_e6 == set(e6_masks))
check("root incidence 288 / 336",
      {sum(1 for m in a8_masks if (m >> i) & 1) for i in range(240)} == {288}
      and {sum(1 for m in e6_masks if (m >> i) & 1) for i in range(240)} == {336})
check("family sizes field", cert["family_sizes"] == {"A8": 960, "E6": 1120})
check("root incidence field", cert["root_incidence"] == {"A8": 288, "E6": 336})

# recount all cross pairs
SIZES = [30, 22, 18]
hist = Counter(); distinct = {s: Counter() for s in SIZES}
deg_a = [Counter() for _ in a8_masks]; deg_e = [Counter() for _ in e6_masks]
rel = [[0] * 1120 for _ in range(960)]
for i, am in enumerate(a8_masks):
    for j, em in enumerate(e6_masks):
        inter = am & em; s = inter.bit_count()
        hist[s] += 1
        if s in distinct: distinct[s][inter] += 1
        deg_a[i][s] += 1; deg_e[j][s] += 1; rel[i][j] = s
check("histogram exact", hist == Counter({30: 80640, 22: 725760, 18: 268800}))
check("histogram field", cert["histogram"] == {"30": 80640, "22": 725760, "18": 268800})
check("total pairs", sum(hist.values()) == 1075200 == cert["total_pairs"])
check("degrees per A8 regular",
      all(tuple(c[s] for s in SIZES) == (84, 756, 280) for c in deg_a))
check("degrees per E6 regular",
      all(tuple(c[s] for s in SIZES) == (72, 648, 240) for c in deg_e))
check("degree fields", cert["degrees_per_a8"] == {"30": 84, "22": 756, "18": 280}
      and cert["degrees_per_e6"] == {"30": 72, "22": 648, "18": 240})
check("distinct intersection counts",
      {s: len(distinct[s]) for s in SIZES} == {30: 40320, 22: 241920, 18: 44800})
check("distinct field", cert["distinct_intersections"]
      == {"30": 40320, "22": 241920, "18": 44800})
check("pairs per distinct set",
      {s: set(distinct[s].values()) for s in SIZES} == {30: {2}, 22: {3}, 18: {6}})
check("pairs-per-distinct field", cert["pairs_per_distinct"]
      == {"30": 2, "22": 3, "18": 6})
check("types field", cert["types"]
      == {"30": "A5", "22": "A4+A1", "18": "A2+A2+A2"})

# components of every distinct intersection, adjacency BFS
adj_mask = []
for i in range(240):
    mm = 0
    for j in range(240):
        if j != i and dot(roots[i], roots[j]) != 0:
            mm |= 1 << j
    adj_mask.append(mm)

def comp_sizes(m):
    out = []
    rest = m
    while rest:
        seed = rest & -rest
        comp = seed; frontier = seed
        while frontier:
            expand = 0; f = frontier
            while f:
                b = f & -f
                expand |= adj_mask[b.bit_length() - 1]
                f ^= b
            frontier = expand & m & ~comp
            comp |= frontier
        out.append(comp.bit_count())
        rest &= ~comp
    return tuple(sorted(out, reverse=True))

EXPECT = {30: (30,), 22: (20, 2), 18: (6, 6, 6)}
check("component patterns of every distinct intersection",
      all(comp_sizes(m) == EXPECT[s] for s in SIZES for m in distinct[s]))
check("component pattern field", cert["component_patterns"]
      == {"30": [30], "22": [20, 2], "18": [6, 6, 6]})

def rank_of(idxs):
    rows = [[Fraction(roots[i][k]) for k in range(8)] for i in idxs]
    r = 0
    for c in range(8):
        piv = next((t for t in range(r, len(rows)) if rows[t][c]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]; rows[r] = [x / pv for x in rows[r]]
        for t in range(len(rows)):
            if t != r and rows[t][c]:
                f = rows[t][c]
                rows[t] = [x - f * y for x, y in zip(rows[t], rows[r])]
        r += 1
    return r

rep_ok = True
for s, want_rank in ((30, 5), (22, 5), (18, 6)):
    rep = cert["representatives"][str(s)]
    bits = rep["roots"]
    m = mask(bits)
    if m not in distinct[s]: rep_ok = False
    if sorted(len(c) for c in rep["components"]) != sorted(EXPECT[s]): rep_ok = False
    if sorted(i for c in rep["components"] for i in c) != sorted(bits): rep_ok = False
    if rank_of(bits) != want_rank or rep["rank"] != want_rank: rep_ok = False
    bitset = set(bits)
    if any(idx[refl(roots[i], roots[j])] not in bitset
           for i in bits for j in bits): rep_ok = False
    census = Counter(dot(roots[i], roots[j]) for i in bits for j in bits if i != j)
    if {str(k): v for k, v in sorted(census.items())} != rep["pair_dot_census"]:
        rep_ok = False
check("representatives: membership, components, rank, closure, pair census", rep_ok)

# pair orbits: find an E8 simple system by backtracking, BFS each relation
target_edges = {(0,2),(1,3),(2,3),(3,4),(4,5),(5,6),(6,7)}
simples = []
def search():
    if len(simples) == 8: return True
    k = len(simples)
    for r in roots:
        if all(dot(r, simples[t]) == (-4 if (min(t, k), max(t, k)) in target_edges
                                      else 0) for t in range(k)):
            simples.append(r)
            if search(): return True
            simples.pop()
    return False
assert search()
check("E8 simple system found by search", len(simples) == 8)
a8_index = {m: i for i, m in enumerate(a8_masks)}
e6_index = {m: i for i, m in enumerate(e6_masks)}
def fam_perm(masks, index, a):
    p = perms240[idx[a]]
    return [index[mask(p[i] for i in range(240) if (m >> i) & 1)] for m in masks]
gen_a = [fam_perm(a8_masks, a8_index, a) for a in simples]
gen_e = [fam_perm(e6_masks, e6_index, a) for a in simples]
orbit_ok = True
for s in SIZES:
    start = next(i * 1120 + j for i in range(960) for j in range(1120)
                 if rel[i][j] == s)
    visited = bytearray(960 * 1120)
    visited[start] = 1; stack = [start]; count = 0
    while stack:
        code = stack.pop(); count += 1
        i, j = divmod(code, 1120)
        if rel[i][j] != s: orbit_ok = False
        for g in range(8):
            nxt = gen_a[g][i] * 1120 + gen_e[g][j]
            if not visited[nxt]:
                visited[nxt] = 1; stack.append(nxt)
    if count != hist[s]: orbit_ok = False
check("each cross relation is one W(E8) pair orbit", orbit_ok)
check("orbit sizes field", cert["pair_orbit_sizes"]
      == {"30": 80640, "22": 725760, "18": 268800})

# common A5 neighbours, set route
rows30 = [sum(1 << j for j in range(1120) if rel[i][j] == 30) for i in range(960)]
cols30 = [sum(1 << i for i in range(960) if rel[i][j] == 30) for j in range(1120)]
common_a8 = {}
for i in range(960):
    for k in range(i, 960):
        key = (a8_masks[i] & a8_masks[k]).bit_count()
        val = (rows30[i] & rows30[k]).bit_count()
        assert common_a8.setdefault(key, val) == val
common_e6 = {}
for i in range(1120):
    for k in range(i, 1120):
        key = (e6_masks[i] & e6_masks[k]).bit_count()
        val = (cols30[i] & cols30[k]).bit_count()
        assert common_e6.setdefault(key, val) == val
check("common A5 neighbours A8 side",
      common_a8 == {72: 84, 36: 21, 24: 8, 18: 3})
check("common A5 neighbours E6 side",
      common_e6 == {72: 72, 40: 16, 24: 0, 20: 5, 12: 12})
check("common neighbour fields",
      cert["common_a5_neighbours_a8"] == {str(k): v for k, v in sorted(common_a8.items())}
      and cert["common_a5_neighbours_e6"] == {str(k): v for k, v in sorted(common_e6.items())})

# Gram eigenvalue arithmetic from imported eigenmatrices (named lemmas)
a8_eigen = [(84, 315, 560), (24, 15, -40), (-12, 27, -16), (0, -9, 8)]
a8_mult = [1, 84, 175, 700]
gram_a8 = [common_a8[72] + common_a8[36] * r[0] + common_a8[24] * r[1]
           + common_a8[18] * r[2] for r in a8_eigen]
e6_eigen = [(81, 270, 648, 120), (33, 30, -24, -40), (21, -30, -12, 20),
            (-3, -6, 12, -4), (-3, 18, -24, 8)]
e6_mult = [1, 35, 84, 700, 300]
gram_e6 = [common_e6[72] + common_e6[40] * r[0] + common_e6[24] * r[1]
           + common_e6[20] * r[2] + common_e6[12] * r[3] for r in e6_eigen]
check("Gram eigenvalues A8 side", gram_a8 == [6048, 588, 0, 36])
check("Gram eigenvalues E6 side", gram_e6 == [6048, 0, 588, 36, 0])
check("rank and nullities consistent",
      sum(m for m, v in zip(a8_mult, gram_a8) if v) == 785
      and sum(m for m, v in zip(e6_mult, gram_e6) if v) == 785
      and cert["incidence_rank"] == 785
      and cert["gram_nullity_a8"] == 175 and cert["gram_nullity_e6"] == 335)
check("gram fields", cert["gram_eigenvalues"] == {"6048": 1, "588": 84, "36": 700}
      and cert["gram_formula_a8"] == "B^T B = 84I + 21A36 + 8A24 + 3A18"
      and cert["gram_formula_e6"] == "BB^T = 72I + 16A40 + 0A24 + 5A20 + 12A12"
      and cert["singular_values"] == ["12*sqrt(42)", "14*sqrt(3)", "6"])
check("6048=144*42, 588=196*3 (singular values)",
      12 * 12 * 42 == 6048 and 14 * 14 * 3 == 588)

failed = [n for n, ok in checks if not ok]
print(f"{len(checks) - len(failed)}/{len(checks)} PASS")
sys.exit(1 if failed else 0)
