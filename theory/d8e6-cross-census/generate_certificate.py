#!/usr/bin/env python3
"""Mission 003 (Crew 6068): D8 x E6 cross-incidence census in E8.
Exact integer arithmetic only. Roots x2-scaled (norm^2=8).
D8 family = Weyl orbit of canonical D8; completeness is the named
Crew 6064 chain identity, rechecked arithmetically. E6 family =
centralizers of all A2 subsystems (Paper 11 / Crew 6023 census),
rebuilt here by enumerating every A2."""
import json, hashlib
from itertools import combinations, product
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0] * 8; v[i] = si; v[j] = sj; roots.append(tuple(v))
for s in product((1, -1), repeat=8):
    if s.count(-1) % 2 == 0:
        roots.append(s)
roots = sorted(set(roots)); assert len(roots) == 240
idx = {r: i for i, r in enumerate(roots)}
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
assert {dot(r, r) for r in roots} == {8}

def reflect(r, a):
    d = dot(r, a) // 4
    return tuple(r[k] - d * a[k] for k in range(8))

def closure(simples):
    S = set(simples); q = deque(simples)
    while q:
        r = q.popleft()
        for a in simples:
            s = reflect(r, a)
            if s not in S:
                assert s in idx
                S.add(s); q.append(s)
    return S

D8_SIMPLES = [tuple(2 if k == i else -2 if k == i + 1 else 0
                    for k in range(8)) for i in range(7)] + \
             [(0, 0, 0, 0, 0, 0, 2, 2)]
E8_SIMPLES = [(1, -1, -1, -1, -1, -1, -1, 1), (2, 2, 0, 0, 0, 0, 0, 0),
              (-2, 2, 0, 0, 0, 0, 0, 0), (0, -2, 2, 0, 0, 0, 0, 0),
              (0, 0, -2, 2, 0, 0, 0, 0), (0, 0, 0, -2, 2, 0, 0, 0),
              (0, 0, 0, 0, -2, 2, 0, 0), (0, 0, 0, 0, 0, -2, 2, 0)]

def gram(simples, edges):
    n = len(simples)
    for i in range(n):
        for j in range(n):
            want = 8 if i == j else -4 if (min(i, j), max(i, j)) in edges else 0
            assert dot(simples[i], simples[j]) == want
# D8 Dynkin: chain 0-1-2-3-4-5, fork 5-6 and 5-7
gram(D8_SIMPLES, {(i, i + 1) for i in range(6)} | {(5, 7)})
gram(E8_SIMPLES, {(0,2),(1,3),(2,3),(3,4),(4,5),(5,6),(6,7)})
canon_d8 = closure(D8_SIMPLES); assert len(canon_d8) == 112
assert 135 * 10321920 == 1393459200  # Crew 6064 chain identity (named lemma)

root_perms = [tuple(idx[reflect(r, a)] for r in roots) for a in E8_SIMPLES]

def mask_of(idxs):
    m = 0
    for i in idxs: m |= 1 << i
    return m

def orbit(canon, simples):
    start = mask_of(idx[r] for r in canon)
    seen = {start: tuple(idx[s] for s in simples)}
    q = deque([start])
    while q:
        cur = q.popleft(); cs = seen[cur]
        bits = [i for i in range(240) if (cur >> i) & 1]
        for perm in root_perms:
            nxt = mask_of(perm[i] for i in bits)
            if nxt not in seen:
                seen[nxt] = tuple(perm[i] for i in cs); q.append(nxt)
    items = sorted(seen.items(), key=lambda kv: sorted(
        i for i in range(240) if (kv[0] >> i) & 1))
    masks = [m for m, _ in items]
    simples_list = [list(s) for _, s in items]
    return masks, simples_list

d8_masks, d8_simples = orbit(canon_d8, D8_SIMPLES)
assert len(d8_masks) == 135 and {m.bit_count() for m in d8_masks} == {112}

# E6 centralizers: enumerate every A2 subsystem, take orthogonal roots
a2_seen = {}
for a, b in combinations(roots, 2):
    if dot(a, b) == -4:
        s = frozenset(closure([a, b]))
        if len(s) == 6 and s not in a2_seen:
            a2_seen[s] = (idx[a], idx[b])
assert len(a2_seen) == 1120
e6_items = []
for s, simples in a2_seen.items():
    m = mask_of(i for i, r in enumerate(roots)
                if all(dot(r, t) == 0 for t in s))
    assert m.bit_count() == 72
    e6_items.append((m, list(simples)))
e6_items.sort(key=lambda kv: sorted(i for i in range(240) if (kv[0] >> i) & 1))
e6_masks = [m for m, _ in e6_items]
e6_a2_simples = [s for _, s in e6_items]
assert len(set(e6_masks)) == 1120

assert {sum(1 for m in d8_masks if (m >> i) & 1) for i in range(240)} == {63}
assert {sum(1 for m in e6_masks if (m >> i) & 1) for i in range(240)} == {336}

# ---- cross census ----
SIZES = [40, 32]
hist = Counter(); distinct = {s: Counter() for s in SIZES}
deg_d = [Counter() for _ in d8_masks]; deg_e = [Counter() for _ in e6_masks]
rel = [[0] * 1120 for _ in range(135)]  # size per pair
for i, dm in enumerate(d8_masks):
    for j, em in enumerate(e6_masks):
        inter = dm & em; s = inter.bit_count()
        assert s in SIZES, s
        hist[s] += 1; distinct[s][inter] += 1
        deg_d[i][s] += 1; deg_e[j][s] += 1; rel[i][j] = s
assert hist == Counter({40: 30240, 32: 120960})
assert sum(hist.values()) == 151200
assert all(tuple(c[s] for s in SIZES) == (224, 896) for c in deg_d)
assert all(tuple(c[s] for s in SIZES) == (27, 108) for c in deg_e)
assert {s: len(distinct[s]) for s in SIZES} == {40: 7560, 32: 40320}
assert {s: set(distinct[s].values()) for s in SIZES} == {40: {4}, 32: {3}}

# ---- component classification of every distinct intersection ----
def components(m):
    bits = [i for i in range(240) if (m >> i) & 1]
    unseen = set(bits); out = []
    while unseen:
        seed = unseen.pop(); stack = [seed]; comp = [seed]
        while stack:
            x = stack.pop()
            for y in list(unseen):
                if dot(roots[x], roots[y]) != 0:
                    unseen.discard(y); stack.append(y); comp.append(y)
        out.append(sorted(comp))
    return sorted(out, key=len, reverse=True)

EXPECT_COMP = {40: (40,), 32: (30, 2)}
reps = {}
for s in SIZES:
    for m in distinct[s]:
        comps = components(m)
        assert tuple(len(c) for c in comps) == EXPECT_COMP[s], (s, comps)
    reps[s] = min(distinct[s])

def rank_of(idxs):
    rows = [[Fraction(roots[i][k]) for k in range(8)] for i in idxs]
    r = 0
    for c in range(8):
        piv = next((t for t in range(r, len(rows)) if rows[t][c] != 0), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for t in range(len(rows)):
            if t != r and rows[t][c] != 0:
                f = rows[t][c]
                rows[t] = [x - f * y for x, y in zip(rows[t], rows[r])]
        r += 1
    return r

rep_info = {}
EXPECT_RANK = {40: 5, 32: 6}
for s in SIZES:
    bits = [i for i in range(240) if (reps[s] >> i) & 1]
    comps = components(reps[s])
    bitset = set(bits)
    for i in bits:
        for j in bits:
            assert idx[reflect(roots[i], roots[j])] in bitset
    pair_census = Counter(dot(roots[i], roots[j])
                          for i in bits for j in bits if i != j)
    rk = rank_of(bits)
    assert rk == EXPECT_RANK[s]
    rep_info[s] = {
        "roots": bits,
        "components": comps,
        "rank": rk,
        "pair_dot_census": {str(k): v for k, v in sorted(pair_census.items())},
    }

# ---- W(E8) pair orbits (union-find under simple reflections) ----
d8_index = {m: i for i, m in enumerate(d8_masks)}
e6_index = {m: i for i, m in enumerate(e6_masks)}
def fam_perms(masks, index):
    perms = []
    for perm in root_perms:
        fp = []
        for m in masks:
            bits = [i for i in range(240) if (m >> i) & 1]
            fp.append(index[mask_of(perm[i] for i in bits)])
        perms.append(fp)
    return perms
d8_perms = fam_perms(d8_masks, d8_index)
e6_perms = fam_perms(e6_masks, e6_index)

parent = list(range(135 * 1120))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(x, y):
    rx, ry = find(x), find(y)
    if rx != ry: parent[rx] = ry
for g in range(8):
    dp, ep = d8_perms[g], e6_perms[g]
    for i in range(135):
        base_i, base_di = i * 1120, dp[i] * 1120
        for j in range(1120):
            union(base_i + j, base_di + ep[j])
orbit_sizes = Counter()
orbit_size_by_rel = {}
for i in range(135):
    for j in range(1120):
        r = find(i * 1120 + j)
        orbit_sizes[r] += 1
        orbit_size_by_rel.setdefault(rel[i][j], set()).add(r)
assert len(orbit_sizes) == 2
assert sorted(orbit_sizes.values()) == [30240, 120960]
for s in SIZES:
    assert len(orbit_size_by_rel[s]) == 1

# ---- common D5-neighbour counts + Gram formulas ----
rows40 = []  # per D8, bitmask over E6 indices with size-40 relation
for i in range(135):
    m = 0
    for j in range(1120):
        if rel[i][j] == 40: m |= 1 << j
    rows40.append(m)
cols40 = []  # per E6, bitmask over D8 indices
for j in range(1120):
    m = 0
    for i in range(135):
        if rel[i][j] == 40: m |= 1 << i
    cols40.append(m)

common_d8 = {}
for i in range(135):
    for k in range(i, 135):
        key = (d8_masks[i] & d8_masks[k]).bit_count()
        val = (rows40[i] & rows40[k]).bit_count()
        assert common_d8.setdefault(key, val) == val
assert common_d8 == {112: 224, 56: 56, 48: 32}, common_d8
common_e6 = {}
for i in range(1120):
    for k in range(i, 1120):
        key = (e6_masks[i] & e6_masks[k]).bit_count()
        val = (cols40[i] & cols40[k]).bit_count()
        assert common_e6.setdefault(key, val) == val
assert common_e6 == {72: 27, 40: 11, 24: 3, 20: 5, 12: 9}, common_e6

# eigenvalues via imported within-family eigenmatrices
# D8 relations order (56,48); eigen rows (Crew 6064):
d8_eigen = [(64, 70), (4, -5), (-8, 7)]
d8_mult = [1, 84, 50]
gram_d8 = [224 + 56 * r[0] + 32 * r[1] for r in d8_eigen]
assert gram_d8 == [6048, 288, 0], gram_d8
# E6 relations order (40,24,20,12); eigen rows (E6 scheme package):
e6_eigen = [(81, 270, 648, 120), (33, 30, -24, -40), (21, -30, -12, 20),
            (-3, -6, 12, -4), (-3, 18, -24, 8)]
e6_mult = [1, 35, 84, 700, 300]
gram_e6 = [27 + 11 * r[0] + 3 * r[1] + 5 * r[2] + 9 * r[3] for r in e6_eigen]
assert gram_e6 == [6048, 0, 288, 0, 0], gram_e6
assert sum(m for m, v in zip(d8_mult, gram_d8) if v) == 85
assert sum(m for m, v in zip(e6_mult, gram_e6) if v) == 85

cert = {
    "theorem": "D8 x E6 cross-incidence census in E8 (Mission 003, Crew 6068)",
    "roots": [list(r) for r in roots],
    "d8_simples": d8_simples,
    "e6_a2_simples": e6_a2_simples,
    "family_sizes": {"D8": 135, "E6": 1120},
    "root_incidence": {"D8": 63, "E6": 336},
    "total_pairs": 151200,
    "histogram": {"40": 30240, "32": 120960},
    "types": {"40": "D5", "32": "A5+A1"},
    "degrees_per_d8": {"40": 224, "32": 896},
    "degrees_per_e6": {"40": 27, "32": 108},
    "distinct_intersections": {"40": 7560, "32": 40320},
    "pairs_per_distinct": {"40": 4, "32": 3},
    "component_patterns": {"40": [40], "32": [30, 2]},
    "representatives": {str(s): rep_info[s] for s in SIZES},
    "pair_orbit_sizes": {"40": 30240, "32": 120960},
    "common_d5_neighbours_d8": {str(k): v for k, v in sorted(common_d8.items())},
    "common_d5_neighbours_e6": {str(k): v for k, v in sorted(common_e6.items())},
    "gram_formula_d8": "BB^T = 224I + 56A56 + 32A48",
    "gram_formula_e6": "B^T B = 27I + 11A40 + 3A24 + 5A20 + 9A12",
    "gram_eigenvalues": {"6048": 1, "288": 84},
    "gram_nullity_d8": 50,
    "gram_nullity_e6": 1035,
    "incidence_rank": 85,
    "singular_values": ["12*sqrt(42)", "12*sqrt(2)"],
}
out = HERE / "certificate.json"
out.write_text(json.dumps(cert, sort_keys=True, separators=(",", ":")) + "\n")
digest = hashlib.sha256(out.read_bytes()).hexdigest()
print("certificate bytes", out.stat().st_size, "sha256", digest)
print("ALL GENERATOR CHECKS PASS")
