#!/usr/bin/env python3
"""Crew 6057: A5 census certificate generator.
Exact integer/Fraction arithmetic only. Roots: D8+spinor, x2 scaling
(norm^2=8; unscaled inner product = scaled/4). Canonical A5 =
Bourbaki nodes {4,5,6,7,8}; orthogonal complement = A2 + A1 with
explicit simples below. Mixed roots split into sectors 72/90/40 by
projection norm^2 triple. Global census by memoised chain DP and
Weyl-orbit BFS over root-index permutations."""
import json, hashlib
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0]*8; v[i] = si; v[j] = sj; roots.append(tuple(v))
for s in product((1, -1), repeat=8):
    if s.count(-1) % 2 == 0:
        roots.append(s)
roots = sorted(set(roots)); assert len(roots) == 240
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
alpha = [None, (1,-1,-1,-1,-1,-1,-1,1), (2,2,0,0,0,0,0,0),
         (-2,2,0,0,0,0,0,0), (0,-2,2,0,0,0,0,0), (0,0,-2,2,0,0,0,0),
         (0,0,0,-2,2,0,0,0), (0,0,0,0,-2,2,0,0), (0,0,0,0,0,-2,2,0)]
edges = {(1,3),(3,4),(4,5),(5,6),(6,7),(7,8),(2,4)}
for i, j in combinations(range(1, 9), 2):
    assert dot(alpha[i], alpha[j]) == (-4 if (i, j) in edges else 0)

def closure(simples):
    gen = set(simples); front = list(gen)
    while front:
        x = front.pop()
        for r in simples:
            c = dot(x, r) // 4
            y = tuple(x[t] - c*r[t] for t in range(8))
            if y not in gen:
                gen.add(y); front.append(y)
    return sorted(gen)

A5_SIM = [alpha[i] for i in (4, 5, 6, 7, 8)]
A2_SIM = [(-2,0,0,0,0,0,0,-2), (1,-1,-1,-1,-1,-1,-1,1)]
A1_SIM = [(-2,0,0,0,0,0,0,2)]
for sim, n in ((A5_SIM, 5), (A2_SIM, 2), (A1_SIM, 1)):
    for i, j in combinations(range(n), 2):
        assert dot(sim[i], sim[j]) == (-4 if j == i+1 else 0)
for s in A5_SIM:
    for t in A2_SIM + A1_SIM:
        assert dot(s, t) == 0
assert dot(A2_SIM[0], A1_SIM[0]) == dot(A2_SIM[1], A1_SIM[0]) == 0
A5 = closure(A5_SIM); A2 = closure(A2_SIM); A1 = closure(A1_SIM)
assert (len(A5), len(A2), len(A1)) == (30, 6, 2)
orth = [r for r in roots if all(dot(r, s) == 0 for s in A5)]
assert set(orth) == set(A2) | set(A1), "complement is exactly A2+A1"
mixed = [r for r in roots if r not in set(A5) and r not in set(orth)]
assert len(mixed) == 202

def pair_census(vecs):
    return {str(k): v for k, v in sorted(
        Counter(dot(vecs[i], vecs[j])
                for i, j in combinations(range(len(vecs)), 2)).items())}
assert pair_census(A5) == {"-8":15,"-4":120,"0":180,"4":120}
assert pair_census(orth) == {"-8":4,"-4":6,"0":12,"4":6}

def labels(r, sim):
    out = []
    for s in sim:
        d = dot(r, s); assert d % 4 == 0
        out.append(d // 4)
    return tuple(out)

def proj(r, sim):
    # inverse-Cartan projection for A_n: G = 4*C,
    # C^{-1}_{ij} = min(i,j) - ij/(n+1)  (1-based)
    n = len(sim)
    b = [dot(r, sim[j]) for j in range(n)]
    x = [sum((Fraction(min(i+1, j+1)) - Fraction((i+1)*(j+1), n+1)) / 4 * b[j]
             for j in range(n)) for i in range(n)]
    return tuple(sum(x[i]*sim[i][t] for i in range(n)) for t in range(8))

def pnorm2(r, sim):
    p = proj(r, sim)
    return sum(v*v for v in p)

SECTOR_KEYS = [(Fraction(10,3), Fraction(8,3), Fraction(2)),
               (Fraction(16,3), Fraction(8,3), Fraction(0)),
               (Fraction(6), Fraction(0), Fraction(2))]
sectors = {k: [] for k in SECTOR_KEYS}
for r in mixed:
    key = (pnorm2(r, A5_SIM), pnorm2(r, A2_SIM), pnorm2(r, A1_SIM))
    assert key in sectors and sum(key) == 8
    sectors[key].append(r)
assert [len(sectors[k]) for k in SECTOR_KEYS] == [72, 90, 40]

P = {(1,0),(0,-1),(-1,1)}; Q = {(-1,0),(0,1),(1,-1)}
# A5 dominant label -> (sector index, A2 chirality set or None)
ORBIT_OF = {}
sector_data = []
for si, key in enumerate(SECTOR_KEYS):
    vecs = sorted(sectors[key])
    joint = [(labels(r, A5_SIM), labels(r, A2_SIM), labels(r, A1_SIM))
             for r in vecs]
    assert len(set(joint)) == len(vecs), "joint labels bijective"
    fib = {}
    for r in vecs:
        fib.setdefault(proj(r, A5_SIM), []).append(r)
    weights = sorted(fib)
    assert len(weights) == (12, 30, 20)[si]
    assert set(len(v) for v in fib.values()) == {(6, 3, 2)[si]}
    # dominant weights present identify the A5 orbits in this sector
    dom = sorted({labels(r, A5_SIM) for r in vecs
                  if all(v >= 0 for v in labels(r, A5_SIM))})
    # chirality: A2 label set seen per A5 label must be P, Q, or {(0,0)}
    chir = {}
    for r in vecs:
        chir.setdefault(labels(r, A5_SIM), set()).add(labels(r, A2_SIM))
    for lab5, s in chir.items():
        assert s in (P, Q, {(0,0)}), (si, lab5, s)
    a1labs = Counter(labels(r, A1_SIM) for r in vecs)
    sector_data.append({
        "norms": [str(x) for x in key],
        "roots": [list(r) for r in vecs],
        "joint_labels": [[list(a), list(b), list(c)] for a, b, c in joint],
        "weights": [[str(x) for x in w] for w in weights],
        "fibers": [[list(r) for r in sorted(fib[w])] for w in weights],
        "dominant_labels": [list(d) for d in dom],
        "a1_label_census": {str(k): v for k, v in sorted(a1labs.items())},
    })
assert sector_data[0]["dominant_labels"] == [[0,0,0,0,1],[1,0,0,0,0]]
assert sector_data[1]["dominant_labels"] == [[0,0,0,1,0],[0,1,0,0,0]]
assert sector_data[2]["dominant_labels"] == [[0,0,1,0,0]]
# chirality correlation at the dominant weights
def chir_at(si, dom):
    s = set()
    for r in sectors[SECTOR_KEYS[si]]:
        if labels(r, A5_SIM) == dom:
            s.add(labels(r, A2_SIM))
    return s
assert chir_at(0, (1,0,0,0,0)) == P and chir_at(0, (0,0,0,0,1)) == Q
assert chir_at(1, (0,1,0,0,0)) == Q and chir_at(1, (0,0,0,1,0)) == P
assert chir_at(2, (0,0,1,0,0)) == {(0,0)}

def frac_census(counter):
    return {str(k): v for k, v in sorted(counter.items())}

weight_censuses = []
for si, key in enumerate(SECTOR_KEYS):
    fib = {}
    for r in sectors[key]:
        fib.setdefault(proj(r, A5_SIM), []).append(r)
    ws = sorted(fib)
    pair = Counter(sum(a*b for a, b in zip(ws[i], ws[j]))
                   for i, j in combinations(range(len(ws)), 2))
    diffs = Counter(tuple(ws[i][t]-ws[j][t] for t in range(8))
                    for i in range(len(ws)) for j in range(len(ws)))
    sums = Counter(tuple(ws[i][t]+ws[j][t] for t in range(8))
                   for i in range(len(ws)) for j in range(i, len(ws)))
    weight_censuses.append({
        "pair_dots": frac_census(pair),
        "diff_distinct": len(diffs),
        "diff_multiplicity": frac_census(Counter(diffs.values())),
        "sum_distinct": len(sums),
        "sum_multiplicity": frac_census(Counter(sums.values())),
    })
assert weight_censuses[0]["pair_dots"] == {"-10/3":6,"-2/3":30,"2/3":30}
assert weight_censuses[1]["pair_dots"] == \
    {"-16/3":15,"-8/3":90,"-4/3":120,"4/3":120,"8/3":90}
assert weight_censuses[2]["pair_dots"] == {"-6":10,"-2":90,"2":90}
assert [w["diff_distinct"] for w in weight_censuses] == [73, 301, 141]
assert [w["sum_distinct"] for w in weight_censuses] == [73, 301, 141]
assert weight_censuses[0]["diff_multiplicity"] == {"1":12,"2":60,"12":1}
assert weight_censuses[1]["diff_multiplicity"] == \
    {"1":30,"2":210,"6":30,"8":30,"30":1}
assert weight_censuses[2]["diff_multiplicity"] == {"1":20,"2":90,"6":30,"20":1}
assert weight_censuses[0]["sum_multiplicity"] == {"1":72,"6":1}
assert weight_censuses[1]["sum_multiplicity"] == {"1":240,"3":30,"4":30,"15":1}
assert weight_censuses[2]["sum_multiplicity"] == {"1":110,"3":30,"10":1}

def cross_census(xs, ys):
    return {str(k): v for k, v in sorted(
        Counter(dot(a, b) for a in xs for b in ys).items())}
sec = [sorted(sectors[k]) for k in SECTOR_KEYS]
sector_censuses = {
    "internal": [pair_census(s) for s in sec],
    "cross_72_90": cross_census(sec[0], sec[1]),
    "cross_72_40": cross_census(sec[0], sec[2]),
    "cross_90_40": cross_census(sec[1], sec[2]),
    "a5_vs_sector": [cross_census(A5, s) for s in sec],
    "complement_vs_sector": [cross_census(orth, s) for s in sec],
}
assert sector_censuses["internal"] == [
    {"-8":36,"-4":648,"0":1224,"4":648},
    {"-8":45,"-4":990,"0":1980,"4":990},
    {"-8":20,"-4":200,"0":360,"4":200}]
assert sector_censuses["cross_72_90"] == {"-4":1440,"0":3600,"4":1440}
assert sector_censuses["cross_72_40"] == {"-4":720,"0":1440,"4":720}
assert sector_censuses["cross_90_40"] == {"-4":720,"0":2160,"4":720}
assert sector_censuses["a5_vs_sector"] == [
    {"-4":360,"0":1440,"4":360},
    {"-4":720,"0":1260,"4":720},
    {"-4":360,"0":480,"4":360}]
assert sector_censuses["complement_vs_sector"] == [
    {"-4":216,"0":144,"4":216},
    {"-4":180,"0":360,"4":180},
    {"-4":40,"0":240,"4":40}]

# --- global chain census by memoised DP over (last, orth-to-earlier) ---
idx = {r: i for i, r in enumerate(roots)}
adj = [0]*240; orthm = [0]*240
for i, a in enumerate(roots):
    for j, b in enumerate(roots):
        d = dot(a, b)
        if d == -4: adj[i] |= 1 << j
        if d == 0: orthm[i] |= 1 << j
ALL = (1 << 240) - 1

@lru_cache(maxsize=None)
def chains_from(last, orth_earlier, depth):
    allowed = adj[last] & orth_earlier
    if depth == 4:
        return bin(allowed).count("1")
    total = 0; m = allowed
    new_orth = orth_earlier & orthm[last]
    while m:
        lsb = m & -m; j = lsb.bit_length() - 1; m -= lsb
        total += chains_from(j, new_orth, depth + 1)
    return total

per_root_start = [chains_from(i, ALL, 1) for i in range(240)]
assert set(per_root_start) == {241920}
total_chains = sum(per_root_start)
assert total_chains == 58060800

# canonical internal chains, explicit recursion
def count_chains(pool):
    pool = list(pool); starts = Counter(); total = 0
    def rec(chosen):
        nonlocal total
        if len(chosen) == 5:
            total += 1; starts[chosen[0]] += 1; return
        for r in pool:
            if r in chosen: continue
            if dot(r, chosen[-1]) != -4: continue
            if any(dot(r, c) != 0 for c in chosen[:-1]): continue
            rec(chosen + [r])
    for r in pool:
        rec([r])
    return total, starts
canon_chains, canon_starts = count_chains(A5)
assert canon_chains == 1440
assert set(canon_starts.values()) == {48} and len(canon_starts) == 30

# --- Weyl orbit of canonical A5 set, reflection permutations ---
perms = []
for s in alpha[1:]:
    p = []
    for r in roots:
        c = dot(r, s) // 4
        p.append(idx[tuple(r[t] - c*s[t] for t in range(8))])
    perms.append(p)
start = tuple(sorted(idx[r] for r in A5))
orbit = {start}; front = [start]
while front:
    cur = front.pop()
    for p in perms:
        img = tuple(sorted(p[i] for i in cur))
        if img not in orbit:
            orbit.add(img); front.append(img)
assert len(orbit) == 40320
assert len(orbit) * canon_chains == total_chains
orbit_hash = hashlib.sha256(
    "\n".join(",".join(map(str, x)) for x in sorted(orbit)).encode()
).hexdigest()

startset = set(start)
inter_dist = Counter()
inter_census = {}   # size -> {census-json: count}
per_root_sub = Counter()
for x in orbit:
    inter = sorted(startset & set(x))
    inter_dist[len(inter)] += 1
    cen = pair_census([roots[i] for i in inter])
    key = json.dumps(cen, sort_keys=True)
    inter_census.setdefault(len(inter), Counter())[key] += 1
    for i in x:
        per_root_sub[i] += 1
assert dict(sorted(inter_dist.items())) == \
    {0:2400, 2:17280, 4:9450, 6:7650, 8:2520, 12:920, 14:45, 20:54, 30:1}
assert set(per_root_sub.values()) == {5040} and len(per_root_sub) == 240
# (size, census) -> type; size 6 and 12 each split in two
INTER_TYPES = { (size, json.dumps(cen, sort_keys=True)): typ for size, cen, typ in [
    (0, {}, "empty"),
    (2, {"-8":1}, "A1"),
    (4, {"-8":2,"0":4}, "A1xA1"),
    (6, {"-8":3,"-4":6,"4":6}, "A2"),
    (6, {"-8":3,"0":12}, "3A1"),
    (8, {"-8":4,"-4":6,"0":12,"4":6}, "A2+A1"),
    (12, {"-8":6,"-4":24,"0":12,"4":24}, "A3"),
    (12, {"-8":6,"-4":12,"0":36,"4":12}, "A2xA2"),
    (14, {"-8":7,"-4":24,"0":36,"4":24}, "A3+A1"),
    (20, {"-8":10,"-4":60,"0":60,"4":60}, "A4"),
    (30, {"-8":15,"-4":120,"0":180,"4":120}, "A5"),
] }
inter_typed = {}
for size in sorted(inter_census):
    rows = []
    for key, n in sorted(inter_census[size].items(),
                         key=lambda kv: -kv[1]):
        cen = json.loads(key)
        assert (size, key) in INTER_TYPES, (size, cen)
        rows.append({"type": INTER_TYPES[(size, key)],
                     "count": n, "pair_census": cen})
    inter_typed[str(size)] = rows
assert [(r["type"], r["count"]) for r in inter_typed["6"]] == \
    [("A2", 7560), ("3A1", 90)]
assert [(r["type"], r["count"]) for r in inter_typed["12"]] == \
    [("A3", 870), ("A2xA2", 50)]

cert = {
    "crew": 6057,
    "theorem": "A5 census theorem",
    "scaling": "roots x2, norm^2=8, unscaled dot = scaled/4",
    "a5_simples": [list(s) for s in A5_SIM],
    "a2_simples": [list(s) for s in A2_SIM],
    "a1_simples": [list(s) for s in A1_SIM],
    "a5_roots": [list(r) for r in A5],
    "a2_roots": [list(r) for r in A2],
    "a1_roots": [list(r) for r in A1],
    "a5_pair_census": pair_census(A5),
    "complement_pair_census": pair_census(orth),
    "sectors": sector_data,
    "weight_censuses": weight_censuses,
    "sector_censuses": sector_censuses,
    "branching_shadow":
        "248=(35,1,1)+(1,8,1)+(1,1,3)+(6,3,2)+(6bar,3bar,2)"
        "+(15,3bar,1)+(15bar,3,1)+(20,1,2)",
    "global": {
        "ordered_chains": total_chains,
        "chains_per_first_root": 241920,
        "canonical_ordered_bases": canon_chains,
        "canonical_chains_per_root": 48,
        "a5_subsystems": len(orbit),
        "subsystems_per_root": 5040,
        "a5_a2_a1_decompositions": len(orbit),
        "orbit_sha256": orbit_hash,
        "intersection_distribution":
            {str(k): v for k, v in sorted(inter_dist.items())},
        "intersection_typed_censuses": inter_typed,
    },
}
blob = json.dumps(cert, indent=1, sort_keys=True).encode() + b"\n"
(HERE / "certificate.json").write_bytes(blob)
digest = hashlib.sha256(blob).hexdigest()
(HERE / "manifest.sha256").write_text(f"{digest}  certificate.json\n")
print(f"certificate.json {len(blob)} bytes sha256 {digest}")
print("sectors 72/90/40, chains", total_chains,
      "subsystems", len(orbit), "orbit sha", orbit_hash[:16])
print("GENERATOR OK")
