#!/usr/bin/env python3
"""Mission 019 verification: exact-arithmetic checks of THEORY019 identities.

Checks, on random binary tables (including near-half margins with >=2 bad
coordinates):
 1. Histogram formula v_{a,d}(e) vs direct A-model neighbor counting.
 2. Character functional L_eta formula (1).
 3. Master moment identity (2) for general E (not only e_i), exponents
    p in {1,2,3}, random psi; M computed from Hist fibers.
 4. Lemma 4: Q_I formula (3) vs coefficient of X extracted from the
    aliasing expression by finite difference in z_{supp chi}.
 5. Triangular final step: with proper subcharacter values |T|>=2 set
    to 0, Q_{supp minus j0} = 2^{2-r} prod alpha_i (algebra sanity).
 6. D-model: h_D = 2 h_A by direct sign-root neighbor counting, and
    root multiplicity per fiber.
 7. Exhaustive k=3 binary Hist collisions (equal margins, no s_i=N/2):
    expect zero (M018 already certifies k<=4). Random near-half
    equal-margin pairs at k=6,7: Hist
    differs (sanity only, not a proof).
All arithmetic exact (int / Fraction). Exit nonzero on any failure.
"""
import itertools
import random
from collections import Counter, defaultdict
from fractions import Fraction

rng = random.Random(6089)


_XHAT_CACHE = {}
def xhat_all(A, k):
    key = (tuple(A), k)
    if key not in _XHAT_CACHE:
        arr = [1 if a in set(A) else 0 for a in range(1 << k)]
        h = 1
        while h < (1 << k):
            for i in range(0, 1 << k, 2 * h):
                for j in range(i, i + h):
                    arr[j], arr[j + h] = arr[j] + arr[j + h], arr[j] - arr[j + h]
            h *= 2
        _XHAT_CACHE[key] = arr
    return _XHAT_CACHE[key]

def xhat(A, k, chi):
    return xhat_all(A, k)[chi]


def margins(A, k):
    return [sum((a >> i) & 1 for a in A) for i in range(k)]


def hist_vectors(A, k):
    """Fiber d -> list of v_{a,d} as tuples over e, by the formula."""
    Aset = set(A)
    fibers = defaultdict(list)
    for a in A:
        for b in A:
            if a == b:
                continue
            d = a ^ b
            v = tuple(
                (1 if (a ^ e) in Aset else 0)
                + (1 if (b ^ e) in Aset else 0)
                - 2 * (e == 0)
                - 2 * (e == d)
                for e in range(1 << k)
            )
            fibers[d].append(v)
    return fibers


def L(eta, v, k):
    return sum((-1) ** bin(eta & e).count("1") * v[e] for e in range(1 << k))


def span_rank(E):
    basis = []
    for eta in E:
        x = eta
        # gaussian elimination over GF(2), highest-bit pivots
        while x:
            p = x.bit_length() - 1
            piv = [b for b in basis if b.bit_length() - 1 == p]
            if piv:
                x ^= piv[0]
            else:
                basis.append(x)
                break
    span = {0}
    for eta in E:
        span |= {s ^ eta for s in list(span)}
    return len(basis), span


def moment_root_sum(A, k, E, psi, p):
    Aset = set(A)
    betas = [xhat(A, k, eta) for eta in E]
    total = Fraction(0)
    for d in range(1, 1 << k):
        if any(bin(eta & d).count("1") % 2 for eta in E):
            continue
        w = (-1) ** bin(psi & d).count("1")
        for a in A:
            if (a ^ d) not in Aset:
                continue
            term = Fraction(w)
            for eta, pe, beta in zip(E, p, betas):
                term *= Fraction((-1) ** bin(eta & a).count("1") * beta - 2) ** pe
            total += term
    return total

def moment_from_hist(A, k, E, psi, p):
    fibers = hist_vectors(A, k)
    total = Fraction(0)
    for d, vs in fibers.items():
        if any(bin(eta & d).count("1") % 2 for eta in E):
            continue
        w = (-1) ** bin(psi & d).count("1")
        for v in vs:
            term = Fraction(w)
            for eta, pe in zip(E, p):
                term *= Fraction(L(eta, v, k), 2) ** pe
            total += term
    return total


def alias_rhs(A, k, E, psi, p, zoverride=None):
    """RHS of (2) minus d=0 sum; zoverride: dict chi->value replacing xhat."""
    def zh(chi):
        if zoverride and chi in zoverride:
            return zoverride[chi]
        return xhat(A, k, chi)

    rank, span = span_rank(E)
    total = Fraction(0)
    d0 = Fraction(0)
    for mask in range(1 << len(E)):
        J = [i for i in range(len(E)) if mask >> i & 1]
        c = Fraction(1)
        theta = 0
        for i, eta in enumerate(E):
            beta = zh(eta)
            Ap = Fraction((beta - 2) ** p[i] + (-beta - 2) ** p[i], 2)
            Bp = Fraction((beta - 2) ** p[i] - (-beta - 2) ** p[i], 2)
            c *= Bp if i in J else Ap
            if i in J:
                theta ^= eta
        d0 += c * zh(theta)
        s = sum(zh(psi ^ lam) * zh(psi ^ lam ^ theta) for lam in span)
        total += c * s
    return total / (1 << rank) - d0


def random_table(k, n):
    return sorted(rng.sample(range(1 << k), n))


def near_half_table(k, n, bad_coords):
    """Random A, |A|=n even, alpha_i=+-2 for i in bad_coords, alpha_i!=0 else."""
    for _restart in range(500):
        A = set(random_table(k, n))
        s = margins(sorted(A), k)
        def cost(s):
            c = 0
            for i in range(k):
                alpha = n - 2 * s[i]
                if i in bad_coords:
                    c += 0 if abs(alpha) == 2 else abs(abs(alpha) - 2)
                elif alpha == 0:
                    c += 4
            return c
        cur = cost(s)
        for _step in range(20000):
            if cur == 0:
                return sorted(A)
            a = rng.choice(sorted(A))
            b = rng.randrange(1 << k)
            if b in A:
                continue
            s2 = [s[i] - ((a >> i) & 1) + ((b >> i) & 1) for i in range(k)]
            c2 = cost(s2)
            if c2 < cur or (c2 == cur and rng.random() < 0.05):
                A = (A - {a}) | {b}
                s, cur = s2, c2
    raise RuntimeError("near-half construction failed")


checks = Counter()

# --- 1+2: histogram formula and L_eta vs direct counting (k=4) ---
for trial in range(30):
    k, n = 4, rng.randrange(2, 15)
    A = random_table(k, n)
    Aset = set(A)
    roots = [(a, b) for a in A for b in A if a != b]  # e_a - e_b
    for (a, b) in roots:
        d = a ^ b
        # direct: neighbors sigma=(c,e2), inner product 1, histogram by
        # neighbor color 1-(c^e2); v(e) = n(rho, 1-e)
        v_direct = [0] * (1 << k)
        for (c, e2) in roots:
            inner = (a == c) - (a == e2) - (b == c) + (b == e2)
            if inner == 1:
                v_direct[c ^ e2] += 1
        v_formula = [
            (1 if (a ^ e) in Aset else 0) + (1 if (b ^ e) in Aset else 0)
            - 2 * (e == 0) - 2 * (e == d)
            for e in range(1 << k)
        ]
        assert v_direct == v_formula, (A, a, b, v_direct, v_formula)
        checks["histogram_formula"] += 1
        for eta in range(1 << k):
            val = L(eta, v_formula, k)
            if bin(eta & d).count("1") % 2:
                assert val == 0
            else:
                beta = xhat(A, k, eta)
                assert val == 2 * ((-1) ** bin(eta & a).count("1") * beta - 2)
            checks["L_eta"] += 1

# --- 3: master identity, general E ---
tables = []
for k in (5, 6, 7, 8):
    for n in (6, 10, 16, 24, 40):
        if n < (1 << k):
            tables.append((k, random_table(k, n)))
for k, n in ((5, 16), (6, 20), (6, 32), (7, 34), (8, 60)):
    A = near_half_table(k, n, bad_coords=[0, 1, 2])
    s = margins(A, k)
    assert all(abs(n - 2 * s[i]) == 2 for i in (0, 1, 2)), (k, n, s)
    assert all(n - 2 * s[i] != 0 for i in range(k))
    tables.append((k, A))
    checks["near_half_tables"] += 1

for k, A in tables:
    for _ in range(12):
        m = rng.randrange(1, 5)
        E = [rng.randrange(1, 1 << k) for _ in range(m)]
        p = [rng.randrange(1, 4) for _ in range(m)]
        psi = rng.randrange(1 << k)
        lhs = moment_root_sum(A, k, E, psi, p)
        rhs = alias_rhs(A, k, E, psi, p)
        assert lhs == rhs, (k, A, E, psi, p, lhs, rhs)
        checks["master_identity"] += 1
        if k <= 6:
            assert moment_from_hist(A, k, E, psi, p) == lhs
            checks["moment_hist_fiber_equals_root_sum"] += 1

# --- 4+5: Lemma 4 Q_I formula and triangular final step ---
for k, A in tables:
    alpha = [xhat(A, k, 1 << i) for i in range(k)]
    for _ in range(10):
        r = rng.randrange(2, k + 1)
        supp = sorted(rng.sample(range(k), r))
        chi = sum(1 << i for i in supp)
        if xhat(A, k, chi) == 0 or any(alpha[i] == 0 for i in supp):
            continue
        # every proper nonempty I
        for mask in range(1, (1 << r) - 1):
            I = [supp[j] for j in range(r) if mask >> j & 1]
            E = [1 << i for i in I]
            p = [1] * len(I)
            # Q by formula (3)
            Q = Fraction(0)
            for sub in range(1, 1 << len(I)):
                J = [I[j] for j in range(len(I)) if sub >> j & 1]
                coeff = Fraction(1)
                for i in J:
                    coeff *= alpha[i]
                coeff *= (-2) ** (len(I) - len(J))
                T = [i for i in supp if i not in J]
                Q += coeff * xhat(A, k, sum(1 << i for i in T))
            Q *= Fraction(1, 1 << (len(I) - 1)) if len(I) >= 1 else 1
            # Q by finite difference of alias expression in z_chi
            Fp = alias_rhs(A, k, E, chi, p, zoverride={chi: 1})
            Fm = alias_rhs(A, k, E, chi, p, zoverride={chi: -1})
            Q_fd = (Fp - Fm) / 2
            assert Q == Q_fd, (k, A, supp, I, Q, Q_fd)
            checks["Q_formula"] += 1
        # triangular final step algebra
        j0 = supp[0]
        I = supp[1:]
        Q = Fraction(0)
        for sub in range(1, 1 << len(I)):
            J = [I[j] for j in range(len(I)) if sub >> j & 1]
            T = [i for i in supp if i not in J]
            zT = alpha[T[0]] if len(T) == 1 else 0  # claim: proper |T|>=2 vanish
            coeff = Fraction(1)
            for i in J:
                coeff *= alpha[i]
            coeff *= (-2) ** (len(I) - len(J))
            Q += coeff * zT
        Q *= Fraction(1, 1 << (len(I) - 1)) if len(I) >= 1 else 1
        prod_alpha = 1
        for i in supp:
            prod_alpha *= alpha[i]
        assert Q == Fraction(prod_alpha, 1 << (r - 2)) if r >= 2 else Q == prod_alpha
        assert Q != 0
        checks["triangular_final"] += 1

# --- 6: D-model direct counting ---
for trial in range(20):
    k, n = 4, rng.randrange(3, 13)
    A = random_table(k, n)
    Aset = set(A)
    atoms = A  # pattern of atom u is u itself (binary)
    # D roots: (u, v, su, sv), u<v atoms, su,sv in {+1,-1}: su e_u + sv e_v
    droots = [
        (u, v, su, sv)
        for iu, u in enumerate(atoms)
        for v in atoms[iu + 1:]
        for su in (1, -1)
        for sv in (1, -1)
    ]
    def dvec(root):
        u, v, su, sv = root
        d = {}
        d[u] = d.get(u, 0) + su
        d[v] = d.get(v, 0) + sv
        return d
    fiber_count = Counter()
    for root in droots:
        u, v, su, sv = root
        d = u ^ v
        fiber_count[d] += 1
        v_direct = [0] * (1 << k)
        rv = dvec(root)
        for other in droots:
            ov = dvec(other)
            inner = sum(rv.get(t, 0) * ov.get(t, 0) for t in set(rv) | set(ov))
            if inner == 1:
                v_direct[other[0] ^ other[1]] += 1
        v_formula = [
            2 * ((1 if (u ^ e) in Aset else 0) + (1 if (v ^ e) in Aset else 0)
                 - 2 * (e == 0) - 2 * (e == d))
            for e in range(1 << k)
        ]
        assert v_direct == v_formula, (A, root, v_direct, v_formula)
        checks["D_histogram_2hA"] += 1
    # multiplicity: D roots per fiber vs A ordered roots per fiber
    a_fiber = Counter(a ^ b for a in A for b in A if a != b)
    for d, cnt in a_fiber.items():
        assert fiber_count[d] == 2 * cnt, (d, fiber_count[d], cnt)
    checks["D_multiplicity_2_per_ordered_pair"] += 1

# --- 7: exhaustive k=3 collisions (M018 certifies k<=4); random near-half pairs ---
k = 3
groups = {}
collisions = 0
for mask in range(1 << (1 << k)):
    A = [a for a in range(1 << k) if mask >> a & 1]
    n = len(A)
    if n < 2:
        continue
    s = tuple(margins(A, k))
    if any(n - 2 * s[i] == 0 for i in range(k)):
        continue
    fibers = hist_vectors(A, k)
    hist_key = tuple(
        (d, tuple(sorted(fibers.get(d, [])))) for d in range(1 << k)
    )
    key = (n, s, hist_key)
    if key in groups and groups[key] != A:
        collisions += 1
    groups.setdefault(key, A)
assert collisions == 0, collisions
checks["exhaustive_k3_keys"] = len(groups)

for k, n in ((6, 20), (7, 34)):
    for _ in range(30):
        A = near_half_table(k, n, bad_coords=[0, 1])
        sA = margins(A, k)
        # random B with same margins by swaps from A (keeps margins iff
        # swap preserves each coordinate count; use rectangle swaps)
        B = set(A)
        for _step in range(200):
            a, b = rng.sample(sorted(B), 2)
            t = rng.randrange(1 << k)
            a2, b2 = a ^ t, b ^ t
            # margins preserved iff for each coord, bits of (a,b) = bits of (a2,b2)
            # as multiset; true iff t has support disjoint from a^b... use check
            if a2 in B or b2 in B or a2 == b2:
                continue
            cand = (B - {a, b}) | {a2, b2}
            if margins(sorted(cand), k) == sA:
                B = cand
        B = sorted(B)
        if B == A:
            continue
        hA = {d: sorted(v) for d, v in hist_vectors(A, k).items()}
        hB = {d: sorted(v) for d, v in hist_vectors(B, k).items()}
        assert hA != hB, (A, B)
        checks["near_half_random_pairs_hist_differs"] += 1

print("ALL CHECKS PASSED")
for name in sorted(checks):
    print(f"  {name}: {checks[name]}")
