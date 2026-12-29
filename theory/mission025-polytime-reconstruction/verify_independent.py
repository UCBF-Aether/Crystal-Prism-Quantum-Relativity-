#!/usr/bin/env python3
"""Mission 025 independent verifier. Fresh implementations (no import of
theory/ or search/ code): exact integer/Fraction arithmetic, brute-force
Weyl-group conjugacy in small rank, identity reconstruction for the
k=1 / k=2 / fixed-rank / degree / chirality claims, and cross-checks of
the search arm's published numbers against its JSON results."""
import itertools, json, math, pathlib, random
from collections import Counter
from fractions import Fraction

HERE = pathlib.Path(__file__).parent
rng = random.Random(25025)
PASS = []
def check(name, cond, detail=""):
    assert cond, f"FAIL {name} {detail}"
    PASS.append(name); print(f"PASS {name} {detail}")

# ---------- root systems in coordinates ----------
def roots_A(n):  # A_n, coords n+1, root = (i,j) meaning e_i-e_j, i!=j
    return [(i, j) for i in range(n + 1) for j in range(n + 1) if i != j]
def roots_D(n):  # root = (i,j,si,sj), i<j, si*e_i+sj*e_j
    return [(i, j, si, sj) for i in range(n) for j in range(i + 1, n)
            for si in (1, -1) for sj in (1, -1)]
def act_D(root, pi, F):
    i, j, si, sj = root
    a, b = pi[i], pi[j]
    sa = si * (-1 if i in F else 1); sb = sj * (-1 if j in F else 1)
    return (a, b, sa, sb) if a < b else (b, a, sb, sa)
def signed_perms(n, even_only=False):
    for pi in itertools.permutations(range(n)):
        for mask in range(1 << n):
            F = {i for i in range(n) if mask >> i & 1}
            if even_only and len(F) % 2: continue
            yield pi, F
def conj_D(S, T, n, even_only=True):
    S, T = set(S), set(T)
    return any({act_D(r, pi, F) for r in S} == T
               for pi, F in signed_perms(n, even_only))

# ---------- k=1, type A: partitions ----------
def levi_A(partition):
    return {(i, j) for b in partition for i in b for j in b if i != j}
def partitions_of(s):
    s = list(s)
    if not s: yield []; return
    first, rest = s[0], s[1:]
    for p in partitions_of(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p
parts5 = list(partitions_of(range(5)))
inv = lambda p: tuple(sorted((len(b) for b in p), reverse=True))
# brute conjugacy in S5 for every pair of partitions of a 5-set
ok = True
for p, q in itertools.product(parts5, repeat=2):
    brute = any({(pi[i], pi[j]) for i, j in levi_A(p)} == levi_A(q)
                for pi in itertools.permutations(range(5)))
    ok &= (brute == (inv(p) == inv(q)))
check("k1_A_partition_invariant", ok, f"partitions={len(parts5)} pairs={len(parts5)**2}")

# ---------- k=1, type D: block invariant read off the root set ----------
def invariant_D(S, n):
    S = set(S); adj = {i: set() for i in range(n)}
    for i, j, si, sj in S: adj[i].add(j); adj[j].add(i)
    seen, blocks = set(), []
    for i in range(n):
        if i in seen or not adj[i]: continue
        comp, stack = set(), [i]
        while stack:
            x = stack.pop()
            if x in comp: continue
            comp.add(x); stack += list(adj[x] - comp)
        seen |= comp; s = len(comp)
        cnt = sum(1 for r in S if r[0] in comp)
        kind = "D" if cnt == 2 * s * (s - 1) else "L"
        assert cnt in (2 * s * (s - 1), s * (s - 1)), (comp, cnt)
        eps = None
        if kind == "L":
            ref = min(comp); eps = {ref: 1}
            for j in comp - {ref}:
                # occurring pair type between ref,j determines eps_j
                types = {(si, sj) for (a, b, si, sj) in S if {a, b} == {ref, j}}
                # root +-(eps_ref e_ref - eps_j e_j): si*sj = -eps_ref*eps_j (ordered a<b care)
                a, b = min(ref, j), max(ref, j)
                prod = next(si * sj for (x, y, si, sj) in S if (x, y) == (a, b))
                eps[j] = -prod * eps[ref] if a == ref else -prod * eps[ref]
        blocks.append((kind, s, eps))
    unused = n - sum(s for _, s, _ in blocks)
    split_type = unused == 0 and all(k == "L" and s % 2 == 0 for k, s, _ in blocks)
    p = None
    if split_type:
        p = 1
        for _, _, eps in blocks:
            for v in eps.values(): p *= v
    return (tuple(sorted((k, s) for k, s, _ in blocks)), unused, p)
def subsystem_D(blocks, n):
    """blocks: list of (kind, coords, eps dict or None)"""
    S = set()
    for kind, coords, eps in blocks:
        for i, j in itertools.combinations(sorted(coords), 2):
            if kind == "D":
                for si in (1, -1):
                    for sj in (1, -1): S.add((i, j, si, sj))
            else:
                S.add((i, j, eps[i], -eps[j])); S.add((i, j, -eps[i], eps[j]))
    return S
def random_subsystem_D(n):
    coords = list(range(n)); rng.shuffle(coords); blocks = []; i = 0
    while i < n:
        if rng.random() < 0.25 or i == n - 1: i += 1; continue  # unused
        s = rng.randint(2, n - i); comp = coords[i:i + s]; i += s
        kind = rng.choice("DL")
        eps = {c: rng.choice((1, -1)) for c in comp} if kind == "L" else None
        blocks.append((kind, comp, eps))
    return subsystem_D(blocks, n)
ok = True; trials = 0
for _ in range(60):
    S, T = random_subsystem_D(6), random_subsystem_D(6); trials += 1
    ok &= (conj_D(S, T, 6) == (invariant_D(S, 6) == invariant_D(T, 6)))
check("k1_D_block_invariant_vs_brute_W", ok, f"random pairs D6={trials}")

# Dynkin type insufficient in D4 (both examples brute non-conjugate)
d2 = subsystem_D([("D", [0, 1], None)], 4)
two_a1 = subsystem_D([("L", [0, 1], {0: 1, 1: 1}), ("L", [2, 3], {2: 1, 3: 1})], 4)
d3 = subsystem_D([("D", [0, 1, 2], None)], 4)
levi_a3 = subsystem_D([("L", [0, 1, 2, 3], {i: 1 for i in range(4)})], 4)
check("k1_D4_dynkin_type_insufficient",
      not conj_D(d2, two_a1, 4) and not conj_D(d3, levi_a3, 4)
      and invariant_D(d2, 4) != invariant_D(two_a1, 4)
      and invariant_D(d3, 4) != invariant_D(levi_a3, 4),
      "A1+A1: D2-block vs two Levi A1; A3: D3-block vs Levi A3")

# D6 split parity: A5 a vs b brute non-conjugate under W, conjugate under odd flip
a5a = subsystem_D([("L", list(range(6)), {i: 1 for i in range(6)})], 6)
eps_b = {i: 1 for i in range(6)}; eps_b[5] = -1
a5b = subsystem_D([("L", list(range(6)), eps_b)], 6)
check("k1_D6_split_parity_brute",
      invariant_D(a5a, 6)[2] == 1 and invariant_D(a5b, 6)[2] == -1
      and not conj_D(a5a, a5b, 6) and conj_D(a5a, a5b, 6, even_only=False),
      "|W(D6)|=23040 brute")

# ---------- k=2 encoding: pair of partitions = incidence bipartite graph ----------
def encode_graph(G, nverts):
    """Delete isolates (counted), pad triangles to N>=4; return (P,Q,N,iso)."""
    edges = sorted(G); deg = Counter()
    for u, v in edges: deg[u] += 1; deg[v] += 1
    iso = nverts - len(deg)
    verts = sorted(deg); relabel = {v: i for i, v in enumerate(verts)}
    edges = [(relabel[u], relabel[v]) for u, v in edges]; nv = len(verts)
    while 2 * len(edges) < 4:
        edges += [(nv, nv + 1), (nv + 1, nv + 2), (nv, nv + 2)]; nv += 3
    incid = [(v, ei) for ei, (u, w) in enumerate(edges) for v in (u, w)]
    idx = {x: i for i, x in enumerate(incid)}
    P = [[idx[(v, ei)] for ei, e in enumerate(edges) if v in e] for v in range(nv)]
    Q = [[idx[(u, ei)], idx[(w, ei)]] for ei, (u, w) in enumerate(edges)]
    return P, Q, len(incid), iso
def recover_partition(S_roots_A, N):
    adj = {i: set() for i in range(N)}
    for i, j in S_roots_A: adj[i].add(j); adj[j].add(i)
    seen, blocks = set(), []
    for i in range(N):
        if i in seen: continue
        comp, stack = set(), [i]
        while stack:
            x = stack.pop()
            if x in comp: continue
            comp.add(x); stack += list(adj[x] - comp)
        seen |= comp; blocks.append(sorted(comp))
    return sorted(blocks)
def graph_iso(G, H, n):
    G, H = {tuple(sorted(e)) for e in G}, {tuple(sorted(e)) for e in H}
    return any({tuple(sorted((pi[u], pi[v]))) for u, v in G} == H
               for pi in itertools.permutations(range(n)))
def pair_conj_A(P1, Q1, P2, Q2, N):
    S1, T1, S2, T2 = levi_A(P1), levi_A(P2), levi_A(Q1), levi_A(Q2)
    return any({(pi[i], pi[j]) for i, j in S1} == T1 and
               {(pi[i], pi[j]) for i, j in S2} == T2
               for pi in itertools.permutations(range(N)))
curated = [  # (G, H, nverts) small enough for brute incidence permutations
    ({(0, 1), (1, 2)}, {(0, 1), (0, 2)}, 3),
    ({(0, 1), (1, 2), (2, 3)}, {(0, 1), (1, 2), (0, 3)}, 4),      # P4 vs star-ish
    ({(0, 1), (2, 3)}, {(0, 1), (1, 2)}, 5),                      # isolates differ in structure
    ({(0, 1), (1, 2), (0, 2)}, {(0, 1), (1, 2), (2, 3)}, 4),      # triangle+iso vs P4
    (set(), {(0, 1)}, 3),
    ({(0, 1)}, {(0, 2)}, 3),
]
ok = True
for G, H, n in curated:
    P1, Q1, N1, iso1 = encode_graph(G, n); P2, Q2, N2, iso2 = encode_graph(H, n)
    assert recover_partition(levi_A(P1), N1) == sorted([sorted(b) for b in P1])
    assert recover_partition(levi_A(Q1), N1) == sorted([sorted(b) for b in Q1])
    conj = (iso1 == iso2 and N1 == N2 and pair_conj_A(P1, Q1, P2, Q2, N1))
    ok &= (conj == graph_iso(G, H, n))
check("k2_pair_partition_encoding_A", ok, f"curated graph pairs={len(curated)} recovery exact")

# D version: signed-Levi pair, brute signed permutations (N=6)
def levi_D(partition, N):
    return subsystem_D([("L", b, {c: 1 for c in b}) for b in partition if len(b) >= 2], N)
G = {(0, 1), (1, 2), (2, 0)}; H = {(0, 1), (1, 2), (2, 3)}
P1, Q1, N1, _ = encode_graph(G, 4); P2, Q2, N2, _ = encode_graph(H, 4)
def pair_conj_D(P1, Q1, P2, Q2, N):
    S1, T1, S2, T2 = levi_D(P1, N), levi_D(P2, N), levi_D(Q1, N), levi_D(Q2, N)
    return any({act_D(r, pi, F) for r in S1} == T1 and
               {act_D(r, pi, F) for r in S2} == T2
               for pi, F in signed_perms(N, even_only=True))
check("k2_pair_partition_encoding_D",
      N1 == N2 == 6 and not pair_conj_D(P1, Q1, P2, Q2, 6)
      and pair_conj_D(P1, Q1, P1, Q1, 6) and not graph_iso(G, H, 4),
      "triangle+iso vs P4 in D6, brute W")

# k=1 subsets GI encoding in D4 (difference roots)
def subset_D(G):
    return {(min(u, v), max(u, v), 1, -1) for u, v in G} | \
           {(min(u, v), max(u, v), -1, 1) for u, v in G}
ok = True
graphs4 = [{(0, 1), (1, 2), (2, 3)}, {(0, 1), (0, 2), (0, 3)},
           {(0, 1), (2, 3)}, {(0, 1), (1, 2), (0, 2)}]
for G, H in itertools.product(graphs4, repeat=2):
    ok &= (conj_D(subset_D(G), subset_D(H), 4) == graph_iso(G, H, 4))
check("subset_k1_D_encoding", ok, "4 graphs on 4 vertices, all pairs")

# ---------- fixed rank: color compression ----------
def canonical_coloring(tuple_masks, roots, group_actions):
    """tuple_masks: k sets of roots; group_actions: perms of root indices."""
    color = [tuple(1 if r in m else 0 for m in tuple_masks) for r in roots]
    return min(tuple(color[p[i]] for i in range(len(roots))) for p in group_actions)
roots4 = roots_D(4); ridx = {r: i for i, r in enumerate(roots4)}
actions = []
for pi, F in signed_perms(4, even_only=True):
    actions.append([ridx[act_D(r, pi, F)] for r in roots4])
ok = True
for _ in range(30):
    def rand_tuple():
        return [set(rng.sample(roots4, rng.randint(0, 10))) for _ in range(5)]
    S, T = rand_tuple(), rand_tuple()
    brute = any(all({act_D(r, pi, F) for r in S[k]} == T[k] for k in range(5))
                for pi, F in signed_perms(4, even_only=True))
    ok &= (brute == (canonical_coloring(S, roots4, actions) ==
                      canonical_coloring(T, roots4, actions)))
check("fixed_rank_color_compression", ok, "D4 k=5 random subset tuples vs brute W")
deg = {"E6": [2, 5, 6, 8, 9, 12], "E7": [2, 6, 8, 10, 12, 14, 18],
       "E8": [2, 8, 12, 14, 18, 20, 24, 30]}
orders = {k: math.prod(v) for k, v in deg.items()}
check("fixed_rank_W_orders", orders == {"E6": 51840, "E7": 2903040, "E8": 696729600},
      str(orders))

# ---------- trace-word degree lower bound (exact Fractions) ----------
def cycle_pair(L):
    def encode(cycles):
        edges, X, Y = [], {}, {}
        for ci, cyc in enumerate(cycles):
            for i in range(cyc):
                a, b = (ci, i), (ci, (i + 1) % cyc)
                x, y = (a, b) if i % 2 == 0 else (b, a)
                e = len(edges); edges.append((x, y))
                X.setdefault(x, []).append(e); Y.setdefault(y, []).append(e)
        return len(edges), list(X.values()), list(Y.values())
    return encode([2 * L, 2 * L]), encode([4 * L])
def averaging(blocks, N):
    M = [[Fraction(0)] * N for _ in range(N)]
    for b in blocks:
        for i in b:
            for j in b: M[i][j] = Fraction(1, len(b))
    return M
def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
def trace(A): return sum(A[i][i] for i in range(len(A)))
ok = True
for L in range(2, 7):
    (N, P, Q), (N2, P2, Q2) = cycle_pair(L)
    A = matmul(averaging(P, N), averaging(Q, N))
    B = matmul(averaging(P2, N2), averaging(Q2, N2))
    Aj, Bj = A, B
    for j in range(1, L + 1):
        if j > 1: Aj, Bj = matmul(Aj, A), matmul(Bj, B)
        if j < L:
            ok &= trace(Aj) == trace(Bj)
            ok &= trace(Aj) == Fraction(4 * L * math.comb(2 * j, j), 2 ** (2 * j + 1))
        else:
            ok &= trace(Aj) > trace(Bj)
check("trace_cycle_lower_bound", ok, "tr((PQ)^j) equal j<L, differ j=L, L=2..6, walk formula exact")

# L5 projection profile collides on the same cycle pair (scope boundary)
def l5_profile(N, P, Q):
    def proj(blocks, a, b):
        v = [Fraction(0)] * N; v[a] += 1; v[b] -= 1
        for bl in blocks:
            m = sum(v[i] for i in bl) / len(bl)
            for i in bl: v[i] -= m
        return v
    bid = lambda blocks: {a: i for i, bl in enumerate(blocks) for a in bl}
    bp, bq = bid(P), bid(Q); prof = Counter()
    for a in range(N):
        for b in range(N):
            if a == b: continue
            p, q = proj(P, a, b), proj(Q, a, b)
            prof[(bp[a] == bp[b], bq[a] == bq[b], sum(x * x for x in p),
                  sum(x * x for x in q), sum(x * y for x, y in zip(p, q)))] += 1
    return prof
ok = all(l5_profile(*cycle_pair(L)[0]) == l5_profile(*cycle_pair(L)[1])
         for L in (3, 4, 5))
check("L5_cycle_counterexample", ok,
      "L5 identical on C_{2L}+C_{2L} vs C_{4L} pairs, L=3,4,5 (A11,A15,A19): L5 not general-complete")

# ---------- anti-invariant degree ----------
def monomial_anti_average(monomial, n):
    """monomial: tuple of (i,j,sign) variables y_{ij}^{sign}; average over flip
    group with character (-1)^|F|; return dict monomial->Fraction."""
    out = Counter()
    for mask in range(1 << n):
        F = {i for i in range(n) if mask >> i & 1}
        img = tuple(sorted((i, j, -s if (i in F) != (j in F) else s)
                           for i, j, s in monomial))
        out[img] += Fraction(-1 if len(F) % 2 else 1, 1 << n)
    return {k: v for k, v in out.items() if v}
pairs6 = [(i, j) for i in range(6) for j in range(i + 1, 6)]
ok = True
for d in (1, 2):  # m=3, degree < m
    for combo in itertools.combinations_with_replacement(pairs6, d):
        for signs in itertools.product((1, -1), repeat=d):
            mon = tuple((i, j, s) for (i, j), s in zip(combo, signs))
            ok &= monomial_anti_average(mon, 6) == {}
matching = ((0, 1, 1), (2, 3, 1), (4, 5, 1))
ok &= monomial_anti_average(matching, 6) != {}
check("anti_invariant_degree_lower_bound", ok,
      "m=3: every monomial deg<3 has zero anti-invariant average; matching deg3 nonzero")
def hafnian(B, idx):
    if not idx: return 1
    i, rest, total = idx[0], idx[1:], 0
    for t, j in enumerate(rest):
        total += B[i][j] * hafnian(B, rest[:t] + rest[t + 1:])
    return total
ok = True
for m in (3, 4):
    n = 2 * m
    B = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n): B[i][j] = B[j][i] = rng.randint(-3, 3)
    h = hafnian(B, list(range(n)))
    for mask in range(1 << n):  # flip F: B_ij -> -B_ij iff F separates i,j
        F = {i for i in range(n) if mask >> i & 1}
        Bf = [[B[i][j] * (-1 if (i in F) != (j in F) else 1) for j in range(n)]
              for i in range(n)]
        ok &= hafnian(Bf, list(range(n))) == (-1 if len(F) % 2 else 1) * h
    # complete product parity
    for mask in range(1 << n):
        F = {i for i in range(n) if mask >> i & 1}
        sep = sum(1 for i, j in itertools.combinations(range(n), 2)
                  if (i in F) != (j in F))
        ok &= sep % 2 == len(F) % 2
check("hafnian_and_complete_product", ok, "haf anti-invariant all flips m=3,4; product parity identity")
ok = True
for exps in itertools.product(range(4), repeat=6):
    pair_flip_invariant = all((exps[i] + exps[j]) % 2 == 0
                              for i, j in itertools.combinations(range(6), 2))
    single_flip_anti = all(e % 2 == 1 for e in exps)
    if pair_flip_invariant and single_flip_anti:
        ok &= sum(exps) >= 6
check("coordinate_anti_invariant_degree", ok, "all exponents odd => degree>=2m (m=3 enumerated)")

# ---------- balanced two-half obstruction (brute stabilizers) ----------
def balanced_role(half, edges, eps):
    S = set()
    for i, j in edges:
        a, b = min(i, j), max(i, j)
        S.add((a, b, eps[a], -eps[b])); S.add((a, b, -eps[a], eps[b]))
    return S
ok = True; swaps_seen = 0
for trial in range(40):
    X, Y = [0, 1, 2], [3, 4, 5]
    roles = []
    for _ in range(2):
        ex = [(i, j) for i, j in itertools.combinations(X, 2) if rng.random() < 0.7]
        ey = [(i + 3, j + 3) for i, j in ex]
        epsx = {i: rng.choice((1, -1)) for i in X}
        epsy = {i + 3: epsx[i] for i in X}
        roles.append(balanced_role(X, ex, epsx) | balanced_role(Y, ey, epsy))
    stab = [(pi, F) for pi, F in signed_perms(6, even_only=False)
            if all({act_D(r, pi, F) for r in S} == S for S in roles)]
    # reconstruct the proof step: from any swap automorphism (pi,F) build the
    # involutive swap (pi0,F0), F0 = F_X u pi(F_X), |F0| even, preserving S;
    # quotient is half-preserving with the same flip parity as (pi,F).
    for pi, F in stab:
        if not all(pi[i] >= 3 for i in X): continue
        swaps_seen += 1
        phi = {i: pi[i] for i in X}
        pi0 = [0] * 6
        for i in X: pi0[i] = phi[i]; pi0[phi[i]] = i
        F0 = {i for i in X if i in F} | {phi[i] for i in X if i in F}
        ok &= len(F0) % 2 == 0
        ok &= all({act_D(r, tuple(pi0), F0) for r in S} == S for S in roles)
        # quotient parity: |F| + |F0| = |F| (mod 2), and pi0^{-1} pi preserves halves
        quot_pi = tuple(pi0[pi[i]] for i in range(6))
        ok &= all(quot_pi[i] < 3 for i in X)
check("balanced_two_half_obstruction", ok and swaps_seen > 0,
      f"40 random balanced instances, involutive-swap construction verified on {swaps_seen} swap automorphisms")

# ---------- bounded block degree bound ----------
ok = True
for b in (2, 3, 4, 6):
    n = 2 * b
    S = subsystem_D([("D", list(range(b)), None),
                     ("L", list(range(b, 2 * b)), {i: 1 for i in range(b, 2 * b)})], n)
    for i in range(n):
        for sigma in (1, -1):
            deg_i = sum(1 for (a, c, sa, sc) in S
                        if (a == i and sa == sigma) or (c == i and sc == sigma))
            ok &= deg_i <= 2 * (b - 1)
check("bounded_block_degree_bound", ok, "root-node incidence per (i,sigma) <= 2(b-1), b=2,3,4,6")

# ---------- counting bound ----------
ok = True
for m in (10, 20, 40):
    N = m * m // 2; r = N - 1
    log_orbits = (math.lgamma(m * m - m + 1) - math.lgamma(N - m + 1)
                  - math.lgamma(m * m - N + 1)) / math.log(2) - 2 * math.lgamma(m + 1) / math.log(2)
    ok &= log_orbits > r / 2
check("counting_bits_Omega_r_k2", ok, "log2 orbits > r/2 at m=10,20,40")

# ---------- search arm numbers cross-checked from JSON ----------
summary = json.loads((HERE / "search/summary_results.json").read_text())
dom = summary["domain"]; pooled = summary["k2_pooled_collision_pairs"]
aut = summary["autcheck_pooled_k2"]; chir = summary["chirality"]
check("search_domain_counts",
      dom == {"systems": ["A2", "A3", "A4", "A5", "A6", "D4", "D5", "D6", "E6"],
              "k2_configs": 1689, "k2_states": 32811834, "k2_orbits": 9085,
              "k1_orbits": 101, "skipped_configs": 0}, str(dom))
check("search_L5_collisions",
      all(pooled[s]["L5_projprof"] == 0 for s in ("A2", "A3", "A4", "A5", "A6", "D5", "E6"))
      and pooled["D4"]["L5_projprof"] == 231 and pooled["D6"]["L5_projprof"] == 960
      and aut["D4"]["L5_projprof"]["aut_explained_pairs"] == 231
      and aut["D6"]["L5_projprof"]["aut_explained_pairs"] == 960,
      "L5 pooled: 0 outside D4/D6; D4 231/231, D6 960/960 Aut-explained")
check("search_weaker_candidates_fail",
      pooled["A4"]["L2_intertype"] == 4 and pooled["A5"]["L4_step2"] == 2
      and aut["A5"]["L4_step2"]["unexplained_pairs"] == 2
      and pooled["D6"]["L6_wl"] == 986
      and aut["D6"]["L6_wl"]["unexplained_pairs"] == 26
      and pooled["E6"]["Pmom_full"] == 1316 and pooled["A6"]["Pmom_full"] == 128,
      "L2 first fail A4; L4 non-Aut A5; WL 26 unexplained D6; Pmom_full collides")
check("search_moment_saturation",
      all(pooled[s]["Emom2"] == pooled[s]["Emom3"] == pooled[s]["Emom4"]
          for s in pooled)
      and pooled["E6"]["Emom4"] == 298 and pooled["D6"]["Pmom3"] == 6521,
      "Emom2=Emom3=Emom4 every system, still colliding")
check("search_chirality_k_le_2",
      chir["D4"]["k2_outer_invariant_split_orbits"] == 18
      and chir["D6"]["k2_outer_invariant_split_orbits"] == 636
      and all(chir[s]["k2_outer_invariant_split_orbits"] == 0
              for s in ("A4", "A5", "A6", "D5", "E6")),
      "split orbits D4 18/96, D6 636/3078, zero A4/A5/A6/D5/E6 (scoped universe)")
fb = summary["framebench_k2"]
check("search_framebench_fixed_rank",
      fb["E8"]["encoding_bits"] == 240 * (2 + 3 * 8)
      and fb["E6"]["encoding_bits"] == 72 * (2 + 3 * 6)
      and abs(fb["E8"]["naive_minframe_s_extrapolated"] - 475816.341) < 1,
      "bits=|Phi|(k+3r) k=2; E8 naive extrap ~475,816 s")
ver = json.loads((HERE / "search/verify_results.json").read_text())
check("search_collisions_reverified",
      ver["collisions_verified"] == "677/677"
      and ver["split_examples_verified"] == "29/29"
      and ver["split_genuine"] == 28 and ver["failures"] == [], str(ver))

print(f"\nALL {len(PASS)} CHECKS PASS")
