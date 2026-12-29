#!/usr/bin/env python3
"""Stage 2: sign-flip (T3/T4 kernel) targeted search, k=6,7,8.

A nonconjugate Hist partner of x must be a binary table from a T3
kernel sign flip u outside the H-flip subspace (excess_dim>0), with
equal margins automatic. So: generate structured half-margin tables
(families021 pool, fresh seed), prioritise sparse Fourier support
(full support => excess 0), analyse T3/T4 kernel + binary flips
exactly (flip_cap per table, disclosed; exhaustive when
2^dim-1<=flip_cap), classify binary flips translate vs non-translate,
exact Hist + Step2/Triple on non-translate binary flips.
Stratified caps: per-family cap + global cap per k, sparsest first
within each stratum. Tables with excess_dim>0 are preserved (capped
examples) even when no binary flip realises a collision.
Checkpoint stage2_signflip.json/.log after each k. Seed 609102."""
import collections
import json
import random
import sys
import time
from pathlib import Path

import numpy as np

import core021 as E
import families021 as F

HERE = Path(__file__).resolve().parent
CAPS = {
    6: dict(global_cap=12000, per_family_cap=1500, flip_cap=4096,
            hist_cap=200),
    7: dict(global_cap=10000, per_family_cap=1200, flip_cap=4096,
            hist_cap=50),
    8: dict(global_cap=6000, per_family_cap=800, flip_cap=1024,
            hist_cap=100),
}
EXCESS_EXAMPLE_CAP = 25
res = {'stage': 2, 'seed': 609102,
       'caps': {str(k): CAPS[k] for k in CAPS}, 'cases': {}}
logf = open(HERE / 'stage2_signflip.log',
            'a' if len(sys.argv) > 1 else 'w')


def log(m):
    print(m, flush=True)
    logf.write(m + '\n')
    logf.flush()


def ckpt():
    json.dump(res, open(HERE / 'stage2_signflip.json', 'w'), indent=1,
              default=str)


def process_k(k, rng):
    t0 = time.time()
    caps = CAPS[k]
    pool, gen = F.gen_pool(k, rng)
    half = []  # (support_size, mask, alpha)
    for m, hat in E.batch_hat(sorted(pool), k, chunk=4000):
        alpha = tuple(int(hat[1 << i]) for i in range(k))
        if 0 in alpha and int(hat[0]) > 0:
            half.append((int(np.count_nonzero(hat)), m, alpha))
    half.sort()
    log(f'k={k} pool unique={len(pool)} half={len(half)} '
        f'min_support={half[0][0] if half else None} '
        f'elapsed={round(time.time()-t0,1)}s')

    # stratified selection: sparsest per family, then global sparsest
    selected = {}
    by_family = collections.defaultdict(list)
    for supp_sz, m, alpha in half:
        for fam in pool[m]:
            by_family[fam].append(m)
    for fam, ms in by_family.items():
        for m in ms[:caps['per_family_cap']]:
            selected.setdefault(m, set()).add(fam)
    for supp_sz, m, alpha in half:
        if len(selected) >= caps['global_cap']:
            break
        selected.setdefault(m, set(pool[m]))
    # analyse sparsest first; enforce global cap
    supp_of = {m: s for s, m, a in half}
    order = sorted(selected, key=lambda m: (supp_of[m], m))
    order = order[:caps['global_cap']]
    log(f'k={k} selected={len(order)} (global_cap={caps["global_cap"]}, '
        f'per_family_cap={caps["per_family_cap"]}) '
        f'support_range=({supp_of[order[0]]},{supp_of[order[-1]]}) '
        f'elapsed={round(time.time()-t0,1)}s')

    agg = {
        'analyzed': 0,
        'analyzed_by_family': collections.Counter(),
        't3_dim_dist': collections.Counter(),
        't4_dim_dist': collections.Counter(),
        'excess_dim_dist': collections.Counter(),
        'excess_t4_dist': collections.Counter(),
        'flips_tested': 0, 'flips_exhaustive_tables': 0,
        'binary_flips': 0, 'binary_translate_flips': 0,
        'binary_nontranslate_flips': 0,
        'hist_checked_nontranslate': 0,
        'sketch_equal_nontranslate': 0,
        'tables_excess_positive': 0,
        'tables_excess_t4_positive': 0,
        'tables_binary_nontranslate': 0,
    }
    collisions = []
    excess_examples = []
    near_misses = []
    for idx, m in enumerate(order):
        x = E.mask_to_x(m, k)
        rec = E.analyze_signflip(x, k, rng=rng,
                                 flip_cap=caps['flip_cap'],
                                 hist_cap=caps['hist_cap'])
        agg['analyzed'] += 1
        for fam in pool[m]:
            agg['analyzed_by_family'][fam] += 1
        agg['t3_dim_dist'][rec['t3_dim']] += 1
        agg['t4_dim_dist'][str(rec['t4_dim'])] += 1
        agg['excess_dim_dist'][rec['excess_dim']] += 1
        agg['excess_t4_dist'][str(rec['excess_dim_t4'])] += 1
        agg['flips_tested'] += rec['flips_tested']
        agg['flips_exhaustive_tables'] += int(rec['flips_exhaustive'])
        agg['binary_flips'] += rec['binary_flips']
        agg['binary_translate_flips'] += rec['binary_translate_flips']
        agg['binary_nontranslate_flips'] += \
            rec['binary_nontranslate_flips']
        agg['hist_checked_nontranslate'] += \
            rec['hist_checked_nontranslate']
        agg['sketch_equal_nontranslate'] += \
            rec.get('sketch_equal_nontranslate', 0)
        if rec['excess_dim'] > 0:
            agg['tables_excess_positive'] += 1
            if len(excess_examples) < EXCESS_EXAMPLE_CAP:
                excess_examples.append({
                    'mask': str(m), 'x': x,
                    'families': sorted(pool[m]),
                    'tags': rec['tags'], 'support': rec['support'],
                    't3_dim': rec['t3_dim'], 't4_dim': rec['t4_dim'],
                    'hflip_rank': rec['hflip_rank'],
                    'excess_dim': rec['excess_dim'],
                    'excess_dim_t4': rec['excess_dim_t4'],
                    'binary_flips': rec['binary_flips'],
                    'binary_nontranslate_flips':
                        rec['binary_nontranslate_flips'],
                })
        if rec['excess_dim_t4'] and rec['excess_dim_t4'] > 0:
            agg['tables_excess_t4_positive'] += 1
        if rec['binary_nontranslate_flips'] > 0:
            agg['tables_binary_nontranslate'] += 1
            for nm in rec['near_misses']:
                if len(near_misses) < 25:
                    near_misses.append({'mask': str(m), 'x': x,
                                        'families': sorted(pool[m]),
                                        'alpha': rec['tags']['alpha'],
                                        **nm})
        for col in rec['collisions']:
            col['families_x'] = sorted(pool[m])
            collisions.append(col)
            log(f'k={k} COLLISION signflip jstar={col["jstar_collision"]} '
                f'N={col["N"]} alpha={col["x_alpha"]}')
        if (idx + 1) % 1000 == 0:
            log(f'k={k} analyzed {idx+1}/{len(order)} '
                f'excess_pos={agg["tables_excess_positive"]} '
                f'bin_nontrans={agg["binary_nontranslate_flips"]} '
                f'collisions={len(collisions)} '
                f'elapsed={round(time.time()-t0,1)}s')

    stats = {
        'k': k, 'generated_total': int(sum(gen.values())),
        'unique_pool': len(pool), 'half_unique': len(half),
        'selected': len(order),
        'support_range_selected': [supp_of[order[0]], supp_of[order[-1]]]
        if order else None,
        'caps': caps,
        'analyzed': agg['analyzed'],
        'analyzed_by_family': dict(sorted(
            agg['analyzed_by_family'].items())),
        't3_dim_dist': {str(a): b for a, b in
                        sorted(agg['t3_dim_dist'].items())},
        't4_dim_dist': dict(sorted(agg['t4_dim_dist'].items())),
        'excess_dim_dist': {str(a): b for a, b in
                            sorted(agg['excess_dim_dist'].items())},
        'excess_t4_dist': dict(sorted(agg['excess_t4_dist'].items())),
        'flips_tested': agg['flips_tested'],
        'flips_exhaustive_tables': agg['flips_exhaustive_tables'],
        'binary_flips': agg['binary_flips'],
        'binary_translate_flips': agg['binary_translate_flips'],
        'binary_nontranslate_flips': agg['binary_nontranslate_flips'],
        'hist_checked_nontranslate': agg['hist_checked_nontranslate'],
        'sketch_equal_nontranslate': agg['sketch_equal_nontranslate'],
        'tables_excess_positive': agg['tables_excess_positive'],
        'tables_excess_t4_positive': agg['tables_excess_t4_positive'],
        'tables_binary_nontranslate': agg['tables_binary_nontranslate'],
        'collisions': collisions,
        'jstar_collisions': [c for c in collisions if c['jstar_collision']],
        'excess_examples': excess_examples,
        'near_miss_examples': near_misses,
        'elapsed_s': round(time.time() - t0, 2),
    }
    log(f"k={k} DONE analyzed={stats['analyzed']} "
        f"excess_pos={stats['tables_excess_positive']} "
        f"excess_t4_pos={stats['tables_excess_t4_positive']} "
        f"bin_flips={stats['binary_flips']} "
        f"bin_nontrans={stats['binary_nontranslate_flips']} "
        f"collisions={len(collisions)} elapsed={stats['elapsed_s']}s")
    return stats


def main():
    ks = [int(a) for a in sys.argv[1:]] or [6, 7, 8]
    prev = HERE / 'stage2_signflip.json'
    if prev.exists() and ks != [6, 7, 8]:
        old = json.load(open(prev))
        for kk, c in old.get('cases', {}).items():
            if int(kk[1:]) not in ks:
                res['cases'][kk] = c
    for k in ks:
        # k6 checkpoint: sequential rng seed 609102, hist_cap=200.
        # k7 first attempt stalled in 6000-8000 stratum (hist checks);
        # rerun k7/k8 with seed 609102+k, hist_cap=50, recorded in caps.
        rng = random.Random(res['seed'] + k)
        res['cases'][f'k{k}'] = process_k(k, rng)
        ckpt()
    res['total_collisions'] = sum(len(c['collisions'])
                                  for c in res['cases'].values())
    res['total_jstar_collisions'] = sum(len(c['jstar_collisions'])
                                        for c in res['cases'].values())
    ckpt()
    log(f"STAGE2 DONE collisions={res['total_collisions']} "
        f"jstar={res['total_jstar_collisions']}")


if __name__ == '__main__':
    main()
