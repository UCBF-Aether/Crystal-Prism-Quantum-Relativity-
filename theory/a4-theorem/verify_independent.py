#!/usr/bin/env python3
"""Crew 6045 independent verifier. No shared code with generator.
Roots re-derived from the E8 lattice definition by bounded enumeration
(x2: coords all even or all odd, norm^2=8, sum 0 mod 4). Simples and
weights taken from the certificate; every field recomputed from first
principles: A4 closure by interval sums (not reflection BFS),
projections by Fraction Gaussian elimination (not inverse Cartan),
ordered-chain count by explicit candidate lists (not bitsets)."""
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
rootset = set(roots)
dot = lambda a, b: sum(x*y for x, y in zip(a, b))

A_SIM = [tuple(s) for s in cert["a_simples_nodes_5_6_7_8"]]
B_SIM = [tuple(s) for s in cert["b_simples"]]
def gram_ok(sim):
    return (len(sim) == 4 and all(s in rootset for s in sim) and
            all(dot(sim[i], sim[j]) == (-4 if j == i+1 else 0)
                for i, j in combinations(range(4), 2)))
check("A simples are an A4 chain of roots", gram_ok(A_SIM))
check("B simples are an A4 chain of roots", gram_ok(B_SIM))
check("A simples orthogonal to B simples",
      all(dot(a, b) == 0 for a in A_SIM for b in B_SIM))

def interval_closure(sim):
    out = set()
    for i in range(4):
        s = [0]*8
        for j in range(i, 4):
            s = [s[t] + sim[j][t] for t in range(8)]
            out.add(tuple(s)); out.add(tuple(-x for x in s))
    return out
A = interval_closure(A_SIM); B = interval_closure(B_SIM)
check("A interval sums = 20 listed roots",
      len(A) == 20 and A == {tuple(r) for r in cert["a_roots"]})
check("B interval sums = 20 listed roots",
      len(B) == 20 and B == {tuple(r) for r in cert["b_roots"]})
check("B = all roots orthogonal to A",
      B == {r for r in roots if all(dot(r, s) == 0 for s in A)})
mixed = [r for r in roots if r not in A and r not in B]
check("decomposition 240 = 20 + 20 + 200",
      len(mixed) == 200 and cert["decomposition"] ==
      {"a4": 20, "b4_orth": 20, "mixed": 200})

def pair_census(vecs):
    return {str(k): v for k, v in sorted(
        Counter(dot(vecs[i], vecs[j])
                for i, j in combinations(range(len(vecs)), 2)).items())}
check("root pair censuses",
      cert["root_pair_census_scaled"] ==
      {"A": pair_census(sorted(A)), "B": pair_census(sorted(B))} ==
      {"A": {"-8": 10, "-4": 60, "0": 60, "4": 60},
       "B": {"-8": 10, "-4": 60, "0": 60, "4": 60}})

def proj(r, sim):
    # solve G x = b by Gaussian elimination, G_ij = dot(sim_i, sim_j)
    M = [[Fraction(dot(sim[i], sim[j])) for j in range(4)] +
         [Fraction(dot(r, sim[i]))] for i in range(4)]
    for col in range(4):
        piv = next(i for i in range(col, 4) if M[i][col])
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for i in range(4):
            if i != col and M[i][col]:
                f = M[i][col]
                M[i] = [x - f*y for x, y in zip(M[i], M[col])]
    x = [M[i][4] for i in range(4)]
    return tuple(sum(x[i]*sim[i][t] for i in range(4)) for t in range(8))

def labels(p, sim):
    return tuple(sum(p[t]*sim[i][t] for t in range(8)) / 4 for i in range(4))

NAME = {(1,0,0,0): "omega_1", (0,1,0,0): "omega_2",
        (0,0,1,0): "omega_3", (0,0,0,1): "omega_4"}

def verify_side(sim, listed, tag):
    fib = {}
    for r in mixed:
        fib.setdefault(proj(r, sim), []).append(r)
    check(f"{tag}: 30 projected weights", len(fib) == 30)
    listed_w = [tuple(Fraction(x) for x in w["weight"]) for w in listed]
    check(f"{tag}: listed weights = projected weights, no dup",
          len(listed_w) == 30 and set(listed_w) == set(fib))
    ok = True
    for w, p in zip(listed, listed_w):
        if [str(x) for x in labels(p, sim)] != w["labels"]:
            ok = False
        if sorted(tuple(r) for r in w["fiber"]) != sorted(fib[p]):
            ok = False
        n2 = sum(x*x for x in p)
        if w["orbit"] in ("omega_1", "omega_4"):
            ok = ok and n2 == Fraction(16, 5) and len(fib[p]) == 10
        elif w["orbit"] in ("omega_2", "omega_3"):
            ok = ok and n2 == Fraction(24, 5) and len(fib[p]) == 5
        else:
            ok = False
    check(f"{tag}: labels, fibers, norms by orbit", ok)
    # Weyl orbits via simple reflections
    def refl(v, r):
        c = sum(v[t]*r[t] for t in range(8)) / 4
        return tuple(v[t] - c*r[t] for t in range(8))
    seen = set(); orbit_of = {}
    for w in sorted(fib):
        if w in seen:
            continue
        orb = {w}; front = [w]
        while front:
            x = front.pop()
            for s in sim:
                y = refl(x, s)
                if y not in orb:
                    orb.add(y); front.append(y)
        seen |= orb
        dom = [w for w in orb if all(v >= 0 for v in labels(w, sim))]
        if len(dom) != 1:
            check(f"{tag}: unique dominant per orbit", False)
            return fib, orbit_of
        name = NAME[tuple(int(v) for v in labels(dom[0], sim))]
        for w in orb:
            orbit_of[w] = name
    check(f"{tag}: Weyl orbits 5/10/10/5 with dominant labels",
          Counter(orbit_of.values()) ==
          {"omega_1": 5, "omega_2": 10, "omega_3": 10, "omega_4": 5})
    check(f"{tag}: listed orbit tags match recomputed orbits",
          all(w["orbit"] == orbit_of[p] for w, p in zip(listed, listed_w)))
    return fib, orbit_of

fib_a, orb_a = verify_side(A_SIM, cert["weights_a"], "A")
fib_b, orb_b = verify_side(B_SIM, cert["weights_b"], "B")

# mixed entries, sectors, joint bijection
listed_a = [tuple(Fraction(x) for x in w["weight"]) for w in cert["weights_a"]]
listed_b = [tuple(Fraction(x) for x in w["weight"]) for w in cert["weights_b"]]
entries = cert["mixed_entries"]
ok = len(entries) == 200
joint = set(); sector_counter = Counter(); seen_roots = set()
for e in entries:
    r = tuple(e["root"]); seen_roots.add(r)
    pa, pb = proj(r, A_SIM), proj(r, B_SIM)
    if listed_a[e["a_weight"]] != pa or listed_b[e["b_weight"]] != pb:
        ok = False
    if e["sector"] != [orb_a[pa], orb_b[pb]]:
        ok = False
    if sum(x*x for x in pa) + sum(x*x for x in pb) != 8:
        ok = False
    joint.add((e["a_weight"], e["b_weight"]))
    sector_counter[tuple(e["sector"])] += 1
check("mixed entries: roots, weight indices, sectors, norm split",
      ok and seen_roots == set(mixed))
check("joint projection is a bijection (200 pairs)", len(joint) == 200)
sectors = [{"a_orbit": k[0], "b_orbit": k[1], "count": v}
           for k, v in sorted(sector_counter.items())]
check("four sectors of 50, as listed",
      sectors == cert["sectors"] and len(sectors) == 4
      and all(s["count"] == 50 for s in sectors))

# weight censuses + Petersen
def orbit_census(orb):
    wd = lambda x, y: sum(p*q for p, q in zip(x, y))
    pairs = Counter(wd(orb[i], orb[j])
                    for i, j in combinations(range(len(orb)), 2))
    diffs = Counter(tuple(orb[i][t]-orb[j][t] for t in range(8))
                    for i in range(len(orb)) for j in range(len(orb)))
    sums = Counter(tuple(orb[i][t]+orb[j][t] for t in range(8))
                   for i, j in combinations(range(len(orb)), 2))
    return {"size": len(orb),
            "pair_census_scaled": {str(k): v for k, v in
                                   sorted(pairs.items(), key=lambda kv: kv[0])},
            "diff_distinct": len(diffs),
            "diff_multiplicity_hist": {str(k): v for k, v in
                                       sorted(Counter(diffs.values()).items())},
            "sum_distinct": len(sums),
            "sum_multiplicity_hist": {str(k): v for k, v in
                                      sorted(Counter(sums.values()).items())}}

censuses = {}
for tag, fib, orbit_of in (("A", fib_a, orb_a), ("B", fib_b, orb_b)):
    for name in ("omega_1", "omega_2", "omega_3", "omega_4"):
        orb = sorted(w for w in fib if orbit_of[w] == name)
        censuses[f"{tag}:{name}"] = orbit_census(orb)
check("weight censuses all 8 orbits", censuses == cert["weight_censuses"])
check("5-orbit census values",
      all(censuses[k]["pair_census_scaled"] == {"-4/5": 10}
          and censuses[k]["diff_distinct"] == 21
          and censuses[k]["sum_distinct"] == 10
          for k in censuses if censuses[k]["size"] == 5))
check("10-orbit census values",
      all(censuses[k]["pair_census_scaled"] == {"-16/5": 15, "4/5": 30}
          and censuses[k]["diff_distinct"] == 51
          and censuses[k]["sum_distinct"] == 35
          for k in censuses if censuses[k]["size"] == 10))

def srg_params(orb):
    wd = lambda x, y: sum(p*q for p, q in zip(x, y))
    n = len(orb)
    adj = [{j for j in range(n)
            if j != i and wd(orb[i], orb[j]) == Fraction(-16, 5)}
           for i in range(n)]
    degs = {len(a) for a in adj}
    lam = {len(adj[i] & adj[j]) for i, j in combinations(range(n), 2)
           if j in adj[i]}
    mu = {len(adj[i] & adj[j]) for i, j in combinations(range(n), 2)
          if j not in adj[i]}
    return [n, degs.pop(), lam.pop(), mu.pop()] \
        if len(degs) == len(lam) == len(mu) == 1 else None

petersen = {}
for tag, fib, orbit_of in (("A", fib_a, orb_a), ("B", fib_b, orb_b)):
    for name in ("omega_2", "omega_3"):
        orb = sorted(w for w in fib if orbit_of[w] == name)
        petersen[f"{tag}:{name}"] = srg_params(orb)
check("Petersen srg(10,3,0,1) in all four 10-orbits",
      petersen == cert["petersen_srg"]
      and all(v == [10, 3, 0, 1] for v in petersen.values()))

# global census: ordered chains by explicit candidate lists
D = [[dot(a, b) for b in roots] for a in roots]
adj = [[j for j in range(240) if D[i][j] == -4] for i in range(240)]
chains = 0
for b in range(240):
    for c in adj[b]:
        cand_a = [a for a in adj[b] if a != c and D[a][c] == 0]
        cand_d = [d for d in adj[c] if d != b and D[b][d] == 0]
        for a in cand_a:
            Da = D[a]
            chains += sum(1 for d in cand_d if Da[d] == 0)
check("ordered A4 chains = 5,806,080", chains == 5806080)

canon_bases = sum(1 for a, b, c, d in product(sorted(A), repeat=4)
                  if dot(a,b) == -4 and dot(b,c) == -4 and dot(c,d) == -4
                  and dot(a,c) == 0 and dot(a,d) == 0 and dot(b,d) == 0)
check("canonical A4 ordered bases = 240", canon_bases == 240)
check("global census fields",
      cert["global"] == {"ordered_chains": chains,
                         "ordered_bases_per_subsystem": canon_bases,
                         "a4_subsystems": chains // 240,
                         "subsystems_per_root": chains // 240 * 20 // 240}
      and chains // 240 == 24192)
# root graph connectivity (dot = +-4) as transitivity sanity check
seen = {0}; front = [0]
while front:
    x = front.pop()
    for j in range(240):
        if abs(D[x][j]) == 4 and j not in seen:
            seen.add(j); front.append(j)
check("root graph (dot=+-4) connected on 240 roots", len(seen) == 240)

print(f"{sum(checks)}/{len(checks)} PASS")
sys.exit(0 if all(checks) else 1)
