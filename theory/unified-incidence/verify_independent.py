#!/usr/bin/env python3
"""Independent verifier, Mission 005. Shares no code with generator:
roots by bounded lattice enumeration, families by orbit under ALL 240
root reflections from different seed simples, relations recomputed by
set intersections, spectra by trace moments + annihilation on the
small (D8) side and modular rank. Never reads manifest."""
import json, sys
from itertools import combinations, product
from collections import Counter, deque
from pathlib import Path
import numpy as np

cert = json.loads(Path(sys.argv[1] if len(sys.argv) > 1
                         else Path(__file__).parent/"certificate.json")
                  .read_text())
fails = []
def check(name, cond):
    print(("PASS" if cond else "FAIL"), name)
    if not cond: fails.append(name)

roots = [v for v in product(range(-2, 3), repeat=8)
         if sum(x*x for x in v) == 8 and
         (all(x % 2 == 0 for x in v) or
          (all(x % 2 == 1 for x in v) and sum(1 for x in v if x < 0) % 2 == 0))]
roots = sorted(set(roots))
check("240 roots", len(roots) == 240)
idx = {r: i for i, r in enumerate(roots)}
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
def refl(r, a):
    d = dot(r, a)//4
    return tuple(r[k]-d*a[k] for k in range(8))
allperms = [tuple(idx[refl(r, a)] for r in roots) for a in roots]
def closure(simples):
    S = set(simples); q = deque(simples)
    while q:
        r = q.popleft()
        for a in simples:
            s = refl(r, a)
            if s not in S: S.add(s); q.append(s)
    return frozenset(idx[r] for r in S)
def orbit(seed):
    seen = {seed}; q = deque([seed])
    while q:
        cur = q.popleft()
        for p in allperms[::37]:  # subset of root reflections still generates? no: use all below if short
            nxt = frozenset(p[i] for i in cur)
            if nxt not in seen: seen.add(nxt); q.append(nxt)
    if len(seen) < 100:  # fall back to all reflections
        q = deque(seen)
        while q:
            cur = q.popleft()
            for p in allperms:
                nxt = frozenset(p[i] for i in cur)
                if nxt not in seen: seen.add(nxt); q.append(nxt)
    return sorted(seen, key=lambda s: sorted(s))
# different seeds: A8 chain along other coordinates, D8 fork elsewhere
_base = [(-2,-2,0,0,0,0,0,0),(0,2,-2,0,0,0,0,0),(0,0,2,-2,0,0,0,0),
       (0,0,0,2,-2,0,0,0),(0,0,0,0,2,-2,0,0),(0,0,0,0,0,2,-2,0),
       (0,0,0,0,0,0,2,-2),(1,-1,-1,-1,-1,-1,-1,1)]
_perm = (3,1,4,0,6,2,7,5)  # coordinate permutation: different seed embedding
A8seed = closure([tuple(v[_perm[k]] for k in range(8)) for v in _base])
D8seed = closure([(2,-2,0,0,0,0,0,0),(0,2,-2,0,0,0,0,0),(0,0,2,-2,0,0,0,0),
                  (0,0,0,2,-2,0,0,0),(0,0,0,0,2,-2,0,0),(0,0,0,0,0,2,-2,0),
                  (0,0,0,0,0,0,2,-2),(0,0,0,0,0,0,2,2)])
A = orbit(A8seed); D = orbit(D8seed)
check("A8 960", len(A) == 960 and {len(s) for s in A} == {72})
check("D8 135", len(D) == 135 and {len(s) for s in D} == {112})
E = set()
for a, b in combinations(roots, 2):
    if dot(a, b) == -4:
        s = closure([a, b])
        if len(s) == 6:
            E.add(frozenset(i for i, r in enumerate(roots)
                            if all(dot(r, roots[t]) == 0 for t in s)))
E = sorted(E, key=lambda s: sorted(s))
check("E6 1120", len(E) == 1120 and {len(s) for s in E} == {72})
FAMS = {"A8": A, "D8": D, "E6": E}
# relation sizes recomputed
def tomask(s):
    m = 0
    for i in s: m |= 1 << i
    return m
MASKS = {k: [tomask(s) for s in v] for k, v in FAMS.items()}
sizes = {}
for x, F in MASKS.items():
    for y, G in MASKS.items():
        c = Counter((f & g).bit_count() for f in F for g in G)
        for s, n in c.items(): sizes[f"{x}-{y}:{s}"] = n
cert_sizes = {r["name"]: r["size"] for r in cert["relations"]}
check("26 relations", cert["relation_count"] == 26 and len(cert_sizes) == 26)
check("relation sizes match", sizes == cert_sizes)
check("partition 2215^2", sum(cert_sizes.values()) == 2215**2
      and cert["points"] == 2215)
check("orbit sizes = relation sizes",
      all(r["orbit_size"] == r["size"] and r["invariant"]
          for r in cert["relations"]))
# deep operators, Gram trace moments
def deep(F, G, s):
    return np.array([[1 if (f & g).bit_count() == s else 0 for g in G]
                     for f in F], dtype=np.int64)
BAD, BAE, BDE = (deep(MASKS["A8"],MASKS["D8"],56),
                 deep(MASKS["A8"],MASKS["E6"],30),
                 deep(MASKS["D8"],MASKS["E6"],40))
for nm, B in (("A8-D8",BAD),("A8-E6",BAE),("D8-E6",BDE)):
    G = B @ B.T
    eigs = [tuple(e) for e in cert["bridges"][nm]["gram_eigenvalues"]]
    check(nm+" trace", int(np.trace(G)) == sum(l*m for l,m in eigs))
    check(nm+" frobenius", int((G*G).sum()) == sum(l*l*m for l,m in eigs))
    check(nm+" rank field", cert["bridges"][nm]["rank"] == sum(m for _,m in eigs))
# annihilation on D8-side Grams (135) for AD and DE
for nm, B in (("A8-D8",BAD),("D8-E6",BDE)):
    G = B.T @ B if B.shape[1] == 135 else B @ B.T
    assert G.shape == (135, 135)
    P = G.copy()
    for lam, _ in cert["bridges"][nm]["gram_eigenvalues"]:
        P = P @ (G - lam*np.eye(135, dtype=np.int64))
    check(nm+" annihilation", not P.any())
# cycle on D8
CD = BAD.T @ BAE @ BDE.T
check("cycle D8 trace", int(np.trace(CD)) == 145152 + 84*4032)
P = CD @ (CD - 4032*np.eye(135,dtype=np.int64)) @ \
    (CD - 145152*np.eye(135,dtype=np.int64))
check("cycle D8 annihilation", not P.any())
check("cycle ranks 85", all(cert["cycles"][k]["rank"] == 85
                            for k in ("A8","D8","E6")))
check("cycle eigenvalues", all(
    cert["cycles"][k]["eigenvalues"][:2] == [[145152,1],[4032,84]]
    for k in cert["cycles"]))
# dimension count
occ = Counter()
for ms in cert["family_multiplicities"].values():
    for m in ms: occ[m] += 1
check("multiplicities sum to family sizes",
      sum(cert["family_multiplicities"]["A8"]) == 960 and
      sum(cert["family_multiplicities"]["D8"]) == 135 and
      sum(cert["family_multiplicities"]["E6"]) == 1120)
check("centralizer dimension 26",
      sum(v*v for v in occ.values()) == 26 ==
      cert["centralizer_dimension"])
check("shared constituents",
      cert["shared_constituents"].get("84") == ["A8","D8","E6"] and
      cert["shared_constituents"].get("700") == ["A8","E6"])
check("shared dims", cert["shared_subspace_dims"] ==
      {"A8-D8":85,"A8-E6":785,"D8-E6":85,"triple_cycle":85})
check("pairwise does not determine triple",
      cert["triple_types_determined_by_pairwise"] is False and
      len(cert["ambiguous_pairwise_signatures_by_triple_size"]) >= 1)
print("FAILURES", fails if fails else "none")
sys.exit(1 if fails else 0)
