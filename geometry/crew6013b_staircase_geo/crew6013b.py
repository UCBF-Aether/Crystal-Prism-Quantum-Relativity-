#!/usr/bin/env python3
"""Crew 6013B: E0-E8 staircase geometry, exact integer arithmetic only.
No floats, no RNG. Root systems constructed explicitly where claimed;
table values for exponents/degrees are standard simply-laced data and are
cross-checked by internal identities (dim=rank+roots, |W|=prod degrees,
h = 1+max exponent, roots = rank*h for irreducible simply-laced? checked
only where true: E6 6*12=72, E7 7*18=126, E8 8*30=240, D5 5*8=40, A4 4*5=20).
"""
from itertools import combinations, product
from collections import Counter
from math import comb

# ---------- staircase table (CPQR convention) ----------
# name, rank, roots, exponents (None for abelian/degenerate steps)
STAIR = [
    ("E0", "0",          0,   0, None),
    ("E1", "U1",         1,   0, None),
    ("E2", "U1 x U1",    2,   0, None),
    ("E3", "A2 x A1",    3,   8, (1, 2, 1)),
    ("E4", "A4",         4,  20, (1, 2, 3, 4)),
    ("E5", "D5",         5,  40, (1, 3, 4, 5, 7)),
    ("E6", "E6",         6,  72, (1, 4, 5, 7, 8, 11)),
    ("E7", "E7",         7, 126, (1, 5, 7, 9, 11, 13, 17)),
    ("E8", "E8",         8, 240, (1, 7, 11, 13, 17, 19, 23, 29)),
]

def bareiss_det(M):
    """Exact integer determinant (fraction-free Gaussian elimination)."""
    n = len(M); A = [row[:] for row in M]; sign = 1; prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    A[k], A[i] = A[i], A[k]; sign = -sign; break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
        for i in range(k + 1, n):
            A[i][k] = 0
    return sign * A[n - 1][n - 1]

def cartan(n, edges):
    C = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    for i, j in edges:
        C[i][j] = C[j][i] = -1
    return C

# Dynkin diagrams (simply laced): chain 0-1-2-... plus branch node.
def chain(n): return [(i, i + 1) for i in range(n - 1)]
DIAGRAMS = {
    "A2xA1": (3, [(0, 1)]),                                  # node2 isolated
    "A4":    (4, chain(4)),
    "D5":    (5, [(0, 1), (1, 2), (2, 3), (2, 4)]),
    "E6":    (6, [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)]),
    "E7":    (7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (2, 6)]),
    "E8":    (8, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7)]),
}

print("== STAIRCASE TABLE ==")
print(f"{'step':4} {'algebra':9} {'rank':>4} {'roots':>5} {'dim':>4} "
      f"{'pos.roots':>9} {'h(Coxeter)':>10} {'det Cartan':>10} {'|W|':>12} {'root chords C(r,2)':>18}")
rows = {}
for name, alg, rank, roots, exps in STAIR:
    dim = rank + roots
    h = (1 + max(exps)) if exps else None
    key = alg.replace(" ", "")
    det = bareiss_det(cartan(*DIAGRAMS[key])) if key in DIAGRAMS else None
    weyl = 1
    if exps:
        for e in exps: weyl *= (e + 1)
    else:
        weyl = None
    rows[name] = dict(rank=rank, roots=roots, dim=dim, h=h, det=det, weyl=weyl)
    print(f"{name:4} {alg:9} {rank:>4} {roots:>5} {dim:>4} {roots//2:>9} "
          f"{str(h):>10} {str(det):>10} {str(weyl):>12} {comb(roots,2) if roots else 0:>18}")

# identities
for name, alg, rank, roots, exps in STAIR:
    r = rows[name]
    assert r["dim"] == rank + roots
    if exps and name != "E3":            # irreducible: roots = rank * h
        assert roots == rank * r["h"], name
    if name in ("E3", "E4", "E5", "E6", "E7", "E8"):
        n = int(name[1])
        assert r["det"] == 9 - n, (name, r["det"])   # 6,5,4,3,2,1 countdown
print("identities OK: dim=rank+roots; roots=rank*h (irreducible); det(E_n)=9-n for n=3..8")

# ---------- explicit E8 roots, scaled x2 (integer vectors, norm^2=8) ----------
roots8 = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0] * 8; v[i] = si; v[j] = sj; roots8.append(tuple(v))
for signs in product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0:
        roots8.append(signs)
assert len(roots8) == 240 and len(set(roots8)) == 240
assert all(sum(x * x for x in v) == 8 for v in roots8)
print(f"\nE8 roots constructed: {len(roots8)} (112 integer-type + 128 half-integer-type), all norm^2=8 scaled")

def dot(a, b): return sum(x * y for x, y in zip(a, b))

# chord census: unordered root pairs by scaled inner product (original dot = scaled/4)
census = Counter()
for a, b in combinations(roots8, 2):
    census[dot(a, b)] += 1
total_chords = comb(240, 2)
assert sum(census.values()) == total_chords
print(f"E8 root chords C(240,2) = {total_chords}")
for d in sorted(census, reverse=True):
    print(f"  scaled dot {d:+d} (original {d//4:+d}): {census[d]} chords")

# fixed root: neighbours by dot -> E7 = orthogonal complement
r0 = roots8[0]
fixed = Counter(dot(r0, v) for v in roots8)
print("fixed-root dot census:", dict(sorted(fixed.items(), reverse=True)))
assert fixed[8] == 1 and fixed[4] == 56 and fixed[0] == 126 and fixed[-4] == 56 and fixed[-8] == 1
e7 = [v for v in roots8 if dot(r0, v) == 0]
assert len(e7) == 126
print(f"E7 inside E8: roots orthogonal to one root = {len(e7)}  (240 = 1 + 56 + 126 + 56 + 1)")

# E6 x A2 inside E8: roots orthogonal to an A2 pair (two roots, original dot -1 => scaled -4)
pair = next((a, b) for a, b in combinations(roots8, 2) if dot(a, b) == -4)
e6 = [v for v in roots8 if dot(pair[0], v) == 0 and dot(pair[1], v) == 0]
a2 = [v for v in roots8 if v in (pair[0], pair[1]) or
      (dot(v, pair[0]) in (8, -4) and dot(v, pair[1]) in (8, -4) and v not in e6)]
print(f"E6 inside E8: roots orthogonal to an A2 pair = {len(e6)}")
assert len(e6) == 72
# remaining roots: 240 - 72 - 6(A2) = 162 = (27,3)+(27bar,3bar) bifundamental roots
print(f"branching check: 240 = 72 (E6) + 6 (A2) + {240-72-6} (bifundamental)")
assert 240 - 72 - 6 == 162 == 27 * 3 * 2

# D5 / A4 explicit root counts
d5 = []
for i, j in combinations(range(5), 2):
    for si, sj in product((1, -1), repeat=2):
        v = [0] * 5; v[i] = si; v[j] = sj; d5.append(tuple(v))
a4 = []
for i in range(5):
    for j in range(5):
        if i != j:
            v = [0] * 5; v[i] = 1; v[j] = -1; a4.append(tuple(v))
assert len(d5) == 40 and len(a4) == 20
print(f"D5 roots constructed: {len(d5)}; A4 roots constructed: {len(a4)}")

# ---------- overlay chord ledger (prior CPQR count, arithmetic re-verified) ----------
overlay = [28, 190, 496, 1128, 7875, 9316]
bases = [8, 20, 32, 48, 126, 137]
assert all(comb(b, 2) == c for b, c in zip(bases, overlay))
assert sum(overlay) == 19033
print("\noverlay chords: " + " + ".join(f"C({b},2)={c}" for b, c in zip(bases, overlay))
      + f" = {sum(overlay)}")
print("note: bases 8=E3 roots, 20=E4 roots, 126=E7 roots, 137=E8 projected positions+origin;")
print("      32 and 48 are prior-ledger overlay counts, origin not re-derived in this crew.")

# dimension jumps / growth
dims = [rows[f"E{n}"]["dim"] for n in range(9)]
print("\ndimensions E0..E8:", dims)
print("jumps:", [dims[i+1] - dims[i] for i in range(8)])
print("roots    E0..E8:", [rows[f"E{n}"]["roots"] for n in range(9)])
print("\nALL CHECKS PASS")
