#!/usr/bin/env python3
"""Mission 019 Stage 3: exhaustive small-N binary tables in locus
(>=2 bad, no half), grouped by (margins, |xhat|^2) -- necessary for
Hist equality. Candidate verification in batch numpy:
 exact-key groups via np.unique on (margins, xhat^2) rows;
 translate pairs via canonical translate masks;
 B-equal pairs via B-invariant hashes H_u = sum_{chi,psi}
   (u_chi xhat_chi)(u_psi xhat_psi)(u_{chi^psi} xhat_{chi^psi})
 for 4 fixed integer vectors u (deterministic function of bispectrum,
 so B-equal => H equal), with exact bispectrum verification inside
 hash subgroups; Hist collisions only inside exact B-equal subgroups
 (Hist => B), verified by full Hist + layer equalities.
Cases: k5 N=4,6,8,10 + complements; k6 N=4,6 + complements; k7 N=4 +
complement. Counting-only feasibility counts for k5 N=12,14,16 (exact
in-locus counts; grouping not attempted there).
Checkpoint stage3_exhaustive.json/.log after each case. Rerunnable:
python3 stage3_exhaustive019.py  (compiles stage3_exhaustive019.c)
"""
import array, collections, itertools, json, math, subprocess, time
from pathlib import Path
import numpy as np
import core019 as C

HERE = Path(__file__).resolve().parent
OUT = HERE / 'stage3_exhaustive.json'
LOG = HERE / 'stage3_exhaustive.log'
BIN = HERE / 'stage3_exhaustive019'
results = {'stage': 3, 'cases': {}, 'count_only': {}}
_logf = open(LOG, 'w')


def log(msg):
    print(msg, flush=True)
    _logf.write(msg + '\n'); _logf.flush()


def checkpoint():
    json.dump(results, open(OUT, 'w'), indent=1, default=str)


def mask_to_x(mask, k):
    return [(mask >> a) & 1 for a in range(1 << k)]


def process_candidates(candfile, k, stats):
    # parse masks (lo,hi hex pairs); ncell<=64 in all grouped cases except
    # k7 N=4/124 where hi may be nonzero -- handle general via Python ints
    # only if hi nonzero present; batch path assumes lo-only (k<=6).
    los, his = array.array('Q'), array.array('Q')
    for line in open(candfile):
        parts = line.split()
        cnt = int(parts[0])
        for i in range(cnt):
            los.append(int(parts[1 + 2 * i], 16))
            his.append(int(parts[2 + 2 * i], 16))
    if not los:
        return
    if any(his):
        # k7 small candidate count expected; exact Python path
        xs = []
        for lo, hi in zip(los, his):
            xs.append([((lo >> a) & 1) if a < 64 else ((hi >> (a - 64)) & 1)
                       for a in range(1 << k)])
        bykey = {}
        for x in xs:
            hat = C.fwht(np.asarray(x))
            key = (C.margins(x, k), tuple(int(v) * int(v) for v in hat))
            bykey.setdefault(key, []).append(x)
        for xs2 in bykey.values():
            if len(xs2) < 2:
                continue
            stats['exact_key_groups'] += 1
            for x, y in itertools.combinations(xs2, 2):
                stats['candidate_pairs'] += 1
                if C.is_translate(x, y, k):
                    stats['translate_pairs'] += 1
                    continue
                hx, hy = C.fwht(np.asarray(x)), C.fwht(np.asarray(y))
                if C.bispectrum_key(hx, k) == C.bispectrum_key(hy, k):
                    stats['bispectrum_equal_nontranslate_pairs'] += 1
                    if C.hist_counter_fast(x, k) == C.hist_counter_fast(y, k):
                        info = C.locus_info(x, k)
                        stats['hist_collisions'].append(
                            {'x': x, 'y': y, 'margins': info['margins'],
                             'alpha': info['alpha'], 'bad': info['bad'],
                             'layers': C.layer_equalities(x, y, k)})
        stats['nontranslate_pairs'] = (stats['candidate_pairs']
                                       - stats['translate_pairs'])
        return
    masks = np.frombuffer(los, dtype=np.uint64).copy()
    del los, his
    n = 1 << k
    M = len(masks)
    # x matrix and hat batch (chunked to bound memory)
    hat = np.empty((M, n), dtype=np.int16)
    for s0 in range(0, M, 100000):
        m = masks[s0:s0 + 100000]
        X = ((m[:, None] >> np.arange(n, dtype=np.uint64)[None, :])
             & np.uint64(1)).astype(np.int64)
        hat[s0:s0 + 100000] = C.fwht(X).astype(np.int16)
    N = hat[:, 0].astype(np.int64)
    alpha = hat[:, [1 << i for i in range(k)]].astype(np.int64)
    margins = ((N[:, None] - alpha) // 2).astype(np.int16)
    keymat = np.hstack([margins, (hat.astype(np.int64) ** 2).astype(np.int16)])
    del margins, alpha, N
    void = np.ascontiguousarray(keymat).view(
        np.dtype((np.void, keymat.shape[1] * 2))).ravel()
    _, group_id, group_counts = np.unique(void, return_inverse=True,
                                           return_counts=True)
    del keymat, void
    stats['exact_key_groups'] = int((group_counts > 1).sum())
    stats['candidate_pairs'] = int(sum(int(c) * (int(c) - 1) // 2
                                       for c in group_counts))
    # canonical translate masks (bit-swap translations, vectorized)
    Asw, Bsw = [], []
    for i in range(k):
        Asw.append(np.uint64(sum(1 << c for c in range(n) if not (c >> i & 1))))
        Bsw.append(np.uint64(sum(1 << c for c in range(n) if (c >> i & 1))))
    canon = masks.copy()
    for s_ in range(1, n):
        m = masks.copy()
        ss, i = s_, 0
        while ss:
            if ss & 1:
                m = ((m & Asw[i]) << np.uint64(1 << i)) | \
                    ((m & Bsw[i]) >> np.uint64(1 << i))
            ss >>= 1; i += 1
        canon = np.minimum(canon, m)
    # translate pairs: same (group, canon)
    def pair_count_by(keys_list):
        mat = np.vstack(keys_list).T.astype(np.int64)
        v = np.ascontiguousarray(mat).view(
            np.dtype((np.void, mat.shape[1] * 8))).ravel()
        _, counts = np.unique(v, return_counts=True)
        return int(sum(int(c) * (int(c) - 1) // 2 for c in counts)), v
    stats['translate_pairs'], _ = pair_count_by(
        [group_id, canon.astype(np.int64)])
    stats['nontranslate_pairs'] = (stats['candidate_pairs']
                                   - stats['translate_pairs'])
    # B-invariant hashes H_u for 4 fixed u vectors
    rng_np = np.random.default_rng(6089)
    hashes = []
    for _ in range(4):
        u = rng_np.integers(-2, 3, size=n).astype(np.int64)
        H = np.empty(M, dtype=np.int64)
        for s0 in range(0, M, 100000):
            hchunk = hat[s0:s0 + 100000].astype(np.int64)
            vint = hchunk * u[None, :]
            Vint = C.fwht(vint)
            autocorr = C.fwht(Vint * Vint) // n
            H[s0:s0 + 100000] = (autocorr * vint).sum(1)
        hashes.append(H)
    # subgroups sharing (group, all hashes): potential B-equal pairs
    mat = np.vstack([group_id] + hashes).T.astype(np.int64)
    v = np.ascontiguousarray(mat).view(
        np.dtype((np.void, mat.shape[1] * 8))).ravel()
    _, sub_id, sub_counts = np.unique(v, return_inverse=True,
                                       return_counts=True)
    # exact verification inside subgroups with >1 member and a
    # nontranslate pair
    order = np.argsort(sub_id, kind='stable')
    sorted_sub = sub_id[order]
    bounds = np.searchsorted(sorted_sub, np.arange(len(sub_counts) + 1))
    XOR = np.array([[c ^ q for q in range(n)] for c in range(n)])
    for g in range(len(sub_counts)):
        if sub_counts[g] < 2:
            continue
        members = order[bounds[g]:bounds[g + 1]]
        # split by exact bispectrum
        bybispec = {}
        for idx in members:
            h = hat[idx].astype(np.int64)
            bispec = (h[:, None] * h[None, :] * h[XOR]).tobytes()
            bybispec.setdefault(bispec, []).append(idx)
        for subgroup in bybispec.values():
            if len(subgroup) < 2:
                continue
            bc = collections.Counter(int(canon[i]) for i in subgroup)
            b_pairs = (len(subgroup) * (len(subgroup) - 1) // 2
                       - sum(c * (c - 1) // 2 for c in bc.values()))
            stats['bispectrum_equal_nontranslate_pairs'] += b_pairs
            if b_pairs == 0:
                continue
            if len(stats['bispectrum_examples']) < 3:
                for i, j in itertools.combinations(subgroup, 2):
                    if canon[i] != canon[j]:
                        x = mask_to_x(int(masks[i]), k)
                        y = mask_to_x(int(masks[j]), k)
                        stats['bispectrum_examples'].append(
                            {'x': x, 'y': y, 'margins': C.margins(x, k),
                             'hist_dist': C.hist_dist(
                                 C.hist_counter_fast(x, k),
                                 C.hist_counter_fast(y, k))})
                        break
            byhist = {}
            for idx in subgroup:
                x = mask_to_x(int(masks[idx]), k)
                h = C.hist_counter_fast(x, k)
                byhist.setdefault(hash(frozenset(h.items())), []).append((idx, x, h))
            for hsub in byhist.values():
                if len(hsub) < 2:
                    continue
                for (i, x, hx), (j, y, hy) in itertools.combinations(hsub, 2):
                    if hx == hy and canon[i] != canon[j]:
                        info = C.locus_info(x, k)
                        stats['hist_collisions'].append(
                            {'x': x, 'y': y, 'margins': info['margins'],
                             'alpha': info['alpha'], 'bad': info['bad'],
                             'layers': C.layer_equalities(x, y, k)})


def run_case(k, N):
    t = time.time()
    candfile = HERE / f'stage3_candidates_k{k}_N{N}.txt'
    out = subprocess.run([str(BIN), str(k), str(N), 'group', str(candfile)],
                         capture_output=True, text=True, check=True)
    total, inloc, groups, cand = map(int, out.stdout.split())
    assert total == math.comb(1 << k, N), (total, math.comb(1 << k, N))
    stats = {'k': k, 'N': N, 'subsets_total': total, 'in_locus': inloc,
             'hash_groups_gt1': groups, 'candidate_tables': cand,
             'exact_key_groups': 0, 'candidate_pairs': 0,
             'translate_pairs': 0, 'nontranslate_pairs': 0,
             'bispectrum_equal_nontranslate_pairs': 0,
             'hist_collisions': [], 'bispectrum_examples': []}
    if cand:
        process_candidates(candfile, k, stats)
    stats['seconds'] = round(time.time() - t, 1)
    results['cases'][f'k{k}_N{N}'] = stats
    checkpoint()
    log(f"k{k} N{N}: subsets={total} inloc={inloc} cand_tables={cand} "
        f"exact_groups={stats['exact_key_groups']} pairs={stats['candidate_pairs']} "
        f"translate={stats['translate_pairs']} nontranslate={stats['nontranslate_pairs']} "
        f"B_eq_nontrans={stats['bispectrum_equal_nontranslate_pairs']} "
        f"histcoll={len(stats['hist_collisions'])} ({stats['seconds']}s)")
    return stats


def count_only(k, N):
    t = time.time()
    out = subprocess.run([str(BIN), str(k), str(N), 'count', '/dev/null'],
                         capture_output=True, text=True, check=True)
    total, inloc, _, _ = map(int, out.stdout.split())
    assert total == math.comb(1 << k, N)
    results['count_only'][f'k{k}_N{N}'] = {
        'k': k, 'N': N, 'subsets_total': total, 'in_locus': inloc,
        'seconds': round(time.time() - t, 1),
        'note': 'counted only; grouping/storage not attempted at this size'}
    checkpoint()
    log(f"count_only k{k} N{N}: subsets={total} inloc={inloc} "
        f"({results['count_only'][f'k{k}_N{N}']['seconds']}s)")


def main():
    subprocess.run(['gcc', '-O3', '-o', str(BIN),
                    str(HERE / 'stage3_exhaustive019.c')], check=True)
    for k, Ns in [(5, [4, 28, 6, 26, 8, 24, 10, 22]),
                  (6, [4, 60, 6, 58]),
                  (7, [4, 124])]:
        for N in Ns:
            run_case(k, N)
    for N in (12, 14, 16):
        count_only(5, N)
    results['total_hist_collisions'] = sum(
        len(s['hist_collisions']) for s in results['cases'].values())
    checkpoint()
    log(f"STAGE3 DONE hist_collisions={results['total_hist_collisions']}")


if __name__ == '__main__':
    main()
