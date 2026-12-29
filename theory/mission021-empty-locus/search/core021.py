#!/usr/bin/env python3
"""Mission 021 search core. Binary x on {0,1}^k, k>=6, >=1 half margin
(alpha_i=N-2s_i=0 for i in H), equal margins, Hist per fiber d=a^b:
multiset over ordered roots a!=b in supp x of
v(e)=x[a^e]+x[b^e]-2[e=0]-2[e=d] (A-model; D-model equivalent, M018).
Conjugacy within equal margins = H-flips (translations supported on H);
a general translate with equal margins is automatically an H-flip.
J* collision here = Hist equal + Step2 equal + Triple (trispectrum)
equal, nonconjugate, equal margins (detector identically zero on
partition families, M020 theory sec.5). Reuses M019 core019
(Hist/Step2/Triple/T3-T4 sign kernel) and M020 core020 (check_pair).

Target locus (M020 Theorem 8, with k<=5 now closed exhaustively by
M020 search stage1, so k>=6): minimal flipped chi, R=supp chi,
a=|R\\H|, b=|R cap H|>=1, 2<=r=a+b<k; vanishing z_{R\\J}=0
(J nonempty subset R\\H) if a>=1; delta-parity marginal on R;
bad relation Theta covering [k], m<=|H|+1; J* needs L=m+|gamma|>=5.
Search-side necessary condition used throughout: the T3 sign kernel
(u_0=u_{e_i}=0 for i not in H; e_i not in S for i in H) must strictly
contain the H-flip subspace {u_chi=chi_H.tau}; excess_dim>0 is
necessary for any nonconjugate Hist collision partner of x.
"""
import hashlib
import sys
from pathlib import Path

import numpy as np

_BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_BASE / 'crew6089_mission019_binary_nearhalf' / 'search'))
sys.path.insert(0, str(_BASE / 'crew6090_mission020_half_margin' / 'search'))
import core019 as C  # noqa: E402
import core020 as D  # noqa: E402


def mask_to_x(mask, k):
    return [(mask >> a) & 1 for a in range(1 << k)]


def x_to_mask(x):
    m = 0
    for a, v in enumerate(x):
        if v:
            m |= 1 << a
    return m


def supp_list(mask, k):
    return [a for a in range(1 << k) if (mask >> a) & 1]


def alpha_of_mask(mask, k):
    n = 1 << k
    N = mask.bit_count()
    out = []
    for i in range(k):
        s = sum(1 for a in range(n) if (mask >> a) & 1 and (a >> i) & 1)
        out.append(N - 2 * s)
    return tuple(out)


def hat_of_x(x):
    return C.fwht(np.asarray(x, dtype=np.int64))


def batch_hat(masks, k, chunk=4000):
    """Yield (mask, hat ndarray) in chunks; memory-bounded."""
    n = 1 << k
    masks = list(masks)
    for s0 in range(0, len(masks), chunk):
        part = masks[s0:s0 + chunk]
        X = np.array([[(m >> a) & 1 for a in range(n)] for m in part],
                     dtype=np.int64)
        H = C.fwht(X)
        for idx, m in enumerate(part):
            yield m, H[idx]


def group_digest(alpha, hat):
    """Digest of (|alpha|, |hat|^2). Equal Hist + equal margins up to
    translation => equal (|alpha|, |hat|^2) (autocorrelation), hence
    equal digest. Digest collisions only merge groups (extra exact
    checks); they cannot cause a missed collision."""
    h = hashlib.blake2b(digest_size=16)
    h.update(np.array([abs(a) for a in alpha], dtype=np.int64).tobytes())
    h.update((hat.astype(np.int64) ** 2).astype(np.int64).tobytes())
    return h.digest()


# ---- mask translation via block swaps (pattern-index bit flips) ----
_SWAP_MASKS = {}


def _swap_masks(k):
    if k not in _SWAP_MASKS:
        n = 1 << k
        pairs = []
        for i in range(k):
            lo = 0  # bits a with a_i=0
            for a in range(n):
                if not (a >> i) & 1:
                    lo |= 1 << a
            pairs.append((lo, ((1 << n) - 1) ^ lo, 1 << i))
        _SWAP_MASKS[k] = pairs
    return _SWAP_MASKS[k]


def translate_mask(mask, s, k):
    """Table y[a]=x[a^s] as mask, given x as mask."""
    m = mask
    for i, (lo, hi, sh) in enumerate(_swap_masks(k)):
        if (s >> i) & 1:
            m = ((m & lo) << sh) | ((m & hi) >> sh)
    return m


def is_translate_mask(mx, my, k):
    """Return s with translate_mask(mx,s,k)==my, or None.
    s must send a fixed a0 in supp x to some b in supp y: s=a0^b."""
    if mx.bit_count() != my.bit_count():
        return None
    if mx == my:
        return 0
    sx = supp_list(mx, k)
    if not sx:
        return None
    a0 = sx[0]
    for b in supp_list(my, k):
        s = a0 ^ b
        if translate_mask(mx, s, k) == my:
            return s
    return None


def cluster_translates(masks, k):
    """Cluster masks by translation equivalence. Returns list of
    clusters (each a list of masks); first element is the rep."""
    clusters = []
    reps = []
    for m in masks:
        placed = False
        for idx, r in enumerate(reps):
            if is_translate_mask(r, m, k) is not None:
                clusters[idx].append(m)
                placed = True
                break
        if not placed:
            reps.append(m)
            clusters.append([m])
    return clusters


def _mix64(x):
    x = x ^ (x >> np.uint64(33)); x = x * np.uint64(0xff51afd7ed558ccd)
    x = x ^ (x >> np.uint64(33)); x = x * np.uint64(0xc4ceb9fe1a85ec53)
    return x ^ (x >> np.uint64(33))


def hist_sketch(masks, k, seed=609102):
    """Batch Hist multiset sketch hash (uint64) per mask, adaptive
    chunking (M020 stage2 sketch). Hist-equal => sketch equal for the
    fixed rho; sketch collisions only add exact checks."""
    n = 1 << k
    rng = np.random.default_rng(seed)
    rho = rng.integers(-1000, 1001, size=(2, n)).astype(np.int64)
    rhohat = C.fwht(rho)
    masks = list(masks)
    out = np.zeros(len(masks), dtype=np.uint64)
    idx = 0
    while idx < len(masks):
        # bound pair-array size: chunk * pairs(Nmax~n/2..n) <= ~4M
        pairs_est = max(1, (n // 2) * (n // 2 - 1) // 2)
        chunk_n = int(max(25, min(4000, 4_000_000 // pairs_est)))
        chunk = masks[idx:idx + chunk_n]
        T = len(chunk)
        X = np.array([[(m >> a) & 1 for a in range(n)] for m in chunk],
                     dtype=np.int64)
        hat = C.fwht(X)
        R = [C.fwht(hat * rhohat[t][None, :]) // n for t in range(2)]
        Ns = X.sum(axis=1)
        Nmax = int(Ns.max()) if T else 0
        if Nmax >= 2:
            order = np.argsort(-X, axis=1, kind='stable')[:, :Nmax]
            valid = np.arange(Nmax)[None, :] < Ns[:, None]
            ii, jj = np.triu_indices(Nmax, 1)
            a = order[:, ii]; b = order[:, jj]
            d = a ^ b
            vp = valid[:, ii] & valid[:, jj]
            rows = np.arange(T)[:, None]
            with np.errstate(over='ignore'):
                H = []
                for t in range(2):
                    H.append(R[t][rows, a] + R[t][rows, b]
                             - 2 * rho[t][0] - 2 * rho[t][d])
                key = (_mix64(H[0].astype(np.uint64)
                              ^ (np.uint64(0x9e3779b97f4a7c15)
                                 * (d.astype(np.uint64) + 1)))
                       + _mix64(H[1].astype(np.uint64)
                                + np.uint64(0xbf58476d1ce4e5b9)
                                * (d.astype(np.uint64) + 7)))
                out[idx:idx + T] = np.where(vp, key, np.uint64(0)).sum(axis=1)
        idx += T
    return out


def _rank_f2(vectors):
    piv = {}
    for v in vectors:
        v = int(v)
        while v:
            c = v.bit_length() - 1
            if c in piv:
                v ^= piv[c]
            else:
                piv[c] = v
                break
    return len(piv)


def hflip_rank(S, H):
    """Rank of H-flip sign patterns u_tau(chi)=chi_H.tau on S."""
    pos = {c: i for i, c in enumerate(S)}
    vecs = []
    for h in H:
        v = 0
        for c in S:
            if (c >> h) & 1:
                v |= 1 << pos[c]
        vecs.append(v)
    return _rank_f2(vecs)


def eff_rank(S):
    return _rank_f2(S)


def locus_tags(x, k, hat=None):
    if hat is None:
        hat = hat_of_x(x)
    N = int(hat[0])
    alpha = tuple(int(hat[1 << i]) for i in range(k))
    H = [i for i in range(k) if alpha[i] == 0]
    S = [c for c in range(1 << k) if hat[c] != 0]
    return {
        'k': k, 'N': N, 'alpha': alpha, 'H': H, 'n_half': len(H),
        'margins': tuple((N - a) // 2 for a in alpha),
        'support_size': len(S), 'support': S,
        'eff_rank': eff_rank(S),
        'degenerate': [i for i in range(k) if abs(alpha[i]) == N and N > 0],
        'wt_support_hist': {str(w): sum(1 for c in S
                                        if bin(c).count('1') == w)
                            for w in range(k + 1)},
    }


def check_pair_full(x, y, k):
    """M020 check_pair + J* flag. x,y lists. Collision = Hist equal,
    non-translate, equal-margin translate exists."""
    rec = D.check_pair(x, y, k)
    rec['jstar_collision'] = bool(
        rec['collision'] and rec.get('layers', {}).get('Step2_equal')
        and rec.get('layers', {}).get('Triple_trispectrum_equal'))
    return rec


def analyze_signflip(x, k, rng=None, flip_cap=4096, hist_cap=200,
                     keep_near=3, t4_max_support=96):
    """T3/T4 kernel + binary-flip analysis of one half-margin table.
    Returns dims, excess over H-flip subspace, binary flip counts by
    class, preserved nonconjugate Hist collisions (with layers/J*),
    and capped near-miss examples (binary non-translate flips whose
    Hist differs)."""
    x = [int(v) for v in x]
    hat = hat_of_x(x)
    tags = locus_tags(x, k, hat)
    S, basis3 = C.sign_kernel(hat, k, order=3)
    if basis3 and len(S) <= t4_max_support:
        _, basis4 = C.sign_kernel(hat, k, order=4)
        t4_dim = len(basis4)
    elif not basis3:
        t4_dim = 0
    else:
        t4_dim = None  # capped: |S| too large for exact T4 kernel
    hr = hflip_rank(S, tags['H'])
    tested, binary = flip_tables_fast(hat, k, S, basis3,
                                      cap=flip_cap, rng=rng)
    mx = x_to_mask(x)
    trans_set = ({translate_mask(mx, s, k) for s in range(1 << k)}
                 if binary else set())
    n_trans = 0
    nontrans = []  # (u, y, mask)
    for u, y in binary:
        my = x_to_mask(y)
        if my in trans_set:
            n_trans += 1
        else:
            nontrans.append((u, y, my))
    n_nontrans = len(nontrans)
    collisions = []
    near = []
    hist_checked = 0
    sketch_equal = 0
    if nontrans:
        # Hist-equal => sketch equal: batch sketch filter, exact-check
        # only sketch-equal flips (rigorous, no false negatives).
        sk = hist_sketch([mx] + [m for _, _, m in nontrans], k)
        hx = None
        for (u, y, my), sk_y in zip(nontrans, sk[1:]):
            if int(sk_y) == int(sk[0]):
                sketch_equal += 1
                if hist_checked < hist_cap:
                    hist_checked += 1
                    if hx is None:
                        hx = C.hist_counter_fast(x, k)
                    if C.hist_counter_fast(y, k) == hx:
                        rec = check_pair_full(x, y, k)
                        rec['u'] = list(u)
                        collisions.append(rec)
            elif len(near) < keep_near:
                if hx is None:
                    hx = C.hist_counter_fast(x, k)
                near.append({'u': list(u), 'y': y,
                             'hist_dist': C.hist_dist(
                                 hx, C.hist_counter_fast(y, k))})
    return {
        'tags': {kk: tags[kk] for kk in
                 ('k', 'N', 'alpha', 'H', 'n_half', 'margins',
                  'support_size', 'eff_rank', 'degenerate',
                  'wt_support_hist')},
        'support': S,
        't3_dim': len(basis3), 't4_dim': t4_dim,
        'hflip_rank': hr,
        'excess_dim': len(basis3) - hr,
        'excess_dim_t4': (None if t4_dim is None else t4_dim - hr),
        'flips_tested': tested,
        'flips_exhaustive': (1 << len(basis3)) - 1 == tested
        if basis3 else True,
        'binary_flips': len(binary),
        'binary_translate_flips': n_trans,
        'binary_nontranslate_flips': n_nontrans,
        'hist_checked_nontranslate': hist_checked,
        'sketch_equal_nontranslate': sketch_equal,
        'collisions': collisions,
        'near_misses': near,
    }


def flip_tables_fast(hat, k, S, basis, cap=4096, rng=None):
    """Equivalent to core019.flip_tables but avoids per-combo frozenset
    construction (the bottleneck when dim/binary flips are large).
    basis: list of frozensets of characters (from C.sign_kernel).
    Returns (tested, [(u_sorted_list, y_list), ...]) binary flips."""
    n = 1 << k
    dim = len(basis)
    if dim == 0:
        return 0, []
    if (1 << dim) <= cap:
        combo_list = list(range(1, 1 << dim))
    else:
        seen = set()
        combo_list = [1 << j for j in range(dim)]
        seen.update(combo_list)
        while len(combo_list) < cap:
            c = rng.getrandbits(dim)
            if c and c not in seen:
                seen.add(c)
                combo_list.append(c)
    Bmat = np.zeros((dim, n), dtype=np.float64)
    for j, bj in enumerate(basis):
        for c in bj:
            Bmat[j, c] = 1.0
    carr = np.array(combo_list, dtype=np.int64)
    Cmat = ((carr[:, None] >> np.arange(dim)[None, :]) & 1).astype(
        np.float64)
    U = (Cmat @ Bmat) % 2.0
    H = np.asarray(hat, dtype=np.int64)[None, :] * \
        (1 - 2 * U.astype(np.int64))
    Y = C.fwht(H)
    binary = []
    good = np.flatnonzero(np.all((Y == 0) | (Y == n), axis=1))
    for r in good:
        u = [c for c in S if U[r, c] == 1.0]
        binary.append((u, [int(v // n) for v in Y[r]]))
    return len(combo_list), binary
