#!/usr/bin/env python3
"""Crew 6040 independent verifier. No shared code with generator.
Roots re-derived from E8 lattice definition by bounded enumeration
(x2: coords all even or all odd, norm^2=8, sum 0 mod 4). Weights are
taken from the certificate and every census field is recomputed from
first principles and compared."""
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
    check("manifest sha256", want == hashlib.sha256(cert_path.read_bytes()).hexdigest())

roots = [v for v in product(range(-2, 3), repeat=8)
         if sum(x*x for x in v) == 8 and len({x % 2 for x in v}) == 1
         and sum(v) % 4 == 0]
roots = sorted(set(roots))
check("240 roots from lattice definition", len(roots) == 240)
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
u = tuple(cert["u_a1_root"])
check("u is a root", u in roots)
# E7 simples must be recovered: roots orthogonal to u form E7 (126);
# canonical simples are NOT in cert, so verify E7-ness intrinsically:
e7 = [r for r in roots if dot(r, u) == 0]
mixed = [r for r in roots if abs(dot(r, u)) == 4]
check("decomposition 126+2+112", (len(e7), len(mixed)) == (126, 112)
      and cert["decomposition"] == {"e7_roots":126,"a1_roots":2,"mixed":112})
check("dot-to-u census", Counter(dot(r, u) for r in roots)
      == {0:126, 4:56, -4:56, 8:1, -8:1})

W = [tuple(Fraction(x) for x in w) for w in cert["weights"]]
fibers = [[tuple(r) for r in f] for f in cert["fibers"]]
check("56 distinct weights", len(W) == 56 and len(set(W)) == 56)
# fibers: each pair of mixed roots projecting to the weight, diff = u
ok = True; seen_roots = []
for w, f in zip(W, fibers):
    if len(f) != 2: ok = False; break
    seen_roots += f
    for r in f:
        p = tuple(Fraction(r[i]) - Fraction(dot(r, u), 8)*u[i] for i in range(8))
        if p != w or r not in mixed: ok = False
    if tuple(f[0][i]-f[1][i] for i in range(8)) not in (u, tuple(-x for x in u)):
        ok = False
check("fibers project to weights, pair diff = +-u", ok)
check("fibers partition the 112 mixed roots",
      sorted(seen_roots) == sorted(mixed))
wd = lambda a, b: sum(x*y for x, y in zip(a, b))
check("weights in E7 hyperplane, norm^2=6",
      all(wd(w, u) == 0 and wd(w, w) == 6 for w in W))
pair = Counter(wd(W[i], W[j]) for i, j in combinations(range(56), 2))
check("pair census {2:756,-2:756,-6:28}",
      pair == {2:756, -2:756, -6:28}
      and cert["pair_census_scaled"] == {"-6":28,"-2":756,"2":756})
check("antipodal 28", cert["antipodal_pairs"] == 28
      and all(tuple(-x for x in w) in set(W) for w in W))
check("per-weight split 27/27/1",
      all(Counter(wd(w, x) for x in W) == {6:1, 2:27, -2:27, -6:1} for w in W))

def vc(vecs):
    c = Counter(vecs)
    return {"distinct": len(c),
            "multiplicity_hist": {str(k): v for k, v in sorted(Counter(c.values()).items())},
            "norm_hist": {str(k): v for k, v in sorted(
                Counter(sum(x*x for x in d) for d in c).items())}}
diffs = [tuple(W[i][t]-W[j][t] for t in range(8)) for i in range(56) for j in range(56)]
check("ordered difference census", vc(diffs) == cert["diff_census_ordered"])
sums = [tuple(W[i][t]+W[j][t] for t in range(8)) for i, j in combinations(range(56), 2)]
check("unordered sum census", vc(sums) == cert["sum_census_unordered_distinct_pairs"])
dc = Counter(diffs)
check("each E7 root is a weight difference x12",
      all(dc[tuple(Fraction(x) for x in r)] == 12 for r in e7))

# Weyl: reflections in ALL E7 roots permute weights; simple-system-free
# transitivity via root reflections
def refl(w, r):
    c = Fraction(wd(w, r), 4); return tuple(w[t]-c*r[t] for t in range(8))
Wset = set(W)
check("all E7 root reflections permute weights",
      all(refl(w, r) in Wset for w in W for r in e7))
seen = {W[0]}; front = [W[0]]
while front:
    x = front.pop()
    for r in e7:
        y = refl(x, r)
        if y not in seen: seen.add(y); front.append(y)
check("Weyl orbit transitive, size 56", len(seen) == 56 == cert["weyl_orbit_size"])
check("dominant labels cert = omega_7",
      cert["dominant_labels_nodes1_7"] == ["0"]*6 + ["1"])

check("per-weight root split 27/72/27",
      all(Counter(wd(w, r) for r in e7) == {-4:27, 0:72, 4:27} for w in W))
check("per-root weight split 12/32/12",
      all(Counter(wd(w, r) for w in W) == {-4:12, 0:32, 4:12} for r in e7))
orth = list(dict.fromkeys(frozenset(r for r in e7 if wd(w, r) == 0) for w in W))
def comps(s):
    rest = set(s); sizes = []
    while rest:
        seed = rest.pop(); comp = {seed}; fr = [seed]
        while fr:
            x = fr.pop()
            for y in list(rest):
                if dot(x, y) != 0:
                    rest.discard(y); comp.add(y); fr.append(y)
        sizes.append(len(comp))
    return sorted(sizes, reverse=True)
check("28 orthogonal E6 sets, connected 72",
      len(orth) == 28 == cert["orth_e6_sets"]
      and all(comps(s) == [72] for s in orth))
check("pairwise E6 intersection exactly 40 connected (D5)",
      all(len(a & b) == 40 and comps(a & b) == [40]
          for a, b in combinations(orth, 2)))
check("each E7 root in 16 of the 28 E6 sets",
      all(sum(r in s for s in orth) == 16 for r in e7))

# E6xU1: singlet weights = antipodal pair orthogonal to an E6 set's roots?
# Intrinsic: charge split wrt a singlet direction from cert charges:
# find weight pair whose orthogonal roots = one orth set and which is
# orthogonal to all roots of the E6 it defines... use: w0 with
# Counter(wd(w,w0)) == {6:1,2:27,-2:27,-6:1} is every weight; instead
# verify cert split values and 27-subset census for the subset at
# charge +2 relative to EACH weight that is E6-singlet: singlets are
# weights orthogonal to 72 roots AND with all those roots' reflections
# fixing it (true for all) -- use generator-free route: the two weights
# orthogonal to a fixed orth-E6 set.
s0 = orth[0]
sing = [w for w in W if all(wd(w, r) == 0 for r in s0)]
check("E6 singlets = antipodal pair", len(sing) == 2
      and sing[0] == tuple(-x for x in sing[1]))
charge = Counter(wd(w, sing[0]) for w in W)
check("E6xU1 split 1+27+27+1", charge == {-6:1, -2:27, 2:27, 6:1})
sub = [w for w in W if wd(w, sing[0]) == 2]
check("27-subset pair census {2:216,-2:135}",
      Counter(wd(a, b) for a, b in combinations(sub, 2)) == {2:216, -2:135})
check("D6xA1 split 12+32+12, D6 roots 60",
      Counter(wd(w, e7[0]) for w in W) == {-4:12, 0:32, 4:12}
      and sum(1 for r in e7 if dot(r, e7[0]) == 0) == 60)

adj = [set(j for j in range(56) if wd(W[i], W[j]) == 2) for i in range(56)]
check("Gosset degree 27", all(len(a) == 27 for a in adj))
check("common neighbours 16/10/0",
      all(len(adj[i] & adj[j]) == {2:16, -2:10, -6:0}[wd(W[i], W[j])]
          for i, j in combinations(range(56), 2)))
tri = Counter(tuple(sorted((wd(W[i], W[j]), wd(W[i], W[k]), wd(W[j], W[k]))))
              for i, j, k in combinations(range(56), 3))
check("triple census matches cert",
      {str(k): v for k, v in tri.items()} == cert["triple_census"])
widx = {w: i for i, w in enumerate(W)}; quads = set()
for i, j, k in combinations(range(56), 3):
    y = tuple(-W[i][t]-W[j][t]-W[k][t] for t in range(8))
    if y in widx and widx[y] > k: quads.add((i, j, k, widx[y]))
qp = Counter(tuple(sorted(wd(W[a], W[b]) for a, b in combinations(q, 2)))
             for q in quads)
check("zero-sum quadruples 1008 = 630+378",
      len(quads) == 1008 == cert["zero_sum_quadruples"]
      and {str(k): v for k, v in qp.items()} == cert["zero_sum_quadruple_patterns"])

print(f"{sum(checks)}/{len(checks)} PASS")
sys.exit(0 if all(checks) else 1)
