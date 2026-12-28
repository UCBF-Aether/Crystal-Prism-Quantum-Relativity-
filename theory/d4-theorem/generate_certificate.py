#!/usr/bin/env python3
"""Crew 6048: D4 triality census certificate generator.
Exact integer/Fraction arithmetic only. E8 roots x2-scaled
(norm^2=8; unscaled dot = scaled/4), D8+spinor construction.
Canonical D4xD4 coordinate split R^8=R^4+R^4; mixed sectors
vv/ss/cc project bijectively onto 8x8 triality weight pairs."""
import json, hashlib
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0]*8; v[i] = si; v[j] = sj; roots.append(tuple(v))
for s in product((1, -1), repeat=8):
    if s.count(-1) % 2 == 0:
        roots.append(s)
roots = sorted(set(roots)); assert len(roots) == 240
dot = lambda a, b: sum(x*y for x, y in zip(a, b))

def is_d4_half(x):
    return sorted(abs(t) for t in x) == [0, 0, 2, 2]
def sector(r):
    a, b = r[:4], r[4:]
    if is_d4_half(a) and not any(b): return "L"
    if not any(a) and is_d4_half(b): return "R"
    if all(abs(t) == 1 for t in r):
        return "ss" if a[:].count(-1) % 2 == 0 else "cc"
    return "vv"
secs = {s: [r for r in roots if sector(r) == s]
        for s in ("L", "R", "vv", "ss", "cc")}
assert {s: len(v) for s, v in secs.items()} == \
    {"L": 24, "R": 24, "vv": 64, "ss": 64, "cc": 64}
# right D4 = orthogonal complement of left
orth = [r for r in roots if all(dot(r, x) == 0 for x in secs["L"])]
assert sorted(orth) == secs["R"]

wv = []
for i in range(4):
    for s in (2, -2):
        v = [0]*4; v[i] = s; wv.append(tuple(v))
ws = [s for s in product((1, -1), repeat=4) if s.count(-1) % 2 == 0]
wc = [s for s in product((1, -1), repeat=4) if s.count(-1) % 2 == 1]
weights = {"v": sorted(wv), "s": sorted(ws), "c": sorted(wc)}
d4 = sorted(r[:4] for r in secs["L"]); assert len(d4) == 24
assert d4 == sorted(r[4:] for r in secs["R"])

# sector projection bijection onto weight pairs
sec_type = {"vv": "v", "ss": "s", "cc": "c"}
sector_entries = {}
for sec, typ in sec_type.items():
    W = weights[typ]; idx = {w: i for i, w in enumerate(W)}
    entries = [{"root": list(r), "left": idx[r[:4]], "right": idx[r[4:]]}
               for r in secs[sec]]
    assert len({(e["left"], e["right"]) for e in entries}) == 64
    sector_entries[sec] = entries

def census_str(counter):
    return {str(k): v for k, v in sorted(counter.items())}

weight_census = {}
for typ, W in weights.items():
    assert {dot(w, w) for w in W} == {4}
    pair = Counter(dot(a, b) for a, b in combinations(W, 2))
    assert pair == Counter({-4: 4, 0: 24}), pair
    # srg(8,6,4,6) for dot-0 adjacency
    adj = {i: {j for j in range(8) if j != i and dot(W[i], W[j]) == 0}
           for i in range(8)}
    assert {len(v) for v in adj.values()} == {6}
    lam = {len(adj[i] & adj[j]) for i, j in combinations(range(8), 2)
           if dot(W[i], W[j]) == 0}
    mu = {len(adj[i] & adj[j]) for i, j in combinations(range(8), 2)
          if dot(W[i], W[j]) == -4}
    assert lam == {4} and mu == {6}
    diffs = Counter(tuple(a[t]-b[t] for t in range(4))
                    for a in W for b in W)
    assert len(diffs) == 33
    assert Counter(diffs.values()) == Counter({8: 1, 2: 24, 1: 8})
    assert {d for d, m in diffs.items() if m == 2} == set(d4)
    sums = Counter(tuple(a[t]+b[t] for t in range(4))
                   for a, b in combinations(W, 2))
    assert len(sums) == 25
    assert Counter(sums.values()) == Counter({4: 1, 1: 24})
    assert {d for d, m in sums.items() if m == 1} == set(d4)
    weight_census[typ] = {
        "norm2_scaled": 4, "pair_dots": census_str(pair),
        "srg_dot0": [8, 6, 4, 6],
        "diff_distinct": 33,
        "diff_multiplicities": census_str(Counter(diffs.values())),
        "sum_distinct": 25,
        "sum_multiplicities": census_str(Counter(sums.values()))}

# incidence + orthogonal A3 sets
incidence = {}
all_orth_sets = set()
for typ, W in weights.items():
    per_w = {tuple(sorted(Counter(dot(w, r) for r in d4).items()))
             for w in W}
    per_r = {tuple(sorted(Counter(dot(w, r) for w in W).items()))
             for r in d4}
    assert per_w == {((-4, 6), (0, 12), (4, 6))}
    assert per_r == {((-4, 2), (0, 4), (4, 2))}
    osets = {frozenset(r for r in d4 if dot(w, r) == 0) for w in W}
    assert len(osets) == 4 and {len(o) for o in osets} == {12}
    for o in osets:
        # A3 pair census + connectivity
        pc = Counter(dot(a, b) for a, b in combinations(sorted(o), 2))
        assert pc == Counter({-8: 6, -4: 24, 0: 12, 4: 24}), pc
        seen = {next(iter(o))}; front = list(seen)
        while front:
            x = front.pop()
            for y in o:
                if y not in seen and dot(x, y) == -4:
                    seen.add(y); front.append(y)
        assert seen == set(o)
    all_orth_sets |= osets
    incidence[typ] = {"per_weight_root_dots": {"-4": 6, "0": 12, "4": 6},
                      "per_root_weight_dots": {"-4": 2, "0": 4, "4": 2},
                      "orth_roots_per_weight": 12,
                      "distinct_orth_sets": 4}
assert len(all_orth_sets) == 12

# sector pair censuses
sector_pair = {}
for sec in ("vv", "ss", "cc"):
    pc = Counter(dot(a, b) for a, b in combinations(secs[sec], 2))
    assert pc == Counter({-8: 32, -4: 384, 0: 1216, 4: 384}), pc
    sector_pair[sec + "_internal"] = census_str(pc)
for s1, s2 in combinations(("vv", "ss", "cc"), 2):
    pc = Counter(dot(a, b) for a in secs[s1] for b in secs[s2])
    assert pc == Counter({-4: 1024, 0: 2048, 4: 1024}), pc
    sector_pair[s1 + "_x_" + s2] = census_str(pc)
for sec in ("vv", "ss", "cc"):
    pc = Counter(dot(a, b) for a in secs["L"] for b in secs[sec])
    assert pc == Counter({-4: 384, 0: 768, 4: 384}), pc
    sector_pair["L_x_" + sec] = census_str(pc)

# triality matrix T and swap S (exact fractions)
F = Fraction
T = [[F(1,2), F(1,2), F(1,2), F(1,2)],
     [F(1,2), F(1,2), F(-1,2), F(-1,2)],
     [F(1,2), F(-1,2), F(1,2), F(-1,2)],
     [F(-1,2), F(1,2), F(1,2), F(-1,2)]]
S = [[F(int(i == j)) * (F(-1) if i == 3 else F(1)) for j in range(4)]
     for i in range(4)]
def matmul(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)]
            for i in range(4)]
def apply(M, x):
    return tuple(sum(M[i][j]*x[j] for j in range(4)) for i in range(4))
I4 = [[F(int(i == j)) for j in range(4)] for i in range(4)]
assert matmul(T, matmul(T, T)) == I4 and matmul(T, T) != I4
assert matmul(T, [[T[j][i] for j in range(4)] for i in range(4)]) == I4
assert sum(T[i][i] for i in range(4)) == 1
assert matmul(S, S) == I4
simples = [(2,-2,0,0), (0,2,-2,0), (0,0,2,-2), (0,0,2,2)]
# simples diagram: central index1 joined to leaves 0,2,3
for i, j in combinations(range(4), 2):
    assert dot(simples[i], simples[j]) == (-4 if 1 in (i, j) else 0)
assert [apply(T, tuple(F(t) for t in s)) for s in simples] == \
    [tuple(F(t) for t in simples[k]) for k in (2, 1, 3, 0)]
def wset(typ):
    return {tuple(F(t) for t in w) for w in weights[typ]}
assert {apply(T, w) for w in wset("v")} == wset("c")
assert {apply(T, w) for w in wset("c")} == wset("s")
assert {apply(T, w) for w in wset("s")} == wset("v")
assert {apply(S, w) for w in wset("v")} == wset("v")
assert {apply(S, w) for w in wset("s")} == wset("c")
assert {apply(S, w) for w in wset("c")} == wset("s")
d4F = {tuple(F(t) for t in r) for r in d4}
assert {apply(T, r) for r in d4F} == d4F
assert {apply(S, r) for r in d4F} == d4F
fixed_d4 = sorted(r for r in d4 if apply(T, tuple(F(t) for t in r))
                  == tuple(F(t) for t in r))
assert len(fixed_d4) == 6
pc = Counter(dot(a, b) for a, b in combinations(fixed_d4, 2))
assert pc == Counter({-8: 3, -4: 6, 4: 6}), pc  # A2 census
assert not any(apply(T, w) == w for typ in "vsc" for w in wset(typ))

# diagonal actions on E8
def apply8(M, r):
    return apply(M, tuple(F(t) for t in r[:4])) + \
           apply(M, tuple(F(t) for t in r[4:]))
rootF = {tuple(F(t) for t in r) for r in roots}
assert {apply8(T, r) for r in roots} == rootF
assert {apply8(S, r) for r in roots} == rootF
trans_T = Counter()
for r in roots:
    im = tuple(int(t) for t in apply8(T, r))
    trans_T[(sector(r), sector(im))] += 1
assert trans_T == Counter({("L","L"):24, ("R","R"):24,
                           ("vv","cc"):64, ("cc","ss"):64,
                           ("ss","vv"):64}), trans_T
trans_S = Counter()
for r in roots:
    im = tuple(int(t) for t in apply8(S, r))
    trans_S[(sector(r), sector(im))] += 1
assert trans_S == Counter({("L","L"):24, ("R","R"):24,
                           ("vv","vv"):64, ("ss","cc"):64,
                           ("cc","ss"):64}), trans_S
# TxI does not preserve E8
assert {apply(T, tuple(F(t) for t in r[:4])) +
        tuple(F(t) for t in r[4:]) for r in roots} != rootF
fixed_e8 = [r for r in roots
            if apply8(T, r) == tuple(F(t) for t in r)]
assert len(fixed_e8) == 12
# orbits of TxT
seen = set(); orbit_sizes = Counter()
for r in roots:
    if r in seen: continue
    orb = {r}; cur = r
    for _ in range(2):
        cur = tuple(int(t) for t in apply8(T, cur)); orb.add(cur)
    seen |= orb; orbit_sizes[len(orb)] += 1
assert orbit_sizes == Counter({1: 12, 3: 76}), orbit_sizes
# group <T,S> order 6, full S3 on weight types
group = {tuple(tuple(row) for row in I4)}
front = [I4]
while front:
    g = front.pop()
    for M in (T, S):
        h = matmul(M, g)
        key = tuple(tuple(row) for row in h)
        if key not in group:
            group.add(key); front.append(h)
assert len(group) == 6
perms = set()
for g in group:
    gm = [list(row) for row in g]
    perm = []
    for typ in "vsc":
        img = {apply(gm, w) for w in wset(typ)}
        perm.append(next(t for t in "vsc" if wset(t) == img))
    perms.add(tuple(perm))
assert len(perms) == 6

# global D4 chain census: ordered (leaf, central, leaf, leaf)
def chain_count(universe):
    total = 0
    for c in universe:
        leaves = [r for r in universe if dot(r, c) == -4]
        n = len(leaves)
        orth_mask = [0]*n
        for i in range(n):
            for j in range(n):
                if i != j and dot(leaves[i], leaves[j]) == 0:
                    orth_mask[i] |= 1 << j
        triples = 0
        for i in range(n):
            higher = orth_mask[i] & (~((1 << (i+1)) - 1))
            m = higher
            while m:
                lsb = m & -m; j = lsb.bit_length() - 1; m ^= lsb
                triples += bin(higher & orth_mask[j] &
                               (~((1 << (j+1)) - 1))).count("1")
        total += 6 * triples
    return total
chains = chain_count(roots)
assert chains == 3628800, chains
canon_bases = chain_count(secs["L"])
assert canon_bases == 1152, canon_bases
assert chains % canon_bases == 0
subsystems = chains // canon_bases
assert subsystems == 3150
per_root = subsystems * 24 // 240
assert per_root == 315

cert = {
    "theorem": "D4 triality census theorem (Crew 6048)",
    "scaling": "x2 integer coordinates; norm^2=8 roots, 4 weights; "
               "unscaled dot = scaled/4",
    "decomposition": {"L": 24, "R": 24, "vv": 64, "ss": 64, "cc": 64,
                      "total": 240,
                      "branching_248": "28+28+64+64+64"},
    "left_simples": [list(s) + [0]*4 for s in simples],
    "right_simples": [[0]*4 + list(s) for s in simples],
    "left_roots": [list(r) for r in secs["L"]],
    "right_roots": [list(r) for r in secs["R"]],
    "weights": {t: [list(w) for w in weights[t]] for t in "vsc"},
    "sector_entries": sector_entries,
    "weight_census": weight_census,
    "incidence": incidence,
    "distinct_orth_sets_total": 12,
    "sector_pair_census": sector_pair,
    "triality_matrix": [[str(x) for x in row] for row in T],
    "swap_matrix": [[str(x) for x in row] for row in S],
    "triality": {"order": 3, "trace": 1,
                 "simple_permutation": [2, 1, 3, 0],
                 "weight_cycle": "v->c->s->v",
                 "sector_cycle": "vv->cc->ss->vv",
                 "fixed_d4_roots": [list(r) for r in fixed_d4],
                 "fixed_e8_roots": 12,
                 "e8_orbits": {"1": 12, "3": 76, "total": 88},
                 "txi_preserves_e8": False},
    "s3": {"group_order": 6, "weight_permutations": 6,
           "swap_weight_action": "v fixed, s<->c",
           "swap_sector_action": "vv fixed, ss<->cc"},
    "global": {"ordered_chains": chains,
               "canonical_ordered_bases": canon_bases,
               "d4_subsystems": subsystems,
               "subsystems_per_root": per_root,
               "d4xd4_decompositions_imported_conjugacy": 1575},
}
out = json.dumps(cert, indent=1, sort_keys=True) + "\n"
(HERE / "certificate.json").write_text(out)
digest = hashlib.sha256(out.encode()).hexdigest()
(HERE / "manifest.sha256").write_text(digest + "  certificate.json\n")
print("certificate bytes", len(out.encode()), "sha256", digest)
print("ALL GENERATOR ASSERTIONS PASS")
