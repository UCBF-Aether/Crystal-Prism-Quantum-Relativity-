#!/usr/bin/env python3
"""Mission 019 Stage 1: structured families, binary, >=2 bad, no half.
Families: all quadratics k=5,6; sparse monomials deg<=3/4 k=5,6,7;
product/xor-sum/OR of subcube functions; switching perturbations
(flip 2/4 points, flip affine subspaces) of bent/plateaued/parity bases;
Maiorana-McFarland bent sample k=6; random prescribed-margin locus tables;
random small-N subsets. Every in-locus table is deduplicated up to
translation (Hist/kernel/binary-flip invariant) and analyzed for T3
kernel, binary sign flips, Hist collisions. Counts exact per subfamily.
Checkpoint: stage1_structured.json + stage1_structured.log after each
subfamily. Seed 6089. Rerunnable: python3 stage1_structured019.py
"""
import collections, itertools, json, random, time
from pathlib import Path
import numpy as np
import core019 as C

HERE = Path(__file__).resolve().parent
OUT = HERE / 'stage1_structured.json'
LOG = HERE / 'stage1_structured.log'
rng = random.Random(6089)
results = {'stage': 1, 'seed': 6089, 'subfamilies': {}}
_logf = open(LOG, 'w')


def log(msg):
    print(msg, flush=True)
    _logf.write(msg + '\n'); _logf.flush()


def checkpoint():
    json.dump(results, open(OUT, 'w'), indent=1, default=str)


def mask_to_x(mask, k):
    return [(mask >> a) & 1 for a in range(1 << k)]


def coord_masks(k):
    return [sum(1 << a for a in range(1 << k) if a >> i & 1) for i in range(k)]


CM = {k: coord_masks(k) for k in (5, 6, 7)}


def locus_of_mask(mask, k):
    N = bin(mask).count('1')
    alpha = tuple(N - 2 * bin(mask & CM[k][i]).count('1') for i in range(k))
    bad = sum(1 for v in alpha if abs(v) == 2)
    half = sum(1 for v in alpha if v == 0)
    return N, alpha, bad, half


_SWAP = {}
def _swap_masks(k):
    if k not in _SWAP:
        A, B = [], []
        for i in range(k):
            a = sum(1 << c for c in range(1 << k) if not (c >> i & 1))
            b = sum(1 << c for c in range(1 << k) if (c >> i & 1))
            A.append(a); B.append(b)
        _SWAP[k] = (A, B)
    return _SWAP[k]


def canonical_translate(mask, k):
    A, B = _swap_masks(k)
    best = mask
    for s in range(1, 1 << k):
        m = mask
        ss = s
        i = 0
        while ss:
            if ss & 1:
                m = ((m & A[i]) << (1 << i)) | ((m & B[i]) >> (1 << i))
            ss >>= 1; i += 1
        if m < best:
            best = m
    return best


def analyze_masks(masks, k, generated, in_locus_generated, extra=None):
    """masks: iterable of distinct in-locus masks. Dedupe up to translation,
    analyze reps. Return stats dict."""
    masks = list(masks)
    reps = {}
    for m in masks:
        reps.setdefault(canonical_translate(m, k), m)
    stats = {'k': k, 'generated': generated,
             'in_locus_generated': in_locus_generated,
             'distinct_in_locus': len(masks),
             'translation_classes_analyzed': len(reps),
             'kernel_dim_hist': collections.Counter(),
             'support_size_min': None, 'support_size_hist': collections.Counter(),
             'flips_tested_total': 0, 'binary_flips_total': 0,
             'hist_checked_total': 0, 'hist_collisions': [],
             'binary_flip_examples': [], 'best_example': None}
    if extra:
        stats.update(extra)
    best_key = None
    for rep in reps:
        x = mask_to_x(rep, k)
        rec = C.analyze_table(x, k, rng=rng)
        assert rec['in_locus'], (k, rec['margins'])
        stats['kernel_dim_hist'][rec['t3_kernel_dim']] += 1
        stats['support_size_hist'][rec['support_size']] += 1
        if stats['support_size_min'] is None or rec['support_size'] < stats['support_size_min']:
            stats['support_size_min'] = rec['support_size']
        stats['flips_tested_total'] += rec['flips_tested']
        stats['binary_flips_total'] += rec['binary_flips']
        stats['hist_checked_total'] += rec['hist_checked_binary_flips']
        stats['hist_collisions'].extend(rec['hist_collisions'])
        if rec['binary_flips'] and len(stats['binary_flip_examples']) < 3:
            ex = rec['binary_flip_examples'][0]
            stats['binary_flip_examples'].append(
                {'x': x, 'y': ex['y'], 'u': ex['u'], 'margins': rec['margins'],
                 'alpha': rec['alpha'], 'bad': rec['bad'],
                 'hist_dist': C.hist_dist(C.hist_counter_fast(x, k),
                                          C.hist_counter_fast(ex['y'], k))})
        key = (rec['t3_kernel_dim'], -rec['support_size'])
        if best_key is None or key > best_key:
            best_key = key
            stats['best_example'] = {
                'x': x, 'margins': rec['margins'], 'alpha': rec['alpha'],
                'bad': rec['bad'], 'support_size': rec['support_size'],
                'support': rec['support'], 't3_kernel_dim': rec['t3_kernel_dim'],
                't4_kernel_dim': rec['t4_kernel_dim'],
                'binary_flips': rec['binary_flips']}
    stats['kernel_dim_hist'] = {str(a): b for a, b in sorted(stats['kernel_dim_hist'].items())}
    stats['support_size_hist'] = {str(a): b for a, b in sorted(stats['support_size_hist'].items())}
    return stats


def run_family(name, k, mask_iter, generated, extra=None):
    """mask_iter yields masks (with multiplicity); filter locus, collect
    distinct in-locus, analyze, checkpoint."""
    t = time.time()
    inloc_gen = 0
    distinct = set()
    for mask in mask_iter:
        N, alpha, bad, half = locus_of_mask(mask, k)
        if bad >= 2 and half == 0:
            inloc_gen += 1
            distinct.add(mask)
    stats = analyze_masks(distinct, k, generated, inloc_gen, extra)
    stats['seconds'] = round(time.time() - t, 1)
    results['subfamilies'][name] = stats
    checkpoint()
    log(f"{name}: gen={generated} inloc={inloc_gen} distinct={len(distinct)} "
        f"classes={stats['translation_classes_analyzed']} "
        f"kerneldim={stats['kernel_dim_hist']} minsupp={stats['support_size_min']} "
        f"binflips={stats['binary_flips_total']} histcoll={len(stats['hist_collisions'])} "
        f"({stats['seconds']}s)")
    return stats


# ---------- A. all quadratics k=5,6 (batch) ----------
def quad_all(k):
    n = 1 << k
    mons = [()] + [(i,) for i in range(k)] + list(itertools.combinations(range(k), 2))
    M = np.zeros((n, len(mons)))
    for a in range(n):
        for j, mon in enumerate(mons):
            M[a, j] = 1.0 if all(a >> i & 1 for i in mon) else 0.0
    coord = np.array([[a >> i & 1 for i in range(k)] for a in range(n)], dtype=float)
    total = 1 << len(mons)
    pat = collections.Counter()
    inloc_masks = []
    inloc = 0
    for start in range(0, total, 262144):
        idx = np.arange(start, min(start + 262144, total))
        Cf = ((idx[:, None] >> np.arange(len(mons))[None, :]) & 1).astype(float)
        F = (Cf @ M.T) % 2.0
        N = F.sum(1); alpha = N[:, None] - 2 * (F @ coord)
        bad = (np.abs(alpha) == 2).sum(1); half = (alpha == 0).sum(1)
        sel = np.nonzero((bad >= 2) & (half == 0))[0]
        inloc += len(sel)
        for r in sel:
            inloc_masks.append(sum(int(F[r, a]) << a for a in range(n)))
        for row in alpha:
            pat[tuple(sorted(np.abs(row).astype(int).tolist()))] += 1
    t = time.time()
    stats = analyze_masks(set(inloc_masks), k, total, inloc,
                          {'abs_alpha_patterns': {str(a): b for a, b in sorted(pat.items())}})
    stats['seconds'] = round(time.time() - t, 1)
    results['subfamilies'][f'quad_all_k{k}'] = stats
    checkpoint()
    log(f"quad_all_k{k}: gen={total} inloc={inloc} patterns={len(pat)} "
        f"histcoll={len(stats['hist_collisions'])}")


# ---------- B. sparse monomials ----------
def monomial_masks(k, maxdeg):
    mons = [()]
    for d in range(1, maxdeg + 1):
        mons += list(itertools.combinations(range(k), d))
    masks = []
    for mon in mons:
        m = 0
        for a in range(1 << k):
            if all(a >> i & 1 for i in mon):
                m |= 1 << a
        masks.append(m)
    return masks


def sparse_monomial(k, maxdeg, maxterms):
    mm = monomial_masks(k, maxdeg)
    gen = sum(1 for t in range(maxterms + 1)
              for _ in itertools.combinations(range(len(mm)), t))

    def it():
        for t in range(maxterms + 1):
            for combo in itertools.combinations(range(len(mm)), t):
                m = 0
                for j in combo:
                    m ^= mm[j]
                yield m
    run_family(f'sparse_monomial_k{k}_deg{maxdeg}_terms{maxterms}', k, it(), gen,
               {'monomials_available': len(mm)})


# ---------- C. product / xor-sum / OR of subcube functions ----------
def subcube_family(k, k1):
    k2 = k - k1
    # lifts: A subset of {0,1}^k1 (mask over 2^k1 cells) -> cylinder mask
    def lifts(kk, shift):
        out = []
        for sub in range(1 << (1 << kk)):
            m = 0
            for a in range(1 << k):
                cell = (a >> shift) & ((1 << kk) - 1)
                if (sub >> cell) & 1:
                    m |= 1 << a
            out.append(m)
        return out
    LA = lifts(k1, 0)
    LB = lifts(k2, k1)
    pairs = len(LA) * len(LB)
    for name, op in [('product', lambda a, b: a & b),
                     ('xorsum', lambda a, b: a ^ b),
                     ('or', lambda a, b: a | b)]:
        run_family(f'subcube_{name}_k{k}_split{k1}+{k2}', k,
                   (op(a, b) for a in LA for b in LB), pairs)


# ---------- D. switching perturbations of bases ----------
def mask_of_fn(k, fn):
    return sum((1 << a) for a in range(1 << k) if fn(a))


def affine_subspace_masks(k, maxdim):
    """All affine subspace masks of dim<=maxdim (deduped)."""
    n = 1 << k
    subs = {frozenset([0])}
    vecs = list(range(1, n))
    for r in range(1, maxdim + 1):
        for combo in itertools.combinations(vecs, r):
            span = {0}
            for v in combo:
                span |= {s ^ v for s in list(span)}
            if len(span) == (1 << r):
                subs.add(frozenset(span))
    masks = set()
    for span in subs:
        seen = set()
        for off in range(n):
            coset = frozenset(s ^ off for s in span)
            if coset in seen:
                continue
            seen.add(coset)
            masks.add(sum(1 << a for a in coset))
    return masks


def switching_family(name, k, bases, flip_sizes, affine_maxdim=None,
                    sample_flip4=None):
    gen = 0
    affine_masks = affine_subspace_masks(k, affine_maxdim) if affine_maxdim else []

    def it():
        nonlocal gen
        for base in bases:
            for t in flip_sizes:
                if sample_flip4 and t == 4:
                    for _ in range(sample_flip4):
                        pts = rng.sample(range(1 << k), 4)
                        m = base
                        for p in pts:
                            m ^= 1 << p
                        gen += 1
                        yield m
                else:
                    for pts in itertools.combinations(range(1 << k), t):
                        m = base
                        for p in pts:
                            m ^= 1 << p
                        gen += 1
                        yield m
            if affine_maxdim:
                for am in affine_masks:
                    gen += 1
                    yield base ^ am
    # generated counted during iteration; run_family needs it after: wrap
    t = time.time()
    inloc_gen = 0
    distinct = set()
    for mask in it():
        N, alpha, bad, half = locus_of_mask(mask, k)
        if bad >= 2 and half == 0:
            inloc_gen += 1
            distinct.add(mask)
    stats = analyze_masks(distinct, k, gen, inloc_gen, {'bases': len(bases)})
    stats['seconds'] = round(time.time() - t, 1)
    results['subfamilies'][name] = stats
    checkpoint()
    log(f"{name}: gen={gen} inloc={inloc_gen} distinct={len(distinct)} "
        f"classes={stats['translation_classes_analyzed']} "
        f"kerneldim={stats['kernel_dim_hist']} minsupp={stats['support_size_min']} "
        f"binflips={stats['binary_flips_total']} histcoll={len(stats['hist_collisions'])} "
        f"({stats['seconds']}s)")


# ---------- E. random prescribed-margin / small-N ----------
def construct_margins_N(k, N, margins, rng):
    n = 1 << k
    x = [0] * n
    for a in rng.sample(range(n), N):
        x[a] = 1
    def err(x):
        return sum(abs(a - b) for a, b in zip(C.margins(x, k), margins))
    cur = err(x)
    for step in range(300000):
        if cur == 0:
            return sum(v << a for a, v in enumerate(x))
        atoms = [a for a in range(n) if x[a]]
        empty = [a for a in range(n) if not x[a]]
        p, q = rng.choice(atoms), rng.choice(empty)
        x[p] = 0; x[q] = 1
        e = err(x)
        if e <= cur or rng.random() < 0.01:
            cur = e
        else:
            x[p] = 1; x[q] = 0
    raise RuntimeError('construct failed')


def random_family(name, k, masks, generated):
    run_family(name, k, iter(masks), generated)


def main():
    t0 = time.time()
    quad_all(5)
    quad_all(6)
    sparse_monomial(5, 3, 5)
    sparse_monomial(6, 3, 5)
    sparse_monomial(6, 4, 4)
    sparse_monomial(7, 3, 4)
    sparse_monomial(7, 4, 3)
    subcube_family(5, 2)
    subcube_family(6, 3)
    subcube_family(6, 2)
    # Maiorana-McFarland bent k6 sample: f(u,v)=u.phi(v)+g(v), u,v in F2^3
    def mm_masks(trials):
        for _ in range(trials):
            perm = list(range(8)); rng.shuffle(perm)
            g = [rng.randrange(2) for _ in range(8)]
            m = 0
            for a in range(64):
                u, v = a & 7, a >> 3
                f = (bin(u & perm[v]).count('1') % 2) ^ g[v]
                if f:
                    m |= 1 << a
            yield m
    run_family('mm_bent_k6_sample', 6, mm_masks(4000), 4000)
    # switching bases
    bit = lambda a, i: a >> i & 1
    bases5 = [
        mask_of_fn(5, lambda a: (bit(a,0)&bit(a,1)) ^ (bit(a,2)&bit(a,3)) ^ bit(a,4)),
        mask_of_fn(5, lambda a: bin(a).count('1') % 2),
        mask_of_fn(5, lambda a: (bit(a,0)&bit(a,1)) ^ (bit(a,1)&bit(a,2)) ^
                   (bit(a,2)&bit(a,3)) ^ (bit(a,3)&bit(a,4)) ^ bit(a,0)),
    ]
    # find a k5 quad base with all |alpha|=4 by scanning sparse monomials deg2
    mm5 = monomial_masks(5, 2)
    for combo in itertools.combinations(range(len(mm5)), 6):
        m = 0
        for j in combo:
            m ^= mm5[j]
        N, alpha, bad, half = locus_of_mask(m, 5)
        if half == 0 and all(abs(v) == 4 for v in alpha):
            bases5.append(m)
            break
    switching_family('switching_k5', 5, bases5, flip_sizes=(2, 4), affine_maxdim=3)
    bases6 = [
        mask_of_fn(6, lambda a: (bit(a,0)&bit(a,3)) ^ (bit(a,1)&bit(a,4)) ^ (bit(a,2)&bit(a,5))),
        mask_of_fn(6, lambda a: (bit(a,0)&bit(a,3)) ^ (bit(a,1)&bit(a,4)) ^ (bit(a,2)&bit(a,5)) ^ bit(a,0) ^ bit(a,4)),
        mask_of_fn(6, lambda a: (bit(a,0)&bit(a,1)) ^ (bit(a,2)&bit(a,3)) ^ bit(a,4)),  # plateaued
        mask_of_fn(6, lambda a: bin(a).count('1') % 2),
    ]
    switching_family('switching_k6', 6, bases6, flip_sizes=(2, 4), affine_maxdim=3)
    bases7 = [
        mask_of_fn(7, lambda a: (bit(a,0)&bit(a,3)) ^ (bit(a,1)&bit(a,4)) ^ (bit(a,2)&bit(a,5)) ^ bit(a,6)),
        mask_of_fn(7, lambda a: bin(a).count('1') % 2),
    ]
    switching_family('switching_k7', 7, bases7, flip_sizes=(2, 4),
                     affine_maxdim=None, sample_flip4=150000)
    # random prescribed margins (all-bad where parity allows)
    cases = [
        ('rand_margins_k5_N16', 5, 16, (7, 9, 7, 9, 7), 200),
        ('rand_margins_k5_N14', 5, 14, (6, 8, 6, 8, 6), 200),
        ('rand_margins_k6_N32', 6, 32, (15, 17, 15, 17, 15, 17), 200),
        ('rand_margins_k6_N30', 6, 30, (14, 16, 14, 16, 14, 16), 200),
        ('rand_margins_k7_N64', 7, 64, (31, 33, 31, 33, 31, 33, 30), 100),
    ]
    for name, k, N, marg, trials in cases:
        masks = [construct_margins_N(k, N, marg, rng) for _ in range(trials)]
        random_family(name, k, masks, trials)
    # random small-N subsets
    for k, N, trials in [(6, 8, 20000), (6, 10, 20000), (6, 12, 20000),
                         (7, 8, 20000), (7, 12, 20000), (7, 16, 20000),
                         (5, 10, 20000), (5, 12, 20000)]:
        masks = []
        for _ in range(trials):
            m = 0
            for a in rng.sample(range(1 << k), N):
                m |= 1 << a
            masks.append(m)
        random_family(f'rand_subset_k{k}_N{N}', k, masks, trials)
    results['total_seconds'] = round(time.time() - t0, 1)
    results['total_hist_collisions'] = sum(
        len(s['hist_collisions']) for s in results['subfamilies'].values())
    checkpoint()
    log(f"STAGE1 DONE total_seconds={results['total_seconds']} "
        f"hist_collisions={results['total_hist_collisions']}")


if __name__ == '__main__':
    main()
