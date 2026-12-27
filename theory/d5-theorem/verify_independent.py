#!/usr/bin/env python3
"""Crew 6042 independent verifier. No shared code with generator.
Roots re-derived from the E8 lattice definition by bounded enumeration
(x2: coords all even or all odd, norm^2=8, sum 0 mod 4). E6 simples and
weights are taken from the certificate; every census field is recomputed
from first principles, and completeness of the 27 D5 subsystems is proved
by independent backtracking enumeration of all D5 simple systems in E6."""
import json, sys, hashlib
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert_path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "certificate.json"
cert = json.loads(cert_path.read_text())
checks = []
def check(name, ok):
    checks.append(bool(ok)); print(("PASS " if ok else "FAIL ") + name)

if cert_path.name == "certificate.json" and (HERE / "manifest.sha256").exists():
    want = (HERE / "manifest.sha256").read_text().split()[0]
    check("manifest sha256",
          want == hashlib.sha256(cert_path.read_bytes()).hexdigest())

roots = sorted({v for v in product(range(-2, 3), repeat=8)
                if sum(x*x for x in v) == 8
                and len({x % 2 for x in v}) == 1 and sum(v) % 4 == 0})
check("240 roots from lattice definition", len(roots) == 240)
dot = lambda a, b: sum(x*y for x, y in zip(a, b))

simples = [tuple(s) for s in cert["e6_simples_nodes1_6"]]
check("6 simples are roots", len(simples) == 6
      and all(s in roots for s in simples))
gram = [[dot(simples[i], simples[j]) for j in range(6)] for i in range(6)]
e6_gram = [[8,0,-4,0,0,0],[0,8,0,-4,0,0],[-4,0,8,-4,0,0],
           [0,-4,-4,8,-4,0],[0,0,0,-4,8,-4],[0,0,0,0,-4,8]]
check("simple Gram matrix is E6 (Bourbaki nodes 1..6)", gram == e6_gram)

def reflect(v, r):
    c = Fraction(dot(v, r), 4)
    return tuple(v[t] - c*r[t] for t in range(8))

# E6 subsystem by reflection closure of the simples
gen = {tuple(Fraction(x) for x in s) for s in simples}
front = list(gen)
while front:
    x = front.pop()
    for s in simples:
        y = reflect(x, s)
        if y not in gen:
            gen.add(y); front.append(y)
e6 = sorted(tuple(int(x) for x in g) for g in gen)
check("E6 closure has 72 roots", len(e6) == 72
      and all(r in roots for r in e6))
orth = [r for r in roots if all(dot(r, s) == 0 for s in e6)]
mixed = [r for r in roots if r not in set(e6) and r not in set(orth)]
check("decomposition 72+6+162", (len(e6), len(orth), len(mixed))
      == (72, 6, 162) and cert["decomposition"]["e6_roots"] == 72
      and cert["decomposition"]["a2_roots"] == 6
      and cert["decomposition"]["mixed"] == 162)
check("orthogonal complement is A2 (6 roots, dots in {0,+-4,+-8})",
      Counter(dot(x, y) for x, y in combinations(orth, 2))
      == Counter({-4: 6, 4: 6, -8: 3}))

a, b = (tuple(s) for s in cert["a2_simples"])
check("cert A2 simples in complement with dot -4",
      a in orth and b in orth and dot(a, b) == -4)
def proj_a2(r):
    da, db = dot(r, a), dot(r, b)
    ca, cb = Fraction(8*da + 4*db, 48), Fraction(4*da + 8*db, 48)
    return tuple(ca*a[t] + cb*b[t] for t in range(8))
def proj_e6(r):
    p = proj_a2(r)
    return tuple(Fraction(r[t]) - p[t] for t in range(8))

fib = {}
for r in mixed:
    fib.setdefault(proj_e6(r), []).append(r)
check("54 projection weights, fibers of 3",
      len(fib) == 54 and all(len(v) == 3 for v in fib.values())
      and cert["decomposition"]["weights_total"] == 54
      and cert["decomposition"]["fiber_size"] == 3)
a2vals = Counter(proj_a2(r) for r in mixed)
check("6 A2 projection values x 27 roots",
      len(a2vals) == 6 and set(a2vals.values()) == {27}
      and cert["decomposition"]["a2_projection_values"] == 6
      and cert["decomposition"]["a2_fiber_size"] == 27)

W = [tuple(Fraction(x) for x in w) for w in cert["weights27"]]
fibers = [[tuple(r) for r in f] for f in cert["fibers27"]]
check("27 distinct cert weights, all true projections",
      len(W) == 27 and len(set(W)) == 27 and all(w in fib for w in W))
check("cert fibers match projection fibers",
      all(sorted(f) == sorted(fib[w]) for w, f in zip(W, fibers))
      and sorted(r for f in fibers for r in f)
      == sorted(r for w in W for r in fib[w]))
Wb = [tuple(-x for x in w) for w in W]
check("conjugate sector is exactly the negatives, disjoint",
      all(w in fib for w in Wb) and not set(W) & set(Wb)
      and set(W) | set(Wb) == set(fib))
wd = lambda x, y: sum(p*q for p, q in zip(x, y))
check("weight norm^2 = 16/3 scaled",
      all(wd(w, w) == Fraction(16, 3) for w in W)
      and cert["weight_norm2_scaled"] == "16/3")
pair_census = Counter(wd(W[i], W[j]) for i, j in combinations(range(27), 2))
check("pair census {4/3:216, -8/3:135}",
      pair_census == Counter({Fraction(4, 3): 216, Fraction(-8, 3): 135})
      and cert["pair_census_scaled"] == {"-8/3": 135, "4/3": 216})
per_weight = Counter(tuple(sorted(Counter(wd(w, x) for x in W).items()))
                     for w in W)
check("per weight {16/3:1, 4/3:16, -8/3:10}",
      per_weight == Counter({((Fraction(-8, 3), 10), (Fraction(4, 3), 16),
                              (Fraction(16, 3), 1)): 27})
      and cert["per_weight"] == {str(k): v for k, v in per_weight.items()})
cross = Counter(wd(x, y) for x in W for y in Wb)
check("cross-sector census matches cert",
      cert["cross_sector_census_scaled"]
      == {str(k): v for k, v in sorted(cross.items(), key=str)}
      and cross == Counter({Fraction(8, 3): 270, Fraction(-4, 3): 432,
                            Fraction(-16, 3): 27}))
labels = {w: tuple(wd(w, simples[i])/4 for i in range(6)) for w in W}
dom = [w for w in W if all(x >= 0 for x in labels[w])]
check("unique dominant weight omega_1",
      len(dom) == 1 and labels[dom[0]] == (Fraction(1),) + (Fraction(0),)*5
      and cert["dominant_labels_nodes1_6"] == ["1", "0", "0", "0", "0", "0"])

def vec_census(vecs):
    c = Counter(vecs)
    return {"distinct": len(c),
            "multiplicity_hist": {str(k): v for k, v in
                                  sorted(Counter(c.values()).items())},
            "norm_hist": {str(k): v for k, v in sorted(
                Counter(sum(x*x for x in d) for d in c).items(), key=str)}}
diffs = vec_census([tuple(W[i][t]-W[j][t] for t in range(8))
                    for i in range(27) for j in range(27)])
sums = vec_census([tuple(W[i][t]+W[j][t] for t in range(8))
                   for i, j in combinations(range(27), 2)])
check("difference census 343 distinct, mult {27:1,6:72,1:270}",
      diffs == cert["diff_census_ordered"] and diffs["distinct"] == 343
      and diffs["multiplicity_hist"] == {"1": 270, "6": 72, "27": 1})
check("sum census 243 distinct, mult {5:27,1:216}",
      sums == cert["sum_census_unordered_distinct_pairs"]
      and sums["distinct"] == 243
      and sums["multiplicity_hist"] == {"1": 216, "5": 27})
dc = Counter(tuple(W[i][t]-W[j][t] for t in range(8))
             for i in range(27) for j in range(27))
check("each E6 root occurs exactly 6 times as a weight difference",
      Counter(dc[tuple(Fraction(x) for x in r)] for r in e6)
      == Counter({6: 72})
      and cert["e6_root_diff_multiplicity"] == {"6": 72})

check("simple reflections permute the 27 weights",
      all(reflect(w, s) in set(W) for w in W for s in simples))
seen = {W[0]}; front = [W[0]]
while front:
    x = front.pop()
    for s in simples:
        y = reflect(x, s)
        if y not in seen:
            seen.add(y); front.append(y)
check("Weyl orbit transitive, size 27",
      len(seen) == 27 and cert["weyl_orbit_size"] == 27)
# stronger: all 72 root reflections permute weights
check("all E6 root reflections permute the 27 weights",
      all(reflect(w, r) in set(W) for w in W for r in e6))

per_w_root = Counter(tuple(sorted(Counter(wd(w, r) for r in e6).items()))
                     for w in W)
per_r_weight = Counter(tuple(sorted(Counter(wd(w, r) for w in W).items()))
                       for r in e6)
check("per weight root split 16/40/16",
      per_w_root == Counter({((Fraction(-4), 16), (Fraction(0), 40),
                              (Fraction(4), 16)): 27})
      and cert["per_weight_root_split"]
      == {str(k): v for k, v in per_w_root.items()})
check("per root weight split 6/15/6",
      per_r_weight == Counter({((Fraction(-4), 6), (Fraction(0), 15),
                                (Fraction(4), 6)): 72})
      and cert["per_root_weight_split"]
      == {str(k): v for k, v in per_r_weight.items()})

orth_sets = [frozenset(r for r in e6 if wd(w, r) == 0) for w in W]
cert_d5 = [frozenset(tuple(r) for r in s) for s in cert["d5_orth_sets"]]
check("cert D5 sets are the weight-orthogonal root sets, 27 distinct x40",
      cert_d5 == orth_sets and len(set(orth_sets)) == 27
      and all(len(s) == 40 for s in orth_sets))

def components(rs):
    rest = set(rs); sizes = []
    while rest:
        seed = rest.pop(); comp = {seed}; fr = [seed]
        while fr:
            x = fr.pop()
            for y in list(rest):
                if dot(x, y) != 0:
                    rest.discard(y); comp.add(y); fr.append(y)
        sizes.append(len(comp))
    return sorted(sizes, reverse=True)

def rank(rs):
    M = [[Fraction(x) for x in r] for r in rs]; rk = 0
    for col in range(8):
        piv = [i for i in range(rk, len(M)) if M[i][col] != 0]
        if not piv:
            continue
        i = piv[0]; M[rk], M[i] = M[i], M[rk]
        pv = M[rk][col]; M[rk] = [x/pv for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col]; M[i] = [x - f*y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

check("each orthogonal set connected rank 5 (D5)",
      all(components(s) == [40] and rank(s) == 5 for s in orth_sets)
      and cert["d5_orth_type_components_rank"] == {"((40,), 5)": 27})
inter_ok = True
for dval, want_size, want_rank in ((Fraction(4, 3), 20, 4),
                                   (Fraction(-8, 3), 24, 4)):
    pairs = [(i, j) for i, j in combinations(range(27), 2)
             if wd(W[i], W[j]) == dval]
    got = Counter((len(orth_sets[i] & orth_sets[j]),
                   tuple(components(orth_sets[i] & orth_sets[j])),
                   rank(orth_sets[i] & orth_sets[j])) for i, j in pairs)
    entry = cert["d5_intersections_by_weight_dot"][str(dval)]
    inter_ok &= got == Counter({(want_size, (want_size,), want_rank):
                                len(pairs)})
    inter_ok &= entry["pairs"] == len(pairs)
    inter_ok &= entry["intersection_size"] == {str(want_size): len(pairs)}
check("D5 intersections: 20 (A4) for dot 4/3, 24 (D4) for dot -8/3",
      inter_ok)
check("each E6 root in exactly 15 of the 27 D5 sets",
      Counter(sum(r in s for s in orth_sets) for r in e6) == Counter({15: 72})
      and cert["root_in_how_many_d5"] == {"15": 72})

# Completeness: backtracking enumeration of ALL D5 simple systems in E6.
idx = {r: i for i, r in enumerate(e6)}
D = [[dot(e6[i], e6[j]) for j in range(72)] for i in range(72)]
nbr = [[j for j in range(72) if D[i][j] == -4] for i in range(72)]
nbr_mask = [0]*72; orth_mask = [0]*72
for i in range(72):
    for j in range(72):
        if D[i][j] == -4:
            nbr_mask[i] |= 1 << j
        if D[i][j] == 0:
            orth_mask[i] |= 1 << j
refl_idx = [[0]*72 for _ in range(72)]
for r in range(72):
    for x in range(72):
        y = tuple(e6[x][t] - (D[x][r]//4)*e6[r][t] for t in range(8))
        refl_idx[r][x] = idx[y]
def closure_mask(simples_idx):
    S = 0
    for s in simples_idx:
        S |= 1 << s
    fr = list(simples_idx)
    while fr:
        x = fr.pop()
        for r in simples_idx:
            y = refl_idx[r][x]
            if not (S >> y) & 1:
                S |= 1 << y; fr.append(y)
    return S
found = set()
for c in range(72):
    ns = nbr[c]
    for ai in range(len(ns)):
        l1 = ns[ai]
        cand = [x for x in ns[ai+1:] if D[l1][x] == 0]
        for bi in range(len(cand)):
            l2 = cand[bi]
            for l3 in cand[bi+1:]:
                if D[l2][l3] != 0:
                    continue
                for chain, oa, ob in ((l1, l2, l3), (l2, l1, l3),
                                      (l3, l1, l2)):
                    mm = nbr_mask[chain] & orth_mask[c] & orth_mask[oa] \
                        & orth_mask[ob]
                    m = 0
                    while mm:
                        if mm & 1:
                            S = closure_mask([c, oa, ob, chain, m])
                            if bin(S).count("1") == 40:
                                found.add(S)
                        mm >>= 1; m += 1
orth_masks = {sum(1 << idx[r] for r in s) for s in orth_sets}
check("ALL D5 subsystems of E6 enumerated: exactly 27, equal to orth sets",
      len(found) == 27 and found == orth_masks)

# Graphs
for name, val, deg, common_want in (
        ("schlaefli_skew", Fraction(4, 3), 16,
         {Fraction(4, 3): 10, Fraction(-8, 3): 8}),
        ("meet", Fraction(-8, 3), 10,
         {Fraction(4, 3): 5, Fraction(-8, 3): 1})):
    adj = [set(j for j in range(27) if wd(W[i], W[j]) == val)
           for i in range(27)]
    common = {rel: Counter(len(adj[i] & adj[j])
                           for i, j in combinations(range(27), 2)
                           if wd(W[i], W[j]) == rel)
              for rel in (Fraction(4, 3), Fraction(-8, 3))}
    entry = cert["graphs"][name]
    check(f"{name} graph regular degree {deg}, common neighbours exact",
          all(len(x) == deg for x in adj)
          and entry["degree"] == [deg]
          and all(common[rel] == Counter({common_want[rel]:
                     sum(1 for i, j in combinations(range(27), 2)
                         if wd(W[i], W[j]) == rel)})
                  for rel in common)
          and entry["common_neighbours_by_dot"]
          == {str(rel): {str(k): v for k, v in common[rel].items()}
              for rel in common})

triples = Counter(tuple(sorted((wd(W[i], W[j]), wd(W[i], W[k]),
                                wd(W[j], W[k]))))
                  for i, j, k in combinations(range(27), 3))
check("triple census matches cert",
      cert["triple_census"]
      == {str(k): v for k, v in sorted(triples.items(), key=str)}
      and triples[(Fraction(-8, 3),)*3] == 45
      and triples[(Fraction(4, 3),)*3] == 720)
zero_triples = [(i, j, k) for i, j, k in combinations(range(27), 3)
                if all(W[i][t] + W[j][t] + W[k][t] == 0 for t in range(8))]
check("zero-sum (tritangent) triples = 45, each weight in 5",
      len(zero_triples) == 45 and cert["zero_sum_triples"] == 45
      and Counter(sum(1 for t in zero_triples if i in t) for i in range(27))
      == Counter({5: 27})
      and cert["per_weight_zero_sum_triples"] == {"5": 27})

adj = [set(j for j in range(27) if wd(W[i], W[j]) == Fraction(4, 3))
       for i in range(27)]
sixes = []
def cliques(cand, cur):
    if len(cur) == 6:
        sixes.append(tuple(sorted(cur))); return
    cand = list(cand)
    while cand:
        v = cand.pop()
        if len(cur) + len(cand) + 1 < 6:
            break
        cliques([u for u in cand if u in adj[v]], cur + [v])
cliques(list(range(27)), [])
check("mutually skew sixes = 72, each weight in 16",
      len(sixes) == 72 and cert["sixes"] == 72
      and Counter(sum(1 for s in sixes if i in s) for i in range(27))
      == Counter({16: 27})
      and cert["per_weight_sixes"] == {"16": 27})
double_sixes = [(A, B) for A, B in combinations(sixes, 2)
                if not set(A) & set(B)
                and all(len(adj[x] & set(B)) == 1 for x in A)
                and all(len(adj[x] & set(A)) == 1 for x in B)]
check("double sixes = 36, each six in exactly one",
      len(double_sixes) == 36 and cert["double_sixes"] == 36
      and Counter(sum(1 for A, B in double_sixes if s in (A, B))
                  for s in sixes) == Counter({1: 72})
      and cert["six_in_how_many_double"] == {"1": 72})

branch_ok = True
for val, want_size in ((Fraction(16, 3), 1), (Fraction(4, 3), 16),
                       (Fraction(-8, 3), 10)):
    sub = [w for w in W if wd(w, W[0]) == val]
    entry = cert["d5_branching_1_16_10"][str(val)]
    pc = Counter(wd(x, y) for x, y in combinations(sub, 2))
    branch_ok &= len(sub) == want_size and entry["size"] == want_size
    branch_ok &= entry["pair_census"] == {str(k): v for k, v in
                                          sorted(pc.items(), key=str)}
check("D5 branching 27 = 1+16+10 with exact pair censuses", branch_ok)

print(f"{sum(checks)}/{len(checks)} PASS")
sys.exit(0 if all(checks) else 1)
