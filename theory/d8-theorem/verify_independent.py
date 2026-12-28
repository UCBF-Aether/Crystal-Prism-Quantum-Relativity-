#!/usr/bin/env python3
"""Crew 6064 independent verifier. Shares no code with the generator:
roots re-derived from the E8 lattice definition by bounded
enumeration (x2-scaled: all same parity, sum divisible by 4,
norm^2 = 8); subsystem orbit by all 240 root-reflection permutations
on bitmasks; chain count by bottom-up state aggregation; canonical
bases by brute recursion; ranks by exact Fraction elimination.
Never reads the manifest. Usage:
  python3 verify_independent.py [certificate.json]
Exit 0 and ALL CHECKS PASS iff every check passes."""
import json, hashlib, sys
from itertools import combinations, product
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert_path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "certificate.json"
cert = json.loads(cert_path.read_text())

checks = []
def check(name, ok):
    checks.append(name)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
    if not ok:
        print(f"{len(checks)-1}/{len(checks)} PASS before failure")
        sys.exit(1)

roots = []
for v in product(range(-2, 3), repeat=8):
    if sum(x * x for x in v) != 8:
        continue
    if len({x % 2 for x in v}) != 1:
        continue
    if sum(v) % 4 != 0:
        continue
    roots.append(v)
roots = sorted(roots)
check("240 lattice roots", len(roots) == 240)
idx = {r: i for i, r in enumerate(roots)}
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
check("root norms and dot spectrum",
      all(dot(r, r) == 8 for r in roots)
      and {dot(a, b) for a in roots for b in roots} == {-8, -4, 0, 4, 8})

def T(rows):
    return [tuple(r) for r in rows]
simples = T(cert["d8_simples"]); d8 = T(cert["d8_roots"])
spin = T(cert["spinor_roots"])
edges = {(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (5, 7)}
check("canonical partition 240 = 112 + 128",
      len(d8) == 112 and len(spin) == 128
      and sorted(d8 + spin) == roots
      and cert["roots_scaled_norm2"] == 8)
check("D8 simple Gram", all(
    dot(simples[i], simples[j])
    == (8 if i == j else -4 if (min(i, j), max(i, j)) in edges else 0)
    for i in range(8) for j in range(8)))
check("spinor = even-parity sign vectors",
      set(spin) == {s for s in product((1, -1), repeat=8)
                     if s.count(-1) % 2 == 0})
check("orthogonal complement of D8 empty",
      not [r for r in roots if all(dot(r, x) == 0 for x in d8)])

def reflect(r, a):
    d = dot(r, a) // 4
    return tuple(r[t] - d * a[t] for t in range(8))

def closure(sim):
    seen = set(sim); stack = list(sim)
    while stack:
        x = stack.pop()
        for a in sim:
            y = reflect(x, a)
            if y not in seen:
                seen.add(y); stack.append(y)
    return seen
check("D8 roots = reflection closure of simples",
      closure(simples) == set(d8))

def census(vecs):
    return {str(k): v for k, v in sorted(Counter(
        dot(a, b) for a, b in combinations(vecs, 2)).items())}
check("D8 pair census", census(d8) == cert["d8_pair_census"]
      == {"-8": 56, "-4": 1344, "0": 3472, "4": 1344})
check("spinor pair census", census(spin) == cert["spinor_pair_census"]
      == {"-8": 64, "-4": 1792, "0": 4480, "4": 1792})
cross = {str(k): v for k, v in sorted(Counter(
    dot(a, b) for a in d8 for b in spin).items())}
check("cross census", cross == cert["cross_census"]
      == {"-4": 3584, "0": 7168, "4": 3584})
check("per-root cross dots constant both ways",
      {tuple(sorted(Counter(dot(s, x) for x in d8).items()))
       for s in spin} == {((-4, 28), (0, 56), (4, 28))}
      and {tuple(sorted(Counter(dot(s, x) for s in spin).items()))
           for x in d8} == {((-4, 32), (0, 64), (4, 32))})
diffs = Counter(tuple(a[t] - b[t] for t in range(8))
                for a in spin for b in spin)
check("spinor difference census",
      len(diffs) == cert["spinor_diff_distinct"] == 3153
      and {str(k): v for k, v in sorted(Counter(diffs.values()).items())}
      == cert["spinor_diff_multiplicities"]
      and {d for d, m in diffs.items() if m == 32} == set(d8))
sums = Counter(tuple(a[t] + b[t] for t in range(8))
               for a, b in combinations(spin, 2))
check("spinor sum census",
      len(sums) == cert["spinor_sum_distinct"] == 3025
      and {str(k): v for k, v in sorted(Counter(sums.values()).items())}
      == cert["spinor_sum_multiplicities"]
      and {d for d, m in sums.items() if m == 16} == set(d8))
orth_sets = {frozenset(r for r in d8 if dot(r, s) == 0) for s in spin}
check("orthogonal 56-sets per spinor root",
      cert["orth_sets_per_spinor"] == {"size": 56, "distinct": 64}
      and len(orth_sets) == 64
      and {len(o) for o in orth_sets} == {56})
check("branching shadow", cert["branching_shadow"] == "248=120+128")

# --- chain count by bottom-up state aggregation, first root fixed ---
neg = [0] * 240; zero = [0] * 240
for i, a in enumerate(roots):
    for j, b in enumerate(roots):
        d = dot(a, b)
        if d == -4:
            neg[i] |= 1 << j
        elif d == 0:
            zero[i] |= 1 << j
def req(i, j):
    return -4 if (min(i, j), max(i, j)) in edges else 0
# root transitivity: reflection orbit of roots[0] under all roots
seen = {roots[0]}; stack = [roots[0]]
while stack:
    x = stack.pop()
    for a in roots:
        y = reflect(x, a)
        if y not in seen:
            seen.add(y); stack.append(y)
check("Weyl transitive on roots", len(seen) == 240)
states = {tuple(neg[0] if req(0, k) == -4 else zero[0]
                 for k in range(1, 8)): 1}
for pos in range(1, 8):
    nxt = Counter()
    for masks, mult in states.items():
        cand = masks[0]
        while cand:
            lsb = cand & -cand; j = lsb.bit_length() - 1; cand -= lsb
            nxt[tuple(masks[k - pos]
                      & (neg[j] if req(pos, k) == -4 else zero[j])
                      for k in range(pos + 1, 8))] += mult
    states = nxt
chains_per_root = sum(states.values())
G = cert["global"]
check("ordered chains per root (bottom-up DP)",
      chains_per_root == G["chains_per_root"] == 5806080
      and G["ordered_chains"] == 240 * chains_per_root == 1393459200)

# canonical bases by brute recursion, first simple fixed, x112
d8_mask = sum(1 << idx[r] for r in d8)
first = idx[d8[0]]
sys.setrecursionlimit(10000)
def brute(pos, masks):
    if pos == 8:
        return 1
    cand = masks[0]; total = 0
    while cand:
        lsb = cand & -cand; j = lsb.bit_length() - 1; cand -= lsb
        total += brute(pos + 1, tuple(
            masks[k - pos] & (neg[j] if req(pos, k) == -4 else zero[j])
            for k in range(pos + 1, 8)))
    return total
bases_fixed = brute(1, tuple(
    d8_mask & (neg[first] if req(0, k) == -4 else zero[first])
    for k in range(1, 8)))
check("canonical ordered bases (brute recursion)",
      112 * bases_fixed == G["canonical_bases"] == 10321920)
check("chains / bases = 135 subsystems, no imported lemma",
      G["ordered_chains"] // G["canonical_bases"]
      == G["d8_subsystems"] == 135
      and G["ordered_chains"] % G["canonical_bases"] == 0)

# --- certificate subsystems: each is D8, orbit complete ---
sets = [frozenset(s) for s in G["subsystems"]]
check("135 distinct 112-root subsystems listed",
      len(sets) == 135 and len(set(sets)) == 135
      and all(len(s) == 112 for s in sets)
      and frozenset(idx[r] for r in d8) in sets)
ok = True
for s, sim_idx in zip(sets, G["subsystem_simples"]):
    sim = [roots[i] for i in sim_idx]
    if not all(dot(sim[i], sim[j]) == (8 if i == j else
               -4 if (min(i, j), max(i, j)) in edges else 0)
               for i in range(8) for j in range(8)):
        ok = False; break
    if closure(sim) != {roots[i] for i in s}:
        ok = False; break
check("every listed subsystem is D8 (simples + closure)", ok)
orbit_hash = hashlib.sha256(json.dumps(
    [sorted(s) for s in sets], separators=(",", ":")).encode()).hexdigest()
check("orbit hash", orbit_hash == G["orbit_sha256"])
# orbit under all 240 root-reflection permutations (bitmasks)
set_masks = [sum(1 << i for i in s) for s in sets]
mask_set = set(set_masks)
perms = [[idx[reflect(roots[i], a)] for i in range(240)] for a in roots]
start_mask = sum(1 << idx[r] for r in d8)
orbit = {start_mask}; queue = deque([start_mask])
while queue:
    cur = queue.popleft()
    members = [i for i in range(240) if cur >> i & 1]
    for perm in perms:
        im = 0
        for i in members:
            im |= 1 << perm[i]
        if im not in orbit:
            orbit.add(im); queue.append(im)
check("root-reflection orbit = listed 135", orbit == mask_set)
root_masks = [0] * 240
for n, s in enumerate(sets):
    for i in s:
        root_masks[i] |= 1 << n
check("root incidence 63",
      G["root_incidence"] == 63
      and {m.bit_count() for m in root_masks} == {63})
coincidence = {}
for dval in (-8, -4, 0, 4):
    vals = {(root_masks[i] & root_masks[j]).bit_count()
            for i, j in combinations(range(240), 2)
            if dot(roots[i], roots[j]) == dval}
    coincidence[str(dval)] = next(iter(vals)) if len(vals) == 1 else None
check("root co-incidence by dot",
      coincidence == G["root_coincidence_by_dot"]
      == {"-8": 63, "-4": 27, "0": 31, "4": 27})

# --- pair intersections, components, exact rank ---
nz = [0] * 240
for i, a in enumerate(roots):
    for j, b in enumerate(roots):
        if dot(a, b) != 0:
            nz[i] |= 1 << j
def component_sizes(mask):
    sizes = []
    while mask:
        lsb = mask & -mask
        comp = lsb; frontier = lsb; mask -= lsb
        while frontier:
            nxt = 0; f = frontier
            while f:
                b = f & -f; nxt |= nz[b.bit_length() - 1]; f -= b
            frontier = nxt & mask
            comp |= frontier; mask &= ~frontier
        sizes.append(comp.bit_count())
    return tuple(sorted(sizes, reverse=True))
pair_sizes = Counter(); typed = Counter()
for a, b in combinations(set_masks, 2):
    inter = a & b
    pair_sizes[inter.bit_count()] += 1
    typed[(inter.bit_count(), component_sizes(inter))] += 1
check("pair intersection sizes",
      {str(k): v for k, v in sorted(pair_sizes.items())}
      == G["pair_intersection_sizes"] == {"48": 4725, "56": 4320})
check("pair intersection components",
      typed == Counter({(56, (56,)): 4320, (48, (24, 24)): 4725}))
def exact_rank(idxs):
    rows = [[Fraction(t) for t in roots[i]] for i in idxs]
    rank = 0
    for col in range(8):
        piv = next((r for r in range(rank, len(rows))
                    if rows[r][col] != 0), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        d = rows[rank][col]
        rows[rank] = [v / d for v in rows[rank]]
        for r in range(len(rows)):
            if r != rank and rows[r][col] != 0:
                f = rows[r][col]
                rows[r] = [v - f * w for v, w in zip(rows[r], rows[rank])]
        rank += 1
    return rank
rep56 = next(a & b for a, b in combinations(sets, 2) if len(a & b) == 56)
rep48 = next(a & b for a, b in combinations(sets, 2) if len(a & b) == 48)
check("56-intersection is A7 (connected, rank 7, census)",
      exact_rank(sorted(rep56)) == 7
      and census([roots[i] for i in sorted(rep56)])
      == {"-8": 28, "-4": 336, "0": 840, "4": 336}
      and G["pair_intersection_types"]["56"] == "A7")
# components of rep48 by explicit graph walk
rest = set(rep48); comps = []
while rest:
    x = rest.pop(); comp = {x}; stack = [x]
    while stack:
        y = stack.pop()
        for z in list(rest):
            if dot(roots[y], roots[z]) != 0:
                rest.remove(z); comp.add(z); stack.append(z)
    comps.append(comp)
check("48-intersection is D4xD4 (components, rank, census, orthogonal)",
      sorted(len(c) for c in comps) == [24, 24]
      and all(exact_rank(sorted(c)) == 4 for c in comps)
      and all(census([roots[i] for i in sorted(c)])
              == {"-8": 12, "-4": 96, "0": 72, "4": 96} for c in comps)
      and all(dot(roots[i], roots[j]) == 0
              for i in comps[0] for j in comps[1])
      and G["pair_intersection_types"]["48"] == "D4xD4")
fixed = Counter(len(sets[0] & s) for s in sets)
check("fixed intersection distribution",
      {str(k): v for k, v in sorted(fixed.items())}
      == G["fixed_intersection_distribution"]
      == {"48": 70, "56": 64, "112": 1})
triple = Counter((a & b & c).bit_count()
                 for a, b, c in combinations(set_masks, 3))
check("triple intersection sizes",
      {str(k): v for k, v in sorted(triple.items())}
      == G["triple_intersection_sizes"]
      == {"16": 56700, "24": 302400, "32": 40320, "48": 1575})

# --- association scheme ---
S = cert["scheme"]
rels = [112, 56, 48]
rel = [[rels.index((a & b).bit_count()) for b in set_masks]
       for a in set_masks]
rel_masks = [[0] * 3 for _ in range(135)]
for x in range(135):
    for y in range(135):
        rel_masks[x][rel[x][y]] |= 1 << y
check("scheme points/relations/valencies",
      S["points"] == 135
      and S["relations"] == ["I", "A7-intersection", "D4xD4-intersection"]
      and S["valencies"] == [rel_masks[0][c].bit_count() for c in range(3)]
      == [1, 64, 70])
p_mats = []
for c in range(3):
    mats = {tuple(tuple((rel_masks[x][a] & rel_masks[y][b]).bit_count()
                         for b in range(3)) for a in range(3))
            for x in range(135) for y in range(135) if rel[x][y] == c}
    p_mats.append([list(r) for r in next(iter(mats))]
                  if len(mats) == 1 else None)
check("intersection matrices constant on all ordered pairs",
      p_mats == S["p_matrices"] == [
          [[1, 0, 0], [0, 64, 0], [0, 0, 70]],
          [[0, 1, 0], [1, 28, 35], [0, 35, 35]],
          [[0, 0, 1], [0, 32, 32], [1, 32, 37]]])
check("SRG parameters", S["srg"] == [135, 64, 28, 32])
# A1^2 = 64 I + 28 A1 + 32 A2 entrywise; eigenvalues 64,4,-8;
# multiplicities from dimension + trace equations
adj = rel_masks
ok = True
for x in range(135):
    for y in range(135):
        want = (64 if x == y else 28 if rel[x][y] == 1 else 32)
        if (adj[x][1] & adj[y][1]).bit_count() != want:
            ok = False; break
    if not ok:
        break
# f + g = 134, 64 + 4f - 8g = 0  =>  f = 84, g = 50
f_mult = Fraction(8 * 134 - 64, 12); g_mult = 134 - f_mult
check("eigenmatrix and multiplicities",
      ok and S["eigenmatrix"] == [[1, 64, 70], [1, 4, -5], [1, -8, 7]]
      and f_mult == 84 and g_mult == 50
      and S["multiplicities"] == [1, 84, 50])
connected = []
for c in (1, 2):
    seen = {0}; stack = [0]
    while stack:
        x = stack.pop()
        for y in range(135):
            if rel[x][y] == c and y not in seen:
                seen.add(y); stack.append(y)
    connected.append(len(seen) == 135)
check("primitive (both relation graphs connected)",
      S["primitive"] is True and all(connected))
# Schurian: pair orbits under all root reflections = relations.
# Reflections act as permutations of the 135 subsystems.
set_index = {m: i for i, m in enumerate(set_masks)}
sub_perms = []
for perm in perms:
    image = []
    for m in set_masks:
        im = 0; mm = m
        while mm:
            lsb = mm & -mm
            im |= 1 << perm[lsb.bit_length() - 1]; mm -= lsb
        image.append(set_index[im])
    sub_perms.append(image)
pair_orbit_sizes = []
for c in range(3):
    start_pair = next((x, y) for x in range(135) for y in range(135)
                      if rel[x][y] == c)
    seen = {start_pair}; stack = [start_pair]
    while stack:
        x, y = stack.pop()
        for p in sub_perms:
            q = (p[x], p[y])
            if q not in seen:
                seen.add(q); stack.append(q)
    pair_orbit_sizes.append(len(seen)
                             if all(rel[x][y] == c for x, y in seen) else -1)
check("Schurian pair orbits",
      S["schurian"] is True
      and pair_orbit_sizes == S["pair_orbit_sizes"] == [135, 8640, 9450])

print(f"{len(checks)}/{len(checks)} PASS")
print("ALL CHECKS PASS")
