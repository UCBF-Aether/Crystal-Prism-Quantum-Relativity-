#!/usr/bin/env python3
"""Crew 6065: A8 census theorem certificate generator.
Exact integer arithmetic only. E8 roots x2-scaled (norm^2 = 8;
unscaled inner product = scaled/4), integer+spinor construction.
Global completeness by ordered-chain count = orbit x bases,
no imported conjugacy lemma."""
import json, hashlib
from itertools import combinations, product
from collections import Counter, deque, defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0] * 8; v[i] = si; v[j] = sj; roots.append(tuple(v))
for s in product((1, -1), repeat=8):
    if s.count(-1) % 2 == 0:
        roots.append(s)
roots = sorted(set(roots)); assert len(roots) == 240
idx = {r: i for i, r in enumerate(roots)}
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
assert {dot(r, r) for r in roots} == {8}

def reflect(r, a):
    d = dot(r, a) // 4
    return tuple(r[k] - d * a[k] for k in range(8))

# --- canonical A8 ---
simples = [(-2, -2, 0, 0, 0, 0, 0, 0), (0, 2, -2, 0, 0, 0, 0, 0),
           (0, 0, 2, -2, 0, 0, 0, 0), (0, 0, 0, 2, -2, 0, 0, 0),
           (0, 0, 0, 0, 2, -2, 0, 0), (0, 0, 0, 0, 0, 2, -2, 0),
           (0, 0, 0, 0, 0, 0, 2, -2), (1, -1, -1, -1, -1, -1, -1, 1)]
for i in range(8):
    for j in range(8):
        want = 8 if i == j else -4 if abs(i - j) == 1 else 0
        assert dot(simples[i], simples[j]) == want
S = set(simples); q = deque(simples)
while q:
    r = q.popleft()
    for a in simples:
        s = reflect(r, a)
        if s not in S:
            assert s in idx
            S.add(s); q.append(s)
assert len(S) == 72
comp = [r for r in roots if r not in S]
assert len(comp) == 168
assert not [r for r in roots if all(dot(r, x) == 0 for x in S)]

def census_str(counter):
    return {str(k): v for k, v in sorted(counter.items())}

# complement sectors under A8 reflections
seen = set(); sectors = []
for r in comp:
    if r in seen:
        continue
    orb = {r}; qq = deque([r]); seen.add(r)
    while qq:
        x = qq.popleft()
        for a in simples:
            y = reflect(x, a)
            if y not in orb:
                orb.add(y); seen.add(y); qq.append(y)
    sectors.append(sorted(orb))
sectors.sort(key=lambda o: o[0])
assert [len(o) for o in sectors] == [84, 84]
# antipode swaps sectors
assert all(tuple(-x for x in r) in set(sectors[1]) for r in sectors[0])
comp_pair = Counter(dot(a, b) for a in comp for b in comp)
within = [Counter(dot(a, b) for a in o for b in o) for o in sectors]
cross = Counter(dot(a, b) for a in sectors[0] for b in sectors[1])
assert within[0] == within[1]
assert comp_pair == Counter({0: 15120, 4: 6384, -4: 6384, 8: 168, -8: 168})
cross_dots = Counter(dot(comp[0], s) for s in S)
assert cross_dots == Counter({0: 36, -4: 18, 4: 18})
# ordered differences of complement roots recover A8 roots, mult 42
diff_counter = Counter()
for a in comp:
    for b in comp:
        diff_counter[tuple(a[k] - b[k] for k in range(8))] += 1
assert {diff_counter[s] for s in S} == {42}
diff_distinct = len(diff_counter)

# --- ordered A8 chain count by state aggregation ---
# State (P, last): P = roots orthogonal to all chain roots before last;
# next root must lie in Adj(last) & P; new P' = P & Orth(last).
adj_mask = [0] * 240; orth_mask = [0] * 240
for i, a in enumerate(roots):
    for j, b in enumerate(roots):
        d = dot(a, b)
        if d == -4:
            adj_mask[i] |= 1 << j
        elif d == 0:
            orth_mask[i] |= 1 << j
ALL = (1 << 240) - 1

def chain_count(start_mask):
    level = {(ALL, i): 1 for i in range(240) if (start_mask >> i) & 1}
    totals = [sum(level.values())]
    for _ in range(7):
        nxt = defaultdict(int)
        for (P, last), cnt in level.items():
            cand = adj_mask[last] & P & start_mask
            P2 = P & orth_mask[last]
            while cand:
                lsb = cand & -cand
                x = lsb.bit_length() - 1
                cand -= lsb
                nxt[(P2, x)] += cnt
        level = nxt
        totals.append(sum(level.values()))
    return totals

chain_totals = chain_count(ALL)
assert chain_totals == [240, 13440, 362880, 5806080, 58060800,
                        348364800, 1045094400, 696729600], chain_totals
S_mask = 0
for r in S:
    S_mask |= 1 << idx[r]
base_totals = chain_count(S_mask)
assert base_totals[-1] == 725760, base_totals
ordered_chains = chain_totals[-1]
canonical_bases = base_totals[-1]

# --- Weyl orbit via E8 simple reflections ---
e8_simples = [(1, -1, -1, -1, -1, -1, -1, 1), (2, 2, 0, 0, 0, 0, 0, 0),
              (-2, 2, 0, 0, 0, 0, 0, 0), (0, -2, 2, 0, 0, 0, 0, 0),
              (0, 0, -2, 2, 0, 0, 0, 0), (0, 0, 0, -2, 2, 0, 0, 0),
              (0, 0, 0, 0, -2, 2, 0, 0), (0, 0, 0, 0, 0, -2, 2, 0)]
edges = {(0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)}
for i in range(8):
    for j in range(8):
        want = 8 if i == j else -4 if (min(i, j), max(i, j)) in edges else 0
        assert dot(e8_simples[i], e8_simples[j]) == want
root_perms = []
for a in e8_simples:
    root_perms.append(tuple(idx[reflect(r, a)] for r in roots))

def mask_of(idxs):
    m = 0
    for i in idxs:
        m |= 1 << i
    return m

canon_simples_idx = tuple(idx[s] for s in simples)
orbit = {S_mask: canon_simples_idx}
q = deque([S_mask])
while q:
    cur = q.popleft()
    cur_simples = orbit[cur]
    bits = [i for i in range(240) if (cur >> i) & 1]
    for perm in root_perms:
        nxt = mask_of(perm[i] for i in bits)
        if nxt not in orbit:
            orbit[nxt] = tuple(perm[i] for i in cur_simples)
            q.append(nxt)
assert len(orbit) == 960
assert len(orbit) * canonical_bases == ordered_chains
subsystems = sorted(orbit.keys(),
                    key=lambda m: [i for i in range(240) if (m >> i) & 1])
sub_index = {m: i for i, m in enumerate(subsystems)}
sub_lists = [[i for i in range(240) if (m >> i) & 1] for m in subsystems]
sub_simples = [list(orbit[m]) for m in subsystems]

# incidence / co-incidence
incidence = [sum(1 for m in subsystems if (m >> i) & 1) for i in range(240)]
assert set(incidence) == {288}
root_masks = []
for i in range(240):
    mm = 0
    for v, m in enumerate(subsystems):
        if (m >> i) & 1:
            mm |= 1 << v
    root_masks.append(mm)
coincidence = {}
for i in range(240):
    for j in range(240):
        coincidence.setdefault(dot(roots[i], roots[j]), set()).add(
            (root_masks[i] & root_masks[j]).bit_count())
assert coincidence == {8: {288}, 4: {72}, 0: {96}, -4: {72}, -8: {288}}, coincidence

# --- pair intersections ---
sizes = [72, 36, 24, 18]
rel_of_size = {s: i for i, s in enumerate(sizes)}
pair_sizes = Counter()
distinct_inter = {s: set() for s in sizes[1:]}
R = [[0] * 960 for _ in range(960)]
for a in range(960):
    ma = subsystems[a]
    for b in range(a + 1, 960):
        inter = ma & subsystems[b]
        sz = inter.bit_count()
        assert sz in rel_of_size, sz
        pair_sizes[sz] += 1
        distinct_inter[sz].add(inter)
        R[a][b] = R[b][a] = rel_of_size[sz]
assert pair_sizes == Counter({36: 40320, 24: 151200, 18: 268800})
distinct_counts = {s: len(distinct_inter[s]) for s in sizes[1:]}
assert distinct_counts == {36: 40320, 24: 151200, 18: 44800}
valencies = [Counter(R[0])[i] for i in range(4)]
assert valencies == [1, 84, 315, 560]
assert all([Counter(R[a])[i] for i in range(4)] == valencies
           for a in range(960))

# representative intersection typing: components + exact rank
def components(idxs):
    rest = set(idxs); comps = []
    while rest:
        seed = rest.pop(); comp_set = {seed}; stack = [seed]
        while stack:
            r = stack.pop()
            for s in list(rest):
                if dot(roots[r], roots[s]) != 0:
                    rest.remove(s); comp_set.add(s); stack.append(s)
        comps.append(comp_set)
    return comps

def exact_rank(idxs):
    rows = [[Fraction(x) for x in roots[i]] for i in idxs]
    r = 0
    for c in range(8):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        piv = rows[r][c]
        rows[r] = [x / piv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r

rep_types = {}
rep_pair = {}
for sz in sizes[1:]:
    b = next(b for b in range(960) if R[0][b] == rel_of_size[sz])
    rep_pair[sz] = b
    inter = [i for i in range(240)
             if (subsystems[0] >> i) & 1 and (subsystems[b] >> i) & 1]
    comps = sorted((len(c), exact_rank(sorted(c))) for c in components(inter))
    rep_types[sz] = (comps, exact_rank(inter))
assert rep_types[36] == ([(6, 2), (30, 5)], 7)
assert rep_types[24] == ([(12, 3), (12, 3)], 6)
assert rep_types[18] == ([(6, 2), (6, 2), (6, 2)], 6)
type_names = {72: "A8", 36: "A5+A2", 24: "A3+A3", 18: "A2+A2+A2"}

# triple intersections against representative pairs
triple_census = {}
for sz in sizes[1:]:
    b = rep_pair[sz]
    base = subsystems[0] & subsystems[b]
    triple_census[sz] = Counter((base & m).bit_count() for m in subsystems)
assert triple_census[36] == Counter({10: 540, 6: 180, 16: 90, 18: 70,
                                     12: 60, 22: 18, 36: 2})
assert triple_census[24] == Counter({6: 288, 4: 288, 10: 144, 8: 114,
                                     12: 96, 18: 16, 16: 12, 24: 2})
assert triple_census[18] == Counter({4: 486, 6: 216, 10: 162, 0: 72,
                                     12: 18, 18: 6})

# --- Schurian: pair orbits under E8 simple reflections ---
vertex_perms = []
for perm in root_perms:
    vp = []
    for m in subsystems:
        nxt = mask_of(perm[i] for i in range(240) if (m >> i) & 1)
        vp.append(sub_index[nxt])
    vertex_perms.append(vp)
pair_orbit_sizes = []
for c in range(4):
    y = 0 if c == 0 else rep_pair[sizes[c]]
    seen_pairs = {(0, y)}; qq = deque([(0, y)])
    while qq:
        x, yy = qq.popleft()
        for vp in vertex_perms:
            nxt = (vp[x], vp[yy])
            if nxt not in seen_pairs:
                seen_pairs.add(nxt); qq.append(nxt)
    assert all(R[x][yy] == c for x, yy in seen_pairs)
    assert len(seen_pairs) == 960 * valencies[c]
    pair_orbit_sizes.append(len(seen_pairs))
assert pair_orbit_sizes == [960, 80640, 302400, 537600]

# intersection matrices from representatives (constancy follows from
# the single pair-orbit per relation)
p_matrices = []
for c in range(4):
    y = 0 if c == 0 else rep_pair[sizes[c]]
    mat = [[0] * 4 for _ in range(4)]
    for z in range(960):
        mat[R[0][z]][R[z][y]] += 1
    p_matrices.append(mat)
assert p_matrices[1] == [[0, 1, 0, 0], [1, 18, 45, 20],
                         [0, 45, 90, 180], [0, 20, 180, 360]]
assert p_matrices[2] == [[0, 0, 1, 0], [0, 12, 24, 48],
                         [1, 24, 114, 176], [0, 48, 176, 336]]
assert p_matrices[3] == [[0, 0, 0, 1], [0, 3, 27, 54],
                         [0, 27, 99, 189], [1, 54, 189, 316]]

# eigenmatrix: exact verification against Bose-Mesner algebra
eigenmatrix = [[1, 84, 315, 560], [1, 24, 15, -40],
               [1, -12, 27, -16], [1, 0, -9, 8]]
for lam in eigenmatrix:
    for a in range(4):
        for b in range(4):
            assert lam[a] * lam[b] == sum(
                p_matrices[c][a][b] * lam[c] for c in range(4))
multiplicities = []
for lam in eigenmatrix:
    m = Fraction(960, 1) / sum(Fraction(l * l, v)
                               for l, v in zip(lam, valencies))
    assert m.denominator == 1
    multiplicities.append(int(m))
assert multiplicities == [1, 84, 175, 700]
assert sum(multiplicities) == 960
# orthogonality of eigenmatrix rows weighted by valencies
for i in range(4):
    for j in range(4):
        s = sum(Fraction(eigenmatrix[i][a] * eigenmatrix[j][a], valencies[a])
                for a in range(4))
        assert s == (Fraction(960, multiplicities[i]) if i == j else 0)

# primitivity: each relation graph connected
for c in range(1, 4):
    seen_v = {0}; qq = deque([0])
    while qq:
        x = qq.popleft()
        for y in range(960):
            if R[x][y] == c and y not in seen_v:
                seen_v.add(y); qq.append(y)
    assert len(seen_v) == 960

orbit_sha = hashlib.sha256(
    json.dumps(sub_lists).encode()).hexdigest()
cert = {
    "theorem": "A8 census theorem in E8 (Crew 6065)",
    "roots": [list(r) for r in roots],
    "a8_simples": [list(s) for s in simples],
    "a8_roots": sorted(list(r) for r in S),
    "complement_roots": [list(r) for r in comp],
    "complement_sector_sizes": [len(o) for o in sectors],
    "complement_pair_census": census_str(comp_pair),
    "complement_within_census": census_str(within[0]),
    "complement_cross_census": census_str(cross),
    "complement_cross_dots_per_root": census_str(cross_dots),
    "complement_diff_distinct": diff_distinct,
    "complement_diff_multiplicity_on_a8": 42,
    "branching_shadow": "248=80+84+84bar",
    "global": {
        "ordered_chains": ordered_chains,
        "chain_totals_by_length": chain_totals,
        "canonical_bases": canonical_bases,
        "a8_subsystems": len(subsystems),
        "root_incidence": 288,
        "coincidence_by_dot": {str(k): sorted(v)[0]
                               for k, v in sorted(coincidence.items())},
        "subsystems": sub_lists,
        "subsystem_simples": sub_simples,
        "orbit_sha256": orbit_sha,
        "pair_intersection_sizes": census_str(pair_sizes),
        "pair_intersection_types": {str(s): type_names[s] for s in sizes[1:]},
        "distinct_intersection_sets": {str(s): distinct_counts[s]
                                       for s in sizes[1:]},
        "triple_intersection_census": {
            str(sz): census_str(triple_census[sz]) for sz in sizes[1:]},
    },
    "scheme": {
        "relations": ["I", "A5+A2-intersection", "A3+A3-intersection",
                      "A2+A2+A2-intersection"],
        "valencies": valencies,
        "p_matrices": p_matrices,
        "eigenmatrix": eigenmatrix,
        "multiplicities": multiplicities,
        "pair_orbit_sizes": pair_orbit_sizes,
        "primitive": True,
    },
}
text = json.dumps(cert, indent=1, sort_keys=True) + "\n"
(HERE / "certificate.json").write_text(text)
digest = hashlib.sha256(text.encode()).hexdigest()
(HERE / "manifest.sha256").write_text(f"{digest}  certificate.json\n")
print(f"certificate.json {len(text)} bytes sha256 {digest}")
print("A8 subsystems", len(subsystems), "chains", ordered_chains,
      "bases", canonical_bases)
print("valencies", valencies, "multiplicities", multiplicities)
print("ALL GENERATOR ASSERTIONS PASS")
