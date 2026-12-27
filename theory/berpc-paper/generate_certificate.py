#!/usr/bin/env python3
"""Crew 6023 certificate generator.

Route: A2 pair enumeration -> E6 centralizers -> D5 seed + reflection
orbit BFS inside each E6. Exact arithmetic only: integers and
Fractions in Q(sqrt5) for projection keys/shells. No floats, no RNG.
Deterministic; reruns byte-identical.

Output: certificate.json + manifest.sha256 in this directory.
The independent verifier (verify_independent.py) shares no code with
this file: it constructs roots in a different order, uses Q(phi)
keys, and enumerates D5 subsystems as orthogonal complements of A3
subsystems instead of E6 orbits.
"""
import hashlib
import itertools
import json
from collections import Counter, deque
from fractions import Fraction as F
from functools import cmp_to_key
from pathlib import Path

HERE = Path(__file__).resolve().parent

# ---- roots, scaled x2, canonical lexicographic order ------------------
_roots = [s for s in itertools.product((1, -1), repeat=8)
          if sum(x < 0 for x in s) % 2 == 0]
for _i, _j in itertools.combinations(range(8), 2):
    for _si, _sj in itertools.product((2, -2), repeat=2):
        _v = [0] * 8
        _v[_i], _v[_j] = _si, _sj
        _roots.append(tuple(_v))
roots = sorted(set(_roots))
idx = {r: i for i, r in enumerate(roots)}
assert len(roots) == 240
G = [[sum(x * y for x, y in zip(a, b)) for b in roots] for a in roots]
assert all(G[i][i] == 8 for i in range(240))
neg = [idx[tuple(-x for x in r)] for r in roots]
REFL = [[idx[tuple(roots[v][t] - G[v][r] * roots[r][t] // 4
                    for t in range(8))] for v in range(240)]
        for r in range(240)]

# ---- projection keys / shells, exact Q(sqrt5) -------------------------
# pi coord k (unnormalised): x_k/2 + phi * x_{k+4}/2, phi=(1+sqrt5)/2
#   = (x_k + x_{k+4}/2)/2 + (x_{k+4}/4)*sqrt5  in scaled coords r=2x:
#   = (r_k/2 + r_{k+4}/4) + (r_{k+4}/4)*sqrt5.  Stored as (A,B)=A+B*sqrt5.
def pkey(r):
    out = []
    for k in range(3):
        out.append((F(r[k], 2) + F(r[k + 4], 4), F(r[k + 4], 4)))
    return tuple(out)


def r2(r):
    # |pi|^2 = sum (A+B sqrt5)^2 / (2+phi); 1/(2+phi) = (3-phi)/5
    # and phi=(1+sqrt5)/2, so 1/(2+phi) = (5-sqrt5)/10.
    A = B = F(0)
    for p, q in pkey(r):
        A += p * p + 5 * q * q
        B += 2 * p * q
    # (A+B s)(5-s)/10, s=sqrt5: = ((5A-5B) + (5B-A)s)/10
    return ((5 * A - 5 * B) / 10, (5 * B - A) / 10)


def _sign(A, B):
    if B == 0:
        return (A > 0) - (A < 0)
    if A == 0:
        return (B > 0) - (B < 0)
    if (A > 0) == (B > 0):
        return 1 if A > 0 else -1
    c = (A * A > 5 * B * B) - (A * A < 5 * B * B)
    return c if A > 0 else -c


shell_vals = sorted({r2(r) for r in roots},
                    key=cmp_to_key(lambda p, q: _sign(p[0] - q[0],
                                                      p[1] - q[1])))
assert len(shell_vals) == 12, len(shell_vals)
sh = [shell_vals.index(r2(r)) for r in roots]
shell_counts = [sh.count(i) for i in range(12)]
pos_id = {}
root_pos = []
for r in roots:
    root_pos.append(pos_id.setdefault(pkey(r), len(pos_id)))
assert len(pos_id) == 137  # 136 nonzero + origin fiber


def signature(idxs):
    occ = [0] * 12
    for i in idxs:
        occ[sh[i]] += 1
    return tuple(occ), len({root_pos[i] for i in idxs})


# ---- A2 census -> E6 centralizers --------------------------------------
a2s = set()
for a in range(240):
    for b in range(240):
        if G[a][b] == -4:
            c = tuple(roots[a][t] + roots[b][t] for t in range(8))
            if c in idx:
                a2s.add(frozenset((a, b, idx[c], neg[a], neg[b],
                                   neg[idx[c]])))
assert len(a2s) == 1120, len(a2s)

e6_witness = {}  # e6 tuple -> (a,b) A2 simple pair
for S in sorted(a2s, key=lambda s: sorted(s)):
    e6 = tuple(k for k in range(240) if all(G[k][s] == 0 for s in S))
    assert len(e6) == 72
    if e6 not in e6_witness:
        # recover a simple pair from S: two roots with G=-4 whose sum is in S
        pair = None
        for a in sorted(S):
            for b in sorted(S):
                if G[a][b] == -4 and idx[tuple(
                        roots[a][t] + roots[b][t] for t in range(8))] in S:
                    pair = (a, b)
                    break
            if pair:
                break
        assert pair is not None
        e6_witness[e6] = pair
e6_list = sorted(e6_witness)  # canonical order by root tuple
assert len(e6_list) == 1120, len(e6_list)

# ---- D5 seed + orbit BFS per E6 ----------------------------------------
EDGES = {(0, 1), (0, 2), (0, 3), (3, 4)}  # D5 diagram labelling (BERPC T4)


def find_seed(e6):
    e6set = set(e6)
    adj = {c: {d for d in e6 if G[c][d] == -4} for c in e6}
    orth = {c: {d for d in e6 if G[c][d] == 0} for c in e6}
    chosen = []

    def bt(n, cands):
        if n == 5:
            return list(chosen)
        for c in sorted(cands):
            chosen.append(c)
            if n + 1 < 5:
                keep = e6set - set(chosen)
                for m in range(n + 1):
                    rel = adj if (min(m, n + 1), max(m, n + 1)) in EDGES \
                        else orth
                    keep &= rel[chosen[m]]
                got = bt(n + 1, keep)
            else:
                got = list(chosen)
            if got:
                return got
            chosen.pop()
        return None

    seed = bt(0, e6set)
    assert seed is not None
    return seed


def closure(simple):
    seen = set(simple)
    dq = deque(simple)
    while dq:
        v = dq.popleft()
        for s in simple:
            w = REFL[s][v]
            if w not in seen:
                seen.add(w)
                dq.append(w)
    return frozenset(seen)


d5_simple = {}   # frozenset -> simple system list (first found)
per_e6_d5 = []   # list of list of frozensets, aligned with e6_list
for e6 in e6_list:
    seed = find_seed(e6)
    seed_sys = closure(seed)
    assert len(seed_sys) == 40 and seed_sys <= set(e6)
    orbit = {seed_sys: seed}
    dq = deque([seed_sys])
    while dq:
        S = dq.popleft()
        for r in e6:
            T = frozenset(REFL[r][v] for v in S)
            if T not in orbit:
                assert len(T) == 40 and T <= set(e6)
                orbit[T] = [REFL[r][v] for v in orbit[S]]
                dq.append(T)
    assert len(orbit) == 27, len(orbit)
    per_e6_d5.append(sorted(orbit, key=lambda s: sorted(s)))
    for S, simple in orbit.items():
        d5_simple.setdefault(S, simple)

d5_list = sorted(d5_simple, key=lambda s: sorted(s))
assert len(d5_list) == 7560, len(d5_list)
d5_id = {S: i for i, S in enumerate(d5_list)}

# containment recomputed by bitmask (not trusted from BFS bookkeeping)
e6_masks = []
for e6 in e6_list:
    m = 0
    for i in e6:
        m |= 1 << i
    e6_masks.append(m)
containing = [[] for _ in d5_list]
for S in d5_list:
    m = 0
    for i in S:
        m |= 1 << i
    for ei, em in enumerate(e6_masks):
        if m & ~em == 0:
            containing[d5_id[S]].append(ei)
assert all(len(c) == 4 for c in containing)
# BFS bookkeeping agrees with containment
for ei, orbit in enumerate(per_e6_d5):
    assert {d5_id[S] for S in orbit} == {
        i for i, c in enumerate(containing) if ei in c}

# ---- aggregates ---------------------------------------------------------
e6_sigs = [signature(e6) for e6 in e6_list]
d5_sigs = [signature(sorted(S)) for S in d5_list]
SIGMA_STAR = (4, 0, 0, 0, 0, 0, 24, 0, 0, 0, 12, 0)
star_ids = [i for i, s in enumerate(d5_sigs) if s[0] == SIGMA_STAR]

per_e6_patterns = Counter()
pattern_lock = {}
for ei, orbit in enumerate(per_e6_d5):
    posdist = tuple(sorted(Counter(
        signature(sorted(S))[1] for S in orbit).items()))
    per_e6_patterns[posdist] += 1
    pattern_lock.setdefault(e6_sigs[ei][1], set()).add(posdist)

aggregates = {
    "shell_counts": shell_counts,
    "n_positions": len(pos_id),
    "n_a2": len(a2s),
    "n_e6": len(e6_list),
    "e6_signature_classes": len({s[0] for s in e6_sigs}),
    "e6_position_distribution": dict(sorted(
        Counter(s[1] for s in e6_sigs).items())),
    "d5_per_e6": 27,
    "n_pairs": sum(len(c) for c in containing),
    "n_distinct_d5": len(d5_list),
    "e6_per_d5": 4,
    "d5_position_distribution": dict(sorted(
        Counter(s[1] for s in d5_sigs).items())),
    "d5_signature_classes": len({s[0] for s in d5_sigs}),
    "sigma_star": list(SIGMA_STAR),
    "sigma_star_distinct_d5_count": len(star_ids),
    "sigma_star_positions": d5_sigs[star_ids[0]][1] if star_ids else None,
    "sigma_star_pair_count": sum(len(containing[i]) for i in star_ids),
    "n_19pos_distinct_d5": sum(1 for s in d5_sigs if s[1] == 19),
    "per_e6_d5_position_patterns": [
        {"pattern": [[p, c] for p, c in pat], "n_e6": n}
        for pat, n in sorted(per_e6_patterns.items())],
    "pattern_lock": {str(k): [[[p, c] for p, c in pat] for pat in sorted(v)]
                     for k, v in sorted(pattern_lock.items())},
}

cert = {
    "schema": "BERPC-signature-census-certificate/1",
    "crew": "6023",
    "root_order": "lexicographic sort of scaled (x2) E8 roots",
    "roots": [list(r) for r in roots],
    "aggregates": aggregates,
    "e6": [{"roots": list(e6),
            "a2_witness": list(e6_witness[e6]),
            "signature": list(e6_sigs[i][0]),
            "positions": e6_sigs[i][1]}
           for i, e6 in enumerate(e6_list)],
    "d5": [{"roots": sorted(S),
            "simple": d5_simple[S],
            "signature": list(d5_sigs[i][0]),
            "positions": d5_sigs[i][1],
            "e6_containing": containing[i]}
           for i, S in enumerate(d5_list)],
}

cert_path = HERE / "certificate.json"
cert_path.write_text(json.dumps(cert, separators=(",", ":")) + "\n")
digest = hashlib.sha256(cert_path.read_bytes()).hexdigest()
(HERE / "manifest.sha256").write_text(f"{digest}  certificate.json\n")
print(json.dumps(aggregates, indent=1))
print("certificate sha256", digest)
print("ALL GENERATOR CHECKS PASS")
