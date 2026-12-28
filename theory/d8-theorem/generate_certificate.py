#!/usr/bin/env python3
"""Crew 6064: D8 census theorem certificate generator.
Exact integer arithmetic only. E8 roots x2-scaled (norm^2 = 8;
unscaled inner product = scaled/4), D8+spinor construction.
Canonical D8 = integer roots; spinor sector = even-parity sign
vectors. Global completeness by ordered-chain count = orbit x bases,
no imported conjugacy lemma."""
import json, hashlib
from itertools import combinations, product
from collections import Counter, deque
from functools import lru_cache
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

d8 = [r for r in roots if sorted(abs(t) for t in r)
      == [0, 0, 0, 0, 0, 0, 2, 2]]
spin = [r for r in roots if all(abs(t) == 1 for t in r)]
assert len(d8) == 112 and len(spin) == 128
assert sorted(d8 + spin) == roots
# orthogonal complement of D8 is empty (D8 spans R^8)
assert not [r for r in roots if all(dot(r, x) == 0 for x in d8)]
simples = [(2, -2, 0, 0, 0, 0, 0, 0), (0, 2, -2, 0, 0, 0, 0, 0),
           (0, 0, 2, -2, 0, 0, 0, 0), (0, 0, 0, 2, -2, 0, 0, 0),
           (0, 0, 0, 0, 2, -2, 0, 0), (0, 0, 0, 0, 0, 2, -2, 0),
           (0, 0, 0, 0, 0, 0, 2, -2), (0, 0, 0, 0, 0, 0, 2, 2)]
edges = {(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (5, 7)}
for i in range(8):
    for j in range(8):
        want = 8 if i == j else -4 if (min(i, j), max(i, j)) in edges else 0
        assert dot(simples[i], simples[j]) == want

def census_str(counter):
    return {str(k): v for k, v in sorted(counter.items())}

# --- spinor sector censuses ---
spin_pair = Counter(dot(a, b) for a, b in combinations(spin, 2))
assert spin_pair == Counter({-8: 64, -4: 1792, 0: 4480, 4: 1792})
d8_pair = Counter(dot(a, b) for a, b in combinations(d8, 2))
assert d8_pair == Counter({-8: 56, -4: 1344, 0: 3472, 4: 1344})
cross = Counter(dot(a, b) for a in d8 for b in spin)
assert cross == Counter({-4: 3584, 0: 7168, 4: 3584})
assert {tuple(sorted(Counter(dot(s, x) for x in d8).items()))
        for s in spin} == {((-4, 28), (0, 56), (4, 28))}
assert {tuple(sorted(Counter(dot(s, x) for s in spin).items()))
        for x in d8} == {((-4, 32), (0, 64), (4, 32))}
diffs = Counter(tuple(a[t] - b[t] for t in range(8))
                for a in spin for b in spin)
assert len(diffs) == 3153
assert Counter(diffs.values()) == Counter(
    {128: 1, 32: 112, 8: 1120, 2: 1792, 1: 128})
assert {d for d, m in diffs.items() if m == 32} == set(d8)
sums = Counter(tuple(a[t] + b[t] for t in range(8))
               for a, b in combinations(spin, 2))
assert len(sums) == 3025
assert Counter(sums.values()) == Counter({64: 1, 16: 112, 4: 1120, 1: 1792})
assert {d for d, m in sums.items() if m == 16} == set(d8)
# D8 roots orthogonal to a spinor root: 56 of them, 64 distinct sets
orth_sets = {frozenset(r for r in d8 if dot(r, s) == 0) for s in spin}
assert len(orth_sets) == 64 and {len(o) for o in orth_sets} == {56}
rep_orth = sorted(next(iter(orth_sets)))
assert Counter(dot(a, b) for a, b in combinations(rep_orth, 2)) == \
    Counter({-8: 28, -4: 336, 0: 840, 4: 336})

# --- ordered D8 simple chains (memoised mask DP) ---
neg = [0] * 240; zero = [0] * 240
for i, a in enumerate(roots):
    for j, b in enumerate(roots):
        d = dot(a, b)
        if d == -4:
            neg[i] |= 1 << j
        elif d == 0:
            zero[i] |= 1 << j

def req(i, j):
    return -4 if (min(i, j), max(i, j)) in edges else 0

@lru_cache(maxsize=None)
def chain_count(pos, masks):
    if pos == 8:
        return 1
    cand = masks[0]; total = 0
    while cand:
        lsb = cand & -cand; j = lsb.bit_length() - 1; cand -= lsb
        total += chain_count(pos + 1, tuple(
            masks[k - pos] & (neg[j] if req(pos, k) == -4 else zero[j])
            for k in range(pos + 1, 8)))
    return total

# Weyl group is transitive on roots (reflection orbit check below in
# orbit section is for subsystems; here use all root reflections on
# one root), so count chains with first root fixed and multiply by 240.
def reflect_root(r, a):
    d = dot(r, a) // 4
    return tuple(r[t] - d * a[t] for t in range(8))
root_orbit = {roots[0]}; stack = [roots[0]]
while stack:
    x = stack.pop()
    for a in roots:
        y = reflect_root(x, a)
        if y not in root_orbit:
            root_orbit.add(y); stack.append(y)
assert len(root_orbit) == 240
first = 0
ordered_chains = 240 * chain_count(1, tuple(
    neg[first] if req(0, k) == -4 else zero[first]
    for k in range(1, 8)))
assert ordered_chains == 1393459200, ordered_chains
assert ordered_chains % 240 == 0
chains_per_root = ordered_chains // 240
assert chains_per_root == 5806080
d8_mask = sum(1 << idx[r] for r in d8)
# D8 Weyl group transitive on D8 roots: reflection closure of one root
# under the D8 simples is all 112 roots, so fix first simple, x112.
closure = {d8[0]}; stack = [d8[0]]
while stack:
    x = stack.pop()
    for a in simples:
        y = reflect_root(x, a)
        if y not in closure:
            closure.add(y); stack.append(y)
assert closure == set(d8)
chain_count.cache_clear()
first = idx[d8[0]]
canonical_bases = 112 * chain_count(1, tuple(
    d8_mask & (neg[first] if req(0, k) == -4 else zero[first])
    for k in range(1, 8)))
assert canonical_bases == 10321920, canonical_bases
assert ordered_chains % canonical_bases == 0
n_subsystems = ordered_chains // canonical_bases
assert n_subsystems == 135

# --- Weyl orbit of canonical D8 under E8 simple reflections ---
e8_simples = [(1, -1, -1, -1, -1, -1, -1, 1), (2, 2, 0, 0, 0, 0, 0, 0),
              (-2, 2, 0, 0, 0, 0, 0, 0), (0, -2, 2, 0, 0, 0, 0, 0),
              (0, 0, -2, 2, 0, 0, 0, 0), (0, 0, 0, -2, 2, 0, 0, 0),
              (0, 0, 0, 0, -2, 2, 0, 0), (0, 0, 0, 0, 0, -2, 2, 0)]
def reflect(r, a):
    d = dot(r, a) // 4
    return tuple(r[t] - d * a[t] for t in range(8))

start = frozenset(idx[r] for r in d8)
orbit = {start: tuple(idx[s] for s in simples)}
queue = deque([start])
while queue:
    cur = queue.popleft()
    cur_simples = [roots[i] for i in orbit[cur]]
    for a in e8_simples:
        im = frozenset(idx[reflect(roots[i], a)] for i in cur)
        if im not in orbit:
            orbit[im] = tuple(idx[reflect(s, a)] for s in cur_simples)
            queue.append(im)
assert len(orbit) == 135
# orbit x bases = chains: the orbit is ALL D8 subsystems
assert len(orbit) * canonical_bases == ordered_chains
sets = sorted(orbit, key=lambda s: sorted(s))
assert sets[0] == start or start in sets
root_masks = [0] * 240
for n, s in enumerate(sets):
    for i in s:
        root_masks[i] |= 1 << n
root_incidence = Counter(m.bit_count() for m in root_masks)
assert root_incidence == Counter({63: 240})
coincidence = {}
for dval in (-8, -4, 0, 4):
    vals = Counter((root_masks[i] & root_masks[j]).bit_count()
                   for i, j in combinations(range(240), 2)
                   if dot(roots[i], roots[j]) == dval)
    assert len(vals) == 1, (dval, vals)
    coincidence[str(dval)] = next(iter(vals))
assert coincidence == {"-8": 63, "-4": 27, "0": 31, "4": 27}

# --- pair intersections: sizes, components, rank, type ---
nz_mask = [0] * 240
for i, a in enumerate(roots):
    for j, b in enumerate(roots):
        if dot(a, b) != 0:
            nz_mask[i] |= 1 << j

def components(idxs):
    rest = 0
    for i in idxs:
        rest |= 1 << i
    out = []
    while rest:
        lsb = rest & -rest
        comp = lsb; frontier = lsb; rest -= lsb
        while frontier:
            nxt = 0; f = frontier
            while f:
                b = f & -f; nxt |= nz_mask[b.bit_length() - 1]; f -= b
            frontier = nxt & rest
            comp |= frontier; rest &= ~frontier
        out.append({i for i in range(240) if comp >> i & 1})
    return sorted(out, key=len, reverse=True)

def rank_mod(idxs, p=1000003):
    basis = {}
    for i in idxs:
        x = [t % p for t in roots[i]]
        for col in range(8):
            if x[col]:
                if col not in basis:
                    inv = pow(x[col], -1, p)
                    basis[col] = [t * inv % p for t in x]
                    break
                f = x[col]
                x = [(x[t] - f * basis[col][t]) % p for t in range(8)]
    return len(basis)

pair_sizes = Counter()
typed = Counter()
for a, b in combinations(sets, 2):
    inter = a & b
    pair_sizes[len(inter)] += 1
    rest = 0
    for i in inter:
        rest |= 1 << i
    sizes = []
    while rest:
        lsb = rest & -rest
        comp = lsb; frontier = lsb; rest -= lsb
        while frontier:
            nxt = 0; f = frontier
            while f:
                b = f & -f; nxt |= nz_mask[b.bit_length() - 1]; f -= b
            frontier = nxt & rest
            comp |= frontier; rest &= ~frontier
        sizes.append(comp.bit_count())
    typed[(len(inter), tuple(sorted(sizes, reverse=True)))] += 1
assert pair_sizes == Counter({56: 4320, 48: 4725}), pair_sizes
assert typed == Counter({(56, (56,)): 4320, (48, (24, 24)): 4725})
# representative rank/type certificates (pair-orbit transitivity below
# extends them to every pair; intersections are root subsystems since
# each factor is reflection-closed, so components are ADE types and
# (size, rank) fixes A7 resp. D4)
rep56 = next(a & b for a, b in combinations(sets, 2) if len(a & b) == 56)
rep48 = next(a & b for a, b in combinations(sets, 2) if len(a & b) == 48)
assert rank_mod(rep56) == 7
orth56 = [r for r in roots if all(dot(r, roots[i]) == 0 for i in rep56)]
assert len(orth56) == 2  # rank <= 7, with rank_mod 7 gives rank 7: A7
assert Counter(dot(roots[i], roots[j])
               for i, j in combinations(sorted(rep56), 2)) == \
    Counter({-8: 28, -4: 336, 0: 840, 4: 336})
comps48 = components(rep48)
assert [len(c) for c in comps48] == [24, 24]
for c in comps48:
    assert rank_mod(c) == 4
    assert Counter(dot(roots[i], roots[j])
                   for i, j in combinations(sorted(c), 2)) == \
        Counter({-8: 12, -4: 96, 0: 72, 4: 96})  # D4 census
    # components mutually orthogonal
assert all(dot(roots[i], roots[j]) == 0
           for i in comps48[0] for j in comps48[1])
fixed_dist = Counter(len(sets[0] & s) for s in sets)
assert fixed_dist == Counter({112: 1, 56: 64, 48: 70})
set_masks = [sum(1 << i for i in s) for s in sets]
triple = Counter((a & b & c).bit_count()
                 for a, b, c in combinations(set_masks, 3))
assert triple == Counter({48: 1575, 32: 40320, 24: 302400, 16: 56700})

# --- association scheme on 135 subsystems ---
rels = [112, 56, 48]
rel = [[rels.index(len(a & b)) for b in sets] for a in sets]
valencies = [sum(1 for y in range(135) if rel[0][y] == c) for c in range(3)]
assert valencies == [1, 64, 70]
rel_masks = [[0] * 3 for _ in range(135)]
for x in range(135):
    for y in range(135):
        rel_masks[x][rel[x][y]] |= 1 << y
p_matrices = []
for c in range(3):
    mats = set()
    for x in range(135):
        for y in range(135):
            if rel[x][y] == c:
                mats.add(tuple(tuple(
                    (rel_masks[x][a] & rel_masks[y][b]).bit_count()
                    for b in range(3)) for a in range(3)))
    assert len(mats) == 1, (c, len(mats))
    p_matrices.append([list(row) for row in next(iter(mats))])
assert p_matrices == [
    [[1, 0, 0], [0, 64, 0], [0, 0, 70]],
    [[0, 1, 0], [1, 28, 35], [0, 35, 35]],
    [[0, 0, 1], [0, 32, 32], [1, 32, 37]]]
# SRG(135,64,28,32) for the 56-relation; eigenmatrix exact check via
# Bose-Mesner algebra: A1^2 = 64 I + 28 A1 + 32 A2, A2 = J-I-A1
# eigenvalues of A1: 64, 4, -8 with multiplicities 1, 84, 50
eigenmatrix = [[1, 64, 70], [1, 4, -5], [1, -8, 7]]
multiplicities = [1, 84, 50]
assert sum(multiplicities) == 135
for r in range(3):
    # row r must satisfy the intersection-algebra relations
    lam = eigenmatrix[r][1]
    assert lam * lam == 64 + 28 * lam + 32 * eigenmatrix[r][2]
    assert eigenmatrix[r][2] == (70 if r == 0 else -1 - lam)
# primitivity: both relation graphs connected
for c in (1, 2):
    seen = {0}; stack = [0]
    while stack:
        x = stack.pop()
        for y in range(135):
            if rel[x][y] == c and y not in seen:
                seen.add(y); stack.append(y)
    assert len(seen) == 135
# Schurian: E8 simple reflections act; pair orbits = relations
set_index = {s: i for i, s in enumerate(sets)}
perms = []
for a in e8_simples:
    perms.append([set_index[frozenset(idx[reflect(roots[i], a)]
                                       for i in s)] for s in sets])
pair_orbit_sizes = []
for c in range(3):
    start_pair = next((x, y) for x in range(135) for y in range(135)
                      if rel[x][y] == c)
    seen = {start_pair}; stack = [start_pair]
    while stack:
        x, y = stack.pop()
        for p in perms:
            q = (p[x], p[y])
            if q not in seen:
                seen.add(q); stack.append(q)
    assert all(rel[x][y] == c for x, y in seen)
    pair_orbit_sizes.append(len(seen))
assert pair_orbit_sizes == [135, 8640, 9450], pair_orbit_sizes

orbit_hash = hashlib.sha256(json.dumps(
    [sorted(s) for s in sets], separators=(",", ":")).encode()).hexdigest()

cert = {
    "crew": 6064,
    "theorem": "D8 census theorem in E8",
    "roots_scaled_norm2": 8,
    "d8_simples": [list(s) for s in simples],
    "d8_roots": [list(r) for r in d8],
    "spinor_roots": [list(r) for r in spin],
    "d8_pair_census": census_str(d8_pair),
    "spinor_pair_census": census_str(spin_pair),
    "cross_census": census_str(cross),
    "spinor_diff_distinct": len(diffs),
    "spinor_diff_multiplicities": census_str(Counter(diffs.values())),
    "spinor_sum_distinct": len(sums),
    "spinor_sum_multiplicities": census_str(Counter(sums.values())),
    "orth_sets_per_spinor": {"size": 56, "distinct": 64},
    "branching_shadow": "248=120+128",
    "global": {
        "ordered_chains": ordered_chains,
        "chains_per_root": chains_per_root,
        "canonical_bases": canonical_bases,
        "d8_subsystems": 135,
        "root_incidence": 63,
        "root_coincidence_by_dot": coincidence,
        "orbit_sha256": orbit_hash,
        "subsystems": [sorted(s) for s in sets],
        "subsystem_simples": [list(orbit[s]) for s in sets],
        "pair_intersection_sizes": census_str(pair_sizes),
        "pair_intersection_types": {"56": "A7", "48": "D4xD4"},
        "fixed_intersection_distribution": census_str(fixed_dist),
        "triple_intersection_sizes": census_str(triple),
    },
    "scheme": {
        "points": 135,
        "relations": ["I", "A7-intersection", "D4xD4-intersection"],
        "valencies": valencies,
        "p_matrices": p_matrices,
        "eigenmatrix": eigenmatrix,
        "multiplicities": multiplicities,
        "srg": [135, 64, 28, 32],
        "pair_orbit_sizes": pair_orbit_sizes,
        "primitive": True,
        "schurian": True,
    },
}
out = HERE / "certificate.json"
out.write_text(json.dumps(cert, indent=1, sort_keys=True) + "\n")
manifest = hashlib.sha256(out.read_bytes()).hexdigest()
(HERE / "manifest.sha256").write_text(f"{manifest}  certificate.json\n")
print(f"certificate {out.stat().st_size} bytes sha256 {manifest}")
print("135 D8 subsystems; pairs 56(A7)x4320 48(D4xD4)x4725; "
      "SRG(135,64,28,32); scheme rank 3 primitive Schurian")
print("ALL GENERATOR ASSERTS PASS")
