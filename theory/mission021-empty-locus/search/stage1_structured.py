#!/usr/bin/env python3
"""Stage 1: structured pool Hist collision search, k=6,7,8.
Pool deduped by exact table, filtered >=1 half margin, grouped by
digest(|alpha|,|hat|^2) [Hist-equal equal-margin partners must share
it], Hist sketch inside multi groups [Hist-equal => sketch equal],
translate-clustering inside sketch subgroups, exact Hist + Step2/
Triple (J*) check between non-translate cluster reps. Exact check is
uncapped within the pool up to rep_pair_cap (disclosed if hit).
Checkpoint stage1_structured.json/.log after each k. Seed 609101."""
import collections
import itertools
import json
import random
import sys
import time
from pathlib import Path

import numpy as np

import core021 as E
import core019 as C
import families021 as F

HERE = Path(__file__).resolve().parent
REP_PAIR_CAP = 200000
MIN_DIST_CAPS = {6: 3000, 7: 3000, 8: 500}  # k8 exact Hist costly
res = {'stage': 1, 'seed': 609101, 'caps': {str(k): F.CAPS[k]
                                           for k in F.CAPS},
       'rep_pair_cap': REP_PAIR_CAP, 'min_dist_caps': {str(k): v for k, v in MIN_DIST_CAPS.items()},
       'cases': {}}
logf = open(HERE / 'stage1_structured.log',
            'a' if len(sys.argv) > 1 else 'w')


def log(m):
    print(m, flush=True)
    logf.write(m + '\n')
    logf.flush()


def ckpt():
    json.dump(res, open(HERE / 'stage1_structured.json', 'w'), indent=1,
              default=str)


def process_k(k, rng, rng_seed=None):
    t0 = time.time()
    pool, gen = F.gen_pool(k, rng)
    log(f'k={k} pool unique={len(pool)} generated={sum(gen.values())} '
        f'elapsed={round(time.time()-t0,1)}s')
    masks = sorted(pool)
    half_masks = []
    info = {}
    groups = collections.defaultdict(list)
    for m, hat in E.batch_hat(masks, k, chunk=4000):
        alpha = tuple(int(hat[1 << i]) for i in range(k))
        if 0 in alpha and int(hat[0]) > 0:
            half_masks.append(m)
            info[m] = (alpha, int(np.count_nonzero(hat)))
            groups[E.group_digest(alpha, hat)].append(m)
    multi = [g for g in groups.values() if len(g) > 1]
    cand_masks = [m for g in multi for m in g]
    log(f'k={k} half={len(half_masks)} groups={len(groups)} '
        f'multi={len(multi)} cand_tables={len(cand_masks)} '
        f'elapsed={round(time.time()-t0,1)}s')

    # sketch subgroups within multi groups
    gid = []
    for i, g in enumerate(multi):
        gid += [i] * len(g)
    gid = np.array(gid, dtype=np.int64)
    subgroups = []
    if cand_masks:
        hh = E.hist_sketch(cand_masks, k)
        order = np.lexsort((hh, gid))
        g_s, h_s = gid[order], hh[order]
        cand_arr = [cand_masks[i] for i in order]
        same = np.r_[False, (g_s[1:] == g_s[:-1]) & (h_s[1:] == h_s[:-1])]
        bounds = np.flatnonzero(np.r_[True, ~same[1:], True])
        for lo, hi in zip(bounds[:-1], bounds[1:]):
            if hi - lo >= 2:
                subgroups.append(cand_arr[lo:hi])
    log(f'k={k} sketch_subgroups={len(subgroups)} '
        f'max_subgroup={max((len(s) for s in subgroups), default=0)} '
        f'elapsed={round(time.time()-t0,1)}s')

    translate_pairs = 0
    rep_pairs = 0
    rep_pairs_skipped = 0
    hist_eq_rep_pairs = 0
    collisions = []
    for sg in subgroups:
        clusters = E.cluster_translates(sg, k)
        translate_pairs += sum(len(c) * (len(c) - 1) // 2 for c in clusters)
        reps = [c[0] for c in clusters]
        for m1, m2 in itertools.combinations(reps, 2):
            if rep_pairs >= REP_PAIR_CAP:
                rep_pairs_skipped += 1
                continue
            rep_pairs += 1
            x, y = E.mask_to_x(m1, k), E.mask_to_x(m2, k)
            rec = E.check_pair_full(x, y, k)
            if rec['hist_equal']:
                hist_eq_rep_pairs += 1
            if rec['collision']:
                rec['families_x'] = sorted(pool[m1])
                rec['families_y'] = sorted(pool[m2])
                collisions.append(rec)
                log(f'k={k} COLLISION hist jstar={rec["jstar_collision"]} '
                    f'N={rec["N"]} alpha={rec["x_alpha"]}')
    log(f'k={k} translate_pairs={translate_pairs} rep_pairs_checked='
        f'{rep_pairs} skipped={rep_pairs_skipped} hist_eq_rep_pairs='
        f'{hist_eq_rep_pairs} collisions={len(collisions)} '
        f'elapsed={round(time.time()-t0,1)}s')

    # min exact Hist dist over capped non-translate pairs in multi groups
    min_dist = None
    min_checked = 0
    min_dist_cap = MIN_DIST_CAPS[k]
    group_order = list(multi)
    rng.shuffle(group_order)
    for g in group_order:
        if min_checked >= min_dist_cap:
            break
        gg = list(g)
        rng.shuffle(gg)
        for i in range(0, len(gg) - 1, 2):
            if min_checked >= min_dist_cap:
                break
            m1, m2 = gg[i], gg[i + 1]
            if E.is_translate_mask(m1, m2, k) is not None:
                continue
            min_checked += 1
            d = C.hist_dist(C.hist_counter_fast(E.mask_to_x(m1, k), k),
                            C.hist_counter_fast(E.mask_to_x(m2, k), k))
            if min_dist is None or d < min_dist['dist']:
                min_dist = {'dist': d, 'mask1': str(m1), 'mask2': str(m2),
                            'alpha1': info[m1][0], 'alpha2': info[m2][0]}
    log(f'k={k} min_dist={min_dist} checked={min_checked} '
        f'elapsed={round(time.time()-t0,1)}s')

    half_by_nhalf = collections.Counter(
        sum(1 for a in info[m][0] if a == 0) for m in half_masks)
    supp_sizes = sorted(info[m][1] for m in half_masks)
    stats = {
        'k': k, 'rng_seed': rng_seed, 'generated': dict(gen),
        'generated_total': int(sum(gen.values())),
        'unique_pool': len(masks), 'half_unique': len(half_masks),
        'half_by_n_half': {str(a): b for a, b in
                           sorted(half_by_nhalf.items())},
        'support_size_min': supp_sizes[0] if supp_sizes else None,
        'support_size_median': supp_sizes[len(supp_sizes) // 2]
        if supp_sizes else None,
        'groups': len(groups), 'multi_groups': len(multi),
        'candidate_tables': len(cand_masks),
        'candidate_pairs_in_groups': int(sum(len(g) * (len(g) - 1) // 2
                                             for g in multi)),
        'sketch_subgroups': len(subgroups),
        'max_sketch_subgroup': max((len(s) for s in subgroups), default=0),
        'translate_pairs_in_half_pool': translate_pairs,
        'rep_pairs_exact_checked': rep_pairs,
        'rep_pairs_skipped_cap': rep_pairs_skipped,
        'hist_check_completed': rep_pairs_skipped == 0,
        'hist_equal_rep_pairs': hist_eq_rep_pairs,
        'collisions': collisions,
        'jstar_collisions': [c for c in collisions if c['jstar_collision']],
        'min_hist_dist_sample': min_dist,
        'min_dist_pairs_checked': min_checked,
        'elapsed_s': round(time.time() - t0, 2),
    }
    return stats


def main():
    ks = [int(a) for a in sys.argv[1:]] or [6, 7, 8]
    # resume: keep checkpointed cases not being rerun
    prev = HERE / 'stage1_structured.json'
    if prev.exists() and ks != [6, 7, 8]:
        old = json.load(open(prev))
        for kk, c in old.get('cases', {}).items():
            if int(kk[1:]) not in ks:
                res['cases'][kk] = c
    for k in ks:
        # k6/k7 checkpoint used sequential rng seed 609101 (first run);
        # k8 rerun uses seed 609101+8, recorded per case in rng_seed
        seed = res['seed'] + k
        rng = random.Random(seed)
        res['cases'][f'k{k}'] = process_k(k, rng, rng_seed=seed)
        ckpt()
        c = res['cases'][f'k{k}']
        log(f"k={k} DONE half={c['half_unique']} multi={c['multi_groups']} "
            f"rep_checked={c['rep_pairs_exact_checked']} "
            f"collisions={len(c['collisions'])} "
            f"jstar={len(c['jstar_collisions'])}")
    res['total_collisions'] = sum(len(c['collisions'])
                                  for c in res['cases'].values())
    res['total_jstar_collisions'] = sum(len(c['jstar_collisions'])
                                        for c in res['cases'].values())
    ckpt()
    log(f"STAGE1 DONE collisions={res['total_collisions']} "
        f"jstar={res['total_jstar_collisions']}")


if __name__ == '__main__':
    main()
