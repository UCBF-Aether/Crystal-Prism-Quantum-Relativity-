#!/usr/bin/env python3
"""Crew 6045: A4 20 census certificate generator.
Exact integer/Fraction arithmetic only. Roots: D8+spinor, x2 scaling
(norm^2=8; unscaled inner product = scaled/4). Canonical A4 side A =
Bourbaki nodes {5,6,7,8}; side B = orthogonal complement roots with
explicit simples below. Mixed roots project to 30 weights per side
(5 + 5bar + 10 + 10bar) in four 50-root sectors."""
import json, hashlib
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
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

A_SIM = [alpha[i] for i in (5, 6, 7, 8)]
B_SIM = [(-2,-2,0,0,0,0,0,0), (0,2,0,0,0,0,0,-2),
         (1,-1,-1,-1,-1,-1,-1,1), (1,-1,1,1,1,1,1,-1)]
for sim in (A_SIM, B_SIM):
    for i, j in combinations(range(4), 2):
        assert dot(sim[i], sim[j]) == (-4 if j == i+1 else 0)
A = closure(A_SIM); B = closure(B_SIM)
assert len(A) == 20 and len(B) == 20
orth = [r for r in roots if all(dot(r, s) == 0 for s in A)]
assert set(orth) == set(B), "B is exactly the orthogonal complement"
mixed = [r for r in roots if r not in set(A) and r not in set(B)]
assert len(mixed) == 200

def pair_census(vecs):
    return {str(k): v for k, v in sorted(
        Counter(dot(vecs[i], vecs[j])
                for i, j in combinations(range(len(vecs)), 2)).items())}
root_pair = {"A": pair_census(A), "B": pair_census(B)}
assert root_pair["A"] == root_pair["B"] == \
    {"-8": 10, "-4": 60, "0": 60, "4": 60}
per_root = Counter(tuple(sorted(Counter(dot(a, b) for b in A).items()))
                   for a in A)
assert per_root == {((-8,1),(-4,6),(0,6),(4,6),(8,1)): 20}

def proj(r, sim):
    # inverse-Cartan projection: G = 4*C, C^{-1}_{ij} = min(i,j)-ij/5
    b = [dot(r, sim[j]) for j in range(4)]
    x = [sum((Fraction(min(i+1, j+1)) - Fraction((i+1)*(j+1), 5)) / 4 * b[j]
             for j in range(4)) for i in range(4)]
    return tuple(sum(x[i]*sim[i][t] for i in range(4)) for t in range(8))

def labels(p, sim):
    return tuple(sum(p[t]*sim[i][t] for t in range(8)) / 4 for i in range(4))

def refl(v, r):
    c = sum(v[t]*r[t] for t in range(8)) / 4
    return tuple(v[t] - c*r[t] for t in range(8))

ORBIT_NAME = {(1,0,0,0): "omega_1", (0,1,0,0): "omega_2",
              (0,0,1,0): "omega_3", (0,0,0,1): "omega_4"}

def side_data(sim):
    fib = {}
    for r in mixed:
        fib.setdefault(proj(r, sim), []).append(r)
    assert len(fib) == 30
    seen = set(); orbits = []
    for w in sorted(fib):
        if w in seen:
            continue
        orb = {w}; front = [w]
        while front:
            x = front.pop()
            for s in sim:
                y = refl(x, s)
                if y not in orb:
                    orb.add(y); front.append(y)
        seen |= orb
        dom = [w for w in orb if all(v >= 0 for v in labels(w, sim))]
        assert len(dom) == 1
        lab = tuple(int(v) for v in labels(dom[0], sim))
        orbits.append((ORBIT_NAME[lab], sorted(orb)))
    orbits.sort(key=lambda t: t[0])
    assert [len(o) for _, o in orbits] == [5, 10, 10, 5]
    weights = []
    for name, orb in orbits:
        for w in orb:
            weights.append({"weight": [str(x) for x in w],
                            "labels": [str(x) for x in labels(w, sim)],
                            "orbit": name,
                            "fiber": [list(r) for r in sorted(fib[w])]})
    return weights, orbits, fib

weights_a, orbits_a, fib_a = side_data(A_SIM)
weights_b, orbits_b, fib_b = side_data(B_SIM)
for weights in (weights_a, weights_b):
    for w in weights:
        n2 = sum(Fraction(x)**2 for x in w["weight"])
        if w["orbit"] in ("omega_1", "omega_4"):
            assert n2 == Fraction(16, 5) and len(w["fiber"]) == 10
        else:
            assert n2 == Fraction(24, 5) and len(w["fiber"]) == 5

idx_a = {tuple(Fraction(x) for x in w["weight"]): i
         for i, w in enumerate(weights_a)}
idx_b = {tuple(Fraction(x) for x in w["weight"]): i
         for i, w in enumerate(weights_b)}
mixed_entries = []
sector_counter = Counter()
joint = set()
for r in mixed:
    pa, pb = proj(r, A_SIM), proj(r, B_SIM)
    ia, ib = idx_a[pa], idx_b[pb]
    assert (ia, ib) not in joint
    joint.add((ia, ib))
    assert sum(x*x for x in pa) + sum(x*x for x in pb) == 8
    oa, ob = weights_a[ia]["orbit"], weights_b[ib]["orbit"]
    sector_counter[(oa, ob)] += 1
    mixed_entries.append({"root": list(r), "a_weight": ia, "b_weight": ib,
                          "sector": [oa, ob]})
assert len(joint) == 200
sectors = [{"a_orbit": k[0], "b_orbit": k[1], "count": v}
           for k, v in sorted(sector_counter.items())]
assert len(sectors) == 4 and all(s["count"] == 50 for s in sectors)

def orbit_census(orb):
    wd = lambda x, y: sum(p*q for p, q in zip(x, y))
    pairs = Counter(wd(orb[i], orb[j])
                    for i, j in combinations(range(len(orb)), 2))
    diffs = Counter(tuple(orb[i][t]-orb[j][t] for t in range(8))
                    for i in range(len(orb)) for j in range(len(orb)))
    sums = Counter(tuple(orb[i][t]+orb[j][t] for t in range(8))
                   for i, j in combinations(range(len(orb)), 2))
    return {"size": len(orb),
            "pair_census_scaled": {str(k): v for k, v in
                                   sorted(pairs.items(), key=lambda kv: kv[0])},
            "diff_distinct": len(diffs),
            "diff_multiplicity_hist": {str(k): v for k, v in
                                       sorted(Counter(diffs.values()).items())},
            "sum_distinct": len(sums),
            "sum_multiplicity_hist": {str(k): v for k, v in
                                      sorted(Counter(sums.values()).items())}}

weight_censuses = {}
for side, orbits in (("A", orbits_a), ("B", orbits_b)):
    for name, orb in orbits:
        weight_censuses[f"{side}:{name}"] = orbit_census(orb)
for key, c in weight_censuses.items():
    if c["size"] == 5:
        assert c["pair_census_scaled"] == {"-4/5": 10}
        assert c["diff_distinct"] == 21 and c["sum_distinct"] == 10
    else:
        assert c["pair_census_scaled"] == {"-16/5": 15, "4/5": 30}
        assert c["diff_distinct"] == 51 and c["sum_distinct"] == 35

# Petersen graph inside each 10-orbit: adjacency dot = -16/5
def srg_params(orb):
    wd = lambda x, y: sum(p*q for p, q in zip(x, y))
    n = len(orb)
    adj = [{j for j in range(n) if j != i and wd(orb[i], orb[j]) == Fraction(-16, 5)}
           for i in range(n)]
    degs = {len(a) for a in adj}
    lam = {len(adj[i] & adj[j]) for i, j in combinations(range(n), 2) if j in adj[i]}
    mu = {len(adj[i] & adj[j]) for i, j in combinations(range(n), 2) if j not in adj[i]}
    return [n, degs.pop(), lam.pop(), mu.pop()]
petersen = {}
for side, orbits in (("A", orbits_a), ("B", orbits_b)):
    for name, orb in orbits:
        if len(orb) == 10:
            petersen[f"{side}:{name}"] = srg_params(orb)
            assert petersen[f"{side}:{name}"] == [10, 3, 0, 1]

# Global census: ordered A4 chains via bitsets over root indices
ridx = {r: i for i, r in enumerate(roots)}
adj_bits = [0]*240; orth_bits = [0]*240
for i, a in enumerate(roots):
    for j, b in enumerate(roots):
        if dot(a, b) == -4:
            adj_bits[i] |= 1 << j
        elif dot(a, b) == 0:
            orth_bits[i] |= 1 << j
chains = 0
for b in range(240):
    for c in range(240):
        if not (adj_bits[b] >> c) & 1:
            continue
        cand_a = adj_bits[b] & orth_bits[c] & ~(1 << c)
        cand_d = adj_bits[c] & orth_bits[b] & ~(1 << b)
        a = 0
        m = cand_a
        while m:
            if m & 1:
                chains += bin(cand_d & orth_bits[a]).count("1")
            a += 1; m >>= 1
assert chains == 5806080, chains

# Ordered simple bases inside canonical A: direct enumeration
canon_bases = 0
for a, b, c, d in product(A, repeat=4):
    if (dot(a,b) == -4 and dot(b,c) == -4 and dot(c,d) == -4
        and dot(a,c) == 0 and dot(a,d) == 0 and dot(b,d) == 0):
        canon_bases += 1
assert canon_bases == 240
subsystems = chains // 240
assert subsystems == 24192
per_root_count = subsystems * 20 // 240
assert per_root_count == 2016

cert = {
    "crew": 6045,
    "title": "A4 20 census theorem (A4xA4 in E8)",
    "scaling": "x2 roots, norm^2=8, unscaled dot = scaled/4",
    "a_simples_nodes_5_6_7_8": [list(s) for s in A_SIM],
    "b_simples": [list(s) for s in B_SIM],
    "a_roots": [list(r) for r in A],
    "b_roots": [list(r) for r in B],
    "decomposition": {"a4": 20, "b4_orth": 20, "mixed": 200},
    "root_pair_census_scaled": root_pair,
    "weights_a": weights_a,
    "weights_b": weights_b,
    "mixed_entries": mixed_entries,
    "sectors": sectors,
    "weight_censuses": weight_censuses,
    "petersen_srg": petersen,
    "global": {"ordered_chains": chains,
               "ordered_bases_per_subsystem": canon_bases,
               "a4_subsystems": subsystems,
               "subsystems_per_root": per_root_count},
}
out = HERE / "certificate.json"
out.write_text(json.dumps(cert, indent=1, sort_keys=True) + "\n")
digest = hashlib.sha256(out.read_bytes()).hexdigest()
(HERE / "manifest.sha256").write_text(f"{digest}  certificate.json\n")
print(f"certificate {out.stat().st_size} bytes sha256 {digest[:16]}...")
print("sectors:", [(s["a_orbit"], s["b_orbit"], s["count"]) for s in sectors])
print("global:", cert["global"])
