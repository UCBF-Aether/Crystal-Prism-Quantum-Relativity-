#!/usr/bin/env python3
"""Mission 019 Stage 2: sign-flip (T3) pairs via sparse-spectrum synthesis
+ sparse-spectrum anneal. Binary, >=2 bad, no half throughout.

A. Exact spectrum enumeration: support S={0} U {e_i} U T, T chars of
   weight>=3, |T|=1..3 (bounds per k below), alpha_i=xhat(e_i) even,
   nonzero, |alpha_i|<=bound, >=2 bad (|alpha_i|=2), N even,
   xhat(t) even nonzero; Parseval fixes sum xhat(t)^2. Every such
   spectrum is inverse-transformed (batch) and checked for a binary
   table. Binary tables found are analyzed (T3/T4 kernel, binary
   flips, Hist collisions with layer equalities).
B. Sparse-spectrum anneal: batch walkers, single-atom swaps, objective
   sum_{chi in Z} xhat(chi)^2 + lam * sum_i (xhat(e_i)-alpha_i^target)^2
   for zero sets Z (weight-2 chars, weight-2+3, complement of a sparse
   support). Best walkers analyzed exactly.
Checkpoint stage2_signflip.json/.log per sub-stage. Seed 6089.
Rerunnable: python3 stage2_signflip019.py
"""
import collections, itertools, json, random, time
from pathlib import Path
import numpy as np
import core019 as C

HERE = Path(__file__).resolve().parent
OUT = HERE / 'stage2_signflip.json'
LOG = HERE / 'stage2_signflip.log'
rng = random.Random(6089)
results = {'stage': 2, 'seed': 6089, 'substages': {}}
_logf = open(LOG, 'w')


def log(msg):
    print(msg, flush=True)
    _logf.write(msg + '\n'); _logf.flush()


def checkpoint():
    json.dump(results, open(OUT, 'w'), indent=1, default=str)


def analyze_found(masks_x, k):
    """masks_x: dict mask->x. Analyze each; return summary."""
    out = {'binary_tables': len(masks_x), 'kernel_dim_hist': collections.Counter(),
           'binary_flips_total': 0, 'hist_collisions': [], 'examples': []}
    for x in masks_x.values():
        rec = C.analyze_table(x, k, rng=rng)
        out['kernel_dim_hist'][rec['t3_kernel_dim']] += 1
        out['binary_flips_total'] += rec['binary_flips']
        out['hist_collisions'].extend(rec['hist_collisions'])
        if len(out['examples']) < 5:
            out['examples'].append(
                {'x': x, 'margins': rec['margins'], 'alpha': rec['alpha'],
                 'bad': rec['bad'], 'support': rec['support'],
                 't3_kernel_dim': rec['t3_kernel_dim'],
                 't4_kernel_dim': rec['t4_kernel_dim'],
                 'binary_flips': rec['binary_flips']})
    out['kernel_dim_hist'] = {str(a): b for a, b in sorted(out['kernel_dim_hist'].items())}
    return out


# ---------- A. exact sparse-spectrum enumeration ----------
def spectrum_enumeration(name, k, t_sizes, alpha_bound, N_values, min_t_weight=3):
    t0 = time.time()
    n = 1 << k
    chars = [c for c in range(n) if bin(c).count('1') >= min_t_weight]
    # value tuples by sum of squares, per |T|
    vals = [v for v in range(-n, n + 1) if v != 0 and v % 2 == 0]
    tuples_by_R = {}
    for tsz in t_sizes:
        d = collections.defaultdict(list)
        for tup in itertools.product(vals, repeat=tsz):
            d[sum(v * v for v in tup)].append(tup)
        tuples_by_R[tsz] = d
    T_lists = {tsz: list(itertools.combinations(chars, tsz)) for tsz in t_sizes}
    alpha_options = [v for v in range(-alpha_bound, alpha_bound + 1)
                     if v != 0 and v % 2 == 0]
    spectra_tested = 0
    alpha_tested = 0
    found = {}
    for N in N_values:
        base_sq = n * N - N * N  # = sum alpha^2 + sum xhat(t)^2
        for alpha in itertools.product(alpha_options, repeat=k):
            if sum(1 for v in alpha if abs(v) == 2) < 2:
                continue
            R = base_sq - sum(v * v for v in alpha)
            if R <= 0:
                continue
            alpha_tested += 1
            base = np.zeros(n, dtype=np.int64)
            base[0] = N
            for i in range(k):
                base[1 << i] = alpha[i]
            for tsz in t_sizes:
                vtups = tuples_by_R[tsz].get(R)
                if not vtups:
                    continue
                Ts = T_lists[tsz]
                P = len(Ts) * len(vtups)
                spectra_tested += P
                H = np.tile(base, (P, 1))
                Tarr = np.array(Ts)                       # (len(Ts), tsz)
                Varr = np.array(vtups)                    # (len(vtups), tsz)
                rows = np.arange(P)
                Tfull = np.repeat(Tarr, len(vtups), axis=0)   # (P, tsz)
                Vfull = np.tile(Varr, (len(Ts), 1))           # (P, tsz)
                for j in range(tsz):
                    H[rows, Tfull[:, j]] += Vfull[:, j]
                Y = C.fwht(H)
                good = np.nonzero(np.all((Y == 0) | (Y == n), axis=1))[0]
                for r in good:
                    x = [int(v // n) for v in Y[r]]
                    mask = sum(v << a for a, v in enumerate(x))
                    found[mask] = x
    stats = {'k': k, 't_sizes': t_sizes, 'alpha_bound': alpha_bound,
             'N_values': N_values, 'min_t_weight': min_t_weight,
             'alpha_vectors_tested': alpha_tested,
             'spectra_tested': spectra_tested}
    stats.update(analyze_found(found, k))
    stats['seconds'] = round(time.time() - t0, 1)
    results['substages'][name] = stats
    checkpoint()
    log(f"{name}: alpha_vec={alpha_tested} spectra={spectra_tested} "
        f"binary={stats['binary_tables']} kerneldim={stats['kernel_dim_hist']} "
        f"binflips={stats['binary_flips_total']} histcoll={len(stats['hist_collisions'])} "
        f"({stats['seconds']}s)")


# ---------- B. sparse-spectrum anneal ----------
def sparse_anneal(name, k, Z, alpha_target, N, walkers=256, steps=30000,
                  lam=4.0):
    t0 = time.time()
    n = 1 << k
    rng_np = np.random.default_rng(6089)
    chars = list(Z) + [1 << i for i in range(k)]
    # signT[a, j] = (-1)^{chars[j].a}
    signT = np.array([[1 if bin(chars[j] & a).count('1') % 2 == 0 else -1
                       for j in range(len(chars))] for a in range(n)],
                     dtype=np.int64)
    target = np.array([0] * len(Z) + list(alpha_target), dtype=np.int64)
    weights = np.array([1.0] * len(Z) + [lam] * k)
    # walkers: random N-subsets
    X = np.zeros((walkers, n), dtype=np.int64)
    for w in range(walkers):
        X[w, rng_np.choice(n, size=N, replace=False)] = 1
    hat = X @ signT                      # (W, len(chars))
    def obj(hat):
        d = hat - target[None, :]
        return (weights[None, :] * d * d).sum(1)
    cur = obj(hat)
    best_obj = cur.copy()
    best_X = X.copy()
    proposals = 0
    for step in range(steps):
        T = max(0.5, 30.0 * (1 - step / steps))
        # propose swap: remove random atom p (x=1), add random q (x=0)
        # sample via random keys masked
        keys = rng_np.random((walkers, n))
        p = np.argmax(np.where(X == 1, keys, -1), axis=1)
        q = np.argmax(np.where(X == 0, keys, -1), axis=1)
        delta = signT[q] - signT[p]      # (W, len(chars))
        new_hat = hat + delta
        new_obj = obj(new_hat)
        accept = (new_obj <= cur) | (
            rng_np.random(walkers) < np.exp(-(new_obj - cur) / T))
        proposals += walkers
        idx = np.nonzero(accept)[0]
        X[idx, p[idx]] = 0
        X[idx, q[idx]] = 1
        hat[idx] = new_hat[idx]
        cur[idx] = new_obj[idx]
        improved = cur < best_obj
        if np.any(improved):
            best_obj[improved] = cur[improved]
            best_X[improved] = X[improved]
    # analyze distinct best walkers (by mask), sorted by objective
    order = np.argsort(best_obj)
    seen = {}
    for w in order:
        x = [int(v) for v in best_X[w]]
        mask = sum(v << a for a, v in enumerate(x))
        if mask not in seen:
            seen[mask] = (float(best_obj[w]), x)
        if len(seen) >= 40:
            break
    examples = []
    hist_coll = []
    kernel_hist = collections.Counter()
    binflips = 0
    in_locus_best = 0
    for ob, x in seen.values():
        rec = C.analyze_table(x, k, rng=rng)
        kernel_hist[rec['t3_kernel_dim']] += 1
        binflips += rec['binary_flips']
        hist_coll.extend(rec['hist_collisions'])
        if rec['in_locus']:
            in_locus_best += 1
        if len(examples) < 5:
            examples.append({'objective': ob, 'x': x, 'margins': rec['margins'],
                             'alpha': rec['alpha'], 'bad': rec['bad'],
                             'in_locus': rec['in_locus'],
                             'support_size': rec['support_size'],
                             't3_kernel_dim': rec['t3_kernel_dim'],
                             'binary_flips': rec['binary_flips']})
    stats = {'k': k, 'zero_set_size': len(Z), 'alpha_target': list(alpha_target),
             'N': N, 'walkers': walkers, 'steps': steps, 'proposals': proposals,
             'lam': lam, 'best_objective': float(best_obj.min()),
             'walkers_objective_zero': int((best_obj == 0).sum()),
             'distinct_best_analyzed': len(seen),
             'in_locus_among_best': in_locus_best,
             'kernel_dim_hist_best': {str(a): b for a, b in sorted(kernel_hist.items())},
             'binary_flips_total_best': binflips,
             'hist_collisions': hist_coll, 'examples': examples,
             'seconds': round(time.time() - t0, 1)}
    results['substages'][name] = stats
    checkpoint()
    log(f"{name}: walkers={walkers} steps={steps} proposals={proposals} "
        f"best_obj={stats['best_objective']} zero_walkers={stats['walkers_objective_zero']} "
        f"inloc_best={in_locus_best}/{len(seen)} kerneldim={stats['kernel_dim_hist_best']} "
        f"binflips={binflips} histcoll={len(hist_coll)} ({stats['seconds']}s)")


def main():
    # A: exact spectrum enumeration, scoped bounds stated in JSON
    spectrum_enumeration('spectrum_k5_T1', 5, [1], alpha_bound=8,
                         N_values=list(range(4, 29, 2)))
    spectrum_enumeration('spectrum_k5_T2', 5, [2], alpha_bound=6,
                         N_values=list(range(6, 27, 2)))
    spectrum_enumeration('spectrum_k5_T3', 5, [3], alpha_bound=6,
                         N_values=[12, 14, 16, 18, 20])
    spectrum_enumeration('spectrum_k6_T1', 6, [1], alpha_bound=8,
                         N_values=list(range(4, 61, 2)))
    spectrum_enumeration('spectrum_k6_T2', 6, [2], alpha_bound=4,
                         N_values=list(range(8, 57, 4)))
    spectrum_enumeration('spectrum_k7_T1', 7, [1], alpha_bound=6,
                         N_values=list(range(8, 121, 8)))
    # B: sparse-spectrum anneal
    for k, alpha_t, N in [(5, (2, -2, 2, -2, 2), 16),
                          (5, (2, -2, 2, -2, -2), 14),
                          (6, (2, -2, 2, -2, 2, -2), 32),
                          (6, (2, -2, 2, -2, 2, -2), 30)]:
        Z2 = [c for c in range(1 << k) if bin(c).count('1') == 2]
        sparse_anneal(f'anneal_sparse_k{k}_N{N}_Zweight2', k, Z2, alpha_t, N)
        Z23 = [c for c in range(1 << k) if bin(c).count('1') in (2, 3)]
        sparse_anneal(f'anneal_sparse_k{k}_N{N}_Zweight23', k, Z23, alpha_t, N)
    # complement of sparse support {0,e_i,all-ones}: force all other hat=0
    for k, alpha_t, N in [(5, (2, -2, 2, -2, 2), 16),
                          (6, (2, -2, 2, -2, 2, -2), 32)]:
        keep = {0, (1 << k) - 1} | {1 << i for i in range(k)}
        Z = [c for c in range(1 << k) if c not in keep]
        sparse_anneal(f'anneal_sparse_k{k}_N{N}_Zcomplement_T1', k, Z, alpha_t, N)
    results['total_hist_collisions'] = sum(
        len(s['hist_collisions']) for s in results['substages'].values())
    checkpoint()
    log(f"STAGE2 DONE hist_collisions={results['total_hist_collisions']}")


if __name__ == '__main__':
    main()
