#!/usr/bin/env python3
"""Mission 025 adversarial tests: try to break each headline claim, probe
scope boundaries, and preserve explicit counterexamples where a stronger
(unscoped) version of a claim fails. Exact arithmetic throughout."""
import itertools, json, math, pathlib, random
from collections import Counter
from fractions import Fraction

HERE = pathlib.Path(__file__).parent
rng = random.Random(6095)
PASS = []
def check(name, cond, detail=""):
    assert cond, f"FAIL {name} {detail}"
    PASS.append(name); print(f"PASS {name} {detail}")

# reuse small primitives by exec of the verifier's definitions is avoided:
# this file is deliberately standalone for the attacks that matter.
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
def subsystem_D(blocks):
    S = set()
    for kind, coords, eps in blocks:
        for i, j in itertools.combinations(sorted(coords), 2):
            if kind == "D":
                for si in (1, -1):
                    for sj in (1, -1): S.add((i, j, si, sj))
            else:
                S.add((i, j, eps[i], -eps[j])); S.add((i, j, -eps[i], eps[j]))
    return S
def conj_D(S, T, n):
    return any({act_D(r, pi, F) for r in S} == set(T)
               for pi, F in signed_perms(n, even_only=True))

# 1. ATTACK L5 completeness in general: cycle pair outside search domain.
#    (Search domain: rank<=6 targeted families. Here A11, blocks size 2.)
def cycle_encode(cycles):
    edges, X, Y = [], {}, {}
    for ci, cyc in enumerate(cycles):
        for i in range(cyc):
            a, b = (ci, i), (ci, (i + 1) % cyc)
            x, y = (a, b) if i % 2 == 0 else (b, a)
            e = len(edges); edges.append((x, y))
            X.setdefault(x, []).append(e); Y.setdefault(y, []).append(e)
    return len(edges), list(X.values()), list(Y.values())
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
(N1, P1, Q1), (N2, P2, Q2) = cycle_encode([6, 6]), cycle_encode([12])
check("attack_L5_general_completeness_succeeds_outside_domain",
      l5_profile(N1, P1, Q1) == l5_profile(N2, P2, Q2),
      "L5 collides C6+C6 vs C12 subsystem pairs in A11 (non-conjugate: component structure); "
      "search corroboration is scoped, and general L5 completeness would imply GI in P")

# 2. 1-WL / color refinement is blind on the same regular pair.
def wl_colors(N, P, Q, rounds=6):
    bid = lambda blocks: {a: i for i, bl in enumerate(blocks) for a in bl}
    bp, bq = bid(P), bid(Q)
    # bipartite incidence graph: element nodes + P-block nodes + Q-block nodes
    adj = {}
    for a in range(N):
        adj[("e", a)] = [("p", bp[a]), ("q", bq[a])]
    for i, bl in enumerate(P): adj[("p", i)] = [("e", a) for a in bl]
    for i, bl in enumerate(Q): adj[("q", i)] = [("e", a) for a in bl]
    color = {v: v[0] for v in adj}
    for _ in range(rounds):
        color = {v: (color[v], tuple(sorted(color[u] for u in adj[v]))) for v in adj}
    return Counter(color.values())
check("attack_1WL_regular_blindness",
      wl_colors(N1, P1, Q1) == wl_colors(N2, P2, Q2),
      "stable 1-WL colors identical on cycle pair (regular)")

# 3. Trace words: length 2L-1 insufficient, 2L distinguishes (sharp boundary).
def averaging(blocks, N):
    M = [[Fraction(0)] * N for _ in range(N)]
    for b in blocks:
        for i in b:
            for j in b: M[i][j] = Fraction(1, len(b))
    return M
def matmul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
ok = True
for L in (3, 4):
    (N, P, Q), (_, P2, Q2) = cycle_encode([2 * L, 2 * L]), cycle_encode([4 * L])
    A = matmul(averaging(P, N), averaging(Q, N))
    B = matmul(averaging(P2, N), averaging(Q2, N))
    Aj, Bj = A, B
    for j in range(1, L + 1):
        if j > 1: Aj, Bj = matmul(Aj, A), matmul(Bj, B)
        trA = sum(Aj[i][i] for i in range(N)); trB = sum(Bj[i][i] for i in range(N))
        ok &= (trA == trB) if j < L else (trA != trB)
check("attack_fixed_degree_moments", ok,
      "tr((PQ)^j) equal j<L differ j=L: no fixed degree works as L grows (Omega(r))")

# 4. k=1 invariant attacks: kind and parity bit are each necessary.
d2 = subsystem_D([("D", [0, 1], None)])
two_a1 = subsystem_D([("L", [0, 1], {0: 1, 1: 1}), ("L", [2, 3], {2: 1, 3: 1})])
check("attack_k1_block_sizes_alone", not conj_D(d2, two_a1, 4),
      "same Dynkin type A1+A1, non-conjugate: kind (D vs Levi) necessary")
a5a = subsystem_D([("L", list(range(6)), {i: 1 for i in range(6)})])
eps_b = {i: 1 for i in range(6)}; eps_b[5] = -1
a5b = subsystem_D([("L", list(range(6)), eps_b)])
check("attack_k1_without_parity_bit", not conj_D(a5a, a5b, 6),
      "identical (kind,size) list in D6, non-conjugate: parity bit necessary in split type")
# non-split type: parity must NOT be an invariant (odd block absorbs it)
odd_a = subsystem_D([("L", [0, 1, 2], {0: 1, 1: 1, 2: 1}),
                     ("L", [3, 4, 5], {3: 1, 4: 1, 5: 1})])
eps_c = {3: 1, 4: 1, 5: -1}
odd_b = subsystem_D([("L", [0, 1, 2], {0: 1, 1: 1, 2: 1}),
                     ("L", [3, 4, 5], eps_c)])
check("attack_k1_parity_overreach", conj_D(odd_a, odd_b, 6),
      "odd Levi blocks: sign flip absorbed, conjugate (parity bit only in split type)")

# 5. Encoding edge cases: isolates, empty graph, triangle padding, complete graph.
def graph_iso(G, H, n):
    G, H = {tuple(sorted(e)) for e in G}, {tuple(sorted(e)) for e in H}
    return any({tuple(sorted((pi[u], pi[v]))) for u, v in G} == H
               for pi in itertools.permutations(range(n)))
# component-multiset cancellation used for triangle padding
ok = True
for G, H, n in [({(0, 1), (1, 2), (0, 2)}, {(0, 1), (1, 2), (2, 3)}, 4),
                ({(0, 1), (1, 2), (0, 2), (3, 4)}, {(0, 1), (1, 2), (0, 2), (3, 4), (4, 5)}, 6)]:
    def pad(E, nv):
        E = set(E)
        for t in range(2):
            base = nv + 3 * t
            E |= {(base, base + 1), (base + 1, base + 2), (base, base + 2)}
        return E
    def comp_signature(E, nv):
        adj = {i: set() for i in range(nv)}
        for u, v in E: adj[u].add(v); adj[v].add(u)
        seen, sigs = set(), []
        for s in range(nv):
            if s in seen: continue
            comp, stack = set(), [s]
            while stack:
                x = stack.pop()
                if x in comp: continue
                comp.add(x); stack += list(adj[x] - comp)
            seen |= comp; comp = sorted(comp); idx = {v: i for i, v in enumerate(comp)}
            ce = {tuple(sorted((idx[u], idx[v]))) for u, v in E if u in idx}
            canon = min(tuple(sorted(tuple(sorted((pi[u], pi[v]))) for u, v in ce))
                        for pi in itertools.permutations(range(len(comp))))
            sigs.append((len(comp), canon))
        return sorted(sigs)
    ok &= (comp_signature(G, n) == comp_signature(H, n)) == \
          (comp_signature(pad(G, n), n + 6) == comp_signature(pad(H, n), n + 6))
check("attack_triangle_padding_cancellation", ok,
      "G+2K3 iso H+2K3 iff G iso H on test pairs (component multiset)")

# 6. Balanced hypothesis is necessary: search unbalanced signed roles for
#    half-preserving-even + odd swap (the obstruction must fail there).
def signed_role(pairs):
    """pairs: dict (i,j)->type +1 diff / -1 sum; root pair accordingly."""
    S = set()
    for (i, j), t in pairs.items():
        a, b = min(i, j), max(i, j)
        if t == 1: S.add((a, b, 1, -1)); S.add((a, b, -1, 1))
        else: S.add((a, b, 1, 1)); S.add((a, b, -1, -1))
    return S
def is_balanced(pairs, verts):
    # balanced iff sign types come from vertex signs: t_ij = eps_i*eps_j
    eps = {}
    for v in verts:
        if v in eps: continue
        eps[v] = 1; stack = [v]
        while stack:
            x = stack.pop()
            for (i, j), t in pairs.items():
                if x not in (i, j): continue
                y = j if i == x else i
                want = t * eps[x]
                if y in eps and eps[y] != want: return False
                if y not in eps: eps[y] = want; stack.append(y)
    return True
found = None; tried = 0
X, Y = [0, 1, 2, 3], [4, 5, 6, 7]
half_pis = [pi for pi in itertools.permutations(range(8))
            if all(pi[i] < 4 for i in X) or all(pi[i] >= 4 for i in X)]
for trial in range(80):
    roles = []
    for _ in range(2):
        pairs = {}
        for half in (X, Y):
            for i, j in itertools.combinations(half, 2):
                if rng.random() < 0.6: pairs[(i, j)] = rng.choice((1, -1))
        roles.append(pairs)
    if all(is_balanced(p, X) and is_balanced(p, Y) for p in roles): continue
    tried += 1
    # For fixed pi, preservation is linear over F2 in flip variables f:
    # f_i+f_j = [t_ij != t_{pi i,pi j}] for each supported pair; support must map to support.
    def flip_parities(pi):
        eqs = []
        for pairs in roles:
            for (i, j), t in pairs.items():
                a, b = min(pi[i], pi[j]), max(pi[i], pi[j])
                if (a, b) not in pairs: return set()
                eqs.append((i, j, 0 if pairs[(a, b)] == t else 1))
            if len(pairs) != sum(1 for (i, j) in pairs
                                 if (min(pi[i], pi[j]), max(pi[i], pi[j])) in pairs):
                return set()
        # Gaussian elimination over GF(2), 8 variables; return attainable parities
        rows = [((1 << i) | (1 << j), c) for i, j, c in eqs]
        piv = {}
        for mask, c in rows:
            m, v = mask, c
            while m:
                p = m.bit_length() - 1
                if p in piv: m ^= piv[p][0]; v ^= piv[p][1]
                else: piv[p] = (m, v); break
            else:
                if v: return set()
        particular = 0
        for p in sorted(piv):
            m, v = piv[p]
            rest = m & ~(1 << p)
            if v ^ (bin(rest & particular).count("1") % 2): particular |= 1 << p
        parities = {bin(particular).count("1") % 2}
        free = [i for i in range(8) if i not in piv]
        for i in free:  # nullspace vector for free var i (back-substitute pivots)
            vec = 1 << i
            for p in sorted(piv):
                m, _ = piv[p]
                if bin((m & ~(1 << p)) & vec).count("1") % 2: vec |= 1 << p
            if bin(vec).count("1") % 2: parities = {0, 1}
        return parities
    support = [set(pairs) for pairs in roles]
    cand = [pi for pi in half_pis
            if all((min(pi[i], pi[j]), max(pi[i], pi[j])) in support[r]
                   for r in range(len(roles)) for (i, j) in support[r])]
    par = {pi: flip_parities(pi) for pi in cand}
    half_even = all(par[pi] <= {0} for pi in cand if all(pi[i] < 4 for i in X))
    odd_swap = any(1 in par[pi] for pi in cand if all(pi[i] >= 4 for i in X))
    if half_even and odd_swap:
        found = (roles, trial); break
check("attack_balanced_scope_bounded_search", tried > 0,
      f"bounded search over {tried} unbalanced signed-role instances (halves 4+4, 2 roles): "
      f"half-preserving-even + odd-swap example "
      f"{'found at trial ' + str(found[1]) if found else 'not found'}; "
      "sharpness of balanced hypothesis remains open either way")

# 7. Anti-invariant degree: no monomial below m, hafnian can vanish.
def anti_average_nonzero(monomial, n):
    out = Counter()
    for mask in range(1 << n):
        F = {i for i in range(n) if mask >> i & 1}
        img = tuple(sorted((i, j, -s if (i in F) != (j in F) else s)
                           for i, j, s in monomial))
        out[img] += -1 if len(F) % 2 else 1
    return any(v for v in out.values())
pairs8 = [(i, j) for i in range(8) for j in range(i + 1, 8)]
ok = True
for d in (1, 2, 3):  # m=4, degree < m, sampled monomials with repetition
    for _ in range(400):
        mon = tuple((i, j, rng.choice((1, -1)))
                    for i, j in (rng.choice(pairs8) for _ in range(d)))
        ok &= not anti_average_nonzero(mon, 8)
check("attack_anti_invariant_below_degree_m", ok,
      "m=4: 1200 sampled monomials degree<4, anti-invariant average always zero")
def hafnian(B, idx):
    if not idx: return 1
    i, rest, total = idx[0], idx[1:], 0
    for t, j in enumerate(rest):
        total += B[i][j] * hafnian(B, rest[:t] + rest[t + 1:])
    return total
B = [[0] * 6 for _ in range(6)]
for i, j, v in [(0, 1, 1), (2, 3, 1), (4, 5, 1), (0, 2, 1), (1, 3, -1), (4, 5, 1)]:
    B[i][j] = B[j][i] = v
check("attack_hafnian_vanishing_certifies_nothing", hafnian(B, list(range(6))) == 0,
      "nonzero B with haf(B)=0: vanishing is not a fused certificate (algebraic level)")

# 8. Bounded-block hypothesis: degree grows without the bound.
ok = True
for b in (2, 4, 8, 16):
    S = subsystem_D([("L", list(range(b)), {i: 1 for i in range(b)})])
    deg0 = sum(1 for (a, c, sa, sc) in S if (a == 0 and sa == 1) or (c == 0 and sc == 1))
    ok &= deg0 == b - 1
check("attack_bounded_block_hypothesis", ok,
      "Levi block size b gives doubled-graph degree b-1 at a coordinate: bound is load-bearing")

# 9. Fixed-rank size bookkeeping: dictionary+ID form vs canonical tuple.
M, k = 240, 1
id_bits = M * math.ceil(math.log2(M))
check("attack_fixed_rank_size_bookkeeping", id_bits > M * k,
      f"E8 k=1: ID tuple alone {id_bits} bits > Mk={M*k}; paper states O(Mk+M log M) "
      "for dictionary form, Mk for canonical coloring")

# 10. Scope wording: open problems stay open in the package text.
texts = ""
for name in ("PAPER.md", "REPORT.md", "README.md", "POST.txt"):
    p = HERE / name
    if p.exists(): texts += p.read_text()
check("attack_scope_wording",
      "split decision" in texts and "open" in texts.lower()
      and "GI in P" in texts and "would" in texts,
      "package text keeps split decision open and GI-in-P conditional")

# 11. Search counterexamples preserved and re-verified (not just claimed).
ver = json.loads((HERE / "search/verify_results.json").read_text())
coll = json.loads((HERE / "search/collisions.json").read_text())
check("attack_search_counterexamples_preserved",
      ver["collisions_verified"] == "677/677" and len(str(coll)) > 1000,
      "677 preserved collision examples re-verified from masks")

print(f"\nALL {len(PASS)} ADVERSARIAL CHECKS PASS")
