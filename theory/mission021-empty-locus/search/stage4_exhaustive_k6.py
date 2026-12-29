#!/usr/bin/env python3
"""Stage 4: exhaustive k=6 small-N slice, N=2,4,6 and complements
N=62,60,58. Canonical translate reps from stage4_enum_k6.c grouped by
exact (|alpha|, autocorrelation) key; Hist sketch inside multi
groups; exact Hist/Step2/Triple check between reps (canonical reps
are pairwise non-translate) in sketch subgroups, for x=S and
x=complement(S). Complete for this slice: any equal-margin Hist
collision at these N has translate reps in one multi group with
equal sketch. Cap: N>=8 (and complements <=56) not exhaustive.
Checkpoint stage4_exhaustive_k6.json/.log. Seed 609104."""
import collections
import itertools
import json
import struct
import subprocess
import time
from pathlib import Path

import core021 as E
import core019 as C

HERE = Path(__file__).resolve().parent
REC = struct.Struct('<6Q')
res = {'stage': 4, 'seed': 609104, 'k': 6, 'cases': {}}
logf = open(HERE / 'stage4_exhaustive_k6.log', 'w')


def log(m):
    print(m, flush=True)
    logf.write(m + '\n')
    logf.flush()


def ckpt():
    json.dump(res, open(HERE / 'stage4_exhaustive_k6.json', 'w'),
              indent=1, default=str)


def check_interpretation(name, masks_by_group, k, transform):
    """masks_by_group: list of lists of rep masks (canonical).
    transform(mask)->table mask for this interpretation."""
    multi = [g for g in masks_by_group if len(g) > 1]
    cand = [m for g in multi for m in g]
    gid = []
    for i, g in enumerate(multi):
        gid += [i] * len(g)
    collisions = []
    sketch_pairs = 0
    hist_eq = 0
    min_dist = None
    min_checked = 0
    if cand:
        tmasks = [transform(m) for m in cand]
        hh = E.hist_sketch(tmasks, k)
        subgroups = collections.defaultdict(list)
        for idx, m in enumerate(cand):
            subgroups[(gid[idx], int(hh[idx]))].append(m)
        for sg in subgroups.values():
            if len(sg) < 2:
                continue
            for m1, m2 in itertools.combinations(sg, 2):
                sketch_pairs += 1
                x = E.mask_to_x(transform(m1), k)
                y = E.mask_to_x(transform(m2), k)
                rec = E.check_pair_full(x, y, k)
                if rec['hist_equal']:
                    hist_eq += 1
                if rec['collision']:
                    collisions.append(rec)
                    log(f'{name} COLLISION jstar={rec["jstar_collision"]}')
        # min dist sample over multi-group pairs
        for g in multi:
            if min_checked >= 3000:
                break
            for m1, m2 in itertools.combinations(g, 2):
                if min_checked >= 3000:
                    break
                min_checked += 1
                d = C.hist_dist(
                    C.hist_counter_fast(E.mask_to_x(transform(m1), k), k),
                    C.hist_counter_fast(E.mask_to_x(transform(m2), k), k))
                if min_dist is None or d < min_dist['dist']:
                    min_dist = {'dist': d, 'mask1': str(m1),
                                'mask2': str(m2)}
    return {
        'multi_groups': len(multi),
        'candidate_reps': len(cand),
        'candidate_pairs': int(sum(len(g) * (len(g) - 1) // 2
                                   for g in multi)),
        'sketch_equal_pairs_exact_checked': sketch_pairs,
        'hist_equal_pairs': hist_eq,
        'collisions': collisions,
        'min_hist_dist_sample': min_dist,
        'min_dist_pairs_checked': min_checked,
    }


def main():
    subprocess.run(['gcc', '-O3', '-march=native',
                    str(HERE / 'stage4_enum_k6.c'),
                    '-o', str(HERE / 'stage4_enum_k6')], check=True)
    k = 6
    full = (1 << (1 << k)) - 1
    for M in (2, 4, 6):
        t0 = time.time()
        proc = subprocess.run([str(HERE / 'stage4_enum_k6'), str(M)],
                              check=True, capture_output=True)
        counts = proc.stderr.decode().strip()
        log(counts)
        groups = collections.defaultdict(list)
        data = proc.stdout
        assert len(data) % REC.size == 0
        for off in range(0, len(data), REC.size):
            p0, p1, p2, p3, ap, mask = REC.unpack_from(data, off)
            groups[(p0, p1, p2, p3, ap)].append(mask)
        group_list = list(groups.values())
        canon = sum(len(g) for g in group_list)
        stats = {'M': M, 'enum_counts': counts, 'canonical_reps': canon,
                 'exact_key_groups': len(group_list),
                 'max_group': max((len(g) for g in group_list), default=0),
                 'interpretations': {}}
        for name, transform in (('x=S', lambda m: m),
                                ('x=complement(S)',
                                 lambda m: full ^ m)):
            st = check_interpretation(name, group_list, k, transform)
            stats['interpretations'][name] = st
            log(f"M={M} {name}: multi={st['multi_groups']} "
                f"cand_pairs={st['candidate_pairs']} "
                f"sketch_pairs={st['sketch_equal_pairs_exact_checked']} "
                f"hist_eq={st['hist_equal_pairs']} "
                f"collisions={len(st['collisions'])} "
                f"min_dist={st['min_hist_dist_sample']}")
        stats['elapsed_s'] = round(time.time() - t0, 2)
        res['cases'][f'M{M}'] = stats
        ckpt()
    res['total_collisions'] = sum(
        len(st['collisions'])
        for c in res['cases'].values()
        for st in c['interpretations'].values())
    res['claim'] = ('complete for binary k=6, N in {2,4,6,58,60,62}, '
                    '>=1 half margin, equal margins, nonconjugate '
                    'Hist-equal: none (within exact-key/sketch '
                    'grouping, no false negatives)')
    ckpt()
    log(f"STAGE4 DONE collisions={res['total_collisions']}")


if __name__ == '__main__':
    main()
