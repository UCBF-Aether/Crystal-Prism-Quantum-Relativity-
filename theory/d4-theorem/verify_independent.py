#!/usr/bin/env python3
"""Crew 6048 independent verifier. No shared code with generator:
E8 roots re-derived by bounded enumeration from the lattice
definition (x2 coords: all even or all odd, sum divisible by 4,
norm^2=8); witnesses taken from certificate; every census field
recomputed; D4 chain count by adjacency-bitmask triangles."""
import json, hashlib, sys
from itertools import combinations, product
from collections import Counter
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert_path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "certificate.json"
cert = json.loads(cert_path.read_text())
results = []
def check(name, fn):
    try:
        ok = bool(fn())
    except Exception as e:
        ok = False
        print("FAIL", name, "exception", type(e).__name__, e)
        results.append(False); return
    print(("PASS" if ok else "FAIL"), name)
    results.append(ok)

dot = lambda a, b: sum(x*y for x, y in zip(a, b))
# lattice-definition roots
roots = []
for v in product(range(-2, 3), repeat=8):
    if sum(t*t for t in v) != 8: continue
    if len({t % 2 for t in v}) != 1: continue
    if sum(v) % 4 != 0: continue
    roots.append(v)
rootset = set(roots)
L = [tuple(r) for r in cert["left_roots"]]
R = [tuple(r) for r in cert["right_roots"]]
W = {t: [tuple(w) for w in cert["weights"][t]] for t in "vsc"}
d4 = sorted(r[:4] for r in L)
secs = {"L": L, "R": R}
for sec in ("vv", "ss", "cc"):
    secs[sec] = [tuple(e["root"]) for e in cert["sector_entries"][sec]]
sec_of = {}
for s, rs in secs.items():
    for r in rs: sec_of[r] = s

def manifest_ok():
    if cert_path.name != "certificate.json":
        return True  # adversarial copies: mathematical checks only
    want = (HERE / "manifest.sha256").read_text().split()[0]
    got = hashlib.sha256(cert_path.read_bytes()).hexdigest()
    return want == got
check("manifest sha256", manifest_ok)
check("lattice roots = 240", lambda: len(roots) == 240)
check("left/right witnesses are 24+24 disjoint roots",
      lambda: len(L) == len(R) == 24 and len(set(L)) == 24
      and len(set(R)) == 24 and not set(L) & set(R)
      and set(L) | set(R) <= rootset)
def closure(simples):
    gen = set(simples); front = list(gen)
    while front:
        x = front.pop()
        for r in simples:
            c = dot(x, r) // 4
            y = tuple(x[t] - c*r[t] for t in range(8))
            if y not in gen:
                if y not in rootset or len(gen) >= 240:
                    return gen | {y}  # bounded: cannot equal witness
                gen.add(y); front.append(y)
    return gen
def simples_ok():
    for key, target in (("left_simples", L), ("right_simples", R)):
        sim = [tuple(s) for s in cert[key]]
        if len(sim) != 4: return False
        for i, j in combinations(range(4), 2):
            want = -4 if 1 in (i, j) else 0
            if dot(sim[i], sim[j]) != want: return False
        if closure(sim) != set(target): return False
    return True
check("simples D4 diagram + reflection closure = witnesses", simples_ok)
check("right = orthogonal complement of left",
      lambda: {r for r in roots if all(dot(r, x) == 0 for x in L)}
      == set(R))
def weights_ok():
    if any(len(W[t]) != 8 or len(set(W[t])) != 8 for t in "vsc"):
        return False
    if len(set(W["v"]) | set(W["s"]) | set(W["c"])) != 24:
        return False
    for w in W["v"]:
        if sorted(abs(t) for t in w) != [0, 0, 0, 2]: return False
    for w in W["s"]:
        if not all(abs(t) == 1 for t in w) or list(w).count(-1) % 2:
            return False
    for w in W["c"]:
        if not all(abs(t) == 1 for t in w) or not list(w).count(-1) % 2:
            return False
    return all(dot(w, w) == 4 for t in "vsc" for w in W[t])
check("weight sets 8v/8s/8c definitions", weights_ok)
def sectors_ok():
    seen = []
    for sec, typ in (("vv", "v"), ("ss", "s"), ("cc", "c")):
        entries = cert["sector_entries"][sec]
        if len(entries) != 64: return False
        pairs = set()
        for e in entries:
            r = tuple(e["root"]); seen.append(r)
            if r not in rootset: return False
            if W[typ][e["left"]] != r[:4]: return False
            if W[typ][e["right"]] != r[4:]: return False
            pairs.add((e["left"], e["right"]))
        if len(pairs) != 64: return False
    return len(seen) == 192 and len(set(seen)) == 192 \
        and not set(seen) & (set(L) | set(R)) \
        and set(seen) | set(L) | set(R) == rootset
check("sectors partition mixed roots, 8x8 bijection", sectors_ok)
check("decomposition field",
      lambda: cert["decomposition"] == {"L": 24, "R": 24, "vv": 64,
              "ss": 64, "cc": 64, "total": 240,
              "branching_248": "28+28+64+64+64"}
      and 28+28+64+64+64 == 248 and 24+24+64+64+64 == 240)
def census_str(c):
    return {str(k): v for k, v in sorted(c.items())}
for typ in "vsc":
    def wc(typ=typ):
        wts = W[typ]
        pair = Counter(dot(a, b) for a, b in combinations(wts, 2))
        diffs = Counter(tuple(a[t]-b[t] for t in range(4))
                        for a in wts for b in wts)
        sums = Counter(tuple(a[t]+b[t] for t in range(4))
                       for a, b in combinations(wts, 2))
        f = cert["weight_census"][typ]
        return (f["norm2_scaled"] == 4
                and f["pair_dots"] == census_str(pair)
                and pair == Counter({-4: 4, 0: 24})
                and f["diff_distinct"] == len(diffs) == 33
                and f["diff_multiplicities"]
                    == census_str(Counter(diffs.values()))
                and {d for d, m in diffs.items() if m == 2} == set(d4)
                and f["sum_distinct"] == len(sums) == 25
                and f["sum_multiplicities"]
                    == census_str(Counter(sums.values()))
                and {d for d, m in sums.items() if m == 1} == set(d4))
    check(f"weight census {typ} (pairs/diffs/sums recover D4)", wc)
    def srg(typ=typ):
        wts = W[typ]
        adj = [{j for j in range(8) if j != i and dot(wts[i], wts[j]) == 0}
               for i in range(8)]
        return (cert["weight_census"][typ]["srg_dot0"] == [8, 6, 4, 6]
                and {len(a) for a in adj} == {6}
                and {len(adj[i] & adj[j])
                     for i, j in combinations(range(8), 2)
                     if dot(wts[i], wts[j]) == 0} == {4}
                and {len(adj[i] & adj[j])
                     for i, j in combinations(range(8), 2)
                     if dot(wts[i], wts[j]) == -4} == {6})
    check(f"srg(8,6,4,6) {typ}", srg)
    def inc(typ=typ):
        f = cert["incidence"][typ]
        return (all(Counter(dot(w, r) for r in d4)
                    == Counter({-4: 6, 0: 12, 4: 6}) for w in W[typ])
                and all(Counter(dot(w, r) for w in W[typ])
                        == Counter({-4: 2, 0: 4, 4: 2}) for r in d4)
                and f == {"per_weight_root_dots":
                          {"-4": 6, "0": 12, "4": 6},
                          "per_root_weight_dots":
                          {"-4": 2, "0": 4, "4": 2},
                          "orth_roots_per_weight": 12,
                          "distinct_orth_sets": 4})
    check(f"incidence {typ}", inc)
def orth_ok():
    allsets = set()
    for typ in "vsc":
        osets = {frozenset(r for r in d4 if dot(w, r) == 0)
                 for w in W[typ]}
        if len(osets) != 4: return False
        for o in osets:
            if len(o) != 12: return False
            pc = Counter(dot(a, b) for a, b in combinations(sorted(o), 2))
            if pc != Counter({-8: 6, -4: 24, 0: 12, 4: 24}):
                return False
            # rank 3: some 3 roots linearly independent (Gram det != 0)
            indep = False
            for tri in combinations(sorted(o), 3):
                g = [[dot(tri[i], tri[j]) for j in range(3)]
                     for i in range(3)]
                det = (g[0][0]*(g[1][1]*g[2][2]-g[1][2]*g[2][1])
                       - g[0][1]*(g[1][0]*g[2][2]-g[1][2]*g[2][0])
                       + g[0][2]*(g[1][0]*g[2][1]-g[1][1]*g[2][0]))
                if det != 0: indep = True; break
            if not indep: return False
            seen = {next(iter(o))}; front = list(seen)
            while front:
                x = front.pop()
                for y in o:
                    if y not in seen and dot(x, y) == -4:
                        seen.add(y); front.append(y)
            if seen != set(o): return False
        allsets |= osets
    return len(allsets) == 12 \
        and cert["distinct_orth_sets_total"] == 12
check("orthogonal 12-sets are A3, 4/sector, 12 total", orth_ok)
def sector_pair_ok():
    f = cert["sector_pair_census"]
    for sec in ("vv", "ss", "cc"):
        pc = Counter(dot(a, b) for a, b in combinations(secs[sec], 2))
        if f[sec + "_internal"] != census_str(pc): return False
        if pc != Counter({-8: 32, -4: 384, 0: 1216, 4: 384}):
            return False
    for s1, s2 in combinations(("vv", "ss", "cc"), 2):
        pc = Counter(dot(a, b) for a in secs[s1] for b in secs[s2])
        if f[s1 + "_x_" + s2] != census_str(pc): return False
        if pc != Counter({-4: 1024, 0: 2048, 4: 1024}): return False
    for sec in ("vv", "ss", "cc"):
        pc = Counter(dot(a, b) for a in L for b in secs[sec])
        if f["L_x_" + sec] != census_str(pc): return False
        if pc != Counter({-4: 384, 0: 768, 4: 384}): return False
    return True
check("sector pair censuses", sector_pair_ok)

F = Fraction
T = [[F(x) for x in row] for row in cert["triality_matrix"]]
S = [[F(x) for x in row] for row in cert["swap_matrix"]]
def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)]
            for i in range(4)]
def ap(M, x):
    return tuple(sum(M[i][j]*x[j] for j in range(4)) for i in range(4))
I4 = [[F(int(i == j)) for j in range(4)] for i in range(4)]
check("T orthogonal order 3 trace 1",
      lambda: mm(T, [[T[j][i] for j in range(4)] for i in range(4)]) == I4
      and mm(T, mm(T, T)) == I4 and mm(T, T) != I4
      and sum(T[i][i] for i in range(4)) == 1
      and cert["triality"]["order"] == 3
      and cert["triality"]["trace"] == 1)
def simple_perm_ok():
    sim = [tuple(F(t) for t in s[:4])
           for s in cert["left_simples"]]
    perm = cert["triality"]["simple_permutation"]
    return perm == [2, 1, 3, 0] and \
        [ap(T, s) for s in sim] == [sim[k] for k in perm]
check("T permutes simples (leaf 3-cycle, central fixed)",
      simple_perm_ok)
def wset(t):
    return {tuple(F(x) for x in w) for w in W[t]}
check("T cycles weights v->c->s->v, no fixed weights",
      lambda: {ap(T, w) for w in wset("v")} == wset("c")
      and {ap(T, w) for w in wset("c")} == wset("s")
      and {ap(T, w) for w in wset("s")} == wset("v")
      and cert["triality"]["weight_cycle"] == "v->c->s->v"
      and not any(ap(T, w) == w for t in "vsc" for w in wset(t)))
check("S swaps s<->c, fixes v, order 2",
      lambda: mm(S, S) == I4
      and {ap(S, w) for w in wset("v")} == wset("v")
      and {ap(S, w) for w in wset("s")} == wset("c")
      and {ap(S, w) for w in wset("c")} == wset("s"))
d4F = {tuple(F(t) for t in r) for r in d4}
check("T,S preserve D4 roots",
      lambda: {ap(T, r) for r in d4F} == d4F
      and {ap(S, r) for r in d4F} == d4F)
def fixed_d4_ok():
    fixed = sorted(r for r in d4
                   if ap(T, tuple(F(t) for t in r))
                   == tuple(F(t) for t in r))
    pc = Counter(dot(a, b) for a, b in combinations(fixed, 2))
    return fixed == [tuple(r) for r in
                     cert["triality"]["fixed_d4_roots"]] \
        and len(fixed) == 6 \
        and pc == Counter({-8: 3, -4: 6, 4: 6})
check("fixed D4 roots = 6 forming A2", fixed_d4_ok)
def ap8(M, r):
    return ap(M, tuple(F(t) for t in r[:4])) + \
           ap(M, tuple(F(t) for t in r[4:]))
rootF = {tuple(F(t) for t in r) for r in roots}
def transitions(M):
    c = Counter()
    for r in roots:
        im = tuple(int(t) for t in ap8(M, r))
        c[(sec_of[r], sec_of[im])] += 1
    return c
check("TxT preserves E8, cycles sectors vv->cc->ss->vv",
      lambda: {ap8(T, r) for r in roots} == rootF
      and transitions(T) == Counter({("L","L"):24, ("R","R"):24,
          ("vv","cc"):64, ("cc","ss"):64, ("ss","vv"):64})
      and cert["triality"]["sector_cycle"] == "vv->cc->ss->vv")
check("SxS preserves E8, fixes vv, swaps ss<->cc",
      lambda: {ap8(S, r) for r in roots} == rootF
      and transitions(S) == Counter({("L","L"):24, ("R","R"):24,
          ("vv","vv"):64, ("ss","cc"):64, ("cc","ss"):64}))
check("TxI does not preserve E8",
      lambda: {ap(T, tuple(F(t) for t in r[:4])) +
               tuple(F(t) for t in r[4:]) for r in roots} != rootF
      and cert["triality"]["txi_preserves_e8"] is False)
def orbits_ok():
    fixed = [r for r in roots if ap8(T, r) == tuple(F(t) for t in r)]
    seen = set(); sizes = Counter()
    for r in roots:
        if r in seen: continue
        orb = {r}; cur = r
        for _ in range(2):
            cur = tuple(int(t) for t in ap8(T, cur)); orb.add(cur)
        seen |= orb; sizes[len(orb)] += 1
    return len(fixed) == 12 \
        and cert["triality"]["fixed_e8_roots"] == 12 \
        and sizes == Counter({1: 12, 3: 76}) \
        and cert["triality"]["e8_orbits"] == {"1": 12, "3": 76,
                                              "total": 88}
check("TxT fixed roots 12, orbits 12+76=88", orbits_ok)
def group_ok():
    group = {tuple(tuple(row) for row in I4)}; front = [I4]
    while front:
        g = front.pop()
        for M in (T, S):
            h = mm(M, g); key = tuple(tuple(row) for row in h)
            if key not in group:
                if len(group) >= 12:
                    return False  # bounded: group too large / infinite
                group.add(key); front.append(h)
    perms = set()
    for g in group:
        gm = [list(row) for row in g]; perm = []
        for t in "vsc":
            img = {ap(gm, w) for w in wset(t)}
            perm.append(next(u for u in "vsc" if wset(u) == img))
        perms.add(tuple(perm))
    return len(group) == 6 and len(perms) == 6 \
        and cert["s3"]["group_order"] == 6 \
        and cert["s3"]["weight_permutations"] == 6
check("<T,S> order 6 = full S3 on weight types", group_ok)
def chain_count(universe):
    total = 0
    for c in universe:
        leaves = [r for r in universe if dot(r, c) == -4]
        n = len(leaves)
        nbr = [0]*n
        for i in range(n):
            mask = 0
            for j in range(n):
                if i != j and dot(leaves[i], leaves[j]) == 0:
                    mask |= 1 << j
            nbr[i] = mask
        triangles = 0
        for i in range(n):
            for j in range(i+1, n):
                if (nbr[i] >> j) & 1:
                    common = nbr[i] & nbr[j] & (~((1 << (j+1)) - 1))
                    triangles += bin(common).count("1")
        total += 6 * triangles
    return total
check("global ordered D4 chains = 3,628,800",
      lambda: chain_count(roots) == 3628800
      and cert["global"]["ordered_chains"] == 3628800)
check("canonical ordered bases = 1,152",
      lambda: chain_count(L) == 1152
      and cert["global"]["canonical_ordered_bases"] == 1152)
check("3,150 D4 subsystems, 315 per root",
      lambda: 3628800 // 1152 == 3150
      and cert["global"]["d4_subsystems"] == 3150
      and cert["global"]["subsystems_per_root"] == 315
      and 3150 * 24 == 315 * 240)
print(f"{sum(results)}/{len(results)} PASS")
sys.exit(0 if all(results) else 1)
