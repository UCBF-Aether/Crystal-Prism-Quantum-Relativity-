#!/usr/bin/env python3
"""Mission 002 (Crew 6067): A8 x E6 cross-incidence census in E8.
Exact integer arithmetic only. Roots x2-scaled (norm^2=8).
A8 family = Weyl orbit of canonical A8; completeness is the named
Crew 6065 chain identity, rechecked arithmetically. E6 family =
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

A8_SIMPLES = [(-2, -2, 0, 0, 0, 0, 0, 0), (0, 2, -2, 0, 0, 0, 0, 0),
              (0, 0, 2, -2, 0, 0, 0, 0), (0, 0, 0, 2, -2, 0, 0, 0),
              (0, 0, 0, 0, 2, -2, 0, 0), (0, 0, 0, 0, 0, 2, -2, 0),
              (0, 0, 0, 0, 0, 0, 2, -2), (1, -1, -1, -1, -1, -1, -1, 1)]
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
gram(A8_SIMPLES, {(i, i + 1) for i in range(7)})
gram(E8_SIMPLES, {(0,2),(1,3),(2,3),(3,4),(4,5),(5,6),(6,7)})
canon_a8 = closure(A8_SIMPLES); assert len(canon_a8) == 72
assert 960 * 725760 == 696729600  # Crew 6065 chain identity (named lemma)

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

a8_masks, a8_simples = orbit(canon_a8, A8_SIMPLES)
assert len(a8_masks) == 960 and {m.bit_count() for m in a8_masks} == {72}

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

assert {sum(1 for m in a8_masks if (m >> i) & 1) for i in range(240)} == {288}
assert {sum(1 for m in e6_masks if (m >> i) & 1) for i in range(240)} == {336}

# ---- cross census ----
SIZES = [30, 22, 18]
hist = Counter(); distinct = {s: Counter() for s in SIZES}
deg_a = [Counter() for _ in a8_masks]; deg_e = [Counter() for _ in e6_masks]
rel = [[0] * 1120 for _ in range(960)]  # size per pair
for i, am in enumerate(a8_masks):
    for j, em in enumerate(e6_masks):
        inter = am & em; s = inter.bit_count()
        assert s in SIZES, s
        hist[s] += 1; distinct[s][inter] += 1
        deg_a[i][s] += 1; deg_e[j][s] += 1; rel[i][j] = s
assert hist == Counter({30: 80640, 22: 725760, 18: 268800})
assert sum(hist.values()) == 1075200
assert all(tuple(c[s] for s in SIZES) == (84, 756, 280) for c in deg_a)
assert all(tuple(c[s] for s in SIZES) == (72, 648, 240) for c in deg_e)
assert {s: len(distinct[s]) for s in SIZES} == {30: 40320, 22: 241920, 18: 44800}
assert {s: set(distinct[s].values()) for s in SIZES} == {30: {2}, 22: {3}, 18: {6}}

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

EXPECT_COMP = {30: (30,), 22: (20, 2), 18: (6, 6, 6)}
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
EXPECT_RANK = {30: 5, 22: 5, 18: 6}
for s in SIZES:
    bits = [i for i in range(240) if (reps[s] >> i) & 1]
    comps = components(reps[s])
    # closure under reflections of its own roots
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
a8_index = {m: i for i, m in enumerate(a8_masks)}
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
a8_perms = fam_perms(a8_masks, a8_index)
e6_perms = fam_perms(e6_masks, e6_index)

parent = list(range(960 * 1120))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(x, y):
    rx, ry = find(x), find(y)
    if rx != ry: parent[rx] = ry
for g in range(8):
    ap, ep = a8_perms[g], e6_perms[g]
    for i in range(960):
        base_i, base_ai = i * 1120, ap[i] * 1120
        for j in range(1120):
            union(base_i + j, base_ai + ep[j])
orbit_sizes = Counter()
orbit_size_by_rel = {}
for i in range(960):
    for j in range(1120):
        r = find(i * 1120 + j)
        orbit_sizes[r] += 1
        orbit_size_by_rel.setdefault(rel[i][j], set()).add(r)
assert len(orbit_sizes) == 3
assert sorted(orbit_sizes.values()) == [80640, 268800, 725760]
for s in SIZES:
    assert len(orbit_size_by_rel[s]) == 1

# ---- common A5-neighbour counts + Gram formulas ----
rows30 = []  # per A8, bitmask over E6 indices with size-30 relation
for i in range(960):
    m = 0
    for j in range(1120):
        if rel[i][j] == 30: m |= 1 << j
    rows30.append(m)
cols30 = []
for j in range(1120):
    m = 0
    for i in range(960):
        if rel[i][j] == 30: m |= 1 << i
    cols30.append(m)

common_a8 = {}
for i in range(960):
    for k in range(i, 960):
        key = (a8_masks[i] & a8_masks[k]).bit_count()
        val = (rows30[i] & rows30[k]).bit_count()
        assert common_a8.setdefault(key, val) == val
assert common_a8 == {72: 84, 36: 21, 24: 8, 18: 3}, common_a8
common_e6 = {}
for i in range(1120):
    for k in range(i, 1120):
        key = (e6_masks[i] & e6_masks[k]).bit_count()
        val = (cols30[i] & cols30[k]).bit_count()
        assert common_e6.setdefault(key, val) == val
assert common_e6 == {72: 72, 40: 16, 24: 0, 20: 5, 12: 12}, common_e6

# eigenvalues via imported within-family eigenmatrices (Crews 6065 / scheme)
# A8 relations order (36,24,18); eigen rows:
a8_eigen = [(84, 315, 560), (24, 15, -40), (-12, 27, -16), (0, -9, 8)]
a8_mult = [1, 84, 175, 700]
gram_a8 = [84 + 21 * r[0] + 8 * r[1] + 3 * r[2] for r in a8_eigen]
assert gram_a8 == [6048, 588, 0, 36], gram_a8
# E6 relations order (40,24,20,12); eigen rows:
e6_eigen = [(81, 270, 648, 120), (33, 30, -24, -40), (21, -30, -12, 20),
            (-3, -6, 12, -4), (-3, 18, -24, 8)]
e6_mult = [1, 35, 84, 700, 300]
gram_e6 = [72 + 16 * r[0] + 0 * r[1] + 5 * r[2] + 12 * r[3] for r in e6_eigen]
assert gram_e6 == [6048, 0, 588, 36, 0], gram_e6
assert sum(m for m, v in zip(a8_mult, gram_a8) if v) == 785
assert sum(m for m, v in zip(e6_mult, gram_e6) if v) == 785

cert = {
    "theorem": "A8 x E6 cross-incidence census in E8 (Mission 002, Crew 6067)",
    "roots": [list(r) for r in roots],
    "a8_simples": a8_simples,
    "e6_a2_simples": e6_a2_simples,
    "family_sizes": {"A8": 960, "E6": 1120},
    "root_incidence": {"A8": 288, "E6": 336},
    "total_pairs": 1075200,
    "histogram": {"30": 80640, "22": 725760, "18": 268800},
    "types": {"30": "A5", "22": "A4+A1", "18": "A2+A2+A2"},
    "degrees_per_a8": {"30": 84, "22": 756, "18": 280},
    "degrees_per_e6": {"30": 72, "22": 648, "18": 240},
    "distinct_intersections": {"30": 40320, "22": 241920, "18": 44800},
    "pairs_per_distinct": {"30": 2, "22": 3, "18": 6},
    "component_patterns": {"30": [30], "22": [20, 2], "18": [6, 6, 6]},
    "representatives": {str(s): rep_info[s] for s in SIZES},
    "pair_orbit_sizes": {"30": 80640, "22": 725760, "18": 268800},
    "common_a5_neighbours_a8": {str(k): v for k, v in sorted(common_a8.items())},
    "common_a5_neighbours_e6": {str(k): v for k, v in sorted(common_e6.items())},
    "gram_formula_a8": "B^T B = 84I + 21A36 + 8A24 + 3A18",
    "gram_formula_e6": "BB^T = 72I + 16A40 + 0A24 + 5A20 + 12A12",
    "gram_eigenvalues": {"6048": 1, "588": 84, "36": 700},
    "gram_nullity_a8": 175,
    "gram_nullity_e6": 335,
    "incidence_rank": 785,
    "singular_values": ["12*sqrt(42)", "14*sqrt(3)", "6"],
}
out = HERE / "certificate.json"
out.write_text(json.dumps(cert, sort_keys=True, separators=(",", ":")) + "\n")
digest = hashlib.sha256(out.read_bytes()).hexdigest()
print("certificate bytes", out.stat().st_size, "sha256", digest)
print("ALL GENERATOR CHECKS PASS")
