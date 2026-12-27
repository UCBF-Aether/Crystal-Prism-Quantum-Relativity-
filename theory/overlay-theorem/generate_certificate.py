#!/usr/bin/env python3
"""Crew 6037: staircase overlay chord theorem certificate generator.

Exact integer/Fraction arithmetic only. Roots: D8+spinor construction
(x2 scaling). Entry layers via Gram-reconstruction span membership.
"""
import json, hashlib
from itertools import combinations, product
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent

roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0] * 8; v[i] = si; v[j] = sj; roots.append(tuple(v))
for signs in product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0:
        roots.append(signs)
roots = sorted(set(roots))
assert len(roots) == 240
index = {r: i for i, r in enumerate(roots)}
def dot(a, b): return sum(x * y for x, y in zip(a, b))
DOT = [[dot(a, b) for b in roots] for a in roots]

alpha = [None,
         (1, -1, -1, -1, -1, -1, -1, 1), (2, 2, 0, 0, 0, 0, 0, 0),
         (-2, 2, 0, 0, 0, 0, 0, 0), (0, -2, 2, 0, 0, 0, 0, 0),
         (0, 0, -2, 2, 0, 0, 0, 0), (0, 0, 0, -2, 2, 0, 0, 0),
         (0, 0, 0, 0, -2, 2, 0, 0), (0, 0, 0, 0, 0, -2, 2, 0)]
edges = {(1, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (2, 4)}
for i, j in combinations(range(1, 9), 2):
    assert dot(alpha[i], alpha[j]) == (-4 if (i, j) in edges else 0)
assert all(alpha[i] in index for i in range(1, 9))

STEPS = {0: [], 1: [1], 2: [1, 5], 3: [1, 3, 5], 4: [1, 3, 4, 5],
         5: [1, 2, 3, 4, 5], 6: [1, 2, 3, 4, 5, 6],
         7: [1, 2, 3, 4, 5, 6, 7], 8: [1, 2, 3, 4, 5, 6, 7, 8]}
ALGEBRA = {0: "0", 1: "U1", 2: "U1xU1", 3: "A2xA1", 4: "A4",
           5: "D5", 6: "E6", 7: "E7", 8: "E8"}
ALGEBRA_ROOTS = {0: 0, 1: 0, 2: 0, 3: 8, 4: 20, 5: 40, 6: 72, 7: 126, 8: 240}
ORTH_TYPE = {0: "E8", 1: "E7", 2: "D6", 3: "A5", 4: "A4",
             5: "A3", 6: "A2", 7: "A1", 8: "0"}

def mat_inv(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] +
         [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        d = A[c][c]; A[c] = [x / d for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]

def span_roots(idxs):
    if not idxs: return frozenset()
    Ginv = mat_inv([[dot(alpha[i], alpha[j]) for j in idxs] for i in idxs])
    out = set()
    for ri, r in enumerate(roots):
        b = [dot(r, alpha[i]) for i in idxs]
        c = [sum(Ginv[i][j] * b[j] for j in range(len(idxs))) for i in range(len(idxs))]
        rec = tuple(sum(c[k] * alpha[idxs[k]][t] for k in range(len(idxs))) for t in range(8))
        if rec == tuple(Fraction(x) for x in r):
            out.add(ri)
    return frozenset(out)

def rank_of(idxs):
    M = [[Fraction(roots[i][t]) for t in range(8)] for i in idxs]
    r = 0
    for c in range(8):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        d = M[r][c]; M[r] = [x / d for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r

adj = []
for i in range(240):
    m = 0
    for j in range(240):
        if i != j and DOT[i][j] != 0: m |= 1 << j
    adj.append(m)
def bits(idxs):
    b = 0
    for i in idxs: b |= 1 << i
    return b
def component_sizes(mask):
    sizes, rest = [], mask
    while rest:
        seed = rest & -rest; comp = seed; frontier = seed
        while frontier:
            nxt, f = 0, frontier
            while f:
                lsb = f & -f; nxt |= adj[lsb.bit_length() - 1]; f ^= lsb
            frontier = nxt & rest & ~comp; comp |= frontier
        sizes.append(comp.bit_count()); rest &= ~comp
    return tuple(sorted(sizes, reverse=True))

S = {n: span_roots(STEPS[n]) for n in range(9)}
ORTH = {n: frozenset(i for i, r in enumerate(roots)
                     if all(dot(r, alpha[j]) == 0 for j in STEPS[n])) for n in range(9)}
entry = {ri: min(n for n in range(9) if ri in S[n]) for ri in range(240)}
entry_counts = Counter(entry.values())

# B2: coefficient support mechanism. Coeffs of root in simple basis via
# inverse Gram of all 8 simples: c = Ginv * b, b_i = <r, alpha_i>.
Ginv8 = mat_inv([[dot(alpha[i], alpha[j]) for j in range(1, 9)] for i in range(1, 9)])
support_entry_ok = True
coeff_table = {}
for ri, r in enumerate(roots):
    b = [dot(r, alpha[i]) for i in range(1, 9)]
    c = [sum(Ginv8[i][j] * b[j] for j in range(8)) for i in range(8)]
    assert all(x.denominator == 1 for x in c)
    c = [int(x) for x in c]
    coeff_table[ri] = c
    assert all(x >= 0 for x in c) or all(x <= 0 for x in c)
    supp = {i + 1 for i, x in enumerate(c) if x != 0}
    pred = min(n for n in range(9) if supp <= set(STEPS[n]))
    if pred != entry[ri]: support_entry_ok = False
    assert entry[index[tuple(-x for x in r)]] == entry[ri]  # antipodal preserves layer
print("B2 support determines entry layer for all 240 roots:", support_entry_ok)
assert support_entry_ok

# B1 census
assert [len(S[n]) for n in range(9)] == [0, 2, 4, 8, 20, 40, 72, 126, 240]
assert [len(ORTH[n]) for n in range(9)] == [240, 126, 60, 30, 20, 12, 6, 2, 0]
assert [entry_counts.get(n, 0) for n in range(9)] == [0, 2, 2, 4, 12, 20, 32, 54, 114]
for n in range(9):
    if ORTH[n]:
        assert rank_of(sorted(ORTH[n])) == 8 - n
        assert component_sizes(bits(ORTH[n])) == (len(ORTH[n]),)
    if n >= 3: assert len(S[n]) == ALGEBRA_ROOTS[n]
orth_matrix = [[len(S[i] & ORTH[j]) for j in range(9)] for i in range(9)]
mult_alg = Counter(sum(1 for n in range(3, 9) if ri in S[n]) for ri in range(240))
mult_span = Counter(sum(1 for n in range(1, 9) if ri in S[n]) for ri in range(240))
chords_mult_alg = sum(comb(len(S[n]), 2) for n in range(3, 9))
chords_mult_span = sum(comb(len(S[n]), 2) for n in range(1, 9))
assert (chords_mult_alg, chords_mult_span) == (40109, 40116)

# B3 chord census
chdot = Counter()
for x, y in combinations(range(240), 2):
    e = tuple(sorted((entry[x], entry[y])))
    chdot[(e[0], e[1], DOT[x][y] // 4)] += 1
assert sum(chdot.values()) == 28680
for i in range(1, 9):
    for j in range(i, 9):
        assert chdot[(i, j, 1)] == chdot[(i, j, -1)], (i, j)  # antipodal symmetry
smallest = Counter(max(entry[x], entry[y], 3) for x, y in combinations(range(240), 2))
assert [smallest[n] for n in range(3, 9)] == [28, 162, 590, 1776, 5319, 20805]
anti = Counter(entry[x] for x, y in combinations(range(240), 2) if DOT[x][y] == -8)
assert [anti[n] for n in range(1, 9)] == [1, 1, 2, 6, 10, 16, 27, 57]

# B4 E7 translates
e7_sets = {}
for ri, r in enumerate(roots):
    s = frozenset(i for i in range(240) if DOT[ri][i] == 0)
    e7_sets.setdefault(s, ri)
assert len(e7_sets) == 120 and all(len(s) == 126 for s in e7_sets)
e7_pair = Counter()
for s, t in combinations(e7_sets, 2):
    inter = s & t
    e7_pair[(len(inter), abs(DOT[e7_sets[s]][e7_sets[t]]) // 4,
             component_sizes(bits(inter)))] += 1
assert e7_pair == Counter({(60, 0, (60,)): 3780, (72, 1, (72,)): 3360})
for size, rk in ((60, 6), (72, 6)):
    rep = next(s & t for s, t in combinations(e7_sets, 2) if len(s & t) == size)
    assert rank_of(sorted(rep)) == rk

# B5/B6 E6 translates + A2 relative position
a2_list = []          # (frozenset roots, simple pair (x,y))
seen_a2 = set()
for x, y in combinations(range(240), 2):
    if DOT[x][y] == -4:
        z = index[tuple(roots[x][t] + roots[y][t] for t in range(8))]
        a2 = frozenset([x, y, z] + [index[tuple(-v for v in roots[k])] for k in (x, y, z)])
        if a2 not in seen_a2:
            seen_a2.add(a2); a2_list.append((a2, (x, y)))
assert len(a2_list) == 1120
e6_of_a2 = []
for a2, (x, y) in a2_list:
    e6_of_a2.append(frozenset(i for i in range(240) if DOT[i][x] == 0 and DOT[i][y] == 0))
assert len(set(e6_of_a2)) == 1120 and all(len(s) == 72 for s in e6_of_a2)

def gram_rank(idxs):
    # rank of vectors via Gram matrix fraction elimination
    M = [[Fraction(DOT[i][j]) for j in idxs] for i in idxs]
    n, r = len(M), 0
    for c in range(n):
        p = next((i for i in range(r, n) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        d = M[r][c]; M[r] = [x / d for x in M[r]]
        for i in range(n):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r

e6_pair = Counter()
rel_table = {}        # key -> set of intersection sizes
rel_counts = Counter()
rel_rep_basis = {}    # key -> basis roots of first pair with that key
for (a2a, pa), (a2b, pb), ea, eb in (
        (a2_list[i], a2_list[j], e6_of_a2[i], e6_of_a2[j])
        for i, j in combinations(range(1120), 2)):
    inter = ea & eb
    e6_pair[(len(inter), component_sizes(bits(inter)))] += 1
    shared = len(a2a & a2b)
    cross = Counter(DOT[u][v] // 4 for u in a2a for v in a2b)
    cross_key = tuple(cross[d] for d in (2, 1, 0, -1, -2))
    dim = gram_rank([pa[0], pa[1], pb[0], pb[1]])
    key = (shared, dim, cross_key)
    rel_table.setdefault(key, set()).add(len(inter))
    rel_rep_basis.setdefault(key, [pa[0], pa[1], pb[0], pb[1]])
    rel_counts[(key, len(inter))] += 1
assert e6_pair == Counter({(40, (40,)): 45360, (24, (24,)): 151200,
                           (20, (20,)): 362880, (12, (6, 6)): 67200})
assert sum(e6_pair.values()) == comb(1120, 2)
for size, rk in ((40, 5), (24, 4), (20, 4), (12, 4)):
    rep = next(e6_of_a2[i] & e6_of_a2[j] for i, j in combinations(range(1120), 2)
               if len(e6_of_a2[i] & e6_of_a2[j]) == size)
    assert rank_of(sorted(rep)) == rk
rel_determines = all(len(v) == 1 for v in rel_table.values())
# generated subsystem (roots in span of the two A2s) on one rep per key
def roots_in_span(basis):
    cnt = 0
    for r in range(240):
        # exact projection test via Gram solve on independent subset
        sub = []
        for bidx in basis:
            if gram_rank(sub + [bidx]) > len(sub): sub.append(bidx)
        n = len(sub)
        Ginv = mat_inv([[DOT[sub[i]][sub[j]] for j in range(n)] for i in range(n)])
        b = [DOT[r][sub[i]] for i in range(n)]
        c = [sum(Ginv[i][j] * b[j] for j in range(n)) for i in range(n)]
        rec = tuple(sum(c[k] * roots[sub[k]][t] for k in range(n)) for t in range(8))
        if rec == tuple(Fraction(x) for x in roots[r]): cnt += 1
    return cnt
rel_generated = {key: roots_in_span(basis) for key, basis in rel_rep_basis.items()}
print("generated subsystem root counts by key:", rel_generated)
print("B6 A2 relative-position key determines E6 intersection size:", rel_determines,
      "| distinct keys:", len(rel_table))
for (key, size), cnt in sorted(rel_counts.items()):
    print("  shared=%d dim=%d cross(2,1,0,-1,-2)=%s -> inter %d : %d pairs"
          % (key[0], key[1], key[2], size, cnt))

# B7 canonical vs translates
canon = {}
for n in range(3, 9):
    canon[n] = {
        "vs_e7": dict(sorted(Counter(len(S[n] & s) for s in e7_sets).items())),
        "vs_e6": dict(sorted(Counter(len(S[n] & s) for s in e6_of_a2).items())),
    }
assert canon[6]["vs_e6"] == {12: 120, 20: 648, 24: 270, 40: 81, 72: 1}
assert canon[7]["vs_e7"] == {60: 63, 72: 56, 126: 1}

cert = {
    "theorem": "staircase overlay chord census + translate intersections (Crew 6037)",
    "scaling": "roots x2, norm^2=8, original inner product = scaled/4",
    "simple_roots": [list(alpha[i]) for i in range(1, 9)],
    "steps": {str(n): {"nodes": STEPS[n], "algebra": ALGEBRA[n],
                       "algebra_roots": ALGEBRA_ROOTS[n],
                       "span_roots": sorted(list(roots[i]) for i in S[n]),
                       "orth_type": ORTH_TYPE[n],
                       "orth_roots": sorted(list(roots[i]) for i in ORTH[n]),
                       "mixed": 240 - len(S[n]) - len(ORTH[n]),
                       "entry_layer_size": entry_counts.get(n, 0)}
              for n in range(9)},
    "entry_layer_of_root": [[list(roots[i]), entry[i]] for i in range(240)],
    "coeff_support_determines_entry": support_entry_ok,
    "orth_matrix_Si_cap_orthj": orth_matrix,
    "multiplicity_algebra_steps": {str(k): v for k, v in sorted(mult_alg.items())},
    "multiplicity_spans": {str(k): v for k, v in sorted(mult_span.items())},
    "chords_with_multiplicity_algebra": chords_mult_alg,
    "chords_with_multiplicity_spans": chords_mult_span,
    "distinct_chords": 28680,
    "chord_cells_layer_layer_dot_count": sorted(
        [i, j, d, c] for (i, j, d), c in chdot.items() if c),
    "chords_by_smallest_algebra_step": {str(n): smallest[n] for n in range(3, 9)},
    "antipodal_by_entry_layer": {str(n): anti[n] for n in range(1, 9)},
    "e7_translates": {"count": 120, "size": 126,
                      "defining_root_reps": sorted(list(roots[e7_sets[s]]) for s in e7_sets),
                      "pair_table_size_defdot_components_count": sorted(
                          [sz, dd, list(comp), c] for (sz, dd, comp), c in e7_pair.items())},
    "e6_translates": {"count": 1120, "size": 72,
                      "a2_witness_pairs": sorted([list(roots[x]), list(roots[y])]
                                                 for _, (x, y) in a2_list),
                      "pair_table_size_components_count": sorted(
                          [sz, list(comp), c] for (sz, comp), c in e6_pair.items())},
    "a2_relative_position": {
        "key": "(shared roots, span dim, cross-dot census counts for dot 2,1,0,-1,-2 over 6x6)",
        "determines_intersection_size": rel_determines,
        "table_shared_dim_cross_intersection_pairs": sorted(
            [k[0], k[1], list(k[2]), sz, c] for (k, sz), c in rel_counts.items()),
        "generated_subsystem_roots_by_key_rep": sorted(
            [k[0], k[1], list(k[2]), g] for k, g in rel_generated.items())},
    "canonical_vs_translates": {str(n): canon[n] for n in canon},
}
blob = json.dumps(cert, sort_keys=True, separators=(",", ":")).encode()
(HERE / "certificate.json").write_bytes(blob + b"\n")
digest = hashlib.sha256(blob + b"\n").hexdigest()
(HERE / "manifest.sha256").write_text(f"{digest}  certificate.json\n")
print("certificate bytes", len(blob) + 1, "sha256", digest)
print("ALL GENERATOR CHECKS PASS")
