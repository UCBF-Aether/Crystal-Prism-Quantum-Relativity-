#!/usr/bin/env python3
"""Independently enumerate all A2 embeddings; compare witness set,
signature table, and completeness against a2_orbits.json.  Also verify
the shell-stabilizer order 192 by basis-image backtracking."""
from collections import Counter
from fractions import Fraction as F

from _berpc_verify_common import G, check, idx, load, roots, sh, sig

cert = load("a2_orbits.json")
claims = cert["claims"]

neg = lambda i: idx[tuple(-x for x in roots[i])]
add = lambda i, j: idx[tuple(a + b for a, b in zip(roots[i], roots[j]))]

# Independent census: every ordered pair (i,j) with scaled Gram -4.
mine = {}
for i in range(240):
    for j in range(240):
        if G[i][j] != -4:
            continue
        six = frozenset((i, neg(i), j, neg(j), add(i, j), neg(add(i, j))))
        check(len(six) == 6, "A2 six-set size")
        if six in mine:
            continue
        e6 = [k for k in range(240) if G[k][i] == G[k][j] == 0]
        check(len(e6) == 72, "centralizer size 72")
        mine[six] = sig(e6)

check(len(mine) == claims["a2_embeddings"] == 1120,
      f"A2 count {len(mine)} != 1120")

# Witness-by-witness: certificate set must equal the independent census,
# with matching signatures.  This is the completeness check: a missing,
# extra, duplicated, or mis-signed embedding fails here.
cert_map = {}
for row in cert["embeddings"]:
    six = frozenset(idx[tuple(r)] for r in row["roots"])
    check(len(six) == 6, "certificate embedding size")
    check(six not in cert_map, "duplicate certificate embedding")
    cert_map[six] = (tuple(row["signature"][0]), row["signature"][1])
check(set(cert_map) == set(mine), "certificate embedding set != census")
for six, s in mine.items():
    check(cert_map[six] == s, f"signature mismatch for {sorted(six)}")

sigs = Counter(mine.values())
check(len(sigs) == claims["signatures"] == 45, "signature count")
table = {(tuple(r["signature"][0]), r["signature"][1]): r["count"]
         for r in cert["signature_table"]}
check(table == dict(sigs), "signature table mismatch")
posdist = Counter()
for (occ, pos), c in sigs.items():
    posdist[pos] += c
check({str(k): posdist[k] for k in sorted(posdist)} ==
      claims["centralizer_position_distribution"], "position distribution")
check(dict(posdist) == {35: 80, 51: 512, 64: 120, 72: 408},
      "position distribution value")
rep = (tuple(claims["representative_signature"][0]),
       claims["representative_signature"][1])
check(sigs[rep] == claims["representative_signature_count"] == 4,
      "representative signature count")
check(min(posdist) == claims["minimum_positions"] == 35, "minimum positions")
check(posdist[35] == claims["embeddings_at_minimum"] == 80, "count at minimum")

# Shell stabilizer: linear maps permuting roots and preserving shells,
# counted by images of a fixed simple basis (exact Gram-constrained DFS,
# coordinates by exact linear solve -- independent of generator, which
# does not compute this at all).
basis = [(1, -1, -1, -1, -1, -1, -1, 1), (2, 2, 0, 0, 0, 0, 0, 0),
         (-2, 2, 0, 0, 0, 0, 0, 0), (0, -2, 2, 0, 0, 0, 0, 0),
         (0, 0, -2, 2, 0, 0, 0, 0), (0, 0, 0, -2, 2, 0, 0, 0),
         (0, 0, 0, 0, -2, 2, 0, 0), (0, 0, 0, 0, 0, -2, 2, 0)]
bidx = [idx[x] for x in basis]


def solve(mat, rhs):
    M = [row[:] + [rhs[i]] for i, row in enumerate(mat)]
    for c in range(8):
        p = next(r for r in range(c, 8) if M[r][c])
        M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(8):
            if r != c and M[r][c]:
                M[r] = [x - M[r][c] * y for x, y in zip(M[r], M[c])]
    return [M[i][8] for i in range(8)]


GramB = [[F(G[bidx[i]][bidx[j]], 4) for j in range(8)] for i in range(8)]
coords = []
for v in range(240):
    c = solve(GramB, [F(G[v][bidx[j]], 4) for j in range(8)])
    check(all(x.denominator == 1 for x in c), "basis coordinates integral")
    coords.append([int(x) for x in c])

assign, used, count = [-1] * 8, set(), 0


def dfs(k):
    global count
    if k == 8:
        for v in range(240):
            img = tuple(sum(coords[v][i] * roots[assign[i]][t]
                            for i in range(8)) for t in range(8))
            j = idx.get(img)
            if j is None or sh[j] != sh[v]:
                return
        count += 1
        return
    for cand in range(240):
        if cand in used or sh[cand] != sh[bidx[k]]:
            continue
        if any(G[cand][assign[m]] != G[bidx[k]][bidx[m]] for m in range(k)):
            continue
        assign[k] = cand
        used.add(cand)
        dfs(k + 1)
        used.remove(cand)
        assign[k] = -1


dfs(0)
check(count == claims["shell_stabilizer_order"] == 192,
      f"stabilizer {count} != 192")
print("verify_orbits: 1120 A2, 45 signatures, posdist",
      dict(sorted(posdist.items())), "stabilizer 192")
