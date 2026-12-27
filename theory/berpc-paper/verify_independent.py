#!/usr/bin/env python3
"""Crew 6023 independent verifier. Shares NO code with the generator.

Independence, concretely:
  * Roots constructed integer-roots-first (generator: spinor-first),
    then sorted into the certificate's canonical order.
  * Projection arithmetic in Q(phi), keys (a,b)=a+b*phi
    (generator: Q(sqrt5)).
  * D5 census reached as orthogonal complements of A3 subsystems
    enumerated by chain backtracking (generator: reflection-orbit
    BFS inside each E6). E6 census reached by direct A2 pair scan.
  * Every certificate witness is checked from first principles:
    A2 witness -> centralizer equals listed E6; D5 simple system ->
    Gram is D5 and reflection closure equals listed 40 roots;
    signatures/positions recomputed; containment recomputed.

Exact arithmetic only (integers + Fractions). No floats, no RNG.
Usage: verify_independent.py [--cert-dir DIR]
Exit 0 iff every check passes; AssertionError (exit 1) otherwise.
"""
import argparse
import hashlib
import itertools
import json
import sys
from collections import Counter
from fractions import Fraction as F
from functools import cmp_to_key
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--cert-dir", default=str(Path(__file__).resolve().parent))
args = ap.parse_args()
HERE = Path(args.cert_dir)

# ---- manifest -----------------------------------------------------------
manifest = (HERE / "manifest.sha256").read_text().split()
cert_bytes = (HERE / "certificate.json").read_bytes()
assert hashlib.sha256(cert_bytes).hexdigest() == manifest[0], \
    "manifest hash mismatch"
cert = json.loads(cert_bytes)
print("PASS manifest sha256")

# ---- roots: integer-first construction, canonical sort ------------------
_roots = []
for _i, _j in itertools.combinations(range(8), 2):
    for _si, _sj in itertools.product((2, -2), repeat=2):
        _v = [0] * 8
        _v[_i], _v[_j] = _si, _sj
        _roots.append(tuple(_v))
_roots += [s for s in itertools.product((-1, 1), repeat=8)
           if sum(x < 0 for x in s) % 2 == 0]
roots = sorted(set(_roots))
assert len(roots) == 240
assert [list(r) for r in roots] == cert["roots"], "root order mismatch"
idx = {r: i for i, r in enumerate(roots)}
G = [[sum(x * y for x, y in zip(a, b)) for b in roots] for a in roots]
assert all(G[i][i] == 8 for i in range(240))
REFL = [[idx[tuple(roots[v][t] - G[v][r] * roots[r][t] // 4
                    for t in range(8))] for v in range(240)]
        for r in range(240)]
print("PASS roots 240, scaled Gram diagonal 8")

# ---- projection in Q(phi): key (a,b) = a + b*phi ------------------------
# Unnormalised pi coord k: (r_k/2) + phi*(r_{k+4}/2) in scaled coords.
def pkey(r):
    return tuple((F(r[k], 2), F(r[k + 4], 2)) for k in range(3))


def r2(r):
    # sum (a+b phi)^2 = sum (a^2+b^2) + (2ab+b^2) phi   [phi^2=phi+1]
    # divide by (2+phi): multiply by (3-phi)/5.
    A = B = F(0)
    for a, b in pkey(r):
        A += a * a + b * b
        B += 2 * a * b + b * b
    # (A+B phi)(3-phi) = (3A-B) + (3B-A-B) phi = (3A-B)+(2B-A)phi
    return ((3 * A - B) / 5, (2 * B - A) / 5)


def _sign_phi(A, B):
    # sign of A + B*phi = (A + B/2) + (B/2)*sqrt5
    p, q = A + B / 2, B / 2
    if q == 0:
        return (p > 0) - (p < 0)
    if p == 0:
        return (q > 0) - (q < 0)
    if (p > 0) == (q > 0):
        return 1 if p > 0 else -1
    c = (p * p > 5 * q * q) - (p * p < 5 * q * q)
    return c if p > 0 else -c


shell_vals = sorted({r2(r) for r in roots},
                    key=cmp_to_key(lambda p, q: _sign_phi(p[0] - q[0],
                                                          p[1] - q[1])))
assert len(shell_vals) == 12
sh = [shell_vals.index(r2(r)) for r in roots]
assert [sh.count(i) for i in range(12)] == \
    [4, 16, 6, 24, 48, 12, 24, 48, 24, 16, 12, 6]
pos_id = {}
root_pos = [pos_id.setdefault(pkey(r), len(pos_id)) for r in roots]
assert len(pos_id) == 137
print("PASS projection: 137 positions, 12 shells, counts "
      "[4,16,6,24,48,12,24,48,24,16,12,6]")


def signature(idxs):
    occ = [0] * 12
    for i in idxs:
        occ[sh[i]] += 1
    return tuple(occ), len({root_pos[i] for i in idxs})


def closure(simple):
    seen = set(simple)
    stack = list(simple)
    while stack:
        v = stack.pop()
        for s in simple:
            w = REFL[s][v]
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return frozenset(seen)


# ---- E6 witnesses + independent A2 enumeration --------------------------
cert_e6 = []
for entry in cert["e6"]:
    e6 = tuple(entry["roots"])
    assert len(e6) == 72 and len(set(e6)) == 72
    a, b = entry["a2_witness"]
    assert G[a][b] == -4
    c = tuple(roots[a][t] + roots[b][t] for t in range(8))
    assert c in idx, "A2 witness sum not a root"
    centralizer = tuple(k for k in range(240)
                        if G[k][a] == 0 and G[k][b] == 0)
    assert centralizer == e6, "listed E6 != A2 centralizer"
    assert signature(e6) == (tuple(entry["signature"]),
                             entry["positions"])
    cert_e6.append(e6)
assert len(cert_e6) == len(set(cert_e6)) == 1120

indep_e6 = set()
n_a2 = 0
seen_a2 = set()
for a in range(240):
    for b in range(240):
        if G[a][b] == -4:
            c = tuple(roots[a][t] + roots[b][t] for t in range(8))
            if c in idx:
                S = frozenset((a, b, idx[c],
                               idx[tuple(-x for x in roots[a])],
                               idx[tuple(-x for x in roots[b])],
                               idx[tuple(-x for x in c)]))
                if S not in seen_a2:
                    seen_a2.add(S)
                    n_a2 += 1
                    indep_e6.add(tuple(
                        k for k in range(240)
                        if all(G[k][s] == 0 for s in S)))
assert n_a2 == 1120
assert indep_e6 == set(cert_e6), "independent E6 census != certificate"
print("PASS E6: 1120 A2, 1120 distinct centralizers, witnesses valid, "
      "independent census identical")

# ---- D5 witnesses --------------------------------------------------------
EDGES = {(0, 1), (0, 2), (0, 3), (3, 4)}
cert_d5 = []
for entry in cert["d5"]:
    S = frozenset(entry["roots"])
    assert len(S) == 40
    simple = entry["simple"]
    assert len(simple) == 5 and set(simple) <= S
    for i in range(5):
        for j in range(5):
            want = 8 if i == j else (
                -4 if tuple(sorted((i, j))) in EDGES else 0)
            assert G[simple[i]][simple[j]] == want, "simple Gram not D5"
    assert closure(simple) == S, "simple closure != listed D5"
    assert signature(sorted(S)) == (tuple(entry["signature"]),
                                    entry["positions"])
    cert_d5.append(S)
assert len(cert_d5) == len(set(cert_d5)) == 7560
print("PASS D5 witnesses: 7560 distinct, D5 Gram + closure + signature "
      "verified for each")

# ---- independent D5 census: A3 orthogonal complements -------------------
adj = [{j for j in range(240) if G[i][j] == -4} for i in range(240)]
orth = [{j for j in range(240) if G[i][j] == 0} for i in range(240)]
a3_systems = set()
for b in range(240):
    for a in adj[b]:
        for c in adj[b] & orth[a]:
            if a < c:
                a3_systems.add(closure((a, b, c)))
assert len(a3_systems) == 7560 and all(len(s) == 12 for s in a3_systems)
indep_d5 = set()
for S in a3_systems:
    O = frozenset(r for r in range(240) if all(G[r][s] == 0 for s in S))
    assert len(O) == 40
    indep_d5.add(O)
assert indep_d5 == set(cert_d5), \
    "A3-complement D5 census != certificate D5 census"
print("PASS independent D5 census: 7560 A3 subsystems, every orthogonal "
      "complement 40 roots, set identical to certificate")

# ---- containment + aggregates -------------------------------------------
e6_masks = []
for e6 in cert_e6:
    m = 0
    for i in e6:
        m |= 1 << i
    e6_masks.append(m)
for entry, S in zip(cert["d5"], cert_d5):
    m = 0
    for i in S:
        m |= 1 << i
    containing = [ei for ei, em in enumerate(e6_masks) if m & ~em == 0]
    assert containing == entry["e6_containing"]
    assert len(containing) == 4
per_e6 = [[] for _ in cert_e6]
for entry in cert["d5"]:
    for ei in entry["e6_containing"]:
        per_e6[ei].append(entry)
assert all(len(v) == 27 for v in per_e6)
print("PASS containment: 30240 (E6,D5) pairs, 27 D5 per E6, "
      "4 E6 per D5")

e6_sigs = [signature(e6) for e6 in cert_e6]
d5_sigs = [signature(sorted(S)) for S in cert_d5]
assert len({s[0] for s in e6_sigs}) == 45
assert Counter(s[1] for s in e6_sigs) == \
    Counter({35: 80, 51: 512, 64: 120, 72: 408})
assert Counter(s[1] for s in d5_sigs) == \
    Counter({17: 120, 19: 20, 27: 2240, 32: 30, 34: 320, 40: 4830})
assert len({s[0] for s in d5_sigs}) == 196

patterns = Counter()
lock = {}
for ei, entries in enumerate(per_e6):
    pat = tuple(sorted(Counter(e["positions"] for e in entries).items()))
    patterns[pat] += 1
    lock.setdefault(e6_sigs[ei][1], set()).add(pat)
assert patterns == Counter({
    ((17, 6), (19, 1), (27, 16), (34, 4)): 80,
    ((27, 15), (40, 12)): 512,
    ((32, 1), (34, 8), (40, 18)): 120,
    ((40, 27),): 408,
}), patterns
assert all(len(v) == 1 for v in lock.values()), "pattern not locked"
# 19-position D5 iff minimum (35-position) E6, exactly one there
for ei, entries in enumerate(per_e6):
    n19 = sum(1 for e in entries if e["positions"] == 19)
    assert n19 == (1 if e6_sigs[ei][1] == 35 else 0)
print("PASS census aggregates: 45 E6 signatures, position distributions, "
      "4-pattern lock, 19-position iff minimum E6")

SIGMA_STAR = (4, 0, 0, 0, 0, 0, 24, 0, 0, 0, 12, 0)
star = [e for e in cert["d5"] if tuple(e["signature"]) == SIGMA_STAR]
assert len(star) == 1, f"sigma* count {len(star)} != 1"
assert star[0]["positions"] == 19
assert len(star[0]["e6_containing"]) == 4
assert sum(1 for s in d5_sigs if s[1] == 19) == 20
print("PASS GLOBAL UNIQUE OCCUPANCY: sigma*=(4,0,0,0,0,0,24,0,0,0,12,0) "
      "belongs to exactly ONE distinct D5 (19 positions, 4 pair "
      "occurrences); 20 distinct 19-position D5 exist in total")

# aggregates block in certificate matches recomputation
agg = cert["aggregates"]
assert agg["n_a2"] == 1120 and agg["n_e6"] == 1120
assert agg["n_distinct_d5"] == 7560 and agg["n_pairs"] == 30240
assert agg["sigma_star_distinct_d5_count"] == 1
assert agg["d5_signature_classes"] == 196
print("PASS certificate aggregates block")
print("ALL INDEPENDENT VERIFIER CHECKS PASS")
sys.exit(0)
