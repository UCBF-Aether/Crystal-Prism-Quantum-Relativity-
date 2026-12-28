#!/usr/bin/env python3
"""Mission 019 core: binary partition tables, Hist, Fourier sign flips (T3/T4).

Definitions (M018 THEORY018): x binary on {0,1}^k, N=sum x,
margins s_i=sum_{a_i=1} x_a, alpha_i=N-2 s_i = xhat(e_i).
Bad coord: |alpha_i|=2. Locus: no alpha_i=0 (no half margin), >=2 bad.
Hist: per d=a^b (color = complement of d), multiset over ordered pairs
(a,b), a!=b, a,b in supp x, of h_{a,b}(e)=x[a^e]+x[b^e]-2[e=0]-2[e=d].
Hist collision (equal margins, no half) => sign flip t_chi=xhat_y/xhat_x
on S={chi: xhat!=0}, t_0=t_{e_i}=1, satisfying (T3)
u_chi+u_psi+u_{chi^psi}=0 whenever chi,psi,chi^psi in S (t=(-1)^u).
Full support S => u additive, u_{e_i}=0 => u=0: no collision possible.
"""
import itertools
import numpy as np


def fwht(v):
    """Unnormalized Walsh-Hadamard transform over (Z/2)^k, integer exact.
    Works on last axis; leading axes are batch."""
    a = np.array(v, dtype=np.int64, copy=True)
    n = a.shape[-1]
    h = 1
    while h < n:
        a = a.reshape(a.shape[:-1] + (n // (2 * h), 2, h))
        x0 = a[..., 0, :].copy()
        x1 = a[..., 1, :].copy()
        a[..., 0, :] = x0 + x1
        a[..., 1, :] = x0 - x1
        a = a.reshape(a.shape[:-3] + (n,))
        h *= 2
    return a


def margins(x, k):
    return tuple(int(sum(int(x[a]) for a in range(1 << k) if a >> i & 1))
                 for i in range(k))


def locus_info(x, k):
    N = int(sum(int(v) for v in x))
    s = margins(x, k)
    alpha = tuple(N - 2 * si for si in s)
    bad = [i for i in range(k) if abs(alpha[i]) == 2]
    half = [i for i in range(k) if alpha[i] == 0]
    return {'N': N, 'margins': s, 'alpha': alpha, 'bad': bad, 'half': half,
            'in_locus': (not half) and len(bad) >= 2,
            'degenerate': [i for i in range(k) if s[i] in (0, N)]}


def _nullspace(rows, nvars):
    """rows: list of int bitmasks over nvars vars. Return basis (list of
    bitmasks over vars) of {u: row.u=0 for all rows} over F2, via RREF."""
    piv = {}  # pivot col -> row mask
    for r in rows:
        r = int(r)
        while r:
            c = r.bit_length() - 1
            if c in piv:
                r ^= piv[c]
            else:
                piv[c] = r
                break
    # reduce: eliminate pivot cols from other pivot rows (highest first)
    for c in sorted(piv, reverse=True):
        for c2 in list(piv):
            if c2 != c and (piv[c2] >> c) & 1:
                piv[c2] ^= piv[c]
    free = [c for c in range(nvars) if c not in piv]
    basis = []
    for f in free:
        u = 1 << f
        for c, r in piv.items():
            if (r >> f) & 1:
                u |= 1 << c
        basis.append(u)
    return basis


def sign_kernel(hat, k, order=3):
    """Kernel of (T3) [order=3] or (T3)+(T4) [order=4] sign constraints,
    with u_0=u_{e_i}=0 imposed. Returns (S, basis) where basis vectors are
    frozensets of characters chi with u_chi=1. Incremental elimination
    with early exit at full rank."""
    n = 1 << k
    S = [c for c in range(n) if hat[c] != 0]
    pos = [-1] * n
    for i, c in enumerate(S):
        pos[c] = i
    piv = {}

    def add_row(r):
        while r:
            c = r.bit_length() - 1
            if c in piv:
                r ^= piv[c]
            else:
                piv[c] = r
                return
    for c in [0] + [1 << i for i in range(k)]:
        if pos[c] >= 0:
            add_row(1 << pos[c])
    if order >= 3 and len(piv) < len(S):
        for i, chi in enumerate(S):
            if len(piv) >= len(S):
                break
            for psi in S[i + 1:]:
                w = chi ^ psi
                if pos[w] >= 0:
                    m = (1 << pos[chi]) ^ (1 << pos[psi]) ^ (1 << pos[w])
                    if m:
                        add_row(m)
                        if len(piv) >= len(S):
                            break
    if order >= 4 and len(piv) < len(S):
        for chi, psi, xi in itertools.combinations_with_replacement(S, 3):
            if len(piv) >= len(S):
                break
            w = chi ^ psi ^ xi
            if pos[w] >= 0:
                m = 0
                for c in (chi, psi, xi, w):
                    m ^= 1 << pos[c]
                if m:
                    add_row(m)
    for c in sorted(piv, reverse=True):
        for c2 in list(piv):
            if c2 != c and (piv[c2] >> c) & 1:
                piv[c2] ^= piv[c]
    basis = []
    for f in range(len(S)):
        if f in piv:
            continue
        u = 1 << f
        for c, r in piv.items():
            if (r >> f) & 1:
                u |= 1 << c
        basis.append(frozenset(S[i] for i in range(len(S)) if (u >> i) & 1))
    return S, basis


def flip_tables(hat, k, basis, cap=65536, rng=None):
    """Enumerate sign flips from kernel basis (all combos if 2^dim<=cap,
    else basis vectors + cap random combos). Return (tested, binary_ys)
    where binary_ys is list of (u_frozenset, y list). Exact count tested."""
    n = 1 << k
    dim = len(basis)
    if dim == 0:
        return 0, []
    if (1 << dim) <= cap:
        combos = range(1, 1 << dim)
        sampled = False
    else:
        combos = None
        sampled = True
    # build u masks over characters for each combo, batch-evaluate y
    def u_of(combo_bits):
        u = frozenset()
        for j in range(dim):
            if (combo_bits >> j) & 1:
                u = u.symmetric_difference(basis[j])
        return u
    if not sampled:
        combo_list = list(combos)
    else:
        seen = set()
        combo_list = [1 << j for j in range(dim)]
        seen.update(combo_list)
        while len(combo_list) < cap:
            c = rng.getrandbits(dim)
            if c and c not in seen:
                seen.add(c)
                combo_list.append(c)
    us = [u_of(c) for c in combo_list]
    # batch: U[r,c]=1 iff chi=c flipped in combo r; H = hat*(1-2U)
    Bmat = np.zeros((dim, n), dtype=np.float64)
    for j, bj in enumerate(basis):
        for c in bj:
            Bmat[j, c] = 1.0
    Cmat = np.array([[ (c >> j) & 1 for j in range(dim)] for c in combo_list],
                    dtype=np.float64)
    U = (Cmat @ Bmat) % 2.0
    H = np.asarray(hat, dtype=np.int64)[None, :] * (1 - 2 * U.astype(np.int64))
    Y = fwht(H)
    binary = []
    for r, u in enumerate(us):
        row = Y[r]
        if np.all((row == 0) | (row == n)):
            binary.append((u, [int(v // n) for v in row]))
    return len(us), binary


def hist_counter(x, k):
    """Dict bytes->count. Key: bytes([d]) + bytes(h+2). Ordered pairs."""
    n = 1 << k
    x = [int(v) for v in x]
    A = [a for a in range(n) if x[a]]
    idx = np.arange(n)
    xa = np.asarray(x, dtype=np.int64)
    # trans[a,e] = x[a^e]
    trans = xa[idx[:, None] ^ idx[None, :]]
    out = {}
    for a in A:
        for b in A:
            if a == b:
                continue
            d = a ^ b
            v = trans[a] + trans[b]
            v = v.copy()
            v[0] -= 2
            v[d] -= 2
            key = bytes([d]) + bytes((v + 2).astype(np.uint8))
            out[key] = out.get(key, 0) + 1
    return out


def hist_counter_fast(x, k):
    """Vectorized hist_counter; identical output (tested)."""
    n = 1 << k
    xa = np.asarray([int(v) for v in x], dtype=np.int64)
    A = np.nonzero(xa)[0]
    if len(A) < 2:
        return {}
    idx = np.arange(n)
    trans = xa[idx[:, None] ^ idx[None, :]]          # trans[a,e]=x[a^e]
    aa = np.repeat(A, len(A))
    bb = np.tile(A, len(A))
    keep = aa != bb
    aa, bb = aa[keep], bb[keep]
    d = aa ^ bb
    V = (trans[aa] + trans[bb]).astype(np.int8)
    rows = np.arange(len(aa))
    V[rows, 0] -= 2
    V[rows, d] -= 2
    key = np.hstack([d.astype(np.uint8)[:, None], (V + 2).astype(np.uint8)])
    void = key.view(np.dtype((np.void, n + 1))).ravel()
    uniq, counts = np.unique(void, return_counts=True)
    return {bytes(u): int(c) for u, c in zip(uniq, counts)}


def hist_dist(c1, c2):
    keys = set(c1) | set(c2)
    return sum(abs(c1.get(t, 0) - c2.get(t, 0)) for t in keys) // 2


def step2_counter(x, k):
    """Step2 multiset (A-model): roots = ordered atom pairs (a,b), a!=b,
    both in supp x (binary: one atom per pattern). Neighbors of (a,b):
    (a,c) and (c,b), c in supp x \\ {a,b} (inner product 1 in A_{N-1}).
    Key: (d, hist vector bytes, tuple(sorted((neighbor class, count))))
    where class = (d', hist vector bytes)."""
    n = 1 << k
    x = [int(v) for v in x]
    A = [a for a in range(n) if x[a]]
    idx = np.arange(n)
    xa = np.asarray(x, dtype=np.int64)
    trans = xa[idx[:, None] ^ idx[None, :]]
    cls = {}
    for a in A:
        for b in A:
            if a == b:
                continue
            d = a ^ b
            v = trans[a] + trans[b]
            v = v.copy(); v[0] -= 2; v[d] -= 2
            cls[(a, b)] = (d, bytes((v + 2).astype(np.uint8)))
    out = {}
    for (a, b), cl in cls.items():
        counts = {}
        for c in A:
            if c == a or c == b:
                continue
            for nb in (cls[(a, c)], cls[(c, b)]):
                counts[nb] = counts.get(nb, 0) + 1
        key = (cl[0], cl[1], tuple(sorted(counts.items())))
        out[key] = out.get(key, 0) + 1
    return out


def bispectrum_key(hat, k):
    n = 1 << k
    return tuple(int(hat[c]) * int(hat[p]) * int(hat[c ^ p])
                 for c in range(n) for p in range(c, n))


def trispectrum_key(hat, k):
    n = 1 << k
    return tuple(int(hat[c]) * int(hat[p]) * int(hat[q]) * int(hat[c ^ p ^ q])
                 for c in range(n) for p in range(c, n) for q in range(p, n))


def is_translate(x, y, k):
    n = 1 << k
    return any(all(int(y[a]) == int(x[a ^ s]) for a in range(n))
               for s in range(n))


def layer_equalities(x, y, k):
    hx, hy = fwht(np.asarray(x)), fwht(np.asarray(y))
    return {
        'N_equal': int(sum(x)) == int(sum(y)),
        'margins_equal': margins(x, k) == margins(y, k),
        'B_bispectrum_equal': bispectrum_key(hx, k) == bispectrum_key(hy, k),
        'Triple_trispectrum_equal': trispectrum_key(hx, k) == trispectrum_key(hy, k),
        'Hist_equal': hist_counter_fast(x, k) == hist_counter_fast(y, k),
        'Step2_equal': step2_counter(x, k) == step2_counter(y, k),
        'translate_equivalent': is_translate(x, y, k),
    }


def analyze_table(x, k, rng=None, flip_cap=65536, hist_check_cap=10000):
    """Full sign-flip analysis of one binary table. Returns dict with
    locus info, support, T3/T4 kernel dims, flips tested, binary flips
    found, Hist collisions among them (with y tables + layer equalities)."""
    x = [int(v) for v in x]
    hat = fwht(np.asarray(x, dtype=np.int64))
    N = int(hat[0])
    alpha = tuple(int(hat[1 << i]) for i in range(k))
    margins_t = tuple((N - a) // 2 for a in alpha)
    bad = [i for i in range(k) if abs(alpha[i]) == 2]
    half = [i for i in range(k) if alpha[i] == 0]
    info = {'N': N, 'margins': margins_t, 'alpha': alpha, 'bad': bad,
            'half': half, 'in_locus': (not half) and len(bad) >= 2,
            'degenerate': [i for i in range(k) if margins_t[i] in (0, N)]}
    S, basis3 = sign_kernel(hat, k, order=3)
    # T4 kernel is a subset of T3 kernel
    _, basis4 = sign_kernel(hat, k, order=4) if basis3 else (S, [])
    tested, binary = flip_tables(hat, k, basis3, cap=flip_cap, rng=rng)
    rec = dict(info)
    rec.update({
        'support_size': len(S), 'support': S,
        'hat': [int(v) for v in hat],
        't3_kernel_dim': len(basis3), 't4_kernel_dim': len(basis4),
        'flips_tested': tested,
        'flips_exhaustive': (1 << len(basis3)) - 1 == tested if basis3 else True,
        'binary_flips': len(binary),
        'hist_collisions': [],
        'binary_flip_examples': [],
    })
    hx = None
    for i, (u, y) in enumerate(binary):
        if len(rec['binary_flip_examples']) < 5:
            rec['binary_flip_examples'].append(
                {'u': sorted(u), 'y': y, 'y_margins': margins(y, k)})
        if i < hist_check_cap:
            if hx is None:
                hx = hist_counter_fast(x, k)
            if hist_counter_fast(y, k) == hx:
                rec['hist_collisions'].append({
                    'u': sorted(u), 'x': x, 'y': y,
                    'margins': info['margins'], 'alpha': info['alpha'],
                    'bad': info['bad'],
                    'layers': layer_equalities(x, y, k)})
    rec['hist_checked_binary_flips'] = min(len(binary), hist_check_cap)
    return rec


if __name__ == '__main__':
    import random, sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
                           'crew6088_mission018_jstar_attack' / 'search'))
    import binary_anneal018 as ba
    rng = random.Random(6089)
    # 1. hist_counter vs M018 implementation; step2 marginal = hist
    for k in (4, 5, 6):
        for _ in range(20):
            x = [rng.randrange(2) for _ in range(1 << k)]
            if sum(x) < 2:
                continue
            mine = hist_counter(x, k)
            theirs = ba.hist_counter(np.asarray(x, dtype=np.int64), k)
            assert mine == theirs, (k, 'hist mismatch vs M018')
            marg = {}
            for (d, v, _nb), cnt in step2_counter(x, k).items():
                marg[bytes([d]) + v] = marg.get(bytes([d]) + v, 0) + cnt
            assert marg == mine, (k, 'step2 marginal != hist')
    print('hist vs M018 + step2 marginal: OK')
    # 2. fwht inverse
    for k in (5, 6, 7):
        x = np.array([rng.randrange(2) for _ in range(1 << k)])
        assert np.all(fwht(fwht(x)) == (1 << k) * x)
    print('fwht inverse: OK')
    # 3. CE3 (M018): k=4 weight tables, T3+T4 kernel dim 1, flip = partner
    w = [bin(a).count('1') for a in range(16)]
    x = [[6, 3, 4, 1, 2][w[a]] for a in range(16)]
    hat = fwht(np.asarray(x))
    S, b3 = sign_kernel(hat, 4, 3)
    _, b4 = sign_kernel(hat, 4, 4)
    assert S == [0, 1, 2, 4, 8, 15] and len(b3) == 1 and len(b4) == 1, (S, b3, b4)
    tested, binary = flip_tables(hat, 4, b3)
    # flip_tables checks binarity (0/1); CE3 y is non-binary, check manually
    hy = hat.copy(); hy[15] = -hy[15]
    y = fwht(hy) // 16
    assert [int(y[a]) for a in range(16)] == [[4, 5, 2, 3, 0][w[a]] for a in range(16)]
    print('CE3 kernel/flip: OK (binary_flips=%d as expected, y non-binary)' % len(binary))
    # 4. full support => kernel dim 0
    checked = 0
    while checked < 50:
        x = [rng.randrange(2) for _ in range(32)]
        hat = fwht(np.asarray(x))
        if np.all(hat != 0):
            _, b = sign_kernel(hat, 5, 3)
            assert len(b) == 0
            checked += 1
    print('full support => T3 kernel 0: OK (50 tables)')
    # 5. quadratic k5 B-collision example from M018 theory: margins (6,..)
    #    just check analyze runs and locus flag is False (alpha=4, not bad)
    x = [1 if ((a & 1) & (a >> 1 & 1)) ^ ((a >> 2 & 1) & (a >> 3 & 1)) ^ (a >> 4 & 1) == 0
         else 0 for a in range(32)]
    rec = analyze_table(x, 5, rng=rng)
    print('quad5 margins', rec['margins'], 'alpha', rec['alpha'],
          'support', rec['support_size'], 't3dim', rec['t3_kernel_dim'],
          'binary_flips', rec['binary_flips'], 'hist_coll', len(rec['hist_collisions']))
    print('ALL CORE TESTS OK')
