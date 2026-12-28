#!/usr/bin/env python3
"""Crew 6051 independent verifier. No shared code with generator:
E8 roots re-derived by bounded enumeration from the lattice
definition (x2 coords: all even or all odd, sum divisible by 4,
norm^2=8); witnesses taken from certificate; projections by generic
Gaussian elimination; A2 subsystems by bounded reflection closure;
quadruples counted through unique pair completion."""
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
roots = []
for v in product(range(-2, 3), repeat=8):
    if sum(t*t for t in v) != 8: continue
    if len({t % 2 for t in v}) != 1: continue
    if sum(v) % 4 != 0: continue
    roots.append(v)
rootset = set(roots)
simples = [(tuple(a), tuple(b)) for a, b in cert["simples"]]
factors = [[tuple(r) for r in f] for f in cert["factor_roots"]]
weights = [{t: [tuple(Fraction(x) for x in w) for w in cert["weights"][k][t]]
            for t in "+-"} for k in range(4)]
PATTERNS = cert["patterns"]

def manifest_ok():
    if cert_path.name != "certificate.json":
        return True
    want = (HERE / "manifest.sha256").read_text().split()[0]
    return want == hashlib.sha256(cert_path.read_bytes()).hexdigest()
check("manifest sha256", manifest_ok)
check("lattice roots = 240", lambda: len(roots) == 240)

def closure(sim):
    gen = set(sim); front = list(gen)
    while front:
        x = front.pop()
        for r in sim:
            c = dot(x, r) // 4
            y = tuple(x[t] - c*r[t] for t in range(8))
            if y not in gen:
                if y not in rootset or len(gen) >= 240:
                    return gen | {y}
                gen.add(y); front.append(y)
    return gen
def factors_ok():
    if len(simples) != 4 or len(factors) != 4: return False
    seen = set()
    for k in range(4):
        a, b = simples[k]
        if dot(a, b) != -4: return False
        if closure([a, b]) != set(factors[k]): return False
        if len(factors[k]) != 6 or len(set(factors[k])) != 6: return False
        if seen & set(factors[k]): return False
        seen |= set(factors[k])
    for i, j in combinations(range(4), 2):
        if any(dot(x, y) != 0 for x in factors[i] for y in factors[j]):
            return False
    return len(seen) == 24 and seen <= rootset
check("simples A2 diagram + closure = factors, pairwise orthogonal",
      factors_ok)
left = set(factors[0]) | set(factors[1])
right = set(factors[2]) | set(factors[3])
check("left A2xA2 and right A2xA2 exact orthogonal complements",
      lambda: {r for r in roots if all(dot(r, x) == 0 for x in left)} == right
      and {r for r in roots if all(dot(r, x) == 0 for x in right)} == left)
check("decomposition field",
      lambda: cert["decomposition"] == {
          "factors": [6, 6, 6, 6], "mixed": 216, "total": 240,
          "branching_248": "4x8+8x27",
          "left_right_split": {"16/3,8/3": 108, "8/3,16/3": 108}}
      and 4*8 + 8*27 == 248 and 24 + 216 == 240)

def proj(r, pair):
    # generic Gaussian elimination on the 2x2 Gram system
    a, b = pair
    M = [[Fraction(dot(a, a)), Fraction(dot(a, b)), Fraction(dot(r, a))],
         [Fraction(dot(b, a)), Fraction(dot(b, b)), Fraction(dot(r, b))]]
    for col in range(2):
        piv = next(i for i in range(col, 2) if M[i][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        d = M[col][col]
        M[col] = [x / d for x in M[col]]
        for i in range(2):
            if i != col and M[i][col] != 0:
                f = M[i][col]
                M[i] = [M[i][j] - f*M[col][j] for j in range(3)]
    ca, cb = M[0][2], M[1][2]
    return tuple(ca*a[i] + cb*b[i] for i in range(8))
PLUS = {(1, 0), (-1, 1), (0, -1)}
def typ(r, k):
    p = proj(r, simples[k])
    if not any(p): return "0", p
    lab = (dot(p, simples[k][0]) / 4, dot(p, simples[k][1]) / 4)
    if lab in PLUS: return "+", p
    if tuple(-x for x in lab) in PLUS: return "-", p
    return "?", p

mixed = [r for r in roots if r not in left | right]
def split_ok():
    c = Counter()
    for r in mixed:
        nl = sum(sum(x*x for x in proj(r, simples[k])) for k in (0, 1))
        nr = sum(sum(x*x for x in proj(r, simples[k])) for k in (2, 3))
        c[(str(nl), str(nr))] += 1
    return len(mixed) == 216 and \
        c == Counter({("16/3", "8/3"): 108, ("8/3", "16/3"): 108})
check("mixed 216, left/right projection norm split 108+108", split_ok)

def weights_ok():
    for k in range(4):
        found = {"+": set(), "-": set()}
        for r in mixed:
            t, p = typ(r, k)
            if t == "?": return False
            if t != "0":
                if sum(x*x for x in p) != Fraction(8, 3): return False
                found[t].add(p)
        if found["+"] != set(weights[k]["+"]): return False
        if found["-"] != set(weights[k]["-"]): return False
        if len(weights[k]["+"]) != 3 or len(weights[k]["-"]) != 3:
            return False
    return True
check("weight sets = mixed projections, norm^2 8/3", weights_ok)

for k in range(4):
    for t in "+-":
        def wc(k=k, t=t):
            W = weights[k][t]
            pair = Counter(dot(a, b) for a, b in combinations(W, 2))
            diffs = Counter(tuple(a[i]-b[i] for i in range(8))
                            for a in W for b in W)
            sums = {tuple(a[i]+b[i] for i in range(8))
                    for a, b in combinations(W, 2)}
            f = cert["weight_census"][k][t]
            return (pair == Counter({Fraction(-4, 3): 3})
                    and len(diffs) == 7
                    and Counter(diffs.values()) == Counter({3: 1, 1: 6})
                    and {d for d, m in diffs.items() if m == 1}
                        == {tuple(Fraction(x) for x in r)
                            for r in factors[k]}
                    and sums == {tuple(-x for x in v) for v in W}
                    and f == {"norm2_scaled": "8/3",
                              "pair_dots": {"-4/3": 3},
                              "diff_distinct": 7,
                              "diff_multiplicities": {"1": 6, "3": 1},
                              "sums_are_negatives": True})
        check(f"weight triangle factor {k} type {t}", wc)

EXPECTED = ["+++0", "---0", "+0--", "-0++", "+-0+", "-+0-", "0+-+", "0-+-"]
check("pattern list", lambda: PATTERNS == EXPECTED)
sectors = {}
def sectors_ok():
    seen = []
    for pat in EXPECTED:
        entries = cert["sector_entries"][pat]
        if len(entries) != 27: return False
        triples = set(); rs = []
        for e in entries:
            r = tuple(e["root"]); seen.append(r); rs.append(r)
            if r not in rootset or r in left | right: return False
            projs = []
            for k in range(4):
                t, p = typ(r, k); projs.append(p)
                if t != pat[k]: return False
                if t == "0":
                    if e["weight_index"][k] != -1: return False
                elif weights[k][t][e["weight_index"][k]] != p:
                    return False
            if tuple(sum(projs[k][i] for k in range(4))
                     for i in range(8)) != tuple(Fraction(x) for x in r):
                return False
            triples.add(tuple(e["weight_index"][k] for k in range(4)
                              if pat[k] != "0"))
        if len(triples) != 27: return False
        sectors[pat] = rs
    return len(seen) == 216 and len(set(seen)) == 216 \
        and set(seen) == set(mixed)
check("8 sectors x27, patterns, 3x3x3 bijection, projections sum to root",
      sectors_ok)

def census_str(c):
    return {str(k): v for k, v in sorted(c.items(), key=lambda kv: str(kv[0]))}
conj = lambda p: "".join({"+" : "-", "-": "+", "0": "0"}[ch] for ch in p)
def sector_pair_ok():
    if len(sectors) != 8: return False
    f = cert["sector_pair_census"]
    for pat in EXPECTED:
        pc = Counter(dot(a, b) for a, b in combinations(sectors[pat], 2))
        if pc != Counter({-4: 108, 0: 162, 4: 81}): return False
        if f[pat + "_internal"] != census_str(pc): return False
    nc = no = 0
    for p1, p2 in combinations(EXPECTED, 2):
        pc = Counter(dot(a, b) for a in sectors[p1] for b in sectors[p2])
        if conj(p1) == p2:
            if pc != Counter({-8: 27, -4: 162, 0: 324, 4: 216}):
                return False
            nc += 1
        else:
            if pc != Counter({-4: 162, 0: 405, 4: 162}): return False
            no += 1
        if f[p1 + "_x_" + p2] != census_str(pc): return False
    return (nc, no) == (4, 24)
check("sector pair censuses (internal/conjugate/other)", sector_pair_ok)

def incidence_ok():
    for k in range(4):
        pc = Counter(dot(a, r) for a in factors[k] for r in mixed)
        if pc != Counter({-4: 324, 0: 648, 4: 324}): return False
        comp = {r for r in roots
                if all(dot(r, x) == 0 for x in factors[k])}
        others = set().union(*[set(factors[j]) for j in range(4) if j != k])
        zero_mixed = {r for pat in EXPECTED if pat[k] == "0"
                      for r in sectors.get(pat, [])}
        if len(comp) != 72 or len(zero_mixed) != 54: return False
        if comp != others | zero_mixed: return False
        if cert["incidence"][k] != {
                "factor_mixed_dots": {"-4": 324, "0": 648, "4": 324},
                "orth_complement_size": 72, "zero_sector_mixed": 54}:
            return False
    return True
check("incidence + single-factor complement 72 = 18 + 54", incidence_ok)

# global census, different route: reflection-closure subsystems
index = {r: i for i, r in enumerate(roots)}
chains = 0
sub_set = set()
for a in roots:
    for b in roots:
        if dot(a, b) == -4:
            chains += 1
            sub_set.add(frozenset(closure([a, b])))
sub_list = sorted(sub_set, key=lambda s: sorted(s))
check("global ordered A2 chains = 13,440",
      lambda: chains == 13440
      and cert["global"]["ordered_chains"] == 13440)
check("canonical ordered bases = 12, A2 subsystems = 1,120, 28/root",
      lambda: sum(1 for a in factors[0] for b in factors[0]
                  if dot(a, b) == -4) == 12
      and len(sub_list) == 1120 and chains // 12 == 1120
      and cert["global"]["canonical_ordered_bases"] == 12
      and cert["global"]["a2_subsystems"] == 1120
      and cert["global"]["subsystems_per_root"] == 28
      and 1120 * 6 == 28 * 240)
orth_mask = []
for r in roots:
    m = 0
    for s in roots:
        if dot(r, s) == 0:
            m |= 1 << index[s]
    orth_mask.append(m)
sub_mask = []
for s in sub_list:
    m = 0
    for r in s:
        m |= 1 << index[r]
    sub_mask.append(m)
adj = []
for s in sub_list:
    comp = (1 << 240) - 1
    for r in s:
        comp &= orth_mask[index[r]]
    adj.append({j for j in range(len(sub_list))
                if sub_mask[j] & ~comp == 0})
check("120 orthogonal partners per A2, 67,200 orthogonal pairs",
      lambda: {len(x) for x in adj} == {120}
      and sum(len(x) for x in adj) // 2 == 67200
      and cert["global"]["orth_partners_per_a2"] == 120
      and cert["global"]["orth_pairs"] == 67200)
union_masks = {}
for i in range(len(sub_list)):
    for j in adj[i]:
        if j > i:
            union_masks.setdefault(sub_mask[i] | sub_mask[j],
                                   []).append((i, j))
check("67,200 distinct A2xA2 root sets, unique decomposition",
      lambda: len(union_masks) == 67200
      and {len(v) for v in union_masks.values()} == {1}
      and cert["global"]["distinct_a2a2_root_sets"] == 67200)
def complement_ok():
    for i in range(len(sub_list)):
        for j in adj[i]:
            if j > i:
                comp = (1 << 240) - 1
                for r in sub_list[i] | sub_list[j]:
                    comp &= orth_mask[index[r]]
                if bin(comp).count("1") != 12: return False
                if comp not in union_masks: return False
    return cert["global"]["complement_of_pair_size"] == 12
check("complement of every orthogonal pair = 12 roots, an A2xA2",
      complement_ok)
def quads_ok():
    quads = set()
    for i in range(len(sub_list)):
        for j in adj[i]:
            if j > i:
                common = adj[i] & adj[j]
                if len(common) != 2: return False
                x, y = sorted(common)
                if y not in adj[x]: return False
                quads.add(frozenset((i, j, x, y)))
    if len(quads) != 11200: return False
    if 67200 // 6 != 11200: return False
    per_a2 = Counter(); per_root = Counter()
    for q in quads:
        for i in q:
            per_a2[i] += 1
            for r in sub_list[i]:
                per_root[r] += 1
    return (set(per_a2.values()) == {40} and len(per_a2) == 1120
            and set(per_root.values()) == {1120}
            and len(per_root) == 240
            and cert["global"]["quadruples"] == 11200
            and cert["global"]["quadruples_per_a2"] == 40
            and cert["global"]["completions_per_pair"] == 1
            and cert["global"]["quadruples_per_root"] == 1120)
check("11,200 quadruples, unique pair completion, 40/A2, 1,120/root",
      quads_ok)
print(f"{sum(results)}/{len(results)} PASS")
sys.exit(0 if all(results) else 1)
