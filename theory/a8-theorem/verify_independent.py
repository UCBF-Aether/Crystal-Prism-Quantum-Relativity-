#!/usr/bin/env python3
"""Crew 6065 independent verifier. Shares no code with the generator:
roots are re-derived from the E8 lattice definition by bounded
enumeration, chain counts use a (candidates, orthogonal-mask) state
aggregation, and pair orbits are computed by union-find.
Exact integer/Fraction arithmetic only; never reads the manifest.
Usage: verify_independent.py [certificate.json]"""
import json, sys, hashlib
from collections import Counter, deque, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert_path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "certificate.json"
cert = json.loads(cert_path.read_text())
checks = []

def check(name, ok):
    checks.append(name)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
    if not ok:
        print(f"{len(checks) - 1}/{len(checks)} PASS before failure")
        sys.exit(1)

# Roots from the lattice definition: x2-scaled E8 lattice vectors of
# norm^2 8 have coordinates all of one parity, coordinate sum divisible
# by 4, and each coordinate in [-2, 2].
lattice_roots = set()
for v in product(range(-2, 3), repeat=8):
    if sum(x * x for x in v) != 8:
        continue
    if len({x % 2 for x in v}) != 1:
        continue
    if sum(v) % 4 != 0:
        continue
    lattice_roots.add(v)
roots = [tuple(r) for r in cert["roots"]]
check("roots are exactly the 240 lattice roots",
      len(lattice_roots) == 240 and set(roots) == lattice_roots
      and len(set(roots)) == 240)
pos = {r: i for i, r in enumerate(roots)}

def inner(a, b):
    return sum(a[k] * b[k] for k in range(8))

def reflect_vec(v, a):
    coeff = inner(v, a) // 4
    return tuple(v[k] - coeff * a[k] for k in range(8))

def closure(simples):
    seen = set(simples)
    stack = list(simples)
    while stack:
        v = stack.pop()
        for a in simples:
            w = reflect_vec(v, a)
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return seen

def gram_is_a8(simples):
    if len(simples) != 8 or len(set(simples)) != 8:
        return False
    for i in range(8):
        for j in range(8):
            want = 8 if i == j else -4 if abs(i - j) == 1 else 0
            if inner(simples[i], simples[j]) != want:
                return False
    return True

simples = [tuple(s) for s in cert["a8_simples"]]
a8 = {tuple(r) for r in cert["a8_roots"]}
check("canonical simples have A8 Gram and close to the 72 A8 roots",
      gram_is_a8(simples) and closure(simples) == a8 and len(a8) == 72
      and a8 <= lattice_roots)
comp = [tuple(r) for r in cert["complement_roots"]]
check("complement is the other 168 roots, A8 orthogonal complement empty",
      len(comp) == 168 and set(comp) == lattice_roots - a8
      and not [r for r in roots if all(inner(r, s) == 0 for s in a8)])

# complement sectors under A8 simple reflections
remaining = set(comp)
sector_sizes = []
sector_list = []
while remaining:
    seed = remaining.pop()
    orb = {seed}
    stack = [seed]
    while stack:
        v = stack.pop()
        for a in simples:
            w = reflect_vec(v, a)
            if w in remaining:
                remaining.remove(w)
                orb.add(w)
                stack.append(w)
            elif w not in orb:
                orb.add(w)
    sector_list.append(orb)
    sector_sizes.append(len(orb))
check("complement splits into two 84 sectors, antipode swaps them",
      sorted(sector_sizes) == [84, 84]
      and cert["complement_sector_sizes"] == [84, 84]
      and all(tuple(-x for x in r) in sector_list[1]
              for r in sector_list[0])
      and cert["branching_shadow"] == "248=80+84+84bar")

def census(vecs_a, vecs_b):
    return {str(k): v for k, v in sorted(
        Counter(inner(a, b) for a in vecs_a for b in vecs_b).items())}

check("complement pair censuses match certificate",
      census(comp, comp) == cert["complement_pair_census"]
      and census(sorted(sector_list[0]), sorted(sector_list[0]))
      == cert["complement_within_census"]
      and census(sorted(sector_list[0]), sorted(sector_list[1]))
      == cert["complement_cross_census"]
      and census(comp[:1], sorted(a8))
      == cert["complement_cross_dots_per_root"])
diffs = Counter()
for a in comp:
    for b in comp:
        diffs[tuple(a[k] - b[k] for k in range(8))] += 1
check("complement differences recover A8 roots with multiplicity 42",
      len(diffs) == cert["complement_diff_distinct"]
      and {diffs[s] for s in a8}
      == {cert["complement_diff_multiplicity_on_a8"]} == {42})

# subsystems from certificate
glob = cert["global"]
subs = glob["subsystems"]
sub_simples = glob["subsystem_simples"]
check("960 distinct subsystems listed with simples",
      len(subs) == 960 == glob["a8_subsystems"]
      and len(sub_simples) == 960
      and len({tuple(s) for s in subs}) == 960)
ok = True
masks = []
for lst, sim_idx in zip(subs, sub_simples):
    if len(lst) != 72 or len(set(lst)) != 72:
        ok = False
        break
    sim = [roots[i] for i in sim_idx]
    if not gram_is_a8(sim):
        ok = False
        break
    if closure(sim) != {roots[i] for i in lst}:
        ok = False
        break
    m = 0
    for i in lst:
        m |= 1 << i
    masks.append(m)
check("every subsystem is the reflection closure of its A8 simples", ok)
canon_mask = 0
for r in a8:
    canon_mask |= 1 << pos[r]
check("canonical A8 is among the subsystems", canon_mask in set(masks))
check("orbit sha256 matches subsystem list",
      hashlib.sha256(json.dumps(subs).encode()).hexdigest()
      == glob["orbit_sha256"])

incidence = [0] * 240
for lst in subs:
    for i in lst:
        incidence[i] += 1
check("every root lies in exactly 288 subsystems",
      set(incidence) == {288} == {glob["root_incidence"]})
root_masks = [0] * 240
for v, lst in enumerate(subs):
    for i in lst:
        root_masks[i] |= 1 << v
coincidence = {}
for i in range(240):
    for j in range(240):
        coincidence.setdefault(inner(roots[i], roots[j]), set()).add(
            (root_masks[i] & root_masks[j]).bit_count())
check("co-incidence by inner product matches certificate",
      {str(k): sorted(v)[0] for k, v in sorted(coincidence.items())}
      == glob["coincidence_by_dot"]
      and all(len(v) == 1 for v in coincidence.values()))

# pair intersections
sizes = [72, 36, 24, 18]
rel_of = {s: i for i, s in enumerate(sizes)}
pair_counter = Counter()
distinct = {s: set() for s in sizes[1:]}
relation = [[0] * 960 for _ in range(960)]
bad = False
for a in range(960):
    for b in range(a + 1, 960):
        inter = masks[a] & masks[b]
        sz = inter.bit_count()
        if sz not in rel_of:
            bad = True
            continue
        pair_counter[sz] += 1
        distinct[sz].add(inter)
        relation[a][b] = relation[b][a] = rel_of[sz]
check("pair intersection sizes are only 36, 24, 18 with stated census",
      not bad
      and {str(k): v for k, v in sorted(pair_counter.items())}
      == glob["pair_intersection_sizes"]
      == {"18": 268800, "24": 151200, "36": 40320})
check("distinct intersection set counts match certificate",
      {str(s): len(distinct[s]) for s in sizes[1:]}
      == glob["distinct_intersection_sets"]
      == {"18": 44800, "24": 151200, "36": 40320})
scheme = cert["scheme"]
check("relation labels and valencies match, constant at every vertex",
      scheme["relations"] == ["I", "A5+A2-intersection",
                              "A3+A3-intersection",
                              "A2+A2+A2-intersection"]
      and scheme["valencies"] == [1, 84, 315, 560]
      and all([Counter(relation[a])[i] for i in range(4)]
              == scheme["valencies"] for a in range(960)))

# representative typing by components and exact rank
def component_profile(idxs):
    rest = set(idxs)
    profile = []
    while rest:
        seed = rest.pop()
        comp_set = {seed}
        stack = [seed]
        while stack:
            r = stack.pop()
            for s in list(rest):
                if inner(roots[r], roots[s]) != 0:
                    rest.remove(s)
                    comp_set.add(s)
                    stack.append(s)
        profile.append((len(comp_set), rank_of(sorted(comp_set))))
    return sorted(profile)

def rank_of(idxs):
    rows = [[Fraction(x) for x in roots[i]] for i in idxs]
    rank = 0
    for c in range(8):
        piv_row = next((i for i in range(rank, len(rows))
                        if rows[i][c] != 0), None)
        if piv_row is None:
            continue
        rows[rank], rows[piv_row] = rows[piv_row], rows[rank]
        piv = rows[rank][c]
        rows[rank] = [x / piv for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank

rep_vertex = {}
profiles = {}
for sz in sizes[1:]:
    b = next(b for b in range(960) if relation[0][b] == rel_of[sz])
    rep_vertex[sz] = b
    inter = [i for i in range(240)
             if (masks[0] >> i) & 1 and (masks[b] >> i) & 1]
    profiles[sz] = (component_profile(inter), rank_of(inter))
check("representative intersections type as A5+A2, A3+A3, A2+A2+A2",
      profiles[36] == ([(6, 2), (30, 5)], 7)
      and profiles[24] == ([(12, 3), (12, 3)], 6)
      and profiles[18] == ([(6, 2), (6, 2), (6, 2)], 6)
      and glob["pair_intersection_types"]
      == {"18": "A2+A2+A2", "24": "A3+A3", "36": "A5+A2"})

triple_ok = True
for sz in sizes[1:]:
    base = masks[0] & masks[rep_vertex[sz]]
    counter = Counter((base & m).bit_count() for m in masks)
    if {str(k): v for k, v in sorted(counter.items())} \
            != glob["triple_intersection_census"][str(sz)]:
        triple_ok = False
check("triple intersection censuses match certificate", triple_ok)

# intersection matrices from representatives
p_mats = []
for c in range(4):
    y = 0 if c == 0 else rep_vertex[sizes[c]]
    mat = [[0] * 4 for _ in range(4)]
    for z in range(960):
        mat[relation[0][z]][relation[z][y]] += 1
    p_mats.append(mat)
check("intersection matrices recomputed from representatives match",
      p_mats == scheme["p_matrices"])
eigen = scheme["eigenmatrix"]
valencies = scheme["valencies"]
mult = scheme["multiplicities"]
algebra_ok = all(
    lam[a] * lam[b] == sum(p_mats[c][a][b] * lam[c] for c in range(4))
    for lam in eigen for a in range(4) for b in range(4))
mult_ok = True
for lam, m in zip(eigen, mult):
    value = Fraction(960, 1) / sum(Fraction(l * l, v)
                                   for l, v in zip(lam, valencies))
    if value != m:
        mult_ok = False
orth_ok = True
for i in range(4):
    for j in range(4):
        s = sum(Fraction(eigen[i][a] * eigen[j][a], valencies[a])
                for a in range(4))
        if s != (Fraction(960, mult[i]) if i == j else 0):
            orth_ok = False
check("eigenmatrix, multiplicities, orthogonality exact",
      algebra_ok and mult_ok and orth_ok
      and eigen == [[1, 84, 315, 560], [1, 24, 15, -40],
                    [1, -12, 27, -16], [1, 0, -9, 8]]
      and mult == [1, 84, 175, 700] and sum(mult) == 960)

connected_ok = scheme["primitive"] is True
for c in range(1, 4):
    seen_v = {0}
    qq = deque([0])
    while qq:
        x = qq.popleft()
        for y in range(960):
            if relation[x][y] == c and y not in seen_v:
                seen_v.add(y)
                qq.append(y)
    if len(seen_v) != 960:
        connected_ok = False
check("every relation graph is connected (primitive)", connected_ok)

# Weyl action: E8 simple system (Bourbaki-style), reflections permute
# roots and subsystems; orbit of canonical = certificate set.
e8_simples = [(1, -1, -1, -1, -1, -1, -1, 1), (2, 2, 0, 0, 0, 0, 0, 0),
              (-2, 2, 0, 0, 0, 0, 0, 0), (0, -2, 2, 0, 0, 0, 0, 0),
              (0, 0, -2, 2, 0, 0, 0, 0), (0, 0, 0, -2, 2, 0, 0, 0),
              (0, 0, 0, 0, -2, 2, 0, 0), (0, 0, 0, 0, 0, -2, 2, 0)]
edge_pairs = {(0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)}
gram_ok = all(
    inner(e8_simples[i], e8_simples[j])
    == (8 if i == j else -4 if (min(i, j), max(i, j)) in edge_pairs else 0)
    for i in range(8) for j in range(8))
check("E8 simple system has E8 Gram", gram_ok)
mask_index = {m: i for i, m in enumerate(masks)}
vertex_perms = []
for a in e8_simples:
    perm = [pos[reflect_vec(r, a)] for r in roots]
    vp = []
    for lst in subs:
        m = 0
        for i in lst:
            m |= 1 << perm[i]
        vp.append(mask_index[m])
    vertex_perms.append(vp)
orbit_seen = {mask_index[canon_mask]}
qq = deque([mask_index[canon_mask]])
while qq:
    x = qq.popleft()
    for vp in vertex_perms:
        if vp[x] not in orbit_seen:
            orbit_seen.add(vp[x])
            qq.append(vp[x])
check("Weyl orbit of canonical A8 is the full certificate set",
      len(orbit_seen) == 960)

# pair orbits by union-find over ordered pairs
parent = list(range(960 * 960))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

for vp in vertex_perms:
    for x in range(960):
        base = x * 960
        image_base = vp[x] * 960
        for y in range(960):
            ra = find(base + y)
            rb = find(image_base + vp[y])
            if ra != rb:
                parent[ra] = rb
orbit_of_pair = {}
pair_orbit_sizes = []
single_orbit = True
for c in range(4):
    roots_of_class = set()
    count = 0
    for x in range(960):
        for y in range(960):
            if relation[x][y] == c:
                roots_of_class.add(find(x * 960 + y))
                count += 1
    if len(roots_of_class) != 1:
        single_orbit = False
    pair_orbit_sizes.append(count)
check("each relation is a single Weyl pair-orbit (Schurian)",
      single_orbit and pair_orbit_sizes == scheme["pair_orbit_sizes"]
      == [960, 80640, 302400, 537600])

# chain counts by (candidates, orthogonal-mask) aggregation:
# state after a chain c1..ck is (C, O) with C = roots adjacent to ck
# and orthogonal to c1..c_{k-1} (the legal next roots) and
# O = roots orthogonal to all of c1..ck. Choosing x in C gives
# C' = Adj(x) & O and O' = O & Orth(x).
adj_mask = [0] * 240
orth_mask = [0] * 240
for i, a in enumerate(roots):
    for j, b in enumerate(roots):
        d = inner(a, b)
        if d == -4:
            adj_mask[i] |= 1 << j
        elif d == 0:
            orth_mask[i] |= 1 << j

def chain_totals(allowed_mask):
    level = defaultdict(int)
    for i in range(240):
        if (allowed_mask >> i) & 1:
            level[(adj_mask[i] & allowed_mask,
                   orth_mask[i] & allowed_mask)] += 1
    totals = [sum(level.values())]
    for _ in range(7):
        nxt = defaultdict(int)
        for (cand, orth), cnt in level.items():
            rest = cand
            while rest:
                lsb = rest & -rest
                x = lsb.bit_length() - 1
                rest -= lsb
                nxt[(adj_mask[x] & orth, orth & orth_mask[x])] += cnt
        level = nxt
        totals.append(sum(level.values()))
    return totals

base_totals = chain_totals(canon_mask)
check("ordered bases inside canonical A8 number 725760",
      base_totals[-1] == glob["canonical_bases"] == 725760)
all_totals = chain_totals((1 << 240) - 1)
check("ordered A8 chains in E8 match certificate by length",
      all_totals == glob["chain_totals_by_length"]
      and all_totals[-1] == glob["ordered_chains"] == 696729600)
check("orbit x bases = chains, so orbit is ALL A8 subsystems",
      960 * glob["canonical_bases"] == glob["ordered_chains"])

print(f"{len(checks)}/{len(checks)} PASS")
print("ALL CHECKS PASS")
