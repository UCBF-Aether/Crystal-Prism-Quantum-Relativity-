#!/usr/bin/env python3
"""Crew 6014B: staircase overlay geometry, exact counts and intersections.

All E0..E8 steps are overlaid in one ambient E8 root system (240 roots,
scaled x2 integer coordinates, norm^2 = 8, original inner product = scaled/4).

Canonical nested chain by Dynkin node deletion (Bourbaki simple roots):
  E8 {1,2,3,4,5,6,7,8} > E7 {1..7} > E6 {1..6} > E5=D5 {1..5}
  > E4=A4 {1,3,4,5} > E3=A2xA1 {1,3,5} > E2 span {1,5} > E1 span {1} > E0 {}.
E1/E2 are CPQR-convention abelian steps (U1, U1xU1, zero algebra roots);
their spans still contain the simple roots +-alpha1 (and +-alpha5), so
span-root counts (2 and 4) are reported separately and never conflated
with algebra root counts (0 and 0).

Exact integer / Fraction arithmetic only. No floats, no RNG.
"""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
from math import comb

# ---------- ambient E8 roots, scaled x2 ----------
roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0] * 8; v[i] = si; v[j] = sj; roots.append(tuple(v))
for signs in product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0:
        roots.append(signs)
assert len(roots) == 240 and len(set(roots)) == 240
assert all(sum(x * x for x in v) == 8 for v in roots)
index = {r: i for i, r in enumerate(roots)}

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

# ---------- Bourbaki simple roots, scaled x2 ----------
alpha = [None,
         (1, -1, -1, -1, -1, -1, -1, 1),   # a1 = (e1+e8-e2-...-e7)/2
         (2, 2, 0, 0, 0, 0, 0, 0),          # a2 = e1+e2
         (-2, 2, 0, 0, 0, 0, 0, 0),         # a3 = e2-e1
         (0, -2, 2, 0, 0, 0, 0, 0),         # a4 = e3-e2
         (0, 0, -2, 2, 0, 0, 0, 0),         # a5 = e4-e3
         (0, 0, 0, -2, 2, 0, 0, 0),         # a6 = e5-e4
         (0, 0, 0, 0, -2, 2, 0, 0),         # a7 = e6-e5
         (0, 0, 0, 0, 0, -2, 2, 0)]         # a8 = e7-e6
for i in range(1, 9):
    assert alpha[i] in index
    assert dot(alpha[i], alpha[i]) == 8
edges = {(1, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (2, 4)}
for i, j in combinations(range(1, 9), 2):
    assert dot(alpha[i], alpha[j]) == (-4 if (i, j) in edges else 0), (i, j)
print("Bourbaki simple roots verified: Gram diag 2, edges a1-a3-a4-a5-a6-a7-a8, a2-a4 (original scaling)")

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
    """E8 roots lying in span of the given simple roots (exact reconstruction)."""
    if not idxs:
        return frozenset()
    Ginv = mat_inv([[dot(alpha[i], alpha[j]) for j in idxs] for i in idxs])
    out = set()
    for ri, r in enumerate(roots):
        b = [dot(r, alpha[i]) for i in idxs]
        c = [sum(Ginv[i][j] * b[j] for j in range(len(idxs)))
             for i in range(len(idxs))]
        rec = tuple(sum(c[k] * alpha[idxs[k]][t] for k in range(len(idxs)))
                    for t in range(8))
        if rec == tuple(Fraction(x) for x in r):
            out.add(ri)
    return frozenset(out)

def rank_of(idxs):
    M = [[Fraction(roots[i][t]) for t in range(8)] for i in idxs]
    r = 0
    for c in range(8):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        d = M[r][c]; M[r] = [x / d for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r

# adjacency bitmasks (dot != 0) for component partitions
adj = []
for i, r in enumerate(roots):
    m = 0
    for j, s in enumerate(roots):
        if i != j and dot(r, s) != 0:
            m |= 1 << j
    adj.append(m)

def bits(idxs):
    b = 0
    for i in idxs:
        b |= 1 << i
    return b

def component_sizes(mask):
    sizes = []
    rest = mask
    while rest:
        seed = rest & -rest
        comp = seed
        frontier = seed
        while frontier:
            nxt = 0
            f = frontier
            while f:
                lsb = f & -f
                nxt |= adj[lsb.bit_length() - 1]
                f ^= lsb
            frontier = nxt & rest & ~comp
            comp |= frontier
        sizes.append(comp.bit_count())
        rest &= ~comp
    return tuple(sorted(sizes, reverse=True))

# ---------- canonical overlay ----------
S = {n: span_roots(STEPS[n]) for n in range(9)}
ORTH = {n: frozenset(i for i, r in enumerate(roots)
                     if all(dot(r, alpha[j]) == 0 for j in STEPS[n]))
        for n in range(9)}

print("\n== CANONICAL OVERLAY (one ambient E8) ==")
print(f"{'step':4} {'algebra':7} {'nodes':16} {'alg.roots':>9} {'span roots':>10} "
      f"{'orth roots':>10} {'orth type':>9} {'mixed':>6} {'entry layer':>11}")
entry = {ri: min(n for n in range(9) if ri in S[n]) for ri in range(240)}
entry_counts = Counter(entry.values())
for n in range(9):
    mixed = 240 - len(S[n]) - len(ORTH[n])
    assert not (S[n] & ORTH[n]) or n == 0
    if n >= 3:
        assert len(S[n]) == ALGEBRA_ROOTS[n]
    print(f"E{n:<3} {ALGEBRA[n]:7} {str(STEPS[n]):16} {ALGEBRA_ROOTS[n]:>9} "
          f"{len(S[n]):>10} {len(ORTH[n]):>10} {ORTH_TYPE[n]:>9} {mixed:>6} "
          f"{entry_counts.get(n, 0):>11}")
assert [len(S[n]) for n in range(9)] == [0, 2, 4, 8, 20, 40, 72, 126, 240]
assert [len(ORTH[n]) for n in range(9)] == [240, 126, 60, 30, 20, 12, 6, 2, 0]
assert [entry_counts.get(n, 0) for n in range(9)] == [0, 2, 2, 4, 12, 20, 32, 54, 114]
for n in range(9):
    if ORTH[n]:
        assert rank_of(sorted(ORTH[n])) == 8 - n
        assert component_sizes(bits(ORTH[n])) == (len(ORTH[n]),)
print("entry layers (first span containing the root): "
      "E1:2 E2:2 E3:4 E4:12 E5:20 E6:32 E7:54 E8:114  (sum 240)")
print("algebra entry increments E3..E8: 8, 12, 20, 32, 54, 114")
print("orthogonal-complement root types: E7, D6, A5, A4, A3, A2, A1, 0 "
      "(rank + root count + connectedness verified)")

# nested intersections / unions
print("\ncanonical pairwise intersections |S_i cap S_j| (nested, = smaller span):")
print("      " + "".join(f"E{j:<5}" for j in range(9)))
for i in range(9):
    row = [len(S[i] & S[j]) for j in range(9)]
    assert row == [min(len(S[i]), len(S[j])) for j in range(9)]
    print(f"  E{i}  " + "".join(f"{v:<6}" for v in row))
assert len(set().union(*[S[n] for n in range(9)])) == 240
assert len(set(S[3]) & set(S[4]) & set(S[5]) & set(S[6]) & set(S[7]) & set(S[8])) == 8
print("union E0..E8 = 240 roots; common intersection E3..E8 = 8 roots (the E3 set)")

print("\n|S_i cap (S_j)^perp|  (roots of step i orthogonal to all of step j):")
print("      " + "".join(f"E{j:<5}" for j in range(9)))
for i in range(9):
    print(f"  E{i}  " + "".join(f"{len(S[i] & ORTH[j]):<6}" for j in range(9)))

# overlay multiplicity
mult_alg = Counter(sum(1 for n in range(3, 9) if ri in S[n]) for ri in range(240))
mult_span = Counter(sum(1 for n in range(1, 9) if ri in S[n]) for ri in range(240))
print(f"\nroot multiplicity across algebra steps E3..E8: {dict(sorted(mult_alg.items()))}")
print(f"root multiplicity across spans E1..E8:       {dict(sorted(mult_span.items()))}")
chords_mult_alg = sum(comb(len(S[n]), 2) for n in range(3, 9))
chords_mult_span = sum(comb(len(S[n]), 2) for n in range(1, 9))
print(f"chords counted with multiplicity: E3..E8 sum C(r,2) = {chords_mult_alg}; "
      f"E1..E8 = {chords_mult_span}; distinct E8 chords = {comb(240, 2)}")
assert chords_mult_alg == 40109 and chords_mult_span == 40116

# ---------- chord census by entry layer ----------
print("\n== CHORDS BY ENTRY LAYER (unordered root pairs, original inner product) ==")
ch = Counter(); chdot = Counter()
for x, y in combinations(range(240), 2):
    e = tuple(sorted((entry[x], entry[y])))
    ch[e] += 1
    chdot[(e, dot(roots[x], roots[y]) // 4)] += 1
assert sum(ch.values()) == comb(240, 2) == 28680
for e in sorted(ch):
    d = {k: chdot[(e, k)] for k in (1, 0, -1, -2) if chdot[(e, k)]}
    print(f"  layers E{e[0]}-E{e[1]}: {ch[e]:>6} chords   dot census {d}")
# smallest algebra step containing both endpoints
smallest = Counter(max(entry[x], entry[y], 3) for x, y in combinations(range(240), 2))
print("chords by smallest algebra step containing both roots: "
      + ", ".join(f"E{n}:{smallest[n]}" for n in range(3, 9)))
assert [smallest[n] for n in range(3, 9)] == [28, 162, 590, 1776, 5319, 20805]
# within-layer antipodal pairs
anti = Counter(entry[x] for x, y in combinations(range(240), 2)
               if dot(roots[x], roots[y]) == -8)
print("antipodal pairs by entry layer: "
      + ", ".join(f"E{n}:{anti[n]}" for n in range(1, 9)) + "  (sum 120)")
assert [anti[n] for n in range(1, 9)] == [1, 1, 2, 6, 10, 16, 27, 57]

# ---------- all E7 translates (orthogonal complement of a root line) ----------
e7_sets = {}
for ri, r in enumerate(roots):
    s = frozenset(i for i, x in enumerate(roots) if dot(r, x) == 0)
    e7_sets.setdefault(s, ri)          # one defining root per antipodal pair
assert len(e7_sets) == 120 and all(len(s) == 126 for s in e7_sets)
e7_pair = Counter()
for s, t in combinations(e7_sets, 2):
    inter = s & t
    e7_pair[(len(inter), abs(dot(roots[e7_sets[s]], roots[e7_sets[t]])) // 4,
             component_sizes(bits(inter)))] += 1
print(f"\n== E7 TRANSLATES: {len(e7_sets)} distinct root sets (one per root line) ==")
for (size, defdot, comps), cnt in sorted(e7_pair.items()):
    typ = {60: "D6", 72: "E6"}[size]
    print(f"  pair intersection {size} roots ({typ}, components {comps}), "
          f"defining-root |dot|={defdot}: {cnt} pairs")
assert e7_pair == Counter({(60, 0, (60,)): 3780, (72, 1, (72,)): 3360})
rep60 = next(s & t for s, t in combinations(e7_sets, 2) if len(s & t) == 60)
rep72 = next(s & t for s, t in combinations(e7_sets, 2) if len(s & t) == 72)
assert rank_of(sorted(rep60)) == 6 and rank_of(sorted(rep72)) == 6

# ---------- all E6 translates (orthogonal complement of an A2 subsystem) ----------
a2_sets = set(); e6_sets = set()
for x, y in combinations(range(240), 2):
    if dot(roots[x], roots[y]) == -4:            # original dot -1
        z = tuple(roots[x][t] + roots[y][t] for t in range(8))
        assert z in index
        a2_sets.add(frozenset([x, y, index[z],
                               index[tuple(-v for v in roots[x])],
                               index[tuple(-v for v in roots[y])],
                               index[tuple(-v for v in z)]]))
        e6_sets.add(frozenset(i for i, r in enumerate(roots)
                              if dot(r, roots[x]) == 0 and dot(r, roots[y]) == 0))
assert len(a2_sets) == 1120 and len(e6_sets) == 1120
assert all(len(s) == 72 for s in e6_sets)
e6_pair = Counter()
for s, t in combinations(e6_sets, 2):
    inter = s & t
    e6_pair[(len(inter), component_sizes(bits(inter)))] += 1
print(f"\n== E6 TRANSLATES: {len(e6_sets)} distinct root sets "
      f"(= {len(a2_sets)} A2 subsystems, orthogonal complements) ==")
E6_TYPE = {40: "D5", 24: "D4", 20: "A4", 12: "A2xA2"}
for (size, comps), cnt in sorted(e6_pair.items(), reverse=True):
    print(f"  pair intersection {size} roots ({E6_TYPE[size]}, components {comps}): {cnt} pairs")
assert e6_pair == Counter({(40, (40,)): 45360, (24, (24,)): 151200,
                           (20, (20,)): 362880, (12, (6, 6)): 67200})
assert sum(e6_pair.values()) == comb(1120, 2)
for size, rk in ((40, 5), (24, 4), (20, 4), (12, 4)):
    rep = next(s & t for s, t in combinations(e6_sets, 2) if len(s & t) == size)
    assert rank_of(sorted(rep)) == rk

# ---------- canonical step vs all translates ----------
print("\n== CANONICAL STEP vs TRANSLATES: intersection-size distributions ==")
for n in range(3, 9):
    d7 = Counter(len(S[n] & s) for s in e7_sets)
    d6 = Counter(len(S[n] & s) for s in e6_sets)
    print(f"  E{n} ({len(S[n])} roots) vs 120 E7 translates: {dict(sorted(d7.items()))}")
    print(f"  E{n} ({len(S[n])} roots) vs 1120 E6 translates: {dict(sorted(d6.items()))}")
assert Counter(len(S[6] & s) for s in e6_sets) == Counter({20: 648, 24: 270, 12: 120, 40: 81, 72: 1})
assert Counter(len(S[7] & s) for s in e7_sets) == Counter({60: 63, 72: 56, 126: 1})

print("\nALL CHECKS PASS")
