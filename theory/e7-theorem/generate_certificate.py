#!/usr/bin/env python3
"""Crew 6040: E7 56 representation census certificate generator.
Exact integer/Fraction arithmetic only. Roots: D8+spinor, x2 scaling
(norm^2=8; unscaled inner product = scaled/4)."""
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

# A1 complement of canonical E7 (nodes 1..7)
orth = [r for r in roots if all(dot(r, alpha[i]) == 0 for i in range(1, 8))]
assert len(orth) == 2 and orth[0] == tuple(-x for x in orth[1])
u = max(orth)
e7 = [r for r in roots if dot(r, u) == 0]
mixed = [r for r in roots if abs(dot(r, u)) == 4]
assert (len(e7), len(mixed)) == (126, 112)
assert Counter(dot(r, u) for r in roots) == {0:126, 4:56, -4:56, 8:1, -8:1}

proj = {}
for r in mixed:
    p = tuple(Fraction(r[i]) - Fraction(dot(r, u), 8)*u[i] for i in range(8))
    proj.setdefault(p, []).append(r)
W = sorted(proj)
assert len(W) == 56 and all(len(v) == 2 for v in proj.values())
pair_diffs = Counter(tuple(sorted(v)[0][i]-sorted(v)[1][i] for i in range(8))
                     for v in proj.values())
wd = lambda a, b: sum(x*y for x, y in zip(a, b))
assert all(wd(w, w) == 6 for w in W)
pair_census = Counter(wd(W[i], W[j]) for i, j in combinations(range(56), 2))
per_weight = Counter(tuple(sorted(Counter(wd(w, x) for x in W).items())) for w in W)
antipodal = sum(1 for w in W if tuple(-x for x in w) in proj) // 2

def vec_census(vecs):
    c = Counter(vecs)
    return {"distinct": len(c),
            "multiplicity_hist": {str(k): v for k, v in sorted(Counter(c.values()).items())},
            "norm_hist": {str(k): v for k, v in sorted(
                Counter(sum(x*x for x in d) for d in c).items())}}
diffs = vec_census([tuple(W[i][t]-W[j][t] for t in range(8))
                    for i in range(56) for j in range(56)])
sums = vec_census([tuple(W[i][t]+W[j][t] for t in range(8))
                   for i, j in combinations(range(56), 2)])
# E7 roots as differences: multiplicity of each root in ordered diffs
diff_counter = Counter(tuple(W[i][t]-W[j][t] for t in range(8))
                       for i in range(56) for j in range(56))
root_diff_mult = Counter(diff_counter[tuple(Fraction(x) for x in r)] for r in e7)

# Dynkin labels wrt E7 simples; dominant weight
labels = {w: tuple(wd(w, alpha[i])/4 for i in range(1, 8)) for w in W}
dominant = [w for w in W if all(x >= 0 for x in labels[w])]
assert len(dominant) == 1
dom_labels = labels[dominant[0]]

# Weyl orbit via simple reflections
def refl(w, r):
    c = Fraction(wd(w, r), 4)
    return tuple(w[t] - c*r[t] for t in range(8))
assert all(refl(w, alpha[i]) in proj for w in W for i in range(1, 8))
seen = {W[0]}; front = [W[0]]
while front:
    x = front.pop()
    for i in range(1, 8):
        y = refl(x, alpha[i])
        if y not in seen:
            seen.add(y); front.append(y)
orbit = len(seen)

# root-weight incidence; orthogonal E6 sets
per_w_root = Counter(tuple(sorted(Counter(wd(w, r) for r in e7).items())) for w in W)
per_r_weight = Counter(tuple(sorted(Counter(wd(w, r) for w in W).items())) for r in e7)
orth_sets = list(dict.fromkeys(
    frozenset(r for r in e7 if wd(w, r) == 0) for w in W))
orth_inter = Counter(len(a & b) for a, b in combinations(orth_sets, 2))
root_in_orth = Counter(sum(r in s for s in orth_sets) for r in e7)

def components(mask_roots):
    rest = set(mask_roots); sizes = []
    while rest:
        seed = rest.pop(); comp = {seed}; frontier = [seed]
        while frontier:
            x = frontier.pop()
            for y in list(rest):
                if dot(x, y) != 0:
                    rest.discard(y); comp.add(y); frontier.append(y)
        sizes.append(len(comp))
    return sorted(sizes, reverse=True)
orth_type = Counter(tuple(components(s)) for s in orth_sets)
inter_type = Counter(tuple(components(a & b)) for a, b in combinations(orth_sets, 2))

# E6xU1 branching: E6 = nodes 1..6; singlets = weights with zero E6 labels
singlets = [w for w in W if all(wd(w, alpha[i]) == 0 for i in range(1, 7))]
assert len(singlets) == 2
charge = Counter(wd(w, singlets[0]) for w in W)
sub27 = [w for w in W if wd(w, singlets[0]) == 2]
sub27_pairs = Counter(wd(a, b) for a, b in combinations(sub27, 2))
# D6xA1 branching: charge under an E7 root
d6_charge = Counter(wd(w, e7[0]) for w in W)
d6_roots = [r for r in e7 if dot(r, e7[0]) == 0]

# Gosset graph + triples + zero-sum quadruples
adj = [set(j for j in range(56) if wd(W[i], W[j]) == 2) for i in range(56)]
common = {str(rel): dict(Counter(len(adj[i] & adj[j])
          for i, j in combinations(range(56), 2) if wd(W[i], W[j]) == rel))
          for rel in (2, -2, -6)}
triples = Counter(tuple(sorted((wd(W[i], W[j]), wd(W[i], W[k]), wd(W[j], W[k]))))
                  for i, j, k in combinations(range(56), 3))
windex = {w: i for i, w in enumerate(W)}
quads = set()
for i, j, k in combinations(range(56), 3):
    y = tuple(-W[i][t]-W[j][t]-W[k][t] for t in range(8))
    if y in windex and windex[y] > k:
        quads.add((i, j, k, windex[y]))
quad_patterns = Counter(tuple(sorted(wd(W[a], W[b])
                        for a, b in combinations(q, 2))) for q in quads)

def fs(x):  # Fraction -> str
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
cert = {
 "crew": 6040, "scaling": "x2 roots, norm^2=8, unscaled dot = scaled/4",
 "u_a1_root": list(u),
 "decomposition": {"e7_roots": len(e7), "a1_roots": 2, "mixed": len(mixed)},
 "weights": [[fs(x) for x in w] for w in W],
 "fibers": [[[int(x) for x in r] for r in sorted(proj[w])] for w in W],
 "pair_diffs": {str(k): v for k, v in pair_diffs.items()},
 "weight_norm2_scaled": 6, "antipodal_pairs": antipodal,
 "pair_census_scaled": {str(k): v for k, v in sorted(pair_census.items())},
 "per_weight": {str(k): v for k, v in per_weight.items()},
 "diff_census_ordered": diffs, "sum_census_unordered_distinct_pairs": sums,
 "e7_root_diff_multiplicity": {str(k): v for k, v in root_diff_mult.items()},
 "dominant_labels_nodes1_7": [fs(x) for x in dom_labels],
 "weyl_orbit_size": orbit,
 "per_weight_root_split": {str(k): v for k, v in per_w_root.items()},
 "per_root_weight_split": {str(k): v for k, v in per_r_weight.items()},
 "orth_e6_sets": len(orth_sets),
 "orth_e6_components": {str(k): v for k, v in orth_type.items()},
 "orth_e6_pair_intersection": {str(k): v for k, v in orth_inter.items()},
 "orth_e6_intersection_components": {str(k): v for k, v in inter_type.items()},
 "root_in_how_many_orth_e6": {str(k): v for k, v in root_in_orth.items()},
 "e6_u1_charge_split": {str(k): v for k, v in sorted(charge.items())},
 "sub27_pair_census": {str(k): v for k, v in sorted(sub27_pairs.items())},
 "d6_a1_charge_split": {str(k): v for k, v in sorted(d6_charge.items())},
 "d6_root_count": len(d6_roots),
 "gosset_degree": sorted({len(a) for a in adj}),
 "gosset_common_neighbours": common,
 "triple_census": {str(k): v for k, v in sorted(triples.items(), key=str)},
 "zero_sum_quadruples": len(quads),
 "zero_sum_quadruple_patterns": {str(k): v for k, v in quad_patterns.items()},
}
out = json.dumps(cert, indent=1, sort_keys=True) + "\n"
(HERE / "certificate.json").write_text(out)
h = hashlib.sha256(out.encode()).hexdigest()
(HERE / "manifest.sha256").write_text(f"{h}  certificate.json\n")
print("certificate sha256", h, "bytes", len(out))
print(json.dumps({k: cert[k] for k in
      ("decomposition","pair_census_scaled","dominant_labels_nodes1_7",
       "weyl_orbit_size","orth_e6_sets","orth_e6_pair_intersection",
       "e6_u1_charge_split","d6_a1_charge_split","gosset_degree",
       "zero_sum_quadruples")}, indent=1))
