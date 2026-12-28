#!/usr/bin/env python3
"""Stage 1: k=5 exhaustive, all even N, autocorrelation-grouped.
For each even M in 2..16, C enumerator emits canonical translate reps
S (|S|=M, 0 in S, >=1 half margin) with exact packed key
(|alpha|/2, r_d/2 d=1..31), r_d=#{a in S: a^d in S} = Hist fiber size.
Each rep checked under x=S (N=M) and, M!=16, x=complement(S)
(N=32-M; |alpha| same, r_x determined by r_S). Inside exact-key
groups, C Hist multiset hash (h1,h2) subgroups; pairs sharing hash
checked exactly in Python (Hist, translate, equal-margin translate,
Step2/Triple). Hist-equal => same key and same hash: no false
negatives. Odd N: no half margin. N=0,32 singletons. Zero collisions
here = complete k=5 certificate (scoped to binary, >=1 half, equal
margins up to the stated conjugacy). Checkpoint JSON/log per M;
bucket temp files deleted after each M.
Usage: python3 stage1_exhaustive.py [M ...]
"""
import collections, itertools, json, os, shutil, subprocess, sys, time
from pathlib import Path
import numpy as np
import core020 as D
import core019 as C

HERE = Path(__file__).resolve().parent
OUT = HERE / 'stage1_exhaustive.json'
LOG = HERE / 'stage1_exhaustive.log'
TMP = HERE / 'tmp_stage1'
K = 5
NBUCKETS = 16
REC = np.dtype([('p0', '<u8'), ('p1', '<u8'), ('ap', '<u8'),
                ('m', '<u4'), ('pad', '<u4')])
HREC = np.dtype([('h1', '<u8'), ('h2', '<u8'), ('m', '<u4'), ('pad', '<u4')])

res = {'stage': 1, 'k': K, 'cases': {}}
if OUT.exists() and len(sys.argv) > 1:
    res = json.load(open(OUT))
logf = open(LOG, 'a' if len(sys.argv) > 1 else 'w')
def log(m):
    print(m, flush=True); logf.write(m + '\n'); logf.flush()
def ckpt():
    json.dump(res, open(OUT, 'w'), indent=1, default=str)

def compile_c():
    for src, binname in [('stage1_enum.c', 'stage1_enum'),
                         ('stage1_histhash.c', 'stage1_histhash')]:
        subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp',
                        str(HERE / src), '-o', str(HERE / binname)],
                       check=True)
    return HERE / 'stage1_enum', HERE / 'stage1_histhash'

def hist_hashes(masks, mode, histbin):
    """masks: np uint32 array. Returns HREC array same order, chunked."""
    env = dict(os.environ, OMP_NUM_THREADS='3')
    outs = []
    for s0 in range(0, len(masks), 500000):
        chunk = masks[s0:s0 + 500000].astype('<u4')
        p = subprocess.run([str(histbin), str(mode)], input=chunk.tobytes(),
                           capture_output=True, check=True, env=env)
        outs.append(np.frombuffer(p.stdout, dtype=HREC).copy())
    return np.concatenate(outs) if outs else np.empty(0, dtype=HREC)

def process_M(M, binp, histbin):
    t0 = time.time()
    if TMP.exists():
        shutil.rmtree(TMP)
    TMP.mkdir()
    env = dict(os.environ, OMP_NUM_THREADS='3')
    out = subprocess.run([str(binp), str(M), str(TMP), str(NBUCKETS)],
                         check=True, capture_output=True, text=True, env=env)
    log(out.stdout.strip())
    stats = {'M': M, 'N_values': [M] if M == 16 else [M, 32 - M],
             'enum_stdout': out.stdout.strip(), 'interpretations': {}}
    exact_groups = []   # list of list of masks, same exact (|alpha|,r)
    total_recs = 0
    for b in range(NBUCKETS):
        parts = []
        for f in sorted(TMP.glob(f'bucket_{b}_t*.bin')):
            arr = np.fromfile(f, dtype=REC)
            if len(arr):
                parts.append(arr)
        if not parts:
            continue
        arr = np.concatenate(parts)
        total_recs += len(arr)
        order = np.lexsort((arr['ap'], arr['p1'], arr['p0']))
        arr = arr[order]
        same = np.r_[False, (arr['p0'][1:] == arr['p0'][:-1]) &
                           (arr['p1'][1:] == arr['p1'][:-1]) &
                           (arr['ap'][1:] == arr['ap'][:-1])]
        bounds = np.flatnonzero(np.r_[True, ~same[1:], True])
        for lo, hi in zip(bounds[:-1], bounds[1:]):
            if hi - lo > 1:
                exact_groups.append([int(v) for v in arr['m'][lo:hi]])
        del arr, parts
    stats['records_canonical_reps'] = total_recs
    stats['exact_key_groups_multi'] = len(exact_groups)
    stats['exact_candidate_reps'] = sum(len(g) for g in exact_groups)
    stats['max_exact_group'] = max((len(g) for g in exact_groups), default=0)
    stats['candidate_pairs'] = sum(len(g) * (len(g) - 1) // 2
                                   for g in exact_groups)
    log(f"M={M} canonical_reps={total_recs} exact_key_multi_groups="
        f"{len(exact_groups)} candidate_reps={stats['exact_candidate_reps']} "
        f"candidate_pairs={stats['candidate_pairs']} "
        f"max_group={stats['max_exact_group']}")
    # flattened candidate masks with group id
    if exact_groups:
        masks_all = np.array([m for g in exact_groups for m in g],
                             dtype=np.uint32)
        gid = np.array([i for i, g in enumerate(exact_groups)
                        for _ in g], dtype=np.int64)
    else:
        masks_all = np.empty(0, dtype=np.uint32)
        gid = np.empty(0, dtype=np.int64)
    interps = [('x=S', 0, lambda mask: D.mask_to_x(mask, K))]
    if M != 16:
        interps.append(('x=complement(S)', 1,
                        lambda mask: [1 - v for v in D.mask_to_x(mask, K)]))
    for name, mode, make_x in interps:
        ist = {'hist_hash_subgroup_pairs': 0, 'hist_equal_pairs': 0,
               'translate_pairs': 0, 'collisions': [],
               'min_hist_dist_sample': None, 'min_dist_pairs_checked': 0}
        if len(masks_all):
            hh = hist_hashes(masks_all, mode, histbin)
            assert np.array_equal(hh['m'], masks_all)
            order = np.lexsort((hh['h2'], hh['h1'], gid))
            g_s, h1_s, h2_s, m_s = gid[order], hh['h1'][order], \
                hh['h2'][order], masks_all[order]
            same = np.r_[False, (g_s[1:] == g_s[:-1]) &
                               (h1_s[1:] == h1_s[:-1]) &
                               (h2_s[1:] == h2_s[:-1])]
            bounds = np.flatnonzero(np.r_[True, ~same[1:], True])
            for lo, hi in zip(bounds[:-1], bounds[1:]):
                if hi - lo < 2:
                    continue
                for m1, m2 in itertools.combinations(
                        [int(v) for v in m_s[lo:hi]], 2):
                    ist['hist_hash_subgroup_pairs'] += 1
                    rec = D.check_pair(make_x(m1), make_x(m2), K)
                    if rec['hist_equal']:
                        ist['hist_equal_pairs'] += 1
                    if rec['translate_equivalent']:
                        ist['translate_pairs'] += 1
                    elif rec['collision']:
                        ist['collisions'].append(rec)
            # min exact Hist dist over a capped sample of candidate pairs
            checked = 0
            for g in exact_groups:
                if checked >= 3000:
                    break
                for m1, m2 in itertools.combinations(g, 2):
                    if checked >= 3000:
                        break
                    x, y = make_x(m1), make_x(m2)
                    if C.is_translate(x, y, K):
                        continue
                    checked += 1
                    d = C.hist_dist(C.hist_counter_fast(x, K),
                                    C.hist_counter_fast(y, K))
                    cur = ist['min_hist_dist_sample']
                    if cur is None or d < cur['dist']:
                        ist['min_hist_dist_sample'] = {
                            'dist': d, 'mask1': m1, 'mask2': m2}
            ist['min_dist_pairs_checked'] = checked
        stats['interpretations'][name] = ist
        log(f"M={M} {name}: hist_hash_pairs={ist['hist_hash_subgroup_pairs']} "
            f"hist_eq={ist['hist_equal_pairs']} translate="
            f"{ist['translate_pairs']} collisions={len(ist['collisions'])} "
            f"min_dist_sample={ist['min_hist_dist_sample']} "
            f"(checked {ist['min_dist_pairs_checked']})")
    stats['elapsed_s'] = round(time.time() - t0, 2)
    shutil.rmtree(TMP)
    return stats

def main():
    Ms = [int(a) for a in sys.argv[1:]] or [2, 4, 6, 8, 10, 12, 14, 16]
    binp, histbin = compile_c()
    for M in Ms:
        stats = process_M(M, binp, histbin)
        res['cases'][f'M{M}'] = stats
        ckpt()
        log(f"M={M} done {stats['elapsed_s']}s")
    log('STAGE1 DONE')

if __name__ == '__main__':
    main()
