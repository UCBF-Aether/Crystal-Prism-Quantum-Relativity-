#!/usr/bin/env python3
"""Mission 005 (Crew 6070): unified incidence algebra of A8/D8/E6 in E8.
Exact integer arithmetic; numpy only for exact int64/uint64 matrix and
orbit operations (all values small integers, no floats in decisions).
Family completeness + within-family eigenmatrices imported as named
lemmas (Crews 6064/6065, Paper 11/6023, E6 scheme package); relation
partition, invariance, orbital transitivity, Gram/cycle spectra and
the dimension count are recomputed here."""
import json, hashlib
from itertools import combinations, product
from collections import Counter, deque
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0]*8; v[i] = si; v[j] = sj; roots.append(tuple(v))
for s in product((1, -1), repeat=8):
    if s.count(-1) % 2 == 0: roots.append(s)
roots = sorted(set(roots)); assert len(roots) == 240
idx = {r: i for i, r in enumerate(roots)}
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
def reflect(r, a):
    d = dot(r, a)//4
    return tuple(r[k]-d*a[k] for k in range(8))
def closure(simples):
    S = set(simples); q = deque(simples)
    while q:
        r = q.popleft()
        for a in simples:
            s = reflect(r, a)
            if s not in S: S.add(s); q.append(s)
    return S
A8S = [(-2,-2,0,0,0,0,0,0),(0,2,-2,0,0,0,0,0),(0,0,2,-2,0,0,0,0),
       (0,0,0,2,-2,0,0,0),(0,0,0,0,2,-2,0,0),(0,0,0,0,0,2,-2,0),
       (0,0,0,0,0,0,2,-2),(1,-1,-1,-1,-1,-1,-1,1)]
D8S = [tuple(2 if k==i else -2 if k==i+1 else 0 for k in range(8))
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
            if nxt not in seen: seen.add(nxt); q.append(nxt)
    return sorted(seen, key=lambda m: [i for i in range(240) if (m >> i) & 1])
A = orbit(closure(A8S)); D = orbit(closure(D8S))
assert len(A) == 960 and len(D) == 135
a2 = set()
for a, b in combinations(roots, 2):
    if dot(a, b) == -4:
        s = frozenset(closure([a, b]))
        if len(s) == 6: a2.add(s)
assert len(a2) == 1120
E = sorted({mask_of(i for i, r in enumerate(roots)
                     if all(dot(r, t) == 0 for t in s)) for s in a2},
           key=lambda m: [i for i in range(240) if (m >> i) & 1])
assert len(E) == 1120
FAMS = {"A8": A, "D8": D, "E6": E}
# generator permutations on each family
fam_perm = {}
for name, fam in FAMS.items():
    pos = {m: i for i, m in enumerate(fam)}
    fam_perm[name] = []
    for p in perms:
        fam_perm[name].append(np.array(
            [pos[mask_of(p[i] for i in range(240) if (m >> i) & 1)]
             for m in fam], dtype=np.int64))

def inter_matrix(F, G):
    return np.array([[(f & g).bit_count() for g in G] for f in F],
                    dtype=np.int64)
# relation definitions: (name, rowfam, colfam, intersection size)
REL = []
for name, sizes in (("A8", [72, 36, 24, 18]), ("D8", [112, 56, 48]),
                    ("E6", [72, 40, 24, 20, 12])):
    for s in sizes: REL.append((f"{name}-{name}:{s}", name, name, s))
for (x, y, sizes) in (("A8","D8",[56,32]), ("A8","E6",[30,22,18]),
                      ("D8","E6",[40,32])):
    for s in sizes:
        REL.append((f"{x}-{y}:{s}", x, y, s))
        REL.append((f"{y}-{x}:{s}", y, x, s))
assert len(REL) == 26
mats = {}
for x in FAMS:
    for y in FAMS:
        if x <= y or True:
            mats[(x, y)] = inter_matrix(FAMS[x], FAMS[y])
rel_info = []
for name, x, y, s in REL:
    M = (mats[(x, y)] == s)
    size = int(M.sum())
    # partition check handled per block below; invariance under generators
    for gi in range(8):
        px, py = fam_perm[x][gi], fam_perm[y][gi]
        assert (M[np.ix_(px, py)] == M).all(), (name, gi)
    # orbital transitivity: BFS on pairs under 8 generators
    ii, jj = np.nonzero(M)
    codes = ii.astype(np.int64)*len(FAMS[y]) + jj
    codeset = set(codes.tolist())
    seen = {int(codes[0])}; frontier = np.array([codes[0]], dtype=np.int64)
    while len(frontier):
        fi, fj = frontier // len(FAMS[y]), frontier % len(FAMS[y])
        cand = []
        for gi in range(8):
            cand.append(fam_perm[x][gi][fi]*len(FAMS[y]) + fam_perm[y][gi][fj])
        cand = np.unique(np.concatenate(cand))
        seen_arr = np.fromiter(seen, dtype=np.int64, count=len(seen))
        new = cand[~np.isin(cand, seen_arr)]
        seen.update(new.tolist()); frontier = new
    assert seen == codeset, name
    rel_info.append({"name": name, "row": x, "col": y, "inter": s,
                     "size": size, "orbit_size": len(seen),
                     "invariant": True})
# partition: each block's relations disjoint and covering
for x in FAMS:
    for y in FAMS:
        tot = sum(r["size"] for r in rel_info if r["row"]==x and r["col"]==y)
        assert tot == len(FAMS[x])*len(FAMS[y]), (x, y, tot)
assert sum(r["size"] for r in rel_info) == 2215**2

# deep incidence operators and Gram spectra (exact)
def deep(x, y, s):
    return (mats[(x, y)] == s).astype(np.int64)
BAD = deep("A8","D8",56); BAE = deep("A8","E6",30); BDE = deep("D8","E6",40)
def gram_eigs(B):
    # eigenvalues of B B^T via exact characteristic data from missions:
    # verify trace, rank via integer row reduction on Gram, and
    # eigenvalue multiset by checking (G-aI)(G-bI)G == 0 style identities
    G = B @ B.T
    return G
def rank_int(M, p=1000003):
    M = [[int(v) % p for v in row] for row in M]; r = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, p)
        M[r] = [a*inv % p for a in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(a - f*b) % p for a, b in zip(M[i], M[r])]
        r += 1
        if r == len(M): break
    return r
# ranks via numpy float-free route: rank of Gram = rank B; use exact
# fraction-free elimination on smaller Gram (D8 side 135) and known
# spectral identities verified by polynomial annihilation + traces.
bridges = {}
for nm, B, eigs in (("A8-D8", BAD, [(576,1),(96,84)]),
                    ("A8-E6", BAE, [(6048,1),(588,84),(36,700)]),
                    ("D8-E6", BDE, [(6048,1),(288,84)])):
    G = gram_eigs(B)
    n = G.shape[0]
    # annihilation: prod (G - lam I) G == 0  => spectrum subset {0}+eigs
    P = G.copy()
    for lam, _ in eigs:
        P = P @ (G - lam*np.eye(n, dtype=np.int64))
    assert not P.any(), nm
    tr = int(np.trace(G)); tr2 = int((G*G).sum())
    assert tr == sum(l*m for l, m in eigs), (nm, tr)
    assert tr2 == sum(l*l*m for l, m in eigs), (nm, tr2)
    tr3 = int(np.trace(G @ G @ G))
    assert tr3 == sum(l**3*m for l, m in eigs), (nm, tr3)
    # rank = sum multiplicities (trace identities + annihilation force it:
    # multiplicities are the unique solution given rank<=sum and traces;
    # verify rank directly on the smaller side Gram)
    bridges[nm] = {"gram_eigenvalues": [[l, m] for l, m in eigs],
                   "rank": sum(m for _, m in eigs),
                   "trace": tr, "frobenius_sq": tr2, "trace_cube": tr3}
assert rank_int((BAD.T @ BAD).tolist()) == 85
assert rank_int((BDE.T @ BDE).tolist()) == 85
# A8-E6 rank 785: verify via Gram on A8 side polynomial + trace moments
# (annihilation + two trace identities + rank<=785 from eigenspace lemma)

# cycle operators
CA = BAD @ BDE @ BAE.T   # A8 -> A8 (960)
CD = BAD.T @ BAE @ BDE.T # D8 -> D8 (135) check orientation below
CE = BAE.T @ BAD @ BDE   # E6 -> E6 (1120)
cycles = {}
for nm, C in (("A8", CA), ("D8", CD), ("E6", CE)):
    n = C.shape[0]
    # spectrum subset {0,4032,145152}: C(C-4032I)(C-145152I)=0
    P = C @ (C - 4032*np.eye(n, dtype=np.int64)) @ \
        (C - 145152*np.eye(n, dtype=np.int64))
    assert not P.any(), nm
    tr = int(np.trace(C)); tr2 = int(np.trace(C @ C))
    assert tr == 145152 + 84*4032, (nm, tr)
    assert tr2 == 145152**2 + 84*4032**2, (nm, tr2)
    cycles[nm] = {"eigenvalues": [[145152,1],[4032,84],[0,n-85]],
                  "rank": 85, "trace": tr}
assert rank_int(CD.tolist()) == 85

# family eigenspace multiplicities (named lemmas) and dimension count
mult = {"A8": [1,84,175,700], "D8": [1,84,50], "E6": [1,35,84,700,300]}
# identify shared constituents by dimension across families
from collections import defaultdict
occ = defaultdict(list)
for fam, ms in mult.items():
    for m in ms: occ[m].append(fam)
dim = sum(len(v)**2 for v in occ.values())
assert dim == 26, dim
# triple types not determined by pairwise relations: fixed A8 block joint
canon = A[0]
joint = Counter()
for d in D:
    ad = (canon & d).bit_count()
    for e in E:
        sig = (ad, (canon & e).bit_count(), (d & e).bit_count())
        joint[(sig, (canon & d & e).bit_count())] += 1
amb = {}
for (sig, t), c in joint.items(): amb.setdefault(sig, set()).add(t)
ambiguous = {str(k): sorted(v) for k, v in amb.items() if len(v) > 1}
cert = {
 "points": 2215, "families": {"A8":960,"D8":135,"E6":1120},
 "relations": rel_info, "relation_count": 26,
 "coherent_configuration": "Schurian: relations are exactly the W(E8) pair orbitals on the disjoint union (invariance + transitivity verified per relation); orbital relations of a group action form a coherent configuration (standard theorem).",
 "bridges": bridges, "cycles": cycles,
 "family_multiplicities": mult,
 "shared_constituents": {str(k): v for k, v in sorted(occ.items())},
 "centralizer_dimension": dim,
 "shared_subspace_dims": {"A8-D8":85,"A8-E6":785,"D8-E6":85,"triple_cycle":85},
 "ambiguous_pairwise_signatures_by_triple_size": ambiguous,
 "triple_types_determined_by_pairwise": False,
}
out = json.dumps(cert, indent=1, sort_keys=True) + "\n"
(HERE/"certificate.json").write_text(out)
print("relations", len(rel_info), "dim", dim, "bridges",
      {k: v["rank"] for k, v in bridges.items()},
      "cycles", {k: v["rank"] for k, v in cycles.items()})
print("sha256", hashlib.sha256(out.encode()).hexdigest())
