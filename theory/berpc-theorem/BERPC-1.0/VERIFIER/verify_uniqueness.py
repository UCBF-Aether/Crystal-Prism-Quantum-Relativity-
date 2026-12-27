#!/usr/bin/env python3
"""Verify D5 census + unique 19-position signature.

Independence: the generator found D5 subsystems by Weyl-orbit BFS from
one seed.  This verifier instead enumerates ALL ordered D5 simple
systems inside the E6 centralizer by backtracking (diagram adjacency
constraints only), closes each under its own reflections, and collects
the distinct 40-root subsystems.  Completeness therefore does not rely
on conjugacy or on the generator's seed.
"""
from collections import Counter, deque

from _berpc_verify_common import G, check, idx, load, roots, sig

cert = load("d5_signature.json")
claims = cert["claims"]
a = idx[tuple(cert["simple_roots"]["a"])]
b = idx[tuple(cert["simple_roots"]["b"])]
e6 = [k for k in range(240) if G[k][a] == G[k][b] == 0]
check(len(e6) == claims["e6_roots"] == 72, "E6 centralizer size")
check({tuple(r) for r in cert["e6_roots"]} == {roots[i] for i in e6},
      "certificate E6 root set")


def refl(v, r):
    d = G[v][r]
    return idx[tuple(roots[v][t] - d * roots[r][t] // 4 for t in range(8))]


# D5 diagram: node 0 adjacent to 1,2,3; node 3 adjacent to 4 (branching
# at 0 in this labeling is equivalent under diagram isomorphism; any
# fixed D5 diagram enumerates the same subsystems).
EDGES = {(0, 1), (0, 2), (0, 3), (3, 4)}


def closure(simple):
    seen, dq = set(simple), deque(simple)
    while dq:
        v = dq.popleft()
        for s in simple:
            w = refl(v, s)
            if w not in seen:
                seen.add(w)
                dq.append(w)
    return frozenset(seen)


mine = set()
chosen = []
# Candidate pruning only (no mathematical shortcut): precomputed Gram
# relation sets inside E6, intersected as the diagram constraints accrue.
ADJ = {c: {d for d in e6 if G[c][d] == -4} for c in e6}
ORTH = {c: {d for d in e6 if G[c][d] == 0} for c in e6}


def bt(n, candidates):
    if n == 5:
        # A simple system inside an already-found subsystem generates
        # that subsystem; skip the redundant closure computation.
        if any(set(chosen) <= S for S in mine):
            return
        S = closure(chosen)
        check(len(S) == 40, "D5 closure size 40")
        check(S <= set(e6), "D5 closure inside E6")
        mine.add(S)
        return
    for c in sorted(candidates):
        # Filter candidates for node n+1 against all chosen + c.
        chosen.append(c)
        if n + 1 < 5:
            keep = set(e6) - set(chosen)
            for m in range(n + 1):
                rel = ADJ if (min(m, n + 1), max(m, n + 1)) in EDGES else ORTH
                keep &= rel[chosen[m]]
            bt(n + 1, keep)
        else:
            bt(n + 1, set())
        chosen.pop()


bt(0, set(e6))
check(len(mine) == claims["d5_subsystems"] == 27,
      f"D5 count {len(mine)} != 27")

# Certificate witnesses must equal the independent census exactly.
cert_map = {}
for row in cert["d5_subsystems"]:
    S = frozenset(idx[tuple(r)] for r in row["roots"])
    check(len(S) == 40, "certificate D5 size")
    check(S not in cert_map, "duplicate certificate D5")
    cert_map[S] = (tuple(row["signature"][0]), row["signature"][1])
check(set(cert_map) == mine, "certificate D5 set != independent census")
for S in mine:
    check(cert_map[S] == sig(sorted(S)), "D5 signature mismatch")
    # Structural D5 check: closed under own reflections, antipodal.
    for v in S:
        check(idx[tuple(-x for x in roots[v])] in S, "D5 antipodal")
        for r in S:
            check(refl(v, r) in S, "D5 reflection closure")

posdist = Counter(s[1] for s in cert_map.values())
check({str(k): posdist[k] for k in sorted(posdist)} ==
      claims["position_distribution"], "D5 position distribution")
check(dict(posdist) == {17: 6, 19: 1, 27: 16, 34: 4},
      "D5 position distribution value")
dsig = Counter(s[0] for s in cert_map.values())
check(len(dsig) == claims["signatures"] == 8, "D5 signature count")
check(sorted(dsig.values()) == claims["signature_counts_sorted"]
      == [1, 2, 2, 3, 3, 4, 6, 6], "D5 signature counts")
uniq = [s for s in cert_map.values() if s[1] == 19]
check(len(uniq) == claims["unique_19_count"] == 1, "unique 19-position D5")
check(list(uniq[0][0]) == claims["unique_19_signature"]
      == [4, 0, 0, 0, 0, 0, 24, 0, 0, 0, 12, 0], "unique 19 signature")
check(dsig[uniq[0][0]] == 1, "unique 19 shell signature count")
print("verify_uniqueness: 27 D5, posdist", dict(sorted(posdist.items())),
      "8 signatures, unique 19 x1")
