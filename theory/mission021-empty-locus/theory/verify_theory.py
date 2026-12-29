#!/usr/bin/env python3
"""Mission 021 theory verification. Exact integer/Fraction arithmetic, seed 6091.

Verifies the identities used in THEORY021.md:
 1. Hist moment M(E,psi) = monomial expansion in Fourier values (M019 Lemma 3),
    with every monomial a xor-zero multiset of characters, degree <= |E|+2.
 2. The quadratic half-margin B-collision pair: T3 holds, a length-4 bad
    relation exists, shifted characters vanish, and the E-moment difference
    equals -2^(4-L) prod hat(theta_i) exactly (L=4).
 3. Induction-step algebra: for L=4..9 and every proper nonempty Lambda,
    the two lower relations through A=psi^lambda have lengths in [3,L-1]
    and their u-equations add to the bad-relation sum.
 4. Sign linearity: H-flips give u_theta = theta.tau on S and satisfy
    (T_L) for L<=6; random equal-margin pairs at k=6,7 have Hist equal
    only for H-flips (sanity sample, not proof).
 5. Step2 marginalises to Hist on partition roots; delta-parity single
    table from M020 is non-vacuous (pair impossibility is the theorem).
Not a substitute for the proof.
"""
import itertools, random, time
from collections import Counter, defaultdict
from fractions import Fraction
import numpy as np

rng = random.Random(6091)
t0 = time.time()

def hat_list(x, k):
    return [sum(((-1) ** bin(c & a).count("1")) * x[a] for a in range(1 << k))
            for c in range(1 << k)]

def roots_and_vecs(A, k):
    """Ordered roots (a,d), a,a^d in A, d!=0, with histogram vectors v."""
    s = set(A); roots = []; vecs = []
    for a in A:
        for d in range(1, 1 << k):
            b = a ^ d
            if b not in s:
                continue
            roots.append((a, d))
            vecs.append([ (1 if (a ^ e) in s else 0) + (1 if (b ^ e) in s else 0)
                          - 2 * (e == 0) - 2 * (e == d) for e in range(1 << k)])
    return roots, np.array(vecs, dtype=int)

def fwht_rows(V, k):
    h = V.copy()
    for i in range(k):
        h = h.reshape(h.shape[0], 1 << (k - i - 1), 2, 1 << i)
        a = h[:, :, 0, :].copy(); b = h[:, :, 1, :].copy()
        h[:, :, 0, :] = a + b; h[:, :, 1, :] = a - b
        h = h.reshape(h.shape[0], 1 << k)
    return h

def moment_hist(roots, Ltab, E, psi):
    """M(E,psi) from Hist fibers: Ltab[r,eta]=L_eta(v_r)."""
    tot = 0
    for r, (a, d) in enumerate(roots):
        if any(bin(e & d).count("1") % 2 for e in E):
            continue
        prod = 1
        for e in E:
            l = int(Ltab[r, e]); assert l % 2 == 0; prod *= l // 2
        tot += ((-1) ** bin(psi & d).count("1")) * prod
    return tot

def monomial_terms(hx, E, psi):
    """Terms of M(E,psi) expansion: (coeff Fraction, factor character tuple).
    M = 2^-m sum_J c_J sum_{lam in span E} hx[psi^lam]hx[psi^lam^theta_J]
        - sum_J c_J hx[theta_J],  c_J=(prod_{j in J}hx[eta_j])(-2)^(m-|J|).
    A term's value is coeff * prod hx[factor]; coeff here excludes the
    beta factors, which are listed among the factors."""
    m = len(E)
    # rank / span (E may be dependent in the random test)
    span = {0}
    for e in E:
        span |= {s ^ e for s in list(span)}
    rank = len(span).bit_length() - 1
    assert (1 << rank) == len(span)
    terms = []
    for sub in range(1 << m):
        J = [j for j in range(m) if sub >> j & 1]
        theta = 0
        for j in J: theta ^= E[j]
        c0 = (-2) ** (m - len(J))
        terms.append((Fraction(-c0), tuple(E[j] for j in J) + (theta,)))
        for lam in span:
            terms.append((Fraction(c0, 1 << rank),
                          tuple(E[j] for j in J) + (psi ^ lam, psi ^ lam ^ theta)))
    return terms

def moment_monomial(hx, E, psi):
    tot = Fraction(0)
    for coeff, facs in monomial_terms(hx, E, psi):
        v = coeff
        for f in facs: v *= hx[f]
        tot += v
    return tot

# ---- 1. Moment identity + monomial classification -------------------------
checks = 0; mono_checks = 0
for trial in range(60):
    k = 6; n = 1 << k
    N = rng.choice([16, 20, 24, 28, 32])
    A = rng.sample(range(n), N)
    x = [0] * n
    for a in A: x[a] = 1
    hx = hat_list(x, k)
    roots, V = roots_and_vecs(A, k)
    Ltab = fwht_rows(V, k)
    for _ in range(4):
        m = rng.choice([1, 2, 3, 4])
        E = rng.sample(range(n), m); psi = rng.randrange(n)
        mh = moment_hist(roots, Ltab, E, psi)
        mm = moment_monomial(hx, E, psi)
        assert mm.denominator == 1 and mh == mm, (E, psi, mh, mm)
        checks += 1
        for coeff, facs in monomial_terms(hx, E, psi):
            xx = 0
            for f in facs: xx ^= f
            assert xx == 0 and len(facs) <= m + 2
            mono_checks += 1
print(f"[1] moment identity Hist=monomial: {checks} checks; "
      f"xor-zero degree<=|E|+2 monomials: {mono_checks} OK")

# ---- 2. Quadratic half-margin B-collision, bad relation L=4 ---------------
A = [6,7,10,11,12,13,14,15,17,19,21,22,25,26,28,30]
B = [3,5,6,7,10,12,14,15,17,22,25,26,27,28,29,30]
k = 5
def margins(S, k): return tuple(sum((a >> i) & 1 for a in S) for i in range(k))
assert margins(A, k) == margins(B, k) == (8, 10, 10, 10, 8)  # half at 0,4
xa = [1 if a in set(A) else 0 for a in range(32)]
xb = [1 if a in set(B) else 0 for a in range(32)]
ha, hb = hat_list(xa, k), hat_list(xb, k)
assert [abs(v) for v in ha] == [abs(v) for v in hb]
S = [c for c in range(32) if ha[c] != 0]
u = {c: (0 if ha[c] * hb[c] > 0 else 1) for c in S}
assert all(u[a] ^ u[b] ^ u[a ^ b] == 0 for a in S for b in S if (a ^ b) in u), "T3"
rel = (2, 8, 18, 24)
assert rel[0] ^ rel[1] ^ rel[2] ^ rel[3] == 0
assert sum(u[c] for c in rel) % 2 == 1, "bad L=4 relation"
E, psi = [2, 8], 18
# shifted characters A=psi^lambda, lambda in {2,8}: 16, 26 must vanish
assert ha[16] == ha[26] == 0
rootsA, VA = roots_and_vecs(A, k); rootsB, VB = roots_and_vecs(B, k)
MA = moment_hist(rootsA, fwht_rows(VA, k), E, psi)
MB = moment_hist(rootsB, fwht_rows(VB, k), E, psi)
prod = 1
for c in rel: prod *= ha[c]
assert (MA, MB) == (160, -96) and MB - MA == -prod == -256
# Hist itself differs; B is not a translate of A
def hist_tuple(S, k):
    roots, V = roots_and_vecs(S, k)
    per = defaultdict(list)
    for (a, d), v in zip(roots, V):
        per[d].append(tuple(map(int, v)))
    return tuple(tuple(sorted(per[d])) for d in range(1 << k))
assert hist_tuple(A, k) != hist_tuple(B, k)
assert tuple(sorted(B)) not in {tuple(sorted(a ^ t for a in A)) for t in range(32)}
print(f"[2] quadratic pair margins (8,10,10,10,8), |hat| equal, T3 holds, "
      f"bad relation {rel}, shifted hats 16/26 vanish, "
      f"M(E,psi) {MA} vs {MB}, diff -prod={-prod} OK")

# ---- 3. Induction-step algebra, L=4..9 ------------------------------------
checks = 0
for L in range(4, 10):
    m = L - 2
    for trial in range(200):
        # random independent E in F2^12, random psi; theta_L = psi ^ xor(E)
        while True:
            E = [rng.randrange(1 << 12) for _ in range(m)]
            span = {0}
            for e in E: span |= {s ^ e for s in list(span)}
            if len(span) == (1 << m): break
        psi = rng.randrange(1 << 12)
        thetaE = 0
        for e in E: thetaE ^= e
        thetaL = psi ^ thetaE
        assert psi ^ thetaE ^ thetaL == 0
        for r in range(1, m):
            for Lam in itertools.combinations(range(m), r):
                lam = 0
                for j in Lam: lam ^= E[j]
                Ach = psi ^ lam
                # relation 1: eta_Lambda, psi, A ; relation 2: eta_comp, thetaL, A
                x1 = lam ^ psi ^ Ach
                comp = thetaE ^ lam
                x2 = comp ^ thetaL ^ Ach
                assert x1 == 0 and x2 == 0
                len1, len2 = r + 2, L - r
                assert 3 <= len1 <= L - 1 and 3 <= len2 <= L - 1
                checks += 1
print(f"[3] induction algebra L=4..9: {checks} (Lambda,relation) checks OK")

# ---- 4. Sign linearity + random equal-margin sanity -----------------------
checks = 0
for trial in range(80):
    k = rng.choice([6, 7]); n = 1 << k
    N = rng.choice([16, 24, 32]) if k == 6 else rng.choice([32, 48, 64])
    A = rng.sample(range(n), N)
    x = [0] * n
    for a in A: x[a] = 1
    hx = hat_list(x, k); S = [c for c in range(n) if hx[c] != 0]
    tau = rng.randrange(n)
    Bset = sorted(a ^ tau for a in A)
    y = [0] * n
    for a in Bset: y[a] = 1
    hy = hat_list(y, k)
    for c in S:
        assert hy[c] == ((-1) ** bin(c & tau).count("1")) * hx[c]
    # (T_L) for the flip sign pattern, L<=6, random relations from S
    u = {c: bin(c & tau).count("1") & 1 for c in S}
    for L in range(3, 7):
        for _ in range(30):
            comb = [rng.choice(S) for _ in range(L - 1)]
            last = 0
            for c in comb: last ^= c
            if last in u:
                assert (sum(u[c] for c in comb) + u[last]) % 2 == 0
                checks += 1
print(f"[4a] flip sign linearity + (T_L) L<=6: {checks} relation checks OK")

def canon_flip(A, H):
    best = None
    for sub in range(1 << len(H)):
        t = sum(1 << H[j] for j in range(len(H)) if sub >> j & 1)
        cand = tuple(sorted(a ^ t for a in A))
        if best is None or cand < best: best = cand
    return best

# random equal-margin pairs: Hist equal only if H-flip (sanity sample).
# k=7 graph tables A={(a,f(a))}, f balanced on F2^6: N=64, all margins half.
pairs = 0; hist_eq = 0; flips = 0
for trial in range(60):
    k = 7
    def graph_table():
        ones = set(rng.sample(range(64), 32))
        return sorted(a | ((1 if a in ones else 0) << 6) for a in range(64))
    A = graph_table()
    if trial % 3 == 0:
        tau = rng.randrange(128)
        B = sorted(a ^ tau for a in A); flips += 1
    else:
        B = graph_table()
    assert margins(A, k) == margins(B, k) == (32,) * 7
    pairs += 1
    if hist_tuple(A, k) == hist_tuple(B, k):
        hist_eq += 1
        assert canon_flip(A, list(range(k))) == canon_flip(B, list(range(k))), \
            "Hist collision non-H-flip!"
print(f"[4b] random all-half k=7 graph pairs: {pairs} pairs ({flips} deliberate "
      f"flips), {hist_eq} Hist-equal (all H-flips) OK")

# ---- 5. Step2 marginalises to Hist; delta-parity single table -------------
checks = 0
for trial in range(20):
    k = 5; A = rng.sample(range(32), 16); s = set(A)
    roots, V = roots_and_vecs(A, k)
    cls = {}
    for (a, d), v in zip(roots, V):
        cls[(a, a ^ d)] = (d, tuple(map(int, v)))
    step2 = []
    for (a, b), cl in cls.items():
        neigh = Counter()
        for c in A:
            if c in (a, b): continue
            neigh[cls[(a, c)]] += 1
            neigh[cls[(c, b)]] += 1
        step2.append((cl, tuple(sorted(neigh.items()))))
    # marginalise: multiset of classes = Hist fibers
    per = defaultdict(list)
    for cl, _ in step2: per[cl[0]].append(cl[1])
    marg = tuple(tuple(sorted(per[d])) for d in range(32))
    assert marg == hist_tuple(A, k)
    checks += 1
print(f"[5a] Step2 -> Hist marginalisation: {checks} tables OK")

xR = [3, 2, 1, 2, 1, 2, 2, 1]  # M020 delta-parity example, r=3
hxR = hat_list(xR, 3)
assert hxR == [14, 0, 2, 0, 2, 0, 2, 4]
assert all(xR[a] - xR[a ^ 1] == (-1) ** bin(a).count("1") for a in range(8))
print(f"[5b] delta-parity single table x_R={xR} hat={hxR} c=1 OK "
      f"(non-vacuous alone; pair excluded by Theorem 2)")

print(f"ALL CHECKS PASSED in {time.time() - t0:.1f}s")
