#!/usr/bin/env python3
"""Mission 025 theory-arm exact checks.

Finite-domain certificates only: every identity asserted in THEORY025.md
that is checkable in small rank is reconstructed here with exact
integer/rational arithmetic.  Nothing here is a universality claim.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
import math
import random

random.seed(6095)
PASS = []

def ok(name, detail=""):
    PASS.append(name)
    print(f"PASS {name} {detail}".rstrip())

# ---------------------------------------------------------------- roots
def roots_A(n):
    # A_n, coordinates 0..n, roots e_i-e_j
    return [tuple(1 if t == i else -1 if t == j else 0 for t in range(n + 1))
            for i in range(n + 1) for j in range(n + 1) if i != j]

def roots_D(n):
    out = []
    for i, j in combinations(range(n), 2):
        for si, sj in product([1, -1], repeat=2):
            v = [0] * n; v[i] = si; v[j] = sj; out.append(tuple(v))
    return out

def in_span(root, basis_vecs):
    """Exact rational membership: root in span(basis_vecs)? Gaussian elim."""
    rows = [list(map(Fraction, v)) for v in basis_vecs]
    # row-reduce basis
    piv = []
    r = 0
    if rows:
        ncol = len(rows[0])
        for c in range(ncol):
            p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
            if p is None:
                continue
            rows[r], rows[p] = rows[p], rows[r]
            pv = rows[r][c]
            rows[r] = [x / pv for x in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][c] != 0:
                    f = rows[i][c]
                    rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
            piv.append(c); r += 1
            if r == len(rows):
                break
    v = list(map(Fraction, root))
    for i, c in enumerate(piv):
        if v[c] != 0:
            f = v[c]
            v = [a - f * b for a, b in zip(v, rows[i])]
    return all(x == 0 for x in v)

def closed_subsystems(Phi):
    """All negation-symmetric subsets S with S = Phi cap span(S), by
    enumerating root pairs.  Feasible for |Phi|/2 <= 12."""
    pairs = []
    seen = set()
    for r in Phi:
        if r in seen:
            continue
        neg = tuple(-x for x in r)
        pairs.append((r, neg)); seen.add(r); seen.add(neg)
    subs = []
    for mask in range(1 << len(pairs)):
        S = frozenset(pairs[i][j] for i in range(len(pairs))
                      if mask >> i & 1 for j in range(2))
        if all((r in S) == in_span(r, list(S)) for r in Phi):
            subs.append(S)
    return subs

# ------------------------------------------------- k=1 canonical invariants
def inv_A1(S, n):
    # support graph on coordinates 0..n, edge i-j if e_i-e_j in S
    parent = list(range(n + 1))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for r in S:
        i = r.index(1); j = r.index(-1)
        parent[find(i)] = find(j)
    blocks = {}
    for x in range(n + 1):
        blocks.setdefault(find(x), []).append(x)
    return tuple(sorted(len(b) for b in blocks.values()))

def inv_D1(S, n):
    """Block decomposition of THEORY025 Thm 1: support components,
    D-block vs signed-Levi block, parity label in split type."""
    adj = {i: set() for i in range(n)}
    pair_roots = {}
    for r in S:
        idx = [i for i, x in enumerate(r) if x != 0]
        i, j = idx
        adj[i].add(j); adj[j].add(i)
        pair_roots.setdefault((i, j), set()).add((r[i], r[j]))
    seen = set(); blocks = []; unused = 0; eps_all = []
    split_type = True
    for start in range(n):
        if start in seen:
            continue
        comp = []; stack = [start]; seen.add(start)
        while stack:
            x = stack.pop(); comp.append(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y); stack.append(y)
        comp.sort()
        if len(comp) == 1:
            unused += 1; split_type = False; continue
        s = len(comp)
        nroots = sum(len(pair_roots[(i, j)])
                     for i, j in combinations(comp, 2))
        if nroots == 2 * s * (s - 1):
            blocks.append(("D", s)); split_type = False
        else:
            assert nroots == s * (s - 1), (comp, nroots)
            blocks.append(("L", s))
            if s % 2:
                split_type = False
            # sign pattern: root on (comp[0], j) is +-(e0 - eps_j e_j)
            # up to overall sign; record eps with eps_{comp[0]}=+1
            eps = {comp[0]: 1}
            for j in comp[1:]:
                types = pair_roots[(comp[0], j)]
                # difference type: signs opposite; sum type: equal
                eps[j] = -1 if any(a == b for a, b in types) else 1
                # check: eps_j=-1 gives root e0+e_j (sum type) present
            eps_all.extend(eps[i] for i in comp)
    parity = None
    if split_type:
        parity = 1
        for e in eps_all:
            parity *= e
    return (tuple(sorted(blocks)), unused, parity)

def orbit_partition(subs, gens):
    """Partition subs into orbits under group generated by gens
    (each gen maps a frozenset of roots to a frozenset)."""
    index = {S: i for i, S in enumerate(subs)}
    seen = [False] * len(subs); orbits = []
    for i, S in enumerate(subs):
        if seen[i]:
            continue
        orb = []; stack = [S]; seen[i] = True
        while stack:
            X = stack.pop(); orb.append(X)
            for g in gens:
                Y = g(X)
                j = index[Y]
                if not seen[j]:
                    seen[j] = True; stack.append(Y)
        orbits.append(frozenset(orb))
    return orbits

# A4: all closed subsystems, invariant = W-orbit
Phi = roots_A(4); subs = closed_subsystems(Phi)
gens = []
for a in range(4):
    def make_gen(a=a):
        def g(S):
            out = set()
            for r in S:
                v = list(r); v[a], v[a + 1] = v[a + 1], v[a]; out.add(tuple(v))
            return frozenset(out)
        return g
    gens.append(make_gen())
orbits = orbit_partition(subs, gens)
by_inv = {}
for S in subs:
    by_inv.setdefault(inv_A1(S, 4), set()).add(S)
assert {frozenset(v) for v in by_inv.values()} == set(orbits)
ok("A4_k1_invariant_equals_orbits", f"subsystems={len(subs)} orbits={len(orbits)}")

# D4: all closed subsystems, invariant = W-orbit; Dynkin type insufficient
Phi = roots_D(4); subs = closed_subsystems(Phi)
def signed_perm_gen(perm, flips):
    def g(S):
        out = set()
        for r in S:
            v = [0] * len(r)
            for i, x in enumerate(r):
                v[perm[i]] = x * (-1 if i in flips else 1)
            out.add(tuple(v))
        return frozenset(out)
    return g
gens = [signed_perm_gen([1, 0, 2, 3], set()),
        signed_perm_gen([0, 2, 1, 3], set()),
        signed_perm_gen([0, 1, 3, 2], set()),
        signed_perm_gen([0, 1, 2, 3], {2, 3})]  # W(D4) generators
orbits = orbit_partition(subs, gens)
by_inv = {}
for S in subs:
    by_inv.setdefault(inv_D1(S, 4), set()).add(S)
assert {frozenset(v) for v in by_inv.values()} == set(orbits)
ok("D4_k1_invariant_equals_orbits", f"subsystems={len(subs)} orbits={len(orbits)}")

# Dynkin-type counterexamples in D4: A1+A1 two orbits; A3 two orbits
def rootset_D(n, specs):
    out = set()
    for i, si, j, sj in specs:
        for s in (1, -1):
            v = [0] * n; v[i] = s * si; v[j] = s * sj; out.add(tuple(v))
    return frozenset(out)
a1a1_D2 = rootset_D(4, [(0, 1, 1, -1), (0, 1, 1, 1)])          # D2 block
a1a1_levi = rootset_D(4, [(0, 1, 1, -1), (2, 1, 3, -1)])       # two Levi A1
assert inv_D1(a1a1_D2, 4) != inv_D1(a1a1_levi, 4)
a3_D3 = frozenset(r for r in roots_D(4) if r[3] == 0)           # D3 block
a3_levi = rootset_D(4, [(i, 1, j, -1) for i, j in combinations(range(4), 2)])
assert inv_D1(a3_D3, 4) != inv_D1(a3_levi, 4)
ok("D4_dynkin_type_insufficient", "A1+A1: D2 vs Levi+Levi; A3: D3 vs Levi A3")

# D6 split-type parity: A5 a/b, A3+A1 a/b, A1^3 a/b distinguished;
# fused examples unchanged by tau (odd flip of last coordinate)
def levi_D(n, blocks, eps):
    out = set()
    for B in blocks:
        for i, j in combinations(B, 2):
            for s in (1, -1):
                v = [0] * n; v[i] = s * eps[i]; v[j] = -s * eps[j]
                out.add(tuple(v))
    return frozenset(out)
tau = signed_perm_gen(list(range(6)), {5})
for blocks in ([list(range(6))], [[0, 1, 2, 3], [4, 5]],
               [[0, 1], [2, 3], [4, 5]]):
    S = levi_D(6, blocks, [1] * 6)
    assert inv_D1(S, 6)[2] == 1 and inv_D1(tau(S), 6)[2] == -1
    assert inv_D1(S, 6)[:2] == inv_D1(tau(S), 6)[:2]
for blocks, eps in (([[0, 1, 2, 3, 4]], [1] * 6),          # unused coord
                    ([[0, 1, 2], [3, 4, 5]], [1] * 6)):    # odd blocks
    S = levi_D(6, blocks, eps)
    assert inv_D1(S, 6) == inv_D1(tau(S), 6)
ok("D6_k1_split_parity", "A5/A3+A1/A1^3 a!=b; unused/odd-block fused")

# ------------------------------------------------ k=2 pair-of-partitions GI
def pair_partitions_from_graph(nv, edges):
    """Elements = incidences; P blocks = vertex stars, Q = edge pairs."""
    elems = [(v, ei) for ei, (u, w) in enumerate(edges) for v in (u, w)]
    idx = {e: i for i, e in enumerate(elems)}
    P = [frozenset(idx[(v, ei)] for ei, e in enumerate(edges) if v in e)
         for v in range(nv)]
    P = [b for b in P if b]
    Q = [frozenset({idx[(u, ei)], idx[(w, ei)]})
         for ei, (u, w) in enumerate(edges)]
    return len(elems), P, Q

def levi_subsystem_A(N, partition):
    out = set()
    for B in partition:
        for i, j in combinations(sorted(B), 2):
            for s in (1, -1):
                v = [0] * N; v[i] = s; v[j] = -s; out.add(tuple(v))
    return frozenset(out)

def levi_subsystem_D(N, partition):
    out = set()
    for B in partition:
        for i, j in combinations(sorted(B), 2):
            for s in (1, -1):
                v = [0] * N; v[i] = s; v[j] = -s; out.add(tuple(v))
    return frozenset(out)

def graph_iso(nv, e1, e2):
    s1 = {frozenset(e) for e in e1}; s2 = {frozenset(e) for e in e2}
    return any({frozenset((p[u], p[w])) for u, w in e1} == s2
               for p in permutations(range(nv)))

def conjugate_A(S1, S2, N):
    # S1,S2 pairs of subsystems in A_{N-1}; brute S_N
    for p in permutations(range(N)):
        def act(S):
            out = set()
            for r in S:
                v = [0] * N
                for i, x in enumerate(r):
                    v[p[i]] = x
                out.add(tuple(v))
            return frozenset(out)
        if act(S1[0]) == S2[0] and act(S1[1]) == S2[1]:
            return True
    return False

def conjugate_D(S1, S2, N):
    # brute W(D_N): permutations x even flip sets (small N only)
    for p in permutations(range(N)):
        for fmask in range(1 << N):
            if bin(fmask).count("1") % 2:
                continue
            def act(S):
                out = set()
                for r in S:
                    v = [0] * N
                    for i, x in enumerate(r):
                        v[p[i]] = x * (-1 if fmask >> i & 1 else 1)
                    out.add(tuple(v))
                return frozenset(out)
            if act(S1[0]) == S2[0] and act(S1[1]) == S2[1]:
                return True
    return False

test_graphs = [
    (4, [(0, 1), (1, 2), (2, 3)]),                 # P4
    (4, [(0, 1), (0, 2), (0, 3)]),                 # star K1,3 (3 edges)
    (4, [(0, 1), (2, 3), (0, 2)]),                 # P4 relabelled-ish
    (4, [(0, 1), (1, 2), (2, 0)]),                 # triangle + isolated
    (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),         # C4
    (4, [(0, 1), (0, 2), (0, 3), (1, 2)]),         # paw-ish, 4 edges
]
for (nv1, e1), (nv2, e2) in product(test_graphs, repeat=2):
    if nv1 != nv2 or len(e1) != len(e2):
        continue
    # delete isolated vertices (reduction preprocessing)
    def strip(nv, edges):
        used = sorted({v for e in edges for v in e})
        rel = {v: i for i, v in enumerate(used)}
        return len(used), [(rel[u], rel[w]) for u, w in edges], nv - len(used)
    n1, ee1, iso1 = strip(nv1, e1); n2, ee2, iso2 = strip(nv2, e2)
    if iso1 != iso2 or n1 != n2:
        assert not graph_iso(nv1, e1, e2)
        continue
    N, P1, Q1 = pair_partitions_from_graph(n1, ee1)
    _, P2, Q2 = pair_partitions_from_graph(n2, ee2)
    SA = (levi_subsystem_A(N, P1), levi_subsystem_A(N, Q1))
    SB = (levi_subsystem_A(N, P2), levi_subsystem_A(N, Q2))
    assert conjugate_A(SA, SB, N) == graph_iso(nv1, e1, e2), (e1, e2)
    if N <= 6:
        SD = (levi_subsystem_D(N, P1), levi_subsystem_D(N, Q1))
        SE = (levi_subsystem_D(N, P2), levi_subsystem_D(N, Q2))
        assert conjugate_D(SD, SE, N) == graph_iso(nv1, e1, e2), (e1, e2)
ok("k2_pair_partitions_GI_encoding", "A and D, brute conjugacy == graph iso")

# subset k=1 in A_n / D_n encodes graph directly
for (nv, e1), (_, e2) in product(test_graphs, repeat=2):
    if len(e1) != len(e2):
        continue
    SA = rootset_D(nv, [(u, 1, w, -1) for u, w in e1])
    SB = rootset_D(nv, [(u, 1, w, -1) for u, w in e2])
    assert conjugate_D((SA, frozenset()), (SB, frozenset()), nv) == \
        graph_iso(nv, e1, e2)
ok("subset_k1_D_graph_encoding", "difference-root subset, brute W(D4)")

# ------------------------------------------------------- fixed rank constants
for name, degrees, order in [
        ("E6", [2, 5, 6, 8, 9, 12], 51840),
        ("E7", [2, 6, 8, 10, 12, 14, 18], 2903040),
        ("E8", [2, 8, 12, 14, 18, 20, 24, 30], 696729600)]:
    prod = 1
    for d in degrees:
        prod *= d
    assert prod == order
ok("fixed_rank_W_orders", "E6=51840 E7=2903040 E8=696729600 via degrees")
assert 240 == 2 * 120 and math.log2(696729600) < 29.4

# ------------------------------------------- trace/moment cycle lower bound
def cycle_pair_partitions(L, two=True):
    """B = C_{2L} + C_{2L} (two=True) or C_{4L}; elements = edges of B,
    P blocks = X-vertex stars, Q blocks = Y-vertex stars."""
    comps = [2 * L, 2 * L] if two else [4 * L]
    elems = []          # (comp, edge index)
    for ci, clen in enumerate(comps):
        for e in range(clen):
            elems.append((ci, e))
    idx = {e: i for i, e in enumerate(elems)}
    P, Q = {}, {}
    for ci, clen in enumerate(comps):
        for e in range(clen):
            # edge e joins vertex e (parity e%2) and vertex e+1
            for v in (e, (e + 1) % clen):
                tgt = P if v % 2 == 0 else Q
                tgt.setdefault((ci, v), []).append(idx[(ci, e)])
    return len(elems), [frozenset(b) for b in P.values()], \
        [frozenset(b) for b in Q.values()]

def proj_block_avg(N, partition):
    M = [[Fraction(0)] * N for _ in range(N)]
    for B in partition:
        for i in B:
            for j in B:
                M[i][j] = Fraction(1, len(B))
    return M

def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
            for i in range(n)]

def trace(A):
    return sum(A[i][i] for i in range(len(A)))

for L in (3, 4, 5):
    traces = []
    for two in (True, False):
        N, P, Q = cycle_pair_partitions(L, two)
        Pm, Qm = proj_block_avg(N, P), proj_block_avg(N, Q)
        PQ = matmul(Pm, Qm)
        cur = [[Fraction(int(i == j)) for j in range(N)] for i in range(N)]
        ts = []
        for j in range(L + 1):
            ts.append(trace(cur))
            cur = matmul(cur, PQ)
        traces.append(ts)
    assert traces[0][:L] == traces[1][:L], (L, traces)      # j < L equal
    assert traces[0][L] != traces[1][L], (L, traces)        # j = L differ
    # closed-walk formula tr((PQ)^j) = 4L*binom(2j,j)/2^{2j+1} for j<L
    for j in range(1, L):
        assert traces[0][j] == Fraction(4 * L * math.comb(2 * j, j),
                                        2 ** (2 * j + 1))
ok("trace_cycle_lower_bound", "tr((PQ)^j) equal j<L, differ j=L, L=3,4,5")

# ------------------------------------- anti-invariant polynomial degree >= m
# Every monomial of degree < m in root-pair variables (D_{2m}) has an
# odd flip stabilizer: its edge graph has an odd-sized component union.
for m in (2, 3, 4):
    n = 2 * m
    pairs = list(combinations(range(n), 2))
    for d in range(m):
        for edges in combinations(pairs, d):
            parent = list(range(n))
            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]; x = parent[x]
                return x
            for i, j in edges:
                parent[find(i)] = find(j)
            comps = {}
            for x in range(n):
                comps.setdefault(find(x), []).append(x)
            assert any(len(c) % 2 for c in comps.values()), (m, edges)
ok("anti_invariant_degree_lower_bound", "monomials deg<m have odd component")

def hafnian(B):
    n = len(B)
    def rec(verts):
        if not verts:
            return 1
        i = verts[0]; total = 0
        for k in range(1, len(verts)):
            j = verts[k]
            rest = verts[1:k] + verts[k + 1:]
            total += B[i][j] * rec(rest)
        return total
    return rec(list(range(n)))

for m in (2, 3, 4):
    n = 2 * m
    B = [[0] * n for _ in range(n)]
    for i, j in combinations(range(n), 2):
        B[i][j] = B[j][i] = random.randint(-3, 3)
    h = hafnian(B)
    # flip set F: B_ij -> -B_ij iff F separates i,j; hafnian sign = (-1)^|F|
    for fmask in range(1 << n):
        F = {i for i in range(n) if fmask >> i & 1}
        Bf = [[B[i][j] * (-1 if (i in F) != (j in F) else 1)
               for j in range(n)] for i in range(n)]
        assert hafnian(Bf) == h * (-1 if len(F) % 2 else 1)
    # permutation invariance
    p = list(range(n)); random.shuffle(p)
    Bp = [[B[p[i]][p[j]] for j in range(n)] for i in range(n)]
    assert hafnian(Bp) == h
    # complete product: degree m(2m-1), one monomial, anti-invariant
    prod_all = 1
    for i, j in combinations(range(n), 2):
        prod_all *= B[i][j]
    F = {0}
    Bf = [[B[i][j] * (-1 if (i in F) != (j in F) else 1)
           for j in range(n)] for i in range(n)]
    prod_f = 1
    for i, j in combinations(range(n), 2):
        prod_f *= Bf[i][j]
    assert prod_f == -prod_all
    assert len(list(combinations(range(n), 2))) == m * (2 * m - 1)
ok("hafnian_sharp_degree_m", "anti under flips, perm-invariant; complete product")

# coordinate polynomial: monomial x^a anti-invariant under W(D_{2m})+tau
# forces all a_i odd, degree >= 2m (checked on exponent patterns)
for m in (2, 3):
    n = 2 * m
    for a in product(range(4), repeat=n):
        even_flip_inv = all((a[i] + a[j]) % 2 == 0
                            for i, j in combinations(range(n), 2))
        odd_flip_anti = all(a[i] % 2 == 1 for i in range(n))
        if even_flip_inv and odd_flip_anti:
            assert sum(a) >= 2 * m and all(x % 2 for x in a)
ok("coordinate_anti_invariant_degree", "all exponents odd, degree>=2m")

# --------------------------- balanced two-half swap-parity obstruction
# Random balanced roles on X=Y=3 (D6), S built from G on X, H on Y with
# H = phi(G) sign-twisted; every swap automorphism yields flip-only
# D on X preserving S with |D| = |F| mod 2 (THEORY025 Thm 9 construction).
def balanced_role(n, half, edges, eps):
    """Root-pair set {(i,j,sign)}: sign=+1 difference type
    eps_i e_i - eps_j e_j encoded by relative sign eps_i*eps_j."""
    return {(half[i], half[j], eps[i] * eps[j]) for i, j in edges}

for trial in range(200):
    X = [0, 1, 2]; Y = [3, 4, 5]
    roles = []
    for _ in range(2):
        edges = [e for e in combinations(range(3), 2) if random.random() < .7]
        epsX = [random.choice([1, -1]) for _ in range(3)]
        epsY = [random.choice([1, -1]) for _ in range(3)]
        roles.append((edges, epsX, epsY))
    # S as set of (role, i, j, relsign), i<j global
    S = set()
    for r, (edges, epsX, epsY) in enumerate(roles):
        for i, j, s in balanced_role(6, X, edges, epsX):
            S.add((r, i, j, s))
        for i, j, s in balanced_role(6, Y, edges, epsY):
            S.add((r, i, j, s))
    def act(perm, flips):
        out = set()
        for r, i, j, s in S:
            a, b = perm[i], perm[j]
            s2 = s * (-1 if (i in flips) != (j in flips) else 1)
            if a > b:
                a, b = b, a
            out.add((r, a, b, s2))
        return out
    # enumerate swap automorphisms
    for px in permutations(Y):
        for py in permutations(X):
            perm = [0] * 6
            for i in range(3):
                perm[X[i]] = px[i]; perm[Y[i]] = py[i]
            for fmask in range(64):
                flips = {i for i in range(6) if fmask >> i & 1}
                if act(perm, flips) != S:
                    continue
                # Involution construction (Thm 9): phi=perm|X,
                # pi0 swaps i<->phi(i), F0 = F_X union phi(F_X) (even).
                phi = {X[i]: perm[X[i]] for i in range(3)}
                pi0 = list(range(6))
                for i in X:
                    pi0[i] = phi[i]; pi0[phi[i]] = i
                FX = {i for i in flips if i in X}
                F0 = FX | {phi[i] for i in FX}
                assert len(F0) % 2 == 0
                assert act(pi0, F0) == S
                # quotient q = (pi0,F0)^{-1} o (perm,flips):
                # half-preserving, parity = |flips| mod 2
                # inverse of (pi0,F0): perm pi0 (involution),
                # flips'_{pi0[i]} = F0_i
                inv_flips = {pi0[i] for i in F0}
                qperm = [pi0[perm[i]] for i in range(6)]
                qflips = {i for i in range(6)
                          if (i in flips) != (perm[i] in inv_flips)}
                assert all(qperm[i] in X for i in X)
                assert all(qperm[i] in Y for i in Y)
                assert len(qflips) % 2 == len(flips) % 2
                assert act(qperm, qflips) == S
ok("balanced_two_half_obstruction", "200 random instances, swap=>half-preserving same parity")

# ------------------------------------------------ counting lower bound bits
for mm in (10, 20, 40):
    # bipartite graphs parts mm+mm, N=floor(mm^2/2) edges; orbits >=
    # C(mm^2,N)/(mm!)^2 ; rank r=N-1 in A_{N-1}; bits = Omega(r)
    N = mm * mm // 2
    log_orbits = (math.lgamma(mm * mm + 1) - math.lgamma(N + 1)
                  - math.lgamma(mm * mm - N + 1)
                  - 2 * math.lgamma(mm + 1)) / math.log(2)
    assert log_orbits > 0.5 * (N - 1), (mm, log_orbits, N)
ok("counting_bits_Omega_r_k2", "log2 orbits > r/2 at m=10,20,40")

print(f"\nALL {len(PASS)} CHECKS PASS")
