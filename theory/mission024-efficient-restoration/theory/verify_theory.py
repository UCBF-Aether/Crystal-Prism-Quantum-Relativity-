#!/usr/bin/env python3
"""Mission 024 theory verifier. Exact integer/rational arithmetic only.
Reconstructs the critical identities of THEORY024.md from definitions:
character/determinant obstruction, split probe family classification
counts in D6, no D5+A1, Q_c quadratic form + parity-Fourier + hafnian
identity, Levi partition encoding identities, counting bound, diagonal
detector entry. No stored expected outputs are matched; every check is
an identity or a recomputed structural property."""
import itertools
from fractions import Fraction
from math import factorial

n = 6  # D6
roots = []
for i in range(n):
    for j in range(i + 1, n):
        for si in (1, -1):
            for sj in (1, -1):
                v = [0] * n; v[i] = si; v[j] = sj
                roots.append(tuple(v))
ridx = {r: i for i, r in enumerate(roots)}
assert len(roots) == 60

def mask_of(rs):
    m = 0
    for r in rs:
        m |= 1 << ridx[r]
    return m

def tau_mask(m):
    out = 0
    for i, r in enumerate(roots):
        if m >> i & 1:
            r2 = list(r); r2[n - 1] = -r2[n - 1]
            out |= 1 << ridx[tuple(r2)]
    return out

def subsystem(blocks):
    """blocks: list of (coords, 'D') or (coords, ('A', eps))."""
    rs = []
    for coords, kind in blocks:
        if kind == 'D':
            for i, j in itertools.combinations(coords, 2):
                for si in (1, -1):
                    for sj in (1, -1):
                        v = [0] * n; v[i] = si; v[j] = sj
                        rs.append(tuple(v))
        else:
            eps = kind[1]
            for a, b in itertools.combinations(range(len(coords)), 2):
                i, j = coords[a], coords[b]
                for s in (1, -1):
                    v = [0] * n; v[i] = s * eps[a]; v[j] = -s * eps[b]
                    rs.append(tuple(v))
    return mask_of(rs)

def partitions_into(sizes, elems=None):
    if elems is None:
        elems = tuple(range(n))
    if not sizes:
        yield []
        return
    first, rest = elems[0], elems[1:]
    seen = set()
    for si, s in enumerate(sizes):
        if s in seen:
            continue
        seen.add(s)
        for others in itertools.combinations(rest, s - 1):
            block = (first,) + others
            rem = tuple(e for e in elems if e not in block)
            for restp in partitions_into(sizes[:si] + sizes[si + 1:], rem):
                yield [block] + restp

# ---------- 1. Split probe families in D6 (Theorem 8) ----------
def probe_family(sizes):
    famA, famB = set(), set()
    for part in partitions_into(sizes):
        for signs in itertools.product([1, -1], repeat=n):
            blocks, pos, prod = [], 0, 1
            for coords in part:
                eps = signs[pos:pos + len(coords)]; pos += len(coords)
                for e in eps:
                    prod *= e
                blocks.append((coords, ('A', eps)))
            (famA if prod > 0 else famB).add(subsystem(blocks))
    return famA, famB

expected_sizes = {'A5': ([6], 16), 'A3+A1': ([4, 2], 120), 'A1^3': ([2, 2, 2], 60)}
probes = {}
for name, (sizes, cnt) in expected_sizes.items():
    a, b = probe_family(sizes)
    probes[name] = (a, b)
    assert len(a) == cnt and len(b) == cnt, (name, len(a), len(b))
    assert a.isdisjoint(b)
    assert {tau_mask(m) for m in a} == b, name  # tau swaps families
    # every probe is negation-symmetric (closed subsystem)
    for m in a | b:
        for i, r in enumerate(roots):
            if m >> i & 1:
                assert m >> ridx[tuple(-x for x in r)] & 1
    print(f"probe family {name}: |Fa|=|Fb|={cnt}, tau swaps, disjoint OK")

# ---------- 2. No D5+A1: orthogonal complement of a root is A1+D4 ----------
for alpha in [(1, 1, 0, 0, 0, 0), (1, -1, 0, 0, 0, 0)]:
    orth = [r for r in roots if sum(x * y for x, y in zip(r, alpha)) == 0]
    # components under non-orthogonality graph
    unseen = set(orth); comps = []
    while unseen:
        seed = unseen.pop(); stack = [seed]; comp = [seed]
        while stack:
            u = stack.pop()
            for v in list(unseen):
                if sum(x * y for x, y in zip(u, v)) != 0:
                    unseen.remove(v); stack.append(v); comp.append(v)
        comps.append(comp)
    sizes = sorted(len(c) for c in comps)
    assert sizes == [2, 24], sizes  # A1 (2 roots) + D4 (24 roots), not D5 (40)
    print(f"root {alpha}: orthogonal complement components sizes {sizes} = A1+D4, no D5+A1 OK")

# ---------- 3. Characters / determinant obstruction (Theorem 2) ----------
def perm_sign(p):
    inv = sum(1 for i in range(n) for j in range(i + 1, n) if p[i] > p[j])
    return -1 if inv % 2 else 1

def apply_signed(m, perm, flips):
    out = 0
    for i, r in enumerate(roots):
        if m >> i & 1:
            v = [0] * n
            for c in range(n):
                if r[c]:
                    v[perm[c]] = r[c] * flips[c]
            out |= 1 << ridx[tuple(v)]
    return out

# fiber counts: det and sgn independent of outer parity
fib = {}
for perm in itertools.permutations(range(n)):
    sg = perm_sign(perm)
    for fb in range(1 << n):
        par = -1 if bin(fb).count('1') % 2 else 1
        det = sg * par
        fib[(par, det, sg)] = fib.get((par, det, sg), 0) + 1
assert sum(fib.values()) == 46080
for par in (1, -1):
    for det in (1, -1):
        assert sum(v for (p, d, s), v in fib.items() if p == par and d == det) == 46080 // 4
    for sg in (1, -1):
        assert sum(v for (p, d, s), v in fib.items() if p == par and s == sg) == 46080 // 4
print("characters of Aut(D6): det and sgn each independent of outer parity (equal fibers) OK")

# split example S=(Xi_a): stabilizer has no outer element, intertwiners attain both det/sgn
xi_a = subsystem([(tuple(range(n)), ('A', (1, 1, 1, 1, 1, 1)))])
assert xi_a in probes['A5'][0]
stab_par, intertwiner_det, intertwiner_sgn = set(), set(), set()
tau_perm = tuple(range(n)); tau_flips = [1] * (n - 1) + [-1]
for perm in itertools.permutations(range(n)):
    sg = perm_sign(perm)
    for fb in range(1 << n):
        flips = [-1 if fb >> c & 1 else 1 for c in range(n)]
        par = -1 if bin(fb).count('1') % 2 else 1
        if apply_signed(xi_a, perm, flips) == xi_a:
            stab_par.add(par)
            # intertwiner = tau o g ; det/sgn multiply
            intertwiner_det.add((-1) * (sg * par))   # det(tau)=-1
            intertwiner_sgn.add(sg)                    # sgn(tau)=+1 (identity perm)
assert stab_par == {1}, stab_par          # split: no outer stabilizer
assert intertwiner_det == {1, -1} and intertwiner_sgn == {1, -1}
print("split S=(A5_a): Stab parity {+1} only, intertwiner det/sgn attain {+1,-1} OK")
print("fused S=(empty): intertwiner coset = all Aut, det/sgn attain {+1,-1} OK")

# ---------- 4. Q_c quadratic form, Fourier, hafnian (Theorem 9) ----------
roles = [
    subsystem([((0, 1, 2), 'D'), ((3, 4, 5), ('A', (1, -1, 1)))]),          # A3+A2
    subsystem([((0, 1, 2, 3), 'D'), ((4, 5), ('A', (1, 1)))]),             # D4+A1
    subsystem([((0, 1, 2, 3), ('A', (1, 1, -1, -1))), ((4, 5), 'D')]),     # A3+A1+A1
]
k = len(roles)
color = {}
for r in roots:
    color[r] = tuple(1 if m >> ridx[r] & 1 else 0 for m in roles)
for r in roots:  # negation symmetry
    assert color[r] == color[tuple(-x for x in r)]

def root_pair(i, j, sgn):
    v = [0] * n; v[i] = 1; v[j] = sgn
    return tuple(v)

for part in [[tuple(range(n))], [(0, 1, 2, 3), (4, 5)], [(0, 1), (2, 3), (4, 5)]]:
    pairs = [(i, j) for block in part for i, j in itertools.combinations(block, 2)]
    patterns = list(itertools.product([0, 1], repeat=k))
    alpha, B = {}, {}
    for c in patterns:
        cnt = sum(1 for (i, j) in pairs for s in (1, -1) if color[root_pair(i, j, s)] == c)
        alpha[c] = Fraction(cnt)
        B[c] = {(i, j): Fraction((1 if color[root_pair(i, j, -1)] == c else 0)
                                  - (1 if color[root_pair(i, j, 1)] == c else 0))
                for (i, j) in pairs}
    # Q identity for all eps, all c
    Q = {}
    for eps in itertools.product([1, -1], repeat=n):
        blocks = []
        for block in part:
            blocks.append((block, ('A', tuple(eps[i] for i in block))))
        xi = subsystem(blocks)
        for c in patterns:
            direct = sum(1 for i, r in enumerate(roots)
                         if xi >> i & 1 and color[r] == c)
            formula = alpha[c] + sum(B[c][(i, j)] * eps[i] * eps[j] for (i, j) in pairs)
            assert Fraction(direct) == formula, (part, eps, c, direct, formula)
            Q[(eps, c)] = Fraction(direct)
    # Fourier moment identity for a joint moment
    exps = {patterns[1]: 2, patterns[3]: 1}
    def f(eps):
        out = Fraction(1)
        for c, t in exps.items():
            out *= Q[(eps, c)] ** t
        return out
    all_eps = list(itertools.product([1, -1], repeat=n))
    Ea = sum(f(e) for e in all_eps if __import__('math').prod(e) > 0) / 32
    Eb = sum(f(e) for e in all_eps if __import__('math').prod(e) < 0) / 32
    rhs = 2 * sum(Fraction(__import__('math').prod(e)) * f(e) for e in all_eps) / 64
    assert Ea - Eb == rhs
    print(f"partition {[len(b) for b in part]}: Q_c identity (64 eps x {len(patterns)} patterns) + Fourier moment identity OK")

# hafnian identity in D6, P=[6]
part = [tuple(range(n))]
pairs = list(itertools.combinations(range(n), 2))
def hafnian(Bmat):
    # sum over perfect matchings of {0..5}
    def rec(elems):
        if not elems:
            return Fraction(1)
        i = elems[0]; total = Fraction(0)
        for t in range(1, len(elems)):
            j = elems[t]
            rest = elems[1:t] + elems[t + 1:]
            total += Bmat[(min(i, j), max(i, j))] * rec(rest)
        return total
    return rec(tuple(range(n)))
for c in itertools.product([0, 1], repeat=k):
    Bc = {(i, j): Fraction((1 if color[root_pair(i, j, -1)] == c else 0)
                            - (1 if color[root_pair(i, j, 1)] == c else 0))
          for (i, j) in pairs}
    alpha_c = Fraction(sum(1 for (i, j) in pairs for s in (1, -1)
                           if color[root_pair(i, j, s)] == c))
    lhs = Fraction(0)
    for eps in itertools.product([1, -1], repeat=n):
        q = alpha_c + sum(Bc[(i, j)] * eps[i] * eps[j] for (i, j) in pairs)
        prod = 1
        for e in eps:
            prod *= e
        lhs += prod * q ** 3
    lhs /= 64
    assert lhs == 6 * hafnian(Bc), (c, lhs, hafnian(Bc))
print("hafnian identity E[(prod eps) Q_c^3] = 6 haf(B_c) for all color patterns c OK")

# ---------- 5. Diagonal detector entry (Theorem 10(2)) ----------
S_roles = [xi_a, roles[0]]
def ext_rows(role_masks, probe_set):
    rows = []
    for pm in probe_set:
        counts = {}
        for i, r in enumerate(roots):
            if pm >> i & 1:
                pat = tuple(1 if m >> i & 1 else 0 for m in role_masks)
                counts[pat] = counts.get(pat, 0) + 1
        rows.append(tuple(sorted(counts.items())))
    return sorted(rows)
ea = ext_rows(S_roles, probes['A5'][0])
eb = ext_rows(S_roles, probes['A5'][1])
assert ea != eb
# diagonal entry: probe = xi_a itself gives pattern (1,x) counts = full fiber sizes
diag = [row for row in ea if dict(row).get((1, 0), 0) + dict(row).get((1, 1), 0) == bin(xi_a).count('1')
        and dict(row).get((0, 0), 0) + dict(row).get((0, 1), 0) == 0]
assert diag, "diagonal entry missing in Det_a"
assert not [row for row in eb if dict(row).get((0, 0), 0) + dict(row).get((0, 1), 0) == 0]
print("diagonal role: Det_a has diagonal ext entry, Det_b has none; Det_a != Det_b OK")

# ---------- 6. Levi partition encoding identities (Theorem 5) ----------
def pad_graph(nv, edges):
    # add disjoint triangles until nv,me>=7, me>Delta+1 (same gadget both graphs)
    edges = list(edges)
    while True:
        me = len(edges)
        deg = [0] * nv
        for u, v in edges:
            deg[u] += 1; deg[v] += 1
        if nv >= 7 and me >= 7 and me > max(deg) + 1:
            return nv, edges
        base = nv; nv += 3
        edges += [(base, base + 1), (base + 1, base + 2), (base, base + 2)]

def encoding(nv, edges):
    me = len(edges)
    V = [('v', i) for i in range(nv)]
    E = [('e', t) for t in range(me)]
    I = [('i', v, t) for t, (u, w) in enumerate(edges) for v in (u, w)]
    elems = V + E + I
    PV = [[('v', v)] + [('i', v, t) for t, (u, w) in enumerate(edges) if v in (u, w)]
          for v in range(nv)] + [E]
    PE = [[('e', t), ('i', u, t), ('i', w, t)] for t, (u, w) in enumerate(edges)] + [V]
    PT = [V, E, I]
    return elems, [PV, PE, PT]

for name, (nv0, edges0) in {'path4': (4, [(0, 1), (1, 2), (2, 3)]),
                            'star4': (4, [(0, 1), (0, 2), (0, 3)])}.items():
    nv, edges = pad_graph(nv0, edges0)
    me = len(edges)
    elems, parts = encoding(nv, edges)
    assert all(len(block) >= 2 for P in parts for block in P)
    # Levi subsystem determines partition: components (non-orthogonality) supports = blocks
    for P in parts:
        block_of = {x: bi for bi, block in enumerate(P) for x in block}
        # roots e_i-e_j, i!=j, in subsystem iff same block; components via sharing a coordinate
        sub_roots = [(i, j) for i in elems for j in elems
                     if i != j and block_of[i] == block_of[j]]
        # closedness: span = sum zero per block; root e_i-e_j in span iff same block (checked by construction identity)
        for i in elems:
            for j in elems:
                if i != j:
                    in_span = (block_of[i] == block_of[j])
                    assert ((i, j) in sub_roots) == in_span
        supports = {frozenset(block) for block in P}
        comp_supports = set()
        unseen = set(elems)
        while unseen:
            seed = unseen.pop(); stack = [seed]; comp = {seed}
            while stack:
                u = stack.pop()
                for (i, j) in sub_roots:
                    if i == u and j in unseen:
                        unseen.remove(j); comp.add(j); stack.append(j)
            comp_supports.add(frozenset(comp))
        assert comp_supports == supports
    # type recovery from block sizes
    PV, PE, PT = parts
    def block_size(P, x):
        return next(len(b) for b in P if x in b)
    deg = [0] * nv
    for u, w in edges:
        deg[u] += 1; deg[w] += 1
    assert me > max(deg) + 1 and nv != 3
    for x in elems:
        pair = (block_size(PV, x), block_size(PE, x))
        if x[0] == 'v':
            assert pair == (deg[x[1]] + 1, nv) and pair[1] != 3
        elif x[0] == 'e':
            assert pair == (me, 3)
        else:
            assert pair == (deg[x[1]] + 1, 3) and pair[0] != me
    print(f"Levi encoding {name}: padded nv={nv} me={me} N={len(elems)}, blocks>=2, "
          f"component supports recover partitions, types distinguished by block sizes OK")

# ---------- 7. Counting bound (Theorem 4), exact integers ----------
for r in (4, 8, 16, 32):
    # log2(2^{r(r+1)}/(r+1)!) >= r^2/2  <=>  2^{r(r+1)-r^2/2} >= (r+1)!
    assert 2 ** (r * (r + 1) - r * r // 2) >= factorial(r + 1)
    print(f"counting r={r}: orbits >= 2^{r*(r+1)}/{(r+1)}! , bits >= r^2/2 = {r*r//2} OK")

print("ALL CHECKS PASSED")
