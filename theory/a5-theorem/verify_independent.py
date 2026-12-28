#!/usr/bin/env python3
"""Crew 6057 independent verifier. Shares no code with the generator:
roots re-derived from the E8 lattice definition by bounded
enumeration (x2-scaled coordinates: all same parity, sum divisible
by 4, norm^2 = 8); projections by Gaussian elimination on the Gram
system; chain count by brute recursion from one fixed root plus
reflection-orbit transitivity on roots; Weyl orbit by applying the
reflection formula to root tuples. Usage:
  python3 verify_independent.py [certificate.json]
Exit 0 and ALL CHECKS PASS iff every check passes."""
import json, hashlib, sys
from itertools import combinations, product
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert_path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "certificate.json"
cert = json.loads(cert_path.read_text())

checks = []
def check(name, ok):
    checks.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name, flush=True)
    if not ok:
        print(f"{len(checks)-1}/{len(checks)} PASS before failure")
        sys.exit(1)

# --- roots from lattice definition ---
roots = []
for v in product(range(-2, 3), repeat=8):
    if sum(x*x for x in v) != 8:
        continue
    if len({x % 2 for x in v}) != 1:
        continue
    if sum(v) % 4 != 0:
        continue
    roots.append(v)
roots = sorted(roots)
check("240 lattice roots", len(roots) == 240)
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
check("all roots norm^2=8", all(dot(r, r) == 8 for r in roots))
check("root dot spectrum", set(dot(a, b) for a in roots for b in roots)
      == {-8, -4, 0, 4, 8})

def T(rows):
    return [tuple(r) for r in rows]
a5_sim = T(cert["a5_simples"]); a2_sim = T(cert["a2_simples"])
a1_sim = T(cert["a1_simples"])
a5 = T(cert["a5_roots"]); a2 = T(cert["a2_roots"]); a1 = T(cert["a1_roots"])
check("simples are roots", all(s in roots for s in a5_sim + a2_sim + a1_sim))
check("A5 simple Gram = path", all(
    dot(a5_sim[i], a5_sim[j]) == (8 if i == j else -4 if abs(i-j) == 1 else 0)
    for i in range(5) for j in range(5)))
check("factor spans pairwise orthogonal", all(
    dot(s, t) == 0 for s in a5_sim for t in a2_sim + a1_sim)
    and all(dot(s, t) == 0 for s in a2_sim for t in a1_sim))

def reflect_closure(simples):
    seen = set(simples); stack = list(simples)
    while stack:
        x = stack.pop()
        for s in simples:
            y = tuple(x[t] - (dot(x, s)//4)*s[t] for t in range(8))
            if y not in seen:
                seen.add(y); stack.append(y)
    return seen
check("A5 roots = reflection closure of simples, 30",
      reflect_closure(a5_sim) == set(a5) and len(a5) == 30)
check("A2+A1 roots = closures, 6+2",
      reflect_closure(a2_sim) == set(a2) and len(a2) == 6
      and reflect_closure(a1_sim) == set(a1) and len(a1) == 2)
orth = [r for r in roots if all(dot(r, s) == 0 for s in a5)]
check("orthogonal complement of A5 is exactly A2+A1 (8 roots)",
      set(orth) == set(a2) | set(a1) and len(orth) == 8)
mixed = [r for r in roots if r not in set(a5) and r not in set(orth)]
check("202 mixed roots", len(mixed) == 202)

def pair_census(vecs):
    return {str(k): v for k, v in sorted(Counter(
        dot(vecs[i], vecs[j])
        for i, j in combinations(range(len(vecs)), 2)).items())}
check("A5 pair census", pair_census(a5) == cert["a5_pair_census"]
      == {"-8":15,"-4":120,"0":180,"4":120})
check("complement pair census",
      pair_census(orth) == cert["complement_pair_census"]
      == {"-8":4,"-4":6,"0":12,"4":6})

# --- projections by Gaussian elimination on Gram system ---
def project(r, sim):
    n = len(sim)
    # solve G x = b, G_ij = dot(sim_i, sim_j), b_i = dot(r, sim_i)
    M = [[Fraction(dot(sim[i], sim[j])) for j in range(n)]
         + [Fraction(dot(r, sim[i]))] for i in range(n)]
    for col in range(n):
        piv = next(i for i in range(col, n) if M[i][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        d = M[col][col]
        M[col] = [v/d for v in M[col]]
        for i in range(n):
            if i != col and M[i][col] != 0:
                f = M[i][col]
                M[i] = [v - f*w for v, w in zip(M[i], M[col])]
    x = [M[i][n] for i in range(n)]
    return tuple(sum(x[i]*sim[i][t] for i in range(n)) for t in range(8))

def dynkin(r, sim):
    out = []
    for s in sim:
        d = dot(r, s)
        if d % 4:
            return None
        out.append(d//4)
    return tuple(out)

expected_norms = [(Fraction(10,3), Fraction(8,3), Fraction(2)),
                  (Fraction(16,3), Fraction(8,3), Fraction(0)),
                  (Fraction(6), Fraction(0), Fraction(2))]
sectors = []
ok = True
for si, sec in enumerate(cert["sectors"]):
    vecs = T(sec["roots"])
    sectors.append(vecs)
    if [str(x) for x in expected_norms[si]] != sec["norms"]:
        ok = False
    for r in vecs:
        norms = tuple(sum(v*v for v in project(r, sim))
                      for sim in (a5_sim, a2_sim, a1_sim))
        if norms != expected_norms[si] or sum(norms) != 8:
            ok = False
check("sector projection norm triples (10/3,8/3,2)/(16/3,8/3,0)/(6,0,2)",
      ok)
check("sectors partition the 202 mixed roots",
      sorted(r for s in sectors for r in s) == sorted(mixed)
      and [len(s) for s in sectors] == [72, 90, 40])

ok = True
for si, sec in enumerate(cert["sectors"]):
    vecs = sectors[si]
    joint = [(dynkin(r, a5_sim), dynkin(r, a2_sim), dynkin(r, a1_sim))
             for r in vecs]
    stored = [(tuple(a), tuple(b), tuple(c)) for a, b, c in sec["joint_labels"]]
    # stored order follows sorted roots; compare as multisets + per-root
    if sorted(joint) != sorted(stored) or len(set(joint)) != len(vecs):
        ok = False
    if joint != stored:
        ok = False
check("joint Dynkin labels match roots and are bijective per sector", ok)

P = {(1,0),(0,-1),(-1,1)}; Q = {(-1,0),(0,1),(1,-1)}
def chir(si, dom):
    return {dynkin(r, a2_sim) for r in sectors[si]
            if dynkin(r, a5_sim) == dom}
check("chirality correlation (6,3,2)+(6bar,3bar,2) / "
      "(15,3bar,1)+(15bar,3,1) / (20,1,2)",
      chir(0,(1,0,0,0,0)) == P and chir(0,(0,0,0,0,1)) == Q
      and chir(1,(0,1,0,0,0)) == Q and chir(1,(0,0,0,1,0)) == P
      and chir(2,(0,0,1,0,0)) == {(0,0)}
      and cert["branching_shadow"] ==
      "248=(35,1,1)+(1,8,1)+(1,1,3)+(6,3,2)+(6bar,3bar,2)"
      "+(15,3bar,1)+(15bar,3,1)+(20,1,2)")

ok = True
for si, sec in enumerate(cert["sectors"]):
    fib = defaultdict(list)
    for r in sectors[si]:
        fib[project(r, a5_sim)].append(r)
    stored_w = [tuple(Fraction(x) for x in w) for w in sec["weights"]]
    if sorted(fib) != sorted(stored_w):
        ok = False
    if len(fib) != (12, 30, 20)[si]:
        ok = False
    if {len(v) for v in fib.values()} != {(6, 3, 2)[si]}:
        ok = False
    for w, stored_fiber in zip(sec["weights"], sec["fibers"]):
        key = tuple(Fraction(x) for x in w)
        if sorted(fib[key]) != sorted(T(stored_fiber)):
            ok = False
    dom = sorted({dynkin(r, a5_sim) for r in sectors[si]
                  if all(v >= 0 for v in dynkin(r, a5_sim))})
    if [list(d) for d in dom] != sec["dominant_labels"]:
        ok = False
check("A5 weights 12/30/20, fibers 6/3/2, dominant labels", ok)

def frac_census(counter):
    return {str(k): v for k, v in sorted(counter.items())}
ok = True
for si, sec in enumerate(cert["sectors"]):
    ws = sorted({project(r, a5_sim) for r in sectors[si]})
    pair = Counter(sum(a*b for a, b in zip(ws[i], ws[j]))
                   for i, j in combinations(range(len(ws)), 2))
    diffs = Counter(tuple(ws[i][t]-ws[j][t] for t in range(8))
                    for i in range(len(ws)) for j in range(len(ws)))
    sums = Counter(tuple(ws[i][t]+ws[j][t] for t in range(8))
                   for i in range(len(ws)) for j in range(i, len(ws)))
    got = {"pair_dots": frac_census(pair),
           "diff_distinct": len(diffs),
           "diff_multiplicity": frac_census(Counter(diffs.values())),
           "sum_distinct": len(sums),
           "sum_multiplicity": frac_census(Counter(sums.values()))}
    if got != cert["weight_censuses"][si]:
        ok = False
check("weight pair/difference/sum censuses", ok)

def cross(xs, ys):
    return {str(k): v for k, v in sorted(Counter(
        dot(a, b) for a in xs for b in ys).items())}
got_censuses = {
    "internal": [pair_census(s) for s in sectors],
    "cross_72_90": cross(sectors[0], sectors[1]),
    "cross_72_40": cross(sectors[0], sectors[2]),
    "cross_90_40": cross(sectors[1], sectors[2]),
    "a5_vs_sector": [cross(a5, s) for s in sectors],
    "complement_vs_sector": [cross(orth, s) for s in sectors],
}
check("sector internal/cross/incidence pair censuses",
      got_censuses == cert["sector_censuses"])

# --- chains: brute from one root + root transitivity ---
# simple reflections of E8 (Bourbaki) for transitivity / orbit
alpha = [(1,-1,-1,-1,-1,-1,-1,1), (2,2,0,0,0,0,0,0),
         (-2,2,0,0,0,0,0,0), (0,-2,2,0,0,0,0,0), (0,0,-2,2,0,0,0,0),
         (0,0,0,-2,2,0,0,0), (0,0,0,0,-2,2,0,0), (0,0,0,0,0,-2,2,0)]
check("Bourbaki simples are roots with E8 Gram",
      all(s in roots for s in alpha) and all(
          dot(alpha[i], alpha[j]) ==
          (8 if i == j else -4 if (i, j) in
           {(0,2),(2,3),(3,4),(4,5),(5,6),(6,7),(1,3)} or
           (j, i) in {(0,2),(2,3),(3,4),(4,5),(5,6),(6,7),(1,3)} else 0)
          for i in range(8) for j in range(8)))

def refl_vec(v, s):
    c = dot(v, s)//4
    return tuple(v[t] - c*s[t] for t in range(8))

root_orbit = {roots[0]}; stack = [roots[0]]
while stack:
    x = stack.pop()
    for s in alpha:
        y = refl_vec(x, s)
        if y not in root_orbit:
            root_orbit.add(y); stack.append(y)
check("reflections act transitively on the 240 roots",
      root_orbit == set(roots))

adj = {r: [q for q in roots if dot(r, q) == -4] for r in roots}
def brute_chains_from(first, pool_set=None):
    count = 0
    def rec(chosen):
        nonlocal count
        if len(chosen) == 5:
            count += 1; return
        for q in adj[chosen[-1]]:
            if pool_set is not None and q not in pool_set:
                continue
            if q in chosen:
                continue
            if any(dot(q, c) != 0 for c in chosen[:-1]):
                continue
            rec(chosen + [q])
    rec([first])
    return count

per_first = brute_chains_from(roots[0])
check("brute chains from a fixed root = 241,920", per_first == 241920)
total_chains = 240 * per_first
check("ordered A5 chains = 58,060,800",
      total_chains == cert["global"]["ordered_chains"] == 58060800
      and cert["global"]["chains_per_first_root"] == 241920)

canon_per_root = [brute_chains_from(r, set(a5)) for r in a5]
check("canonical ordered bases 1,440, 48 from each root",
      sum(canon_per_root) == 1440 and set(canon_per_root) == {48}
      and cert["global"]["canonical_ordered_bases"] == 1440
      and cert["global"]["canonical_chains_per_root"] == 48)

# --- Weyl orbit by reflection formula on root tuples ---
idx0 = {r: i for i, r in enumerate(roots)}
perms = [[idx0[refl_vec(r, s)] for r in roots] for s in alpha]
start = tuple(sorted(idx0[r] for r in a5))
orbit_idx = {start}; stack = [start]
while stack:
    cur = stack.pop()
    for p in perms:
        img = tuple(sorted(p[i] for i in cur))
        if img not in orbit_idx:
            orbit_idx.add(img); stack.append(img)
orbit = [frozenset(roots[i] for i in x) for x in orbit_idx]
check("Weyl orbit of canonical A5 has 40,320 members",
      len(orbit) == 40320 == cert["global"]["a5_subsystems"])
check("orbit x bases = all chains (orbit = all A5 subsystems)",
      len(orbit) * 1440 == total_chains
      and cert["global"]["a5_a2_a1_decompositions"] == 40320)
orbit_hash = hashlib.sha256("\n".join(
    ",".join(map(str, x)) for x in sorted(orbit_idx)).encode()).hexdigest()
check("orbit hash matches certificate",
      orbit_hash == cert["global"]["orbit_sha256"])

per_root_sub = Counter()
inter = defaultdict(Counter)
for x in orbit:
    for r in x:
        per_root_sub[r] += 1
    common = [r for r in x if r in set(a5)]
    cen = json.dumps(pair_census(common), sort_keys=True)
    inter[len(common)][cen] += 1
check("each root in exactly 5,040 subsystems",
      set(per_root_sub.values()) == {5040} and len(per_root_sub) == 240
      and cert["global"]["subsystems_per_root"] == 5040)
dist = {str(k): sum(v.values()) for k, v in sorted(inter.items())}
check("intersection size distribution",
      dist == cert["global"]["intersection_distribution"] ==
      {"0":2400,"2":17280,"4":9450,"6":7650,"8":2520,"12":920,
       "14":45,"20":54,"30":1})
typed = {}
for size in sorted(inter):
    typed[str(size)] = sorted(
        ((json.loads(cen), n) for cen, n in inter[size].items()),
        key=lambda t: json.dumps(t[0], sort_keys=True))
stored_typed = {}
for size, rows in cert["global"]["intersection_typed_censuses"].items():
    stored_typed[size] = sorted(
        ((r["pair_census"], r["count"]) for r in rows),
        key=lambda t: json.dumps(t[0], sort_keys=True))
check("intersection typed censuses (6=A2+3A1, 12=A3+A2xA2 splits)",
      typed == stored_typed)
check("intersection type labels",
      {size: sorted(r["type"] for r in rows) for size, rows in
       cert["global"]["intersection_typed_censuses"].items()} ==
      {"0":["empty"],"2":["A1"],"4":["A1xA1"],"6":["3A1","A2"],
       "8":["A2+A1"],"12":["A2xA2","A3"],"14":["A3+A1"],
       "20":["A4"],"30":["A5"]})

failed = [n for n, ok in checks if not ok]
print(f"{len(checks)-len(failed)}/{len(checks)} PASS")
if failed:
    print("FAILED:", failed)
    sys.exit(1)
print("ALL CHECKS PASS")
