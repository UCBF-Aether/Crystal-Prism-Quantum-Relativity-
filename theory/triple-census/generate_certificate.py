#!/usr/bin/env python3
"""Mission 004 (Crew 6069): E8 triple-intersection census A8 x D8 x E6.
Exact integer arithmetic. Roots x2-scaled (norm^2=8).
Optimized equivalence: W(E8) transitive on A8 family and preserves D8/E6
families, so census over triples with fixed A8 member is identical for
every A8 member; global = 960 x fixed block (151,200 direct intersections).
Family completeness imported as named lemmas: A8 Crew 6065, D8 Crew 6064,
E6 Paper 11 / Crew 6023. numpy used only for exact uint64 orbit BFS and
exact int64 cycle-operator products (justified: exhaustive distinct-set
orbits up to 403,200 sets; all values exact integers, no floats)."""
import json, hashlib
from itertools import combinations, product
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path
import numpy as np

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

def closure(simples):
    S = set(simples); q = deque(simples)
    while q:
        r = q.popleft()
        for a in simples:
            s = reflect(r, a)
            if s not in S:
                assert s in idx
                S.add(s); q.append(s)
    return S

A8S = [(-2,-2,0,0,0,0,0,0),(0,2,-2,0,0,0,0,0),(0,0,2,-2,0,0,0,0),
       (0,0,0,2,-2,0,0,0),(0,0,0,0,2,-2,0,0),(0,0,0,0,0,2,-2,0),
       (0,0,0,0,0,0,2,-2),(1,-1,-1,-1,-1,-1,-1,1)]
D8S = [tuple(2 if k == i else -2 if k == i + 1 else 0 for k in range(8))
       for i in range(7)] + [(0,0,0,0,0,0,2,2)]
E8S = [(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0),(-2,2,0,0,0,0,0,0),
       (0,-2,2,0,0,0,0,0),(0,0,-2,2,0,0,0,0),(0,0,0,-2,2,0,0,0),
       (0,0,0,0,-2,2,0,0),(0,0,0,0,0,-2,2,0)]
perms = [tuple(idx[reflect(r, a)] for r in roots) for a in E8S]

def mask_of(idxs):
    m = 0
    for i in idxs: m |= 1 << i
    return m

def orbit(canon):
    start = mask_of(idx[r] for r in canon)
    seen = {start}; q = deque([start])
    while q:
        cur = q.popleft()
        bits = [i for i in range(240) if (cur >> i) & 1]
        for p in perms:
            nxt = mask_of(p[i] for i in bits)
            if nxt not in seen:
                seen.add(nxt); q.append(nxt)
    return sorted(seen, key=lambda m: [i for i in range(240) if (m >> i) & 1])

A = orbit(closure(A8S)); D = orbit(closure(D8S))
assert len(A) == 960 and {m.bit_count() for m in A} == {72}
assert len(D) == 135 and {m.bit_count() for m in D} == {112}
a2 = set()
for a, b in combinations(roots, 2):
    if dot(a, b) == -4:
        s = frozenset(closure([a, b]))
        if len(s) == 6: a2.add(s)
assert len(a2) == 1120
E = sorted({mask_of(i for i, r in enumerate(roots)
                     if all(dot(r, t) == 0 for t in s)) for s in a2},
           key=lambda m: [i for i in range(240) if (m >> i) & 1])
assert len(E) == 1120 and {m.bit_count() for m in E} == {72}
for fam, want in ((A, 288), (D, 63), (E, 336)):
    assert {sum(1 for m in fam if (m >> i) & 1) for i in range(240)} == {want}
# family invariance under simple reflections (equivalence licence)
for fam in (A, D, E):
    famset = set(fam)
    for p in perms:
        for m in fam:
            bits = [i for i in range(240) if (m >> i) & 1]
            assert mask_of(p[i] for i in bits) in famset
canon = mask_of(idx[r] for r in closure(A8S))
assert canon in set(A)

# ---- classification ----
COMP_TYPE = {2: "A1", 6: "A2", 12: "A3", 20: "A4", 30: "A5"}
def components(m):
    bits = [i for i in range(240) if (m >> i) & 1]
    unseen = set(bits); out = []
    while unseen:
        seed = unseen.pop(); stack = [seed]; comp = [seed]
        while stack:
            x = stack.pop()
            for y in list(unseen):
                if dot(roots[x], roots[y]) != 0:
                    unseen.discard(y); stack.append(y); comp.append(y)
        out.append(sorted(comp))
    return sorted(out, key=lambda c: -len(c))

def pattern(m):
    return tuple(len(c) for c in components(m))

def type_name(pat):
    return "+".join(COMP_TYPE[s] for s in pat)

def rank_of(bits):
    rows = [[Fraction(roots[i][k]) for k in range(8)] for i in bits]
    r = 0
    for c in range(8):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r

# ---- fixed-block exhaustive enumeration ----
AD = [canon & d for d in D]; AE = [canon & e for e in E]
assert Counter(m.bit_count() for m in AD) == Counter({56: 9, 32: 126})
assert Counter(m.bit_count() for m in AE) == Counter({30: 84, 22: 756, 18: 280})
hist = Counter(); joint = Counter(); distinct = Counter()
examples = {}
for di, d in enumerate(D):
    ad = AD[di]
    for ei, e in enumerate(E):
        t = ad & e
        pat = pattern(t)
        hist[pat] += 1; distinct[t] += 1
        sig = (ad.bit_count(), AE[ei].bit_count(), (d & e).bit_count())
        joint[(sig, pat)] += 1
        examples.setdefault((sig, pat), (di, ei, t))
assert sum(hist.values()) == 151200
assert sum(hist.values()) * 960 == 145152000
distinct_by_pat = Counter()
for t in distinct: distinct_by_pat[pattern(t)] += 1
# every distinct set reflection-closed
for t in distinct:
    bits = [i for i in range(240) if (t >> i) & 1]
    for i in bits:
        for j in bits:
            assert (t >> idx[reflect(roots[i], roots[j])]) & 1
# representative geometry per type
reps = {}
for t in distinct:
    reps.setdefault(pattern(t), t)
rep_info = {}
for pat, t in reps.items():
    bits = [i for i in range(240) if (t >> i) & 1]
    comps = components(t)
    rep_info[pat] = {
        "roots": bits,
        "rank": rank_of(bits),
        "component_sizes": list(pat),
        "component_ranks": [rank_of(c) for c in comps],
        "dot_census": {str(k): v for k, v in sorted(
            Counter(dot(roots[i], roots[j]) for i in bits for j in bits).items())},
    }
    # component type check: size s in {2,6,12,20,30} with rank of A-type
    for c, s in zip(comps, pat):
        assert rank_of(c) == {"A1":1,"A2":2,"A3":3,"A4":4,"A5":5}[COMP_TYPE[s]]

# ---- global distinct sets: Weyl orbit of representative, coverage ----
tables = np.zeros((8, 30, 256, 4), dtype=np.uint64)
for pi, p in enumerate(perms):
    for pos in range(30):
        for v in range(256):
            chunks = [0, 0, 0, 0]
            for k in range(8):
                if (v >> k) & 1 and pos * 8 + k < 240:
                    b = p[pos * 8 + k]
                    chunks[b // 64] |= 1 << (b % 64)
            tables[pi, pos, v] = chunks
def orbit_size_and_coverage(rep, pat):
    block_distinct = {t for t in distinct if pattern(t) == pat}
    seen = {rep}; frontier = [rep]; covered = 0
    while frontier:
        covered += sum(1 for m in frontier if m in block_distinct)
        ba = np.zeros((len(frontier), 30), dtype=np.uint8)
        for i, m in enumerate(frontier):
            ba[i] = np.frombuffer(m.to_bytes(30, 'little'), dtype=np.uint8)
        cand = []
        for pi in range(8):
            contrib = tables[pi][np.arange(30)[None, :], ba]
            out = np.bitwise_or.reduce(contrib, axis=1)
            for row in out:
                mm = int.from_bytes(row.tobytes(), 'little')
                if mm not in seen:
                    seen.add(mm); cand.append(mm)
        frontier = cand
    return len(seen), covered

census = []
for pat in sorted(hist, key=lambda p: (-sum(p), p)):
    osize, covered = orbit_size_and_coverage(reps[pat], pat)
    assert covered == distinct_by_pat[pat], (pat, covered, distinct_by_pat[pat])
    glob = hist[pat] * 960
    assert glob % osize == 0
    census.append({
        "type": type_name(pat), "pattern": list(pat), "roots": sum(pat),
        "rank": rep_info[pat]["rank"],
        "per_block": hist[pat], "global": glob,
        "distinct_in_block": distinct_by_pat[pat],
        "global_distinct": osize, "triples_per_distinct": glob // osize,
        "representative": rep_info[pat],
    })
assert sum(c["global"] for c in census) == 145152000

# ---- pairwise determination ----
sig_to_types = {}
for (sig, pat), n in joint.items():
    sig_to_types.setdefault(sig, {})[type_name(pat)] = n * 960
ambiguous = {s: v for s, v in sig_to_types.items() if len(v) > 1}
counterexamples = []
for sig in sorted(ambiguous)[:3]:
    pats = [p for (s, p) in joint if s == sig]
    pair = []
    for pat in sorted(pats)[:2]:
        di, ei, t = examples[(sig, pat)]
        pair.append({"d8_index": di, "e6_index": ei, "type": type_name(pat),
                     "d8_roots": [i for i in range(240) if (D[di] >> i) & 1],
                     "e6_roots": [i for i in range(240) if (E[ei] >> i) & 1],
                     "triple_roots": [i for i in range(240) if (t >> i) & 1]})
    counterexamples.append({"signature_AD_AE_DE_sizes": list(sig), "examples": pair})

# ---- cycle incidence operators (exact int64) ----
def rel_matrix(fam1, fam2, size):
    M = np.zeros((len(fam1), len(fam2)), dtype=np.int64)
    for i, a in enumerate(fam1):
        for j, b in enumerate(fam2):
            if (a & b).bit_count() == size: M[i, j] = 1
    return M
B_AD = rel_matrix(A, D, 56); B_DE = rel_matrix(D, E, 40); B_EA = rel_matrix(E, A, 30)
assert set(B_AD.sum(1).tolist()) == {9} and set(B_AD.sum(0).tolist()) == {64}
assert set(B_DE.sum(1).tolist()) == {224} and set(B_DE.sum(0).tolist()) == {27}
assert set(B_EA.sum(1).tolist()) == {72} and set(B_EA.sum(0).tolist()) == {84}
CYCLES = {
    "A8": (B_AD @ B_DE @ B_EA, A, [72, 36, 24, 18],
           [[1,84,315,560],[1,24,15,-40],[1,-12,27,-16],[1,0,-9,8]],
           [1, 84, 175, 700]),
    "D8": (B_DE @ B_EA @ B_AD, D, [112, 56, 48],
           [[1,64,70],[1,4,-5],[1,-8,7]], [1, 84, 50]),
    "E6": (B_EA @ B_AD @ B_DE, E, [72, 40, 24, 20, 12],
           [[1,81,270,648,120],[1,33,30,-24,-40],[1,21,-30,-12,20],
            [1,-3,-6,12,-4],[1,-3,18,-24,8]], [1, 35, 84, 700, 300]),
}
cycle_info = {}
for name, (C, fam, sizes, P, mult) in CYCLES.items():
    coeff = {}
    for i, a in enumerate(fam):
        for j, b in enumerate(fam):
            s = (a & b).bit_count()
            assert s in sizes
            v = int(C[i, j])
            if s in coeff: assert coeff[s] == v, (name, s)
            else: coeff[s] = v
    coeffs = [coeff[s] for s in sizes]
    eig = [sum(c * p for c, p in zip(coeffs, row)) for row in P]
    rank = sum(m for m, ev in zip(mult, eig) if ev != 0)
    cycle_info[name] = {"relation_sizes": sizes, "coefficients": coeffs,
                        "eigenvalues": eig, "multiplicities": mult,
                        "rank": rank, "nullity": len(fam) - rank}

cert = {
    "theorem": "E8 triple-intersection census A8 x D8 x E6 (Mission 004, Crew 6069)",
    "family_sizes": {"A8": 960, "D8": 135, "E6": 1120},
    "total_triples": 145152000, "per_block_triples": 151200,
    "equivalence": "W(E8) transitive on A8, preserves D8/E6; global = 960 x fixed-A8 block",
    "census": census,
    "joint_signature_type_global": {
        ",".join(map(str, sig)): v for sig, v in sorted(sig_to_types.items())},
    "pairwise_determines_triple": False,
    "ambiguous_signatures": len(ambiguous),
    "total_signatures": len(sig_to_types),
    "counterexamples": counterexamples,
    "pairwise_operators_named_lemmas": {
        "A8_D8_rank": 85, "A8_E6_rank": 785, "D8_E6_rank": 85,
        "shared_eigenspace_dims": {"A8_D8": [1, 84], "A8_E6": [1, 84, 700],
                                   "D8_E6": [1, 84], "all_three": [1, 84]}},
    "cycle_operators": cycle_info,
    "canonical_a8_roots": [i for i in range(240) if (canon >> i) & 1],
}
out = json.dumps(cert, indent=1, sort_keys=True).encode()
(HERE / "certificate.json").write_bytes(out)
print("census types", len(census), "total", sum(c["global"] for c in census))
for c in census:
    print(c["type"], c["roots"], "rank", c["rank"], "global", c["global"],
          "distinct", c["global_distinct"], "mult", c["triples_per_distinct"])
print("signatures", len(sig_to_types), "ambiguous", len(ambiguous))
print("cycles", {k: (v["coefficients"], v["eigenvalues"], v["rank"])
                 for k, v in cycle_info.items()})
print("cert bytes", len(out), "sha256", hashlib.sha256(out).hexdigest())
