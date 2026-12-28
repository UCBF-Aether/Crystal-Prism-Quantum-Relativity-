#!/usr/bin/env python3
"""Mission 001 independent verifier. Shares no code with the generator:
roots from the E8 lattice definition by bounded enumeration, families
rebuilt as orbits under ALL 240 root reflections, components by set
BFS, ranks by Fraction elimination, pair orbits by BFS under all root
reflections. Exact arithmetic only; never reads the manifest.
Usage: verify_independent.py [certificate.json]"""
import json, sys, hashlib
from collections import Counter, deque
from fractions import Fraction
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert = json.loads((Path(sys.argv[1]) if len(sys.argv) > 1
                   else HERE / "certificate.json").read_text())
ncheck = 0
def check(name, ok):
    global ncheck; ncheck += 1
    print(("PASS " if ok else "FAIL ") + name, flush=True)
    if not ok:
        print(f"{ncheck - 1}/{ncheck} PASS before failure"); sys.exit(1)

lattice = set()
for v in product(range(-2, 3), repeat=8):
    if sum(x * x for x in v) == 8 and len({x % 2 for x in v}) == 1 \
            and sum(v) % 4 == 0:
        lattice.add(v)
roots = [tuple(r) for r in cert["roots"]]
check("roots are exactly the 240 lattice roots",
      len(lattice) == 240 and set(roots) == lattice and len(set(roots)) == 240)
pos = {r: i for i, r in enumerate(roots)}
inner = lambda a, b: sum(a[k] * b[k] for k in range(8))

def reflect(v, a):
    c = inner(v, a) // 4
    return tuple(v[k] - c * a[k] for k in range(8))

def closure(simples):
    seen = set(simples); stack = list(simples)
    while stack:
        v = stack.pop()
        for a in simples:
            w = reflect(v, a)
            if w not in seen:
                seen.add(w); stack.append(w)
    return seen

def gram_ok(simples, edges):
    if len(simples) != 8 or len(set(simples)) != 8: return False
    return all(inner(simples[i], simples[j]) ==
               (8 if i == j else -4 if (min(i, j), max(i, j)) in edges else 0)
               for i in range(8) for j in range(8))

# all root-reflection permutations (byte-table mask transforms)
perms = [tuple(pos[reflect(r, a)] for r in roots) for a in roots]
tables = []
for p in perms:
    tab = []
    for byte_i in range(30):
        row = []
        for byte in range(256):
            m = 0
            for bit in range(8):
                if byte >> bit & 1:
                    src = byte_i * 8 + bit
                    if src < 240: m |= 1 << p[src]
            row.append(m)
        tab.append(row)
    tables.append(tab)
def xform(mask, tab):
    out = 0; b = mask.to_bytes(30, "little")
    for i in range(30): out |= tab[i][b[i]]
    return out

def family(canon_simples, edges, size, count):
    simples = [tuple(s) for s in canon_simples]
    assert gram_ok(simples, edges)
    canon = closure(simples); assert len(canon) == size
    start = 0
    for r in canon: start |= 1 << pos[r]
    seen = {start}; q = deque([start])
    while q:
        cur = q.popleft()
        for tab in tables:
            nxt = xform(cur, tab)
            if nxt not in seen:
                seen.add(nxt); q.append(nxt)
    assert len(seen) == count, len(seen)
    return seen

a8_orbit = family(cert["canonical_a8_simples"],
                  {(i, i + 1) for i in range(7)}, 72, 960)
check("canonical A8 simples Gram/closure; all-reflection orbit = 960", True)
d8_orbit = family(cert["canonical_d8_simples"],
                  {(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(5,7)}, 112, 135)
check("canonical D8 simples Gram/closure; all-reflection orbit = 135", True)

def cert_masks(fam):
    return [sum(1 << i for i in s) for s in fam["subsystems"]]
a8_masks = cert_masks(cert["a8"]); d8_masks = cert_masks(cert["d8"])
check("certificate A8 list = rebuilt orbit, sizes 72, simples close correctly",
      set(a8_masks) == a8_orbit and len(a8_masks) == 960
      and all(m.bit_count() == 72 for m in a8_masks)
      and all(gram_ok([roots[i] for i in s], {(i, i + 1) for i in range(7)})
              and {pos[r] for r in closure([roots[i] for i in s])}
                  == set(cert["a8"]["subsystems"][t])
              for t, s in enumerate(cert["a8"]["subsystem_simples"])))
check("certificate D8 list = rebuilt orbit, sizes 112, simples close correctly",
      set(d8_masks) == d8_orbit and len(d8_masks) == 135
      and all(m.bit_count() == 112 for m in d8_masks)
      and all(gram_ok([roots[i] for i in s],
                      {(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(5,7)})
              and {pos[r] for r in closure([roots[i] for i in s])}
                  == set(cert["d8"]["subsystems"][t])
              for t, s in enumerate(cert["d8"]["subsystem_simples"])))
check("family counts/sizes/incidences in certificate",
      cert["a8"]["count"] == 960 and cert["a8"]["size"] == 72
      and cert["d8"]["count"] == 135 and cert["d8"]["size"] == 112
      and cert["a8"]["root_incidence"] == 288
      and cert["d8"]["root_incidence"] == 63
      and {sum(1 for m in a8_masks if m >> i & 1) for i in range(240)} == {288}
      and {sum(1 for m in d8_masks if m >> i & 1) for i in range(240)} == {63})
check("chain identities (named Crew 6065/6064 completeness lemmas)",
      cert["a8"]["chain_identity"] == [696729600, 960, 725760]
      and 960 * 725760 == 696729600
      and cert["d8"]["chain_identity"] == [1393459200, 135, 10321920]
      and 135 * 10321920 == 1393459200)
check("orbit hashes match subsystem lists",
      cert["a8"]["orbit_sha256"] == hashlib.sha256(
          json.dumps(cert["a8"]["subsystems"]).encode()).hexdigest()
      and cert["d8"]["orbit_sha256"] == hashlib.sha256(
          json.dumps(cert["d8"]["subsystems"]).encode()).hexdigest())

# components by set BFS on root indices
nonorth_sets = [{j for j in range(240) if inner(roots[i], roots[j]) != 0}
                for i in range(240)]
def comp_sizes(idxs):
    rest = set(idxs); sizes = []
    while rest:
        seed = rest.pop(); comp = {seed}; stack = [seed]
        while stack:
            x = stack.pop()
            for y in nonorth_sets[x] & rest:
                rest.discard(y); comp.add(y); stack.append(y)
        sizes.append(len(comp))
    return tuple(sorted(sizes, reverse=True))

def rank_of(idxs):
    rows = [[Fraction(roots[i][k]) for k in range(8)] for i in idxs]; r = 0
    for c in range(8):
        piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]; rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r

dist = Counter(); rows = Counter(); cols = [Counter() for _ in range(135)]
distinct = {56: set(), 32: set()}
adj_a8 = [0] * 960; adj_d8 = [0] * 135
a8_sets = [set(s) for s in cert["a8"]["subsystems"]]
d8_sets = [set(s) for s in cert["d8"]["subsystems"]]
for i, A in enumerate(a8_sets):
    row = Counter()
    for j, D in enumerate(d8_sets):
        inter = A & D; key = (len(inter), comp_sizes(inter))
        dist[key] += 1; row[len(inter)] += 1; cols[j][len(inter)] += 1
        distinct[len(inter)].add(frozenset(inter))
        if len(inter) == 56:
            adj_a8[i] |= 1 << j; adj_d8[j] |= 1 << i
    rows[tuple(sorted(row.items()))] += 1
check("all 129,600 cross pairs: only (56,(56,)) and (32,(20,12))",
      dist == Counter({(56, (56,)): 8640, (32, (20, 12)): 120960})
      and cert["cross"]["pairs"] == 129600)
check("row distribution: every A8 has 9 A7 + 126 A4+A3 partners",
      rows == Counter({((32, 126), (56, 9)): 960}))
check("column distribution: every D8 has 64 A7 + 896 A4+A3 partners",
      Counter(tuple(sorted(c.items())) for c in cols)
      == Counter({((32, 896), (56, 64)): 135}))
check("distinct intersection sets: 8,640 and 120,960 (pair determined)",
      {k: len(v) for k, v in distinct.items()} == {56: 8640, 32: 120960})
cd = cert["cross"]["distribution"]
check("certificate distribution fields",
      cd["56"] == {"type": "A7", "components": [56], "rank": 7,
                   "count": 8640, "per_a8": 9, "per_d8": 64,
                   "distinct_sets": 8640}
      and cd["32"] == {"type": "A4+A3", "components": [20, 12], "rank": 7,
                       "count": 120960, "per_a8": 126, "per_d8": 896,
                       "distinct_sets": 120960})
for size, typ in ((56, (56,)), (32, (20, 12))):
    ex = cert["cross"]["examples"][str(size)]
    inter = a8_sets[ex["a8_index"]] & d8_sets[ex["d8_index"]]
    check(f"example {size}: roots/components/rank exact",
          sorted(inter) == ex["intersection_roots"]
          and comp_sizes(inter) == typ
          and ex["components"] == list(typ)
          and rank_of(sorted(inter)) == 7 and ex["rank"] == 7)

# pair orbits under all 240 root reflections (BFS from one pair per type)
a8_index = {m: i for i, m in enumerate(a8_masks)}
d8_index = {m: j for j, m in enumerate(d8_masks)}
refl_a8 = [[a8_index[xform(m, tab)] for m in a8_masks] for tab in tables]
refl_d8 = [[d8_index[xform(m, tab)] for m in d8_masks] for tab in tables]
def pair_orbit(i0, j0):
    seen = {(i0, j0)}; q = deque([(i0, j0)])
    while q:
        i, j = q.popleft()
        for t in range(240):
            p = (refl_a8[t][i], refl_d8[t][j])
            if p not in seen:
                seen.add(p); q.append(p)
    return seen
ex56 = cert["cross"]["examples"]["56"]; ex32 = cert["cross"]["examples"]["32"]
orb56 = pair_orbit(ex56["a8_index"], ex56["d8_index"])
check("A7 pairs form one W(E8) orbit of 8,640, exactly the A7 pairs",
      len(orb56) == 8640 and all(
          (a8_masks[i] & d8_masks[j]).bit_count() == 56 for i, j in orb56))
orb32 = pair_orbit(ex32["a8_index"], ex32["d8_index"])
check("A4+A3 pairs form one W(E8) orbit of 120,960, exactly those pairs",
      len(orb32) == 120960 and all(
          (a8_masks[i] & d8_masks[j]).bit_count() == 32 for i, j in orb32)
      and not (orb56 & orb32))
check("certificate pair orbit sizes",
      cert["cross"]["pair_orbit_sizes"] == [8640, 120960])

common_a8 = Counter(); common_d8 = Counter()
for i in range(960):
    for k in range(i + 1, 960):
        common_a8[((a8_masks[i] & a8_masks[k]).bit_count(),
                   (adj_a8[i] & adj_a8[k]).bit_count())] += 1
for i in range(135):
    for k in range(i + 1, 135):
        common_d8[((d8_masks[i] & d8_masks[k]).bit_count(),
                   (adj_d8[i] & adj_d8[k]).bit_count())] += 1
check("common A7-neighbours of A8 pairs: 3/1/0 by type 36/24/18",
      common_a8 == Counter({(36, 3): 40320, (24, 1): 151200, (18, 0): 268800}))
check("common A7-neighbours of D8 pairs: 8/0 by type 56/48",
      common_d8 == Counter({(56, 8): 4320, (48, 0): 4725}))
cn = cert["cross"]["common_a7_neighbours"]
check("certificate common-neighbour fields",
      cn == {"a8_pairs_by_intersection_size": {"36": 3, "24": 1, "18": 0},
             "a8_pair_counts": {"36": 40320, "24": 151200, "18": 268800},
             "d8_pairs_by_intersection_size": {"56": 8, "48": 0},
             "d8_pair_counts": {"56": 4320, "48": 4725}})

# incidence operator: BBt / BtB entry formulas + imported scheme spectra
# (Crew 6064: D8 A7-pair relation eigenvalues 64/4/-8 mult 1/84/50;
#  Crew 6065: A8 relation eigenvalues per eigenspace, mult 1/84/175/700)
io = cert["cross"]["incidence_operator"]
check("incidence degrees and Gram formulas",
      io["degrees"] == {"a8": 9, "d8": 64}
      and io["BBt"] == "64I + 8*A_D8_A7pair"
      and io["BtB"] == "9I + 3*A_A8_36 + 1*A_A8_24 + 0*A_A8_18"
      and {a.bit_count() for a in adj_a8} == {9}
      and {a.bit_count() for a in adj_d8} == {64})
check("BBt eigenvalues from D8 spectrum: 576^1, 96^84, 0^50",
      [64 + 8 * e for e in (64, 4, -8)] == [576, 96, 0])
check("BtB eigenvalues from A8 spectrum: 576^1, 96^84, 0^(175+700)",
      [9 + 3 * x + y for x, y in
       ((84, 315), (24, 15), (-12, 27), (0, -9))] == [576, 96, 0, 0])
check("certificate operator spectrum/rank/nullities",
      io["nonzero_eigenvalues_BBt_BtB"] == {"576": 1, "96": 84}
      and io["rank"] == 85 and io["nullity_d8_side"] == 50
      and io["nullity_a8_side"] == 875)

def partner_census(adj_bits, masks, n):
    idxs = [j for j in range(n) if adj_bits >> j & 1]
    non = [j for j in range(n) if not adj_bits >> j & 1]
    def pairs(g):
        return {str(k): v for k, v in sorted(Counter(
            (masks[x] & masks[y]).bit_count()
            for ii, x in enumerate(g) for y in g[ii + 1:]).items())}
    return {"adjacent": pairs(idxs), "nonadjacent": pairs(non),
            "cross": {str(k): v for k, v in sorted(Counter(
                (masks[x] & masks[y]).bit_count()
                for x in idxs for y in non).items())}}
check("fixed-A8 partner pair census (9 A7 partners pairwise A7)",
      partner_census(adj_a8[0], d8_masks, 135)
      == cert["cross"]["fixed_a8_partner_pairs"]
      == {"adjacent": {"56": 36}, "nonadjacent": {"48": 4095, "56": 3780},
          "cross": {"48": 630, "56": 504}})
check("fixed-D8 partner pair census",
      partner_census(adj_d8[0], a8_masks, 960)
      == cert["cross"]["fixed_d8_partner_pairs"]
      == {"adjacent": {"24": 1120, "36": 896},
          "nonadjacent": {"18": 232960, "24": 132160, "36": 35840},
          "cross": {"18": 35840, "24": 17920, "36": 3584}})
print(f"ALL CHECKS PASS ({ncheck}/{ncheck})")
