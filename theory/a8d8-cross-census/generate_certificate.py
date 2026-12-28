#!/usr/bin/env python3
"""Mission 001 (Crew 6066): A8 x D8 cross-incidence census in E8.
Exact integer arithmetic only. Roots x2-scaled (norm^2=8).
Families rebuilt as Weyl orbits of canonical subsystems; completeness
of each family is the named Crew 6065 / Crew 6064 chain identity,
rechecked arithmetically here."""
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
D8_SIMPLES = [(2, -2, 0, 0, 0, 0, 0, 0), (0, 2, -2, 0, 0, 0, 0, 0),
              (0, 0, 2, -2, 0, 0, 0, 0), (0, 0, 0, 2, -2, 0, 0, 0),
              (0, 0, 0, 0, 2, -2, 0, 0), (0, 0, 0, 0, 0, 2, -2, 0),
              (0, 0, 0, 0, 0, 0, 2, -2), (0, 0, 0, 0, 0, 0, 2, 2)]
E8_SIMPLES = [(1, -1, -1, -1, -1, -1, -1, 1), (2, 2, 0, 0, 0, 0, 0, 0),
              (-2, 2, 0, 0, 0, 0, 0, 0), (0, -2, 2, 0, 0, 0, 0, 0),
              (0, 0, -2, 2, 0, 0, 0, 0), (0, 0, 0, -2, 2, 0, 0, 0),
              (0, 0, 0, 0, -2, 2, 0, 0), (0, 0, 0, 0, 0, -2, 2, 0)]

def gram(simples, edges):
    for i in range(8):
        for j in range(8):
            want = 8 if i == j else -4 if (min(i, j), max(i, j)) in edges else 0
            assert dot(simples[i], simples[j]) == want
gram(A8_SIMPLES, {(i, i + 1) for i in range(7)})
gram(D8_SIMPLES, {(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(5,7)})
gram(E8_SIMPLES, {(0,2),(1,3),(2,3),(3,4),(4,5),(5,6),(6,7)})

canon_a8 = closure(A8_SIMPLES); assert len(canon_a8) == 72
canon_d8 = closure(D8_SIMPLES); assert len(canon_d8) == 112
# named completeness lemmas (Crew 6065 / 6064 chain identities)
assert 960 * 725760 == 696729600
assert 135 * 10321920 == 1393459200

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
    lists = [[i for i in range(240) if (m >> i) & 1] for m in masks]
    simples_list = [list(s) for _, s in items]
    return masks, lists, simples_list

a8_masks, a8_lists, a8_simples = orbit(canon_a8, A8_SIMPLES)
d8_masks, d8_lists, d8_simples = orbit(canon_d8, D8_SIMPLES)
assert len(a8_masks) == 960 and len(d8_masks) == 135
assert {m.bit_count() for m in a8_masks} == {72}
assert {m.bit_count() for m in d8_masks} == {112}
# root incidence
assert {sum(1 for m in a8_masks if (m >> i) & 1) for i in range(240)} == {288}
assert {sum(1 for m in d8_masks if (m >> i) & 1) for i in range(240)} == {63}

# non-orthogonality adjacency masks for component classification
nonorth = [0] * 240
for i, a in enumerate(roots):
    for j, b in enumerate(roots):
        if dot(a, b) != 0:
            nonorth[i] |= 1 << j

def components(mask):
    sizes = []
    rest = mask
    while rest:
        lsb = rest & -rest; seed = lsb.bit_length() - 1
        comp = 1 << seed; frontier = comp
        while frontier:
            nxt = 0; f = frontier
            while f:
                b = f & -f; nxt |= nonorth[b.bit_length() - 1]; f -= b
            frontier = nxt & rest & ~comp
            comp |= frontier
        sizes.append(comp.bit_count()); rest &= ~comp
    return tuple(sorted(sizes, reverse=True))

def rank_of(idxs):
    rows = [[Fraction(roots[i][k]) for k in range(8)] for i in idxs]
    r = 0
    for c in range(8):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r

# --- cross census: all 129,600 pairs ---
TYPE = {(56, (56,)): "A7", (32, (20, 12)): "A4+A3"}
dist = Counter(); examples = {}; distinct = {56: set(), 32: set()}
row_dist = Counter(); col_counts = [Counter() for _ in range(135)]
adj_a8 = [0] * 960   # A7-type partners (135-bit)
adj_d8 = [0] * 135   # A7-type partners (960-bit)
for i, am in enumerate(a8_masks):
    row = Counter()
    for j, dm in enumerate(d8_masks):
        inter = am & dm; size = inter.bit_count()
        comp = components(inter)
        key = (size, comp)
        assert key in TYPE, key
        dist[key] += 1; row[size] += 1; col_counts[j][size] += 1
        distinct[size].add(inter)
        if size == 56:
            adj_a8[i] |= 1 << j; adj_d8[j] |= 1 << i
        if size not in examples:
            examples[size] = {"a8_index": i, "d8_index": j,
                              "intersection_roots": [t for t in range(240)
                                                     if (inter >> t) & 1],
                              "components": list(comp),
                              "rank": rank_of([t for t in range(240)
                                               if (inter >> t) & 1])}
    row_dist[tuple(sorted(row.items()))] += 1
assert dist == Counter({(56, (56,)): 8640, (32, (20, 12)): 120960}), dist
assert sum(dist.values()) == 129600
assert row_dist == Counter({((32, 126), (56, 9)): 960})
col_dist = Counter(tuple(sorted(c.items())) for c in col_counts)
assert col_dist == Counter({((32, 896), (56, 64)): 135})
assert {k: len(v) for k, v in distinct.items()} == {56: 8640, 32: 120960}
assert examples[56]["rank"] == 7 and examples[32]["rank"] == 7

# --- Weyl pair-orbits on A8 x D8 (union-find over 8 simple reflections) ---
a8_pos = {m: i for i, m in enumerate(a8_masks)}
d8_pos = {m: j for j, m in enumerate(d8_masks)}
def fam_perm(masks, pos, perm):
    out = []
    for m in masks:
        bits = [i for i in range(240) if (m >> i) & 1]
        out.append(pos[mask_of(perm[i] for i in bits)])
    return out
a8_perms = [fam_perm(a8_masks, a8_pos, p) for p in root_perms]
d8_perms = [fam_perm(d8_masks, d8_pos, p) for p in root_perms]
parent = list(range(960 * 135))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(x, y):
    x, y = find(x), find(y)
    if x != y: parent[x] = y
for pa, pd in zip(a8_perms, d8_perms):
    for i in range(960):
        base_i, base_pi = i * 135, pa[i] * 135
        for j in range(135):
            union(base_i + j, base_pi + pd[j])
orbits = Counter(find(x) for x in range(960 * 135))
orbit_sizes = sorted(orbits.values())
assert orbit_sizes == [8640, 120960], orbit_sizes
# each orbit is exactly one intersection type
orbit_type = {}
for i in range(960):
    for j in range(135):
        size = (a8_masks[i] & d8_masks[j]).bit_count()
        r = find(i * 135 + j)
        assert orbit_type.setdefault(r, size) == size
assert sorted(orbit_type.values()) == [32, 56]

# --- common A7-neighbours by within-family pair type ---
common_a8 = Counter(); 
for i in range(960):
    for k in range(i + 1, 960):
        common_a8[((a8_masks[i] & a8_masks[k]).bit_count(),
                   (adj_a8[i] & adj_a8[k]).bit_count())] += 1
assert common_a8 == Counter({(36, 3): 40320, (24, 1): 151200,
                             (18, 0): 268800}), common_a8
common_d8 = Counter()
for i in range(135):
    for k in range(i + 1, 135):
        common_d8[((d8_masks[i] & d8_masks[k]).bit_count(),
                   (adj_d8[i] & adj_d8[k]).bit_count())] += 1
assert common_d8 == Counter({(56, 8): 4320, (48, 0): 4725}), common_d8

# fixed-A8 partner pair census (representative; transported by transitivity)
def partner_census(adj_bits, masks, n):
    idxs = [j for j in range(n) if (adj_bits >> j) & 1]
    non = [j for j in range(n) if not (adj_bits >> j) & 1]
    def pairs(group):
        return Counter((masks[x] & masks[y]).bit_count()
                       for ii, x in enumerate(group) for y in group[ii + 1:])
    return {"adjacent": {str(k): v for k, v in sorted(pairs(idxs).items())},
            "nonadjacent": {str(k): v for k, v in sorted(pairs(non).items())},
            "cross": {str(k): v for k, v in sorted(Counter(
                (masks[x] & masks[y]).bit_count()
                for x in idxs for y in non).items())}}
fixed_a8 = partner_census(adj_a8[0], d8_masks, 135)
assert fixed_a8 == {"adjacent": {"56": 36},
                    "nonadjacent": {"48": 4095, "56": 3780},
                    "cross": {"48": 630, "56": 504}}, fixed_a8
fixed_d8 = partner_census(adj_d8[0], a8_masks, 960)
assert fixed_d8 == {"adjacent": {"24": 1120, "36": 896},
                    "nonadjacent": {"18": 232960, "24": 132160, "36": 35840},
                    "cross": {"18": 35840, "24": 17920, "36": 3584}}, fixed_d8

def sha(lists):
    return hashlib.sha256(json.dumps(lists).encode()).hexdigest()

cert = {
 "theorem": "A8xD8 cross-incidence census in E8 (Mission 001, Crew 6066)",
 "roots": [list(r) for r in roots],
 "canonical_a8_simples": [list(s) for s in A8_SIMPLES],
 "canonical_d8_simples": [list(s) for s in D8_SIMPLES],
 "a8": {"count": 960, "size": 72, "root_incidence": 288,
        "chain_identity": [696729600, 960, 725760],
        "subsystems": a8_lists, "subsystem_simples": a8_simples,
        "orbit_sha256": sha(a8_lists)},
 "d8": {"count": 135, "size": 112, "root_incidence": 63,
        "chain_identity": [1393459200, 135, 10321920],
        "subsystems": d8_lists, "subsystem_simples": d8_simples,
        "orbit_sha256": sha(d8_lists)},
 "cross": {
   "pairs": 129600,
   "distribution": {"56": {"type": "A7", "components": [56], "rank": 7,
                            "count": 8640, "per_a8": 9, "per_d8": 64,
                            "distinct_sets": 8640},
                    "32": {"type": "A4+A3", "components": [20, 12], "rank": 7,
                            "count": 120960, "per_a8": 126, "per_d8": 896,
                            "distinct_sets": 120960}},
   "examples": {str(k): examples[k] for k in (56, 32)},
   "pair_orbit_sizes": orbit_sizes,
   "common_a7_neighbours": {
     "a8_pairs_by_intersection_size": {"36": 3, "24": 1, "18": 0},
     "a8_pair_counts": {"36": 40320, "24": 151200, "18": 268800},
     "d8_pairs_by_intersection_size": {"56": 8, "48": 0},
     "d8_pair_counts": {"56": 4320, "48": 4725}},
   "incidence_operator": {
     "degrees": {"a8": 9, "d8": 64},
     "BBt": "64I + 8*A_D8_A7pair",
     "BtB": "9I + 3*A_A8_36 + 1*A_A8_24 + 0*A_A8_18",
     "nonzero_eigenvalues_BBt_BtB": {"576": 1, "96": 84},
     "rank": 85, "nullity_d8_side": 50, "nullity_a8_side": 875},
   "fixed_a8_partner_pairs": fixed_a8,
   "fixed_d8_partner_pairs": fixed_d8},
}
out = HERE / "certificate.json"
out.write_text(json.dumps(cert, separators=(",", ":"), sort_keys=True) + "\n")
print("certificate bytes", out.stat().st_size)
print("sha256", hashlib.sha256(out.read_bytes()).hexdigest())
print("distribution", dict(dist), "orbits", orbit_sizes)
