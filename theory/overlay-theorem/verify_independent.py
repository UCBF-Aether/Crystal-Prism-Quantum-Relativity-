#!/usr/bin/env python3
"""Crew 6037 independent verifier. No shared code with generator.

Roots re-derived from the E8 lattice definition by bounded enumeration
(x2 scaling: coords all even or all odd, norm^2=8, coord sum 0 mod 4).
Entry layers via simple-root coefficient support (coordinate linear
solve), not Gram span reconstruction. Translate intersections via
integer bitmasks.
"""
import json, sys, hashlib
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert_path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "certificate.json"
cert = json.loads(cert_path.read_text())
checks = []
def check(name, ok):
    checks.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)
    return ok

# manifest (only for the shipped certificate path)
if cert_path.name == "certificate.json" and (HERE / "manifest.sha256").exists():
    want = (HERE / "manifest.sha256").read_text().split()[0]
    got = hashlib.sha256(cert_path.read_bytes()).hexdigest()
    check("manifest sha256", want == got)

roots = []
for v in product(range(-2, 3), repeat=8):
    if sum(x * x for x in v) != 8: continue
    if len({x % 2 for x in v}) != 1: continue
    if sum(v) % 4 != 0: continue
    roots.append(v)
roots = sorted(set(roots))
check("240 roots from lattice definition", len(roots) == 240)
index = {r: i for i, r in enumerate(roots)}
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
DOT = [[dot(a, b) for b in roots] for a in roots]
alpha = [tuple(v) for v in cert["simple_roots"]]
check("simple roots are roots with E8 Gram",
      all(a in index for a in alpha) and
      sorted(dot(alpha[i], alpha[j]) for i in range(8) for j in range(i + 1, 8))
      == [-4] * 7 + [0] * 21)

# coefficient support via coordinate solve: alpha as columns, invert 8x8
def invert(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] +
         [Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c])
        A[c], A[p] = A[p], A[c]
        d = A[c][c]; A[c] = [x / d for x in A[c]]
        for r in range(n):
            if r != c and A[r][c]:
                f = A[r][c]; A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]
Binv = invert([[alpha[j][i] for j in range(8)] for i in range(8)])
STEPS = {int(n): cert["steps"][n]["nodes"] for n in cert["steps"]}
entry, support = {}, {}
for ri, r in enumerate(roots):
    c = [sum(Binv[i][j] * r[j] for j in range(8)) for i in range(8)]
    assert all(x.denominator == 1 for x in c)
    supp = {i + 1 for i, x in enumerate(c) if x}
    support[ri] = supp
    entry[ri] = min(n for n in range(9) if supp <= set(STEPS[n]))
cert_entry = {tuple(v): n for v, n in cert["entry_layer_of_root"]}
check("entry layers = coefficient-support prediction, all 240",
      cert["coeff_support_determines_entry"] is True and
      all(cert_entry[r] == entry[index[r]] for r in roots))
check("antipodal preserves entry layer",
      all(entry[index[tuple(-x for x in r)]] == entry[index[r]] for r in roots))

ok = True
for n in range(9):
    st = cert["steps"][str(n)]
    mine_span = sorted(list(roots[i]) for i in range(240)
                       if support[i] <= set(STEPS[n]))
    mine_orth = sorted(list(roots[i]) for i in range(240)
                       if all(dot(roots[i], alpha[j - 1]) == 0 for j in STEPS[n]))
    ok &= mine_span == st["span_roots"] and mine_orth == st["orth_roots"]
    ok &= st["mixed"] == 240 - len(mine_span) - len(mine_orth)
    ok &= st["entry_layer_size"] == sum(1 for i in range(240) if entry[i] == n)
check("step span/orth root sets, mixed, entry sizes (all 9 steps)", ok)
S = {n: {index[tuple(v)] for v in cert["steps"][str(n)]["span_roots"]} for n in range(9)}
ORTH = {n: {index[tuple(v)] for v in cert["steps"][str(n)]["orth_roots"]} for n in range(9)}
check("orth matrix", cert["orth_matrix_Si_cap_orthj"] ==
      [[len(S[i] & ORTH[j]) for j in range(9)] for i in range(9)])
from math import comb
check("chords with multiplicity",
      cert["chords_with_multiplicity_algebra"] == sum(comb(len(S[n]), 2) for n in range(3, 9)) == 40109 and
      cert["chords_with_multiplicity_spans"] == sum(comb(len(S[n]), 2) for n in range(1, 9)) == 40116 and
      cert["distinct_chords"] == 28680)
mult = Counter(sum(1 for n in range(3, 9) if i in S[n]) for i in range(240))
check("overlay multiplicity", cert["multiplicity_algebra_steps"] ==
      {str(k): v for k, v in sorted(mult.items())})

chdot = Counter()
for x, y in combinations(range(240), 2):
    i, j = sorted((entry[x], entry[y]))
    chdot[(i, j, DOT[x][y] // 4)] += 1
check("chord cell table (layer,layer,dot) full recount",
      cert["chord_cells_layer_layer_dot_count"] ==
      sorted([i, j, d, c] for (i, j, d), c in chdot.items() if c))
check("chord +1/-1 symmetry every cell",
      all(chdot[(i, j, 1)] == chdot[(i, j, -1)] for i in range(1, 9) for j in range(i, 9)))
smallest = Counter(max(entry[x], entry[y], 3) for x, y in combinations(range(240), 2))
anti = Counter(entry[x] for x, y in combinations(range(240), 2) if DOT[x][y] == -8)
check("smallest-step + antipodal tables",
      cert["chords_by_smallest_algebra_step"] == {str(n): smallest[n] for n in range(3, 9)} and
      cert["antipodal_by_entry_layer"] == {str(n): anti[n] for n in range(1, 9)})

def mask(idxs):
    m = 0
    for i in idxs: m |= 1 << i
    return m
adj = [mask(j for j in range(240) if j != i and DOT[i][j]) for i in range(240)]
def components(m):
    sizes = []
    while m:
        seed = m & -m; comp = seed; frontier = seed
        while frontier:
            nxt, f = 0, frontier
            while f:
                lsb = f & -f; nxt |= adj[lsb.bit_length() - 1]; f ^= lsb
            frontier = nxt & m & ~comp; comp |= frontier
        sizes.append(comp.bit_count()); m &= ~comp
    return tuple(sorted(sizes, reverse=True))

# E7 translates from root lines
e7 = {}
for ri in range(240):
    e7.setdefault(mask(i for i in range(240) if DOT[ri][i] == 0), ri)
check("120 E7 translates size 126", len(e7) == 120 and
      all(m.bit_count() == 126 for m in e7) and
      cert["e7_translates"]["count"] == 120)
e7_pair = Counter()
for (m, ri), (t, rj) in combinations(e7.items(), 2):
    inter = m & t
    e7_pair[(inter.bit_count(), abs(DOT[ri][rj]) // 4, components(inter))] += 1
check("E7 pair intersection table", cert["e7_translates"]["pair_table_size_defdot_components_count"] ==
      sorted([sz, dd, list(comp), c] for (sz, dd, comp), c in e7_pair.items()))

# A2 subsystems independently: closure of dot=-1 pairs
a2_sets, a2_pair_of = {}, {}
for x, y in combinations(range(240), 2):
    if DOT[x][y] == -4:
        z = index[tuple(roots[x][t] + roots[y][t] for t in range(8))]
        s = frozenset([x, y, z] + [index[tuple(-v for v in roots[k])] for k in (x, y, z)])
        a2_sets.setdefault(s, (x, y))
check("1120 A2 subsystems", len(a2_sets) == 1120)
def a2_closure(a, b):
    s = tuple(a[t] + b[t] for t in range(8))
    return frozenset(index[v] for v in
                     [tuple(a), tuple(b), s,
                      tuple(-x for x in a), tuple(-x for x in b),
                      tuple(-x for x in s)])
cert_a2 = {a2_closure(a, b) for a, b in cert["e6_translates"]["a2_witness_pairs"]}
check("certificate A2 witnesses = independent A2 census", cert_a2 == set(a2_sets))
a2_list = sorted(a2_sets, key=lambda s: sorted(s))
e6_masks = []
for s in a2_list:
    x, y = a2_sets[s]
    e6_masks.append(mask(i for i in range(240) if DOT[i][x] == 0 and DOT[i][y] == 0))
check("1120 E6 translates size 72", len(set(e6_masks)) == 1120 and
      all(m.bit_count() == 72 for m in e6_masks))

def gram_rank(idxs):
    M = [[Fraction(DOT[i][j]) for j in idxs] for i in idxs]
    n, r = len(M), 0
    for c in range(n):
        p = next((i for i in range(r, n) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        d = M[r][c]; M[r] = [x / d for x in M[r]]
        for i in range(n):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r

# packed cross-dot census per (A2, root): base-37 digits for dot 2,1,0,-1,-2
POW = [37**k for k in range(5)]
packed = []
for s_ in a2_list:
    row = []
    for v in range(240):
        acc = 0
        for u in s_:
            acc += POW[2 - DOT[u][v] // 4]
        row.append(acc)
    packed.append(row)
e6_sizes, rel = Counter(), Counter()
comp_rep = {}
for i, j in combinations(range(1120), 2):
    inter = e6_masks[i] & e6_masks[j]
    sz = inter.bit_count()
    e6_sizes[sz] += 1
    if sz not in comp_rep: comp_rep[sz] = components(inter)
    A, B = a2_list[i], a2_list[j]
    acc = 0
    pi = packed[i]
    for v in B: acc += pi[v]
    cross = tuple((acc // POW[k]) % 37 for k in range(5))
    # span dim: 3 iff Gram det of the two simple pairs vanishes (Schur, integer)
    (a1, a2), (b1, b2) = a2_sets[A], a2_sets[B]
    c11, c12, c21, c22 = DOT[a1][b1], DOT[a1][b2], DOT[a2][b1], DOT[a2][b2]
    # M = 48*G_B - C^T [[8,4],[4,8]] C ; G_B = [[8,-4],[-4,8]]
    m11 = 384 - (8*c11*c11 + 8*c11*c21 + 8*c21*c21)
    m12 = -192 - (8*c11*c12 + 4*c11*c22 + 4*c21*c12 + 8*c21*c22)
    m22 = 384 - (8*c12*c12 + 8*c12*c22 + 8*c22*c22)
    dim = 3 if m11 * m22 - m12 * m12 == 0 else 4
    rel[((len(A & B), dim, cross), sz)] += 1
cert_e6 = {(sz, tuple(comp)): c for sz, comp, c in
           cert["e6_translates"]["pair_table_size_components_count"]}
check("E6 pair intersection sizes + component reps",
      all(e6_sizes[sz] == c and comp_rep[sz] == comp
          for (sz, comp), c in cert_e6.items()) and
      sum(e6_sizes.values()) == comb(1120, 2) and len(cert_e6) == 4)
check("A2 relative-position table (4 keys, determines size)",
      cert["a2_relative_position"]["determines_intersection_size"] is True and
      cert["a2_relative_position"]["table_shared_dim_cross_intersection_pairs"] ==
      sorted([k[0], k[1], list(k[2]), sz, c] for (k, sz), c in rel.items()) and
      len({k for k, _ in rel}) == 4)

canon_ok = True
for n in range(3, 9):
    sm = mask(S[n])
    d7 = Counter((sm & m).bit_count() for m in e7)
    d6 = Counter((sm & m).bit_count() for m in e6_masks)
    cc = cert["canonical_vs_translates"][str(n)]
    canon_ok &= cc["vs_e7"] == {str(k): v for k, v in sorted(d7.items())}
    canon_ok &= cc["vs_e6"] == {str(k): v for k, v in sorted(d6.items())}
check("canonical step vs translates distributions", canon_ok)

print(f"{sum(ok for _, ok in checks)}/{len(checks)} PASS")
sys.exit(0 if all(ok for _, ok in checks) else 1)
