#!/usr/bin/env python3
"""Crew 6051: A2xA2 census certificate generator.
Exact integer/Fraction arithmetic only. E8 roots x2-scaled
(norm^2=8; unscaled dot = scaled/4), D8+spinor construction.
Canonical mutually orthogonal A2 quadruple read as
(A2xA2)x(A2xA2); 216 mixed roots in 8 sectors of 27 projecting
bijectively onto 3x3x3 weight triples; global census of A2
subsystems, orthogonal pairs and quadruples by bitmask adjacency."""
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
rootset = set(roots)
dot = lambda a, b: sum(x*y for x, y in zip(a, b))

SIMPLES = [((-2,-2,0,0,0,0,0,0), (0,2,-2,0,0,0,0,0)),
           ((0,0,0,-2,0,2,0,0), (0,0,0,0,2,-2,0,0)),
           ((-1,1,1,-1,-1,-1,-1,-1), (0,0,0,0,0,0,2,2)),
           ((-1,1,1,1,1,1,-1,1), (0,0,0,0,0,0,2,-2))]
factors = []
for a, b in SIMPLES:
    assert dot(a, b) == -4 and a in rootset and b in rootset
    c = tuple(a[i]+b[i] for i in range(8))
    fac = sorted([a, b, c] + [tuple(-x for x in v) for v in (a, b, c)])
    assert len(set(fac)) == 6 and set(fac) <= rootset
    factors.append(fac)
# pairwise orthogonal spans
for i, j in combinations(range(4), 2):
    assert all(dot(x, y) == 0 for x in factors[i] for y in factors[j])
union = set().union(*[set(f) for f in factors])
assert len(union) == 24
mixed = [r for r in roots if r not in union]
assert len(mixed) == 216
left = sorted(set(factors[0]) | set(factors[1]))
right = sorted(set(factors[2]) | set(factors[3]))
assert {r for r in roots if all(dot(r, x) == 0 for x in left)} == set(right)
assert {r for r in roots if all(dot(r, x) == 0 for x in right)} == set(left)

F = Fraction
def proj(r, pair):
    a, b = pair; da, db = dot(r, a), dot(r, b)
    ca = F(8*da + 4*db, 48); cb = F(4*da + 8*db, 48)
    return tuple(ca*a[i] + cb*b[i] for i in range(8))
PLUS = {(1, 0), (-1, 1), (0, -1)}
def typ(r, pair):
    p = proj(r, pair)
    if not any(p):
        return "0", p
    lab = (dot(p, pair[0]) // 4, dot(p, pair[1]) // 4)
    assert dot(p, pair[0]) % 4 == 0 and dot(p, pair[1]) % 4 == 0
    if lab in PLUS:
        return "+", p
    assert tuple(-x for x in lab) in PLUS, lab
    return "-", p

# projection norm split left pair span vs right pair span
split = Counter()
for r in mixed:
    nl = sum(sum(x*x for x in proj(r, SIMPLES[k])) for k in (0, 1))
    nr = sum(sum(x*x for x in proj(r, SIMPLES[k])) for k in (2, 3))
    split[(str(nl), str(nr))] += 1
assert split == Counter({("16/3", "8/3"): 108, ("8/3", "16/3"): 108}), split

# weights per factor from mixed projections
weights = []  # weights[k]["+"] sorted list of Fraction vectors
for k in range(4):
    w = {"+": set(), "-": set()}
    for r in mixed:
        t, p = typ(r, SIMPLES[k])
        if t != "0":
            assert sum(x*x for x in p) == F(8, 3)
            w[t].add(p)
    assert len(w["+"]) == 3 and len(w["-"]) == 3
    assert w["-"] == {tuple(-x for x in v) for v in w["+"]}
    weights.append({t: sorted(w[t]) for t in "+-"})

def census_str(counter):
    return {str(k): v for k, v in sorted(counter.items(), key=lambda kv: str(kv[0]))}

weight_census = []
for k in range(4):
    entry = {}
    for t in "+-":
        W = weights[k][t]
        pair = Counter(dot(a, b) for a, b in combinations(W, 2))
        assert pair == Counter({F(-4, 3): 3}), pair
        diffs = Counter(tuple(a[i]-b[i] for i in range(8))
                        for a in W for b in W)
        assert len(diffs) == 7
        assert Counter(diffs.values()) == Counter({3: 1, 1: 6})
        assert {d for d, m in diffs.items() if m == 1} == \
            {tuple(F(x) for x in r) for r in factors[k]}
        sums = [tuple(a[i]+b[i] for i in range(8))
                for a, b in combinations(W, 2)]
        assert set(sums) == {tuple(-x for x in v) for v in W}
        entry[t] = {"norm2_scaled": "8/3",
                    "pair_dots": {"-4/3": 3},
                    "diff_distinct": 7,
                    "diff_multiplicities": {"1": 6, "3": 1},
                    "sums_are_negatives": True}
    weight_census.append(entry)

# sectors
PATTERNS = ["+++0", "---0", "+0--", "-0++", "+-0+", "-+0-", "0+-+", "0-+-"]
sectors = {p: [] for p in PATTERNS}
sector_entries = {}
for r in mixed:
    types, projs = [], []
    for k in range(4):
        t, p = typ(r, SIMPLES[k]); types.append(t); projs.append(p)
    pat = "".join(types)
    assert pat in sectors, pat
    assert tuple(sum(projs[k][i] for k in range(4)) for i in range(8)) == \
        tuple(F(x) for x in r)
    sectors[pat].append(r)
    idx = []
    for k in range(4):
        if types[k] == "0":
            idx.append(-1)
        else:
            idx.append(weights[k][types[k]].index(projs[k]))
    sector_entries.setdefault(pat, []).append(
        {"root": list(r), "weight_index": idx})
for pat in PATTERNS:
    assert len(sectors[pat]) == 27, pat
    triples = {tuple(e["weight_index"][k] for k in range(4)
                     if pat[k] != "0") for e in sector_entries[pat]}
    assert len(triples) == 27  # bijection onto 3x3x3

# sector pair censuses
sector_pair = {}
for pat in PATTERNS:
    pc = Counter(dot(a, b) for a, b in combinations(sectors[pat], 2))
    assert pc == Counter({-4: 108, 0: 162, 4: 81}), (pat, pc)
    sector_pair[pat + "_internal"] = census_str(pc)
conj = lambda p: "".join({"+" : "-", "-": "+", "0": "0"}[ch] for ch in p)
n_conj = n_other = 0
for p1, p2 in combinations(PATTERNS, 2):
    pc = Counter(dot(a, b) for a in sectors[p1] for b in sectors[p2])
    if conj(p1) == p2:
        assert pc == Counter({-8: 27, -4: 162, 0: 324, 4: 216}), (p1, p2, pc)
        n_conj += 1
    else:
        assert pc == Counter({-4: 162, 0: 405, 4: 162}), (p1, p2, pc)
        n_other += 1
    sector_pair[p1 + "_x_" + p2] = census_str(pc)
assert (n_conj, n_other) == (4, 24)

# incidence + single-factor complements (E6 shadow)
incidence = []
for k in range(4):
    pc = Counter(dot(a, r) for a in factors[k] for r in mixed)
    assert pc == Counter({-4: 324, 0: 648, 4: 324}), pc
    comp = [r for r in roots if all(dot(r, x) == 0 for x in factors[k])]
    assert len(comp) == 72
    others = set().union(*[set(factors[j]) for j in range(4) if j != k])
    zero_mixed = [r for pat in PATTERNS if pat[k] == "0"
                  for r in sectors[pat]]
    assert len(zero_mixed) == 54
    assert set(comp) == others | set(zero_mixed)
    incidence.append({"factor_mixed_dots": {"-4": 324, "0": 648, "4": 324},
                      "orth_complement_size": 72,
                      "zero_sector_mixed": 54})

# global census by bitmask adjacency
index = {r: i for i, r in enumerate(roots)}
orth_mask = []
for r in roots:
    m = 0
    for s in roots:
        if dot(r, s) == 0:
            m |= 1 << index[s]
    orth_mask.append(m)
subs = {}
chains = 0
for a in roots:
    for b in roots:
        if dot(a, b) == -4:
            chains += 1
            c = tuple(a[i]+b[i] for i in range(8))
            s = frozenset([a, b, c] +
                          [tuple(-x for x in v) for v in (a, b, c)])
            assert len(s) == 6
            subs.setdefault(s, (a, b))
assert chains == 13440, chains
sub_list = sorted(subs, key=lambda s: sorted(s))
assert len(sub_list) == 1120
canon_bases = sum(1 for a in factors[0] for b in factors[0]
                  if dot(a, b) == -4)
assert canon_bases == 12 and chains // canon_bases == 1120
sub_mask = []
for s in sub_list:
    m = 0
    for r in s:
        m |= 1 << index[r]
    sub_mask.append(m)
# orthogonal partners: subsystem contained in orth complement of simples
adj = []
for s in sub_list:
    a, b = subs[s]
    comp = orth_mask[index[a]] & orth_mask[index[b]]
    adj.append({j for j in range(len(sub_list))
                if sub_mask[j] & ~comp == 0})
assert {len(x) for x in adj} == {120}
orth_pairs = sum(len(x) for x in adj) // 2
assert orth_pairs == 67200
# distinct A2xA2 root sets + complement of every pair
union_masks = {}
for i in range(len(sub_list)):
    for j in adj[i]:
        if j > i:
            union_masks.setdefault(sub_mask[i] | sub_mask[j], []).append((i, j))
assert len(union_masks) == 67200
assert {len(v) for v in union_masks.values()} == {1}
for i in range(len(sub_list)):
    for j in adj[i]:
        if j > i:
            comp = (1 << 240) - 1
            for r in sub_list[i] | sub_list[j]:
                comp &= orth_mask[index[r]]
            assert bin(comp).count("1") == 12
            assert comp in union_masks
# quadruples
quads = []
for i in range(len(sub_list)):
    for j in adj[i]:
        if j <= i:
            continue
        common = [k for k in adj[i] & adj[j] if k > j]
        for x, y in combinations(common, 2):
            if y in adj[x]:
                quads.append((i, j, x, y))
assert len(quads) == 11200, len(quads)
per_a2 = Counter()
per_root = Counter()
pair_in_quad = Counter()
for q in quads:
    for i in q:
        per_a2[i] += 1
        for r in sub_list[i]:
            per_root[r] += 1
    for i, j in combinations(q, 2):
        pair_in_quad[(i, j)] += 1
assert set(per_a2.values()) == {40} and len(per_a2) == 1120
assert set(per_root.values()) == {1120} and len(per_root) == 240
assert set(pair_in_quad.values()) == {1} and len(pair_in_quad) == 67200

cert = {
    "theorem": "A2xA2 census theorem (Crew 6051)",
    "scaling": "x2 integer coordinates; norm^2=8 roots, 8/3 weights; "
               "unscaled dot = scaled/4",
    "decomposition": {"factors": [6, 6, 6, 6], "mixed": 216,
                      "total": 240, "branching_248": "4x8+8x27",
                      "left_right_split": {"16/3,8/3": 108,
                                           "8/3,16/3": 108}},
    "simples": [[list(a), list(b)] for a, b in SIMPLES],
    "factor_roots": [[list(r) for r in f] for f in factors],
    "weights": [{t: [[str(x) for x in w] for w in weights[k][t]]
                 for t in "+-"} for k in range(4)],
    "weight_census": weight_census,
    "patterns": PATTERNS,
    "sector_entries": sector_entries,
    "sector_pair_census": sector_pair,
    "incidence": incidence,
    "global": {"ordered_chains": chains,
               "canonical_ordered_bases": canon_bases,
               "a2_subsystems": 1120,
               "subsystems_per_root": 28,
               "orth_partners_per_a2": 120,
               "orth_pairs": orth_pairs,
               "distinct_a2a2_root_sets": 67200,
               "complement_of_pair_size": 12,
               "quadruples": len(quads),
               "quadruples_per_a2": 40,
               "completions_per_pair": 1,
               "quadruples_per_root": 1120},
}
out = json.dumps(cert, indent=1, sort_keys=True) + "\n"
(HERE / "certificate.json").write_text(out)
digest = hashlib.sha256(out.encode()).hexdigest()
(HERE / "manifest.sha256").write_text(digest + "  certificate.json\n")
print("certificate bytes", len(out.encode()), "sha256", digest)
print("ALL GENERATOR ASSERTIONS PASS")
