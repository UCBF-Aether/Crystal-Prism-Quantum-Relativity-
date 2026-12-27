#!/usr/bin/env python3
"""BERPC-1.0 certificate generator.

Conventions (exact, no floats, no RNG):
  Roots are stored scaled by 2 as integer 8-tuples: D8 roots (+-2,+-2,0..)
  and spinor roots (+-1,...) with an even number of minus signs.
  Scaled Gram G = 4 * (actual inner product); root norm G=8 (actual 2).
  Projection pi(x) = (x_k + phi x_{k+4})/sqrt(2+phi), k=0,1,2, on actual
  coordinates x = stored/2.  Position equality is equality of the exact
  Q(phi) keys ((x_k/2, x_{k+4}/2)) i.e. pairs (a,b) meaning a + b*phi
  before the common 1/sqrt(2+phi) factor.
  Shell of a root = rank of its exact squared projected radius r^2 in
  Q(phi), shells ordered by increasing radius (12 shells incl. origin
  shell of the 4 roots projecting to 0; 137 = 136 nonzero + origin).

This generator is NOT trusted by the verifier: VERIFIER/ rebuilds the
root system in a different order with Q(sqrt5) keys and re-derives every
count, comparing against these certificates witness by witness.
"""
import hashlib
import itertools as it
import json
from collections import Counter, deque
from fractions import Fraction as F
from functools import cmp_to_key
from pathlib import Path

HERE = Path(__file__).resolve().parent

roots = []
for i, j in it.combinations(range(8), 2):
    for si, sj in it.product((2, -2), repeat=2):
        v = [0] * 8
        v[i], v[j] = si, sj
        roots.append(tuple(v))
roots += [s for s in it.product((1, -1), repeat=8)
          if sum(x < 0 for x in s) % 2 == 0]
assert len(roots) == len(set(roots)) == 240
index = {r: i for i, r in enumerate(roots)}
GRAM = [[sum(x * y for x, y in zip(a, b)) for b in roots] for a in roots]


def proj_key(r):
    return tuple((F(r[k], 2), F(r[k + 4], 2)) for k in range(3))


def r2_key(r):
    u = v = F(0)
    for k in range(3):
        x, y = F(r[k], 2), F(r[k + 4], 2)
        u += x * x + y * y
        v += 2 * x * y + y * y
    return ((3 * u - v) / 5, (-u + 2 * v) / 5)  # 1/(2+phi) = (3-phi)/5


def _sgn(A, B):  # exact sign of A + B*sqrt5
    if B == 0:
        return (A > 0) - (A < 0)
    if A == 0:
        return (B > 0) - (B < 0)
    if (A > 0) == (B > 0):
        return 1 if A > 0 else -1
    c = (A * A > 5 * B * B) - (A * A < 5 * B * B)
    return c if A > 0 else -c


shell_keys = sorted({r2_key(r) for r in roots}, key=cmp_to_key(
    lambda p, q: _sgn(p[0] - q[0] + (p[1] - q[1]) / 2, (p[1] - q[1]) / 2)))
shell_of = {k: i for i, k in enumerate(shell_keys)}
root_shell = [shell_of[r2_key(r)] for r in roots]


def signature(idxs):
    return (tuple(sum(root_shell[i] == s for i in idxs)
                  for s in range(len(shell_keys))),
            len({proj_key(roots[i]) for i in idxs}))


def reflect(vi, ri):
    V, R, d = roots[vi], roots[ri], GRAM[vi][ri]
    return index[tuple(V[t] - d * R[t] // 4 for t in range(8))]


neg = lambda i: index[tuple(-x for x in roots[i])]
add = lambda i, j: index[tuple(a + b for a, b in zip(roots[i], roots[j]))]

# ---- A2 census -----------------------------------------------------------
# An A2 embedding = a 6-root subsystem {+-a, +-b, +-(a+b)} with scaled
# Gram(a,b) = -4 (actual -1).  Centralizer = roots orthogonal to a and b
# (72 roots, an E6 root system).  Signature = shell occupancy of the
# centralizer + number of distinct projected positions it occupies.
embeddings = {}
for i in range(240):
    for j in range(240):
        if GRAM[i][j] != -4:
            continue
        six = frozenset((i, neg(i), j, neg(j), add(i, j), neg(add(i, j))))
        if six in embeddings:
            continue
        e6 = [k for k in range(240) if GRAM[k][i] == GRAM[k][j] == 0]
        assert len(e6) == 72
        embeddings[six] = (i, j, e6)
assert len(embeddings) == 1120
sig_counter = Counter(signature(e6) for _, _, e6 in embeddings.values())
posdist = Counter()
for (occ, pos), c in sig_counter.items():
    posdist[pos] += c
assert len(sig_counter) == 45
assert dict(posdist) == {35: 80, 51: 512, 64: 120, 72: 408}

a2_cert = {
    "schema": "BERPC-1.0/a2_orbits",
    "conventions": "roots scaled x2 integer 8-tuples; scaled Gram=4*dot; "
                   "A2 embedding = {+-a,+-b,+-(a+b)}, Gram(a,b)=-4; "
                   "signature = [shell occupancy of 72-root centralizer, "
                   "distinct projected positions]",
    "claims": {
        "roots": 240, "shells": 12, "positions_incl_origin": 137,
        "shell_root_counts": [root_shell.count(s) for s in range(12)],
        "a2_embeddings": 1120, "signatures": 45,
        "centralizer_position_distribution": {str(k): posdist[k]
                                              for k in sorted(posdist)},
        "minimum_positions": 35, "embeddings_at_minimum": 80,
        "representative_signature_count": 4,
        "representative_signature": [[4, 4, 0, 0, 12, 0, 24, 12, 0, 4, 12, 0], 35],
        "shell_stabilizer_order": 192,
    },
    "signature_table": [
        {"signature": [list(occ), pos], "count": c}
        for (occ, pos), c in sorted(sig_counter.items())],
    # Every embedding as a witness: sorted six root vectors + signature.
    "embeddings": [
        {"roots": sorted(list(roots[i]) for i in six),
         "signature": [list(signature(e6)[0]), signature(e6)[1]]}
        for six, (_, _, e6) in sorted(
            embeddings.items(),
            key=lambda kv: sorted(roots[i] for i in kv[0]))],
}

# ---- Branching -----------------------------------------------------------
# Representative A2 with simple roots a, b.  Sector of a root alpha is read
# off its A2 weight (pairings (Gram(alpha,a)/4, Gram(alpha,b)/4)):
#   singlet (E6 centralizer): (0,0)                       -> 72
#   adjoint (the A2 roots):   (2,-1),(-1,2),(1,1)+negs    -> 6
#   triplet 3:                (1,0),(-1,1),(0,-1)         -> 27+27+27=81
#   antitriplet 3bar:         negatives of the above      -> 81
A = (2, 2, 0, 0, 0, 0, 0, 0)
B = (-2, 0, 2, 0, 0, 0, 0, 0)
ai, bi = index[A], index[B]
SECTOR = {(0, 0): "singlet",
          (2, -1): "adjoint", (-2, 1): "adjoint", (-1, 2): "adjoint",
          (1, -2): "adjoint", (1, 1): "adjoint", (-1, -1): "adjoint",
          (1, 0): "triplet", (-1, 1): "triplet", (0, -1): "triplet",
          (-1, 0): "antitriplet", (1, -1): "antitriplet",
          (0, 1): "antitriplet"}
branch_rows = []
for i, r in enumerate(roots):
    w = (GRAM[i][ai] // 4, GRAM[i][bi] // 4)
    assert GRAM[i][ai] % 4 == GRAM[i][bi] % 4 == 0
    branch_rows.append({"root": list(r), "weight": list(w),
                        "sector": SECTOR[w]})
counts = Counter(row["sector"] for row in branch_rows)
assert counts == {"singlet": 72, "adjoint": 6,
                  "triplet": 81, "antitriplet": 81}, counts
branch_cert = {
    "schema": "BERPC-1.0/branching",
    "conventions": "weight = (Gram(alpha,a)/4, Gram(alpha,b)/4) for the "
                   "representative simple roots a,b below; sector table "
                   "as in generate_certificates.py header of this section",
    "simple_roots": {"a": list(A), "b": list(B)},
    "claims": {"singlet": 72, "adjoint": 6, "triplet": 81,
               "antitriplet": 81, "total": 240},
    "roots": sorted(branch_rows, key=lambda row: row["root"]),
}

# ---- D5 census inside the representative E6 ------------------------------
e6 = [k for k in range(240) if GRAM[k][ai] == GRAM[k][bi] == 0]
assert len(e6) == 72
adj = ["01110", "10000", "10000", "10001", "00010"]  # D5 Dynkin diagram
chosen = []


def bt(n):
    if n == 5:
        return list(chosen)
    for c in e6:
        if c not in chosen and all(
                GRAM[c][chosen[m]] == (-4 if adj[n][m] == "1" else 0)
                for m in range(n)):
            chosen.append(c)
            out = bt(n + 1)
            if out:
                return out
            chosen.pop()


simple = bt(0)
assert simple


def bfs(start, step):
    seen, dq = {start}, deque([start])
    while dq:
        for w in step(dq.popleft()):
            if w not in seen:
                seen.add(w)
                dq.append(w)
    return seen


seed = bfs(simple[0], lambda v: [reflect(v, s) for s in simple])
assert len(seed) == 40 and seed <= set(e6)
d5_sets = bfs(frozenset(seed),
              lambda u: [frozenset(reflect(i, r) for i in u) for r in e6])
assert len(d5_sets) == 27
d5_rows = []
for S in d5_sets:
    occ, pos = signature(sorted(S))
    d5_rows.append({"roots": sorted(list(roots[i]) for i in S),
                    "signature": [list(occ), pos]})
d5_rows.sort(key=lambda row: row["roots"])
dpos = Counter(row["signature"][1] for row in d5_rows)
dsig = Counter(tuple(row["signature"][0]) for row in d5_rows)
assert dict(dpos) == {17: 6, 19: 1, 27: 16, 34: 4}
assert len(dsig) == 8 and sorted(dsig.values()) == [1, 2, 2, 3, 3, 4, 6, 6]
uniq = [row for row in d5_rows if row["signature"][1] == 19]
assert len(uniq) == 1 and uniq[0]["signature"][0] == \
    [4, 0, 0, 0, 0, 0, 24, 0, 0, 0, 12, 0]
d5_cert = {
    "schema": "BERPC-1.0/d5_signature",
    "conventions": "D5 subsystems (40 roots) of the representative E6 "
                   "centralizer of a,b; signature as in a2_orbits",
    "simple_roots": {"a": list(A), "b": list(B)},
    "claims": {"e6_roots": 72, "d5_subsystems": 27,
               "position_distribution": {str(k): dpos[k] for k in sorted(dpos)},
               "signatures": 8,
               "signature_counts_sorted": sorted(dsig.values()),
               "unique_19_signature": [4, 0, 0, 0, 0, 0, 24, 0, 0, 0, 12, 0],
               "unique_19_count": 1},
    "e6_roots": sorted(list(roots[i]) for i in e6),
    "d5_subsystems": d5_rows,
}

for name, cert in [("a2_orbits.json", a2_cert),
                   ("branching.json", branch_cert),
                   ("d5_signature.json", d5_cert)]:
    (HERE / name).write_text(json.dumps(cert, indent=1, sort_keys=True) + "\n")
    print("wrote", name)

lines = []
for name in ["a2_orbits.json", "branching.json", "d5_signature.json",
             "generate_certificates.py"]:
    digest = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
    lines.append(f"{digest}  {name}")
(HERE / "manifest.sha256").write_text("\n".join(lines) + "\n")
print("wrote manifest.sha256")
print("claims: 1120 A2, 45 signatures, posdist", dict(sorted(posdist.items())),
      "| branching", dict(counts),
      "| D5 27, posdist", dict(sorted(dpos.items())), "unique 19 x1")
