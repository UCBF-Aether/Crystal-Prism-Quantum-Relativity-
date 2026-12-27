#!/usr/bin/env python3
"""Verify branching 240 = 72 singlet + 6 adjoint + 81 triplet +
81 antitriplet, for the certificate representative and for every one
of the 1120 A2 embeddings (each with an ordered simple pair)."""
from collections import Counter

from _berpc_verify_common import G, check, idx, load, roots

cert = load("branching.json")
a = idx[tuple(cert["simple_roots"]["a"])]
b = idx[tuple(cert["simple_roots"]["b"])]
check(G[a][b] == -4, "simple roots Gram -4")

# Sector by A2 weight (pairings with a, b).  Triplet weights and their
# negatives; adjoint = A2 roots themselves; singlet = centralizer.
SECTOR = {(0, 0): "singlet",
          (2, -1): "adjoint", (-2, 1): "adjoint", (-1, 2): "adjoint",
          (1, -2): "adjoint", (1, 1): "adjoint", (-1, -1): "adjoint",
          (1, 0): "triplet", (-1, 1): "triplet", (0, -1): "triplet",
          (-1, 0): "antitriplet", (1, -1): "antitriplet",
          (0, 1): "antitriplet"}


def sectors(ai, bi):
    out = {}
    for i in range(240):
        check(G[i][ai] % 4 == 0 and G[i][bi] % 4 == 0, "pairing integral")
        w = (G[i][ai] // 4, G[i][bi] // 4)
        check(w in SECTOR, f"unclassified weight {w}")
        out[i] = (w, SECTOR[w])
    return out


mine = sectors(a, b)
counts = Counter(s for _, s in mine.values())
check(counts == Counter(cert["claims"]) - Counter({"total": 240})
      or dict(counts) == {k: cert["claims"][k] for k in
                          ("singlet", "adjoint", "triplet", "antitriplet")},
      f"branching counts {dict(counts)}")
check(dict(counts) == {"singlet": 72, "adjoint": 6,
                       "triplet": 81, "antitriplet": 81}, "81+81+6+72")
# Weight multiplicities: each triplet/antitriplet weight class has 27.
wc = Counter(w for w, _ in mine.values())
for w in [(1, 0), (-1, 1), (0, -1), (-1, 0), (1, -1), (0, 1)]:
    check(wc[w] == 27, f"weight class {w} multiplicity {wc[w]} != 27")

# Certificate witnesses: all 240 roots exactly once, correct labels.
seen = set()
for row in cert["roots"]:
    i = idx[tuple(row["root"])]
    check(i not in seen, "duplicate root in branching certificate")
    seen.add(i)
    check(tuple(row["weight"]) == mine[i][0], "weight label mismatch")
    check(row["sector"] == mine[i][1], "sector label mismatch")
check(seen == set(range(240)), "branching certificate completeness")

# Universality: same branching for every A2 embedding.  Enumerate
# embeddings independently and test one ordered simple pair per embedding
# (sector counts are invariant under the choice of simple pair; the
# triplet/antitriplet split may swap, so test the unordered pair {81,81}).
neg = lambda i: idx[tuple(-x for x in roots[i])]
add = lambda i, j: idx[tuple(x + y for x, y in zip(roots[i], roots[j]))]
done = set()
for i in range(240):
    for j in range(240):
        if G[i][j] != -4:
            continue
        six = frozenset((i, neg(i), j, neg(j), add(i, j), neg(add(i, j))))
        if six in done:
            continue
        done.add(six)
        c = Counter(s for _, s in sectors(i, j).values())
        check(c["singlet"] == 72 and c["adjoint"] == 6
              and sorted((c["triplet"], c["antitriplet"])) == [81, 81],
              f"branching fails for embedding {sorted(six)}: {dict(c)}")
check(len(done) == 1120, "embedding count in branching universality")
print("verify_branching: 72+6+81+81 representative and all 1120 embeddings")
