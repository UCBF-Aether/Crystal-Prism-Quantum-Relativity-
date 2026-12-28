#!/usr/bin/env python3
"""Independent verifier, Mission 003 D8 x E6 cross census.
Shares no code with generate_certificate.py. Roots by bounded lattice
enumeration; families rebuilt from certificate simples and re-closed,
completeness by orbit under all 240 root reflections (D8) and by
enumerating every A2 subsystem (E6); all 151,200 pairs recounted;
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

# D8 family from certificate simples, each re-closed
D8_EDGES = {(i, i + 1) for i in range(6)} | {(5, 7)}
d8_masks = []
for simples in cert["d8_simples"]:
    s = [roots[i] for i in simples]
    ok = all(dot(s[i], s[j]) == (8 if i == j else
             -4 if (min(i, j), max(i, j)) in D8_EDGES else 0)
             for i in range(8) for j in range(8))
    assert ok
    d8_masks.append(mask(close(s)))
check("135 distinct D8, 112 roots each",
      len(set(d8_masks)) == 135 and {m.bit_count() for m in d8_masks} == {112})
# completeness: orbit of first under all 240 root reflections = family
perms240 = [tuple(idx[refl(r, a)] for r in roots) for a in roots]
tables240 = [bytes(p) + bytes(range(240, 256)) for p in perms240]
def mask_bytes(m):
    return bytes(i for i in range(240) if (m >> i) & 1)
start_b = mask_bytes(d8_masks[0])
seen_b = {start_b}; q = deque([start_b])
while q:
    cur = q.popleft()
    for t in tables240:
        nxt = bytes(sorted(cur.translate(t)))
        if nxt not in seen_b:
            seen_b.add(nxt); q.append(nxt)
check("D8 orbit under all 240 reflections = certificate family",
      {mask(b) for b in seen_b} == set(d8_masks))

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
check("root incidence 63 / 336",
      {sum(1 for m in d8_masks if (m >> i) & 1) for i in range(240)} == {63}
      and {sum(1 for m in e6_masks if (m >> i) & 1) for i in range(240)} == {336})
check("family sizes field", cert["family_sizes"] == {"D8": 135, "E6": 1120})
check("root incidence field", cert["root_incidence"] == {"D8": 63, "E6": 336})

# recount all cross pairs
SIZES = [40, 32]
hist = Counter(); distinct = {s: Counter() for s in SIZES}
deg_d = [Counter() for _ in d8_masks]; deg_e = [Counter() for _ in e6_masks]
rel = [[0] * 1120 for _ in range(135)]
for i, dm in enumerate(d8_masks):
    for j, em in enumerate(e6_masks):
        inter = dm & em; s = inter.bit_count()
        hist[s] += 1
        if s in distinct: distinct[s][inter] += 1
        deg_d[i][s] += 1; deg_e[j][s] += 1; rel[i][j] = s
check("histogram exact", hist == Counter({40: 30240, 32: 120960}))
check("histogram field", cert["histogram"] == {"40": 30240, "32": 120960})
check("total pairs", sum(hist.values()) == 151200 == cert["total_pairs"])
check("degrees per D8 regular",
      all(tuple(c[s] for s in SIZES) == (224, 896) for c in deg_d))
check("degrees per E6 regular",
      all(tuple(c[s] for s in SIZES) == (27, 108) for c in deg_e))
check("degree fields", cert["degrees_per_d8"] == {"40": 224, "32": 896}
      and cert["degrees_per_e6"] == {"40": 27, "32": 108})
check("distinct intersection counts",
      {s: len(distinct[s]) for s in SIZES} == {40: 7560, 32: 40320})
check("distinct field", cert["distinct_intersections"]
      == {"40": 7560, "32": 40320})
check("pairs per distinct set",
      {s: set(distinct[s].values()) for s in SIZES} == {40: {4}, 32: {3}})
check("pairs-per-distinct field", cert["pairs_per_distinct"]
      == {"40": 4, "32": 3})
check("types field", cert["types"] == {"40": "D5", "32": "A5+A1"})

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

EXPECT = {40: (40,), 32: (30, 2)}
check("component patterns of every distinct intersection",
      all(comp_sizes(m) == EXPECT[s] for s in SIZES for m in distinct[s]))
check("component pattern field", cert["component_patterns"]
      == {"40": [40], "32": [30, 2]})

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
for s, want_rank in ((40, 5), (32, 6)):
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
d8_index = {m: i for i, m in enumerate(d8_masks)}
e6_index = {m: i for i, m in enumerate(e6_masks)}
def fam_perm(masks, index, a):
    p = perms240[idx[a]]
    return [index[mask(p[i] for i in range(240) if (m >> i) & 1)] for m in masks]
gen_d = [fam_perm(d8_masks, d8_index, a) for a in simples]
gen_e = [fam_perm(e6_masks, e6_index, a) for a in simples]
orbit_ok = True
for s in SIZES:
    start = next(i * 1120 + j for i in range(135) for j in range(1120)
                 if rel[i][j] == s)
    visited = bytearray(135 * 1120)
    visited[start] = 1; stack = [start]; count = 0
    while stack:
        code = stack.pop(); count += 1
        i, j = divmod(code, 1120)
        if rel[i][j] != s: orbit_ok = False
        for g in range(8):
            nxt = gen_d[g][i] * 1120 + gen_e[g][j]
            if not visited[nxt]:
                visited[nxt] = 1; stack.append(nxt)
    if count != hist[s]: orbit_ok = False
check("each cross relation is one W(E8) pair orbit", orbit_ok)
check("orbit sizes field", cert["pair_orbit_sizes"]
      == {"40": 30240, "32": 120960})

# common D5 neighbours
rows40 = [sum(1 << j for j in range(1120) if rel[i][j] == 40) for i in range(135)]
cols40 = [sum(1 << i for i in range(135) if rel[i][j] == 40) for j in range(1120)]
common_d8 = {}
for i in range(135):
    for k in range(i, 135):
        key = (d8_masks[i] & d8_masks[k]).bit_count()
        val = (rows40[i] & rows40[k]).bit_count()
        assert common_d8.setdefault(key, val) == val
common_e6 = {}
for i in range(1120):
    for k in range(i, 1120):
        key = (e6_masks[i] & e6_masks[k]).bit_count()
        val = (cols40[i] & cols40[k]).bit_count()
        assert common_e6.setdefault(key, val) == val
check("common D5 neighbours D8 side",
      common_d8 == {112: 224, 56: 56, 48: 32})
check("common D5 neighbours E6 side",
      common_e6 == {72: 27, 40: 11, 24: 3, 20: 5, 12: 9})
check("common neighbour fields",
      cert["common_d5_neighbours_d8"] == {str(k): v for k, v in sorted(common_d8.items())}
      and cert["common_d5_neighbours_e6"] == {str(k): v for k, v in sorted(common_e6.items())})

# Gram eigenvalue arithmetic from imported eigenmatrices (named lemmas)
d8_eigen = [(64, 70), (4, -5), (-8, 7)]
d8_mult = [1, 84, 50]
gram_d8 = [common_d8[112] + common_d8[56] * r[0] + common_d8[48] * r[1]
           for r in d8_eigen]
e6_eigen = [(81, 270, 648, 120), (33, 30, -24, -40), (21, -30, -12, 20),
            (-3, -6, 12, -4), (-3, 18, -24, 8)]
e6_mult = [1, 35, 84, 700, 300]
gram_e6 = [common_e6[72] + common_e6[40] * r[0] + common_e6[24] * r[1]
           + common_e6[20] * r[2] + common_e6[12] * r[3] for r in e6_eigen]
check("Gram eigenvalues D8 side", gram_d8 == [6048, 288, 0])
check("Gram eigenvalues E6 side", gram_e6 == [6048, 0, 288, 0, 0])
check("rank and nullities consistent",
      sum(m for m, v in zip(d8_mult, gram_d8) if v) == 85
      and sum(m for m, v in zip(e6_mult, gram_e6) if v) == 85
      and cert["incidence_rank"] == 85
      and cert["gram_nullity_d8"] == 50 and cert["gram_nullity_e6"] == 1035)
check("gram fields", cert["gram_eigenvalues"] == {"6048": 1, "288": 84}
      and cert["gram_formula_d8"] == "BB^T = 224I + 56A56 + 32A48"
      and cert["gram_formula_e6"] == "B^T B = 27I + 11A40 + 3A24 + 5A20 + 9A12"
      and cert["singular_values"] == ["12*sqrt(42)", "12*sqrt(2)"])
check("6048=144*42, 288=144*2 (singular values)",
      12 * 12 * 42 == 6048 and 12 * 12 * 2 == 288)

failed = [n for n, ok in checks if not ok]
print(f"{len(checks) - len(failed)}/{len(checks)} PASS")
sys.exit(1 if failed else 0)
