#!/usr/bin/env python3
"""Stage 0: verify parent k=3/k=4 exhaustive zero-collision claim
independently, exact Hist grouping; plus invariance checks justifying
stage1 grouping. Checkpoint stage0_verify.json/.log."""
import collections, itertools, json, random, time
from pathlib import Path
import numpy as np
import core020 as D
import core019 as C

HERE = Path(__file__).resolve().parent
res = {'stage': 0, 'cases': {}, 'checks': {}}
logf = open(HERE / 'stage0_verify.log', 'w')
def log(m):
    print(m, flush=True); logf.write(m + '\n'); logf.flush()
def ckpt():
    json.dump(res, open(HERE / 'stage0_verify.json', 'w'), indent=1, default=str)

t0 = time.time()
# invariance checks
rng = random.Random(6090)
inv = {'translate_hist_equal': 0, 'translate_hist_tested': 0,
       'hist_fiber_eq_autocorr': 0, 'hist_fiber_tested': 0}
for k in (5, 6, 7):
    for _ in range(60):
        x = [rng.randrange(2) for _ in range(1 << k)]
        if sum(x) < 2:
            continue
        s = rng.randrange(1 << k)
        y = D.translate(x, s, k)
        inv['translate_hist_tested'] += 1
        inv['translate_hist_equal'] += int(
            C.hist_counter_fast(x, k) == C.hist_counter_fast(y, k))
        # fiber sizes of Hist == autocorr r_d for d!=0
        fib = collections.Counter()
        for key, cnt in C.hist_counter_fast(x, k).items():
            fib[key[0]] += cnt
        r = D.autocorr(x, k)
        inv['hist_fiber_tested'] += 1
        inv['hist_fiber_eq_autocorr'] += int(
            all(fib.get(d, 0) == r[d] for d in range(1, 1 << k)))
res['checks']['invariance'] = inv
log(f"invariance {inv}")
assert inv['translate_hist_equal'] == inv['translate_hist_tested']
assert inv['hist_fiber_eq_autocorr'] == inv['hist_fiber_tested']

for k in (3, 4):
    n = 1 << k
    half = []          # (mask, x, margins)
    byN = collections.Counter()
    for mask in range(1 << n):
        x = D.mask_to_x(mask, k)
        N = sum(x)
        if N == 0 or N % 2:
            continue
        if D.half_coords(x, k):
            half.append((mask, x))
            byN[N] += 1
    # exact grouping: (margins, Hist) over ALL half tables
    groups = collections.defaultdict(list)
    for mask, x in half:
        hk = tuple(sorted(C.hist_counter_fast(x, k).items()))
        groups[(C.margins(x, k), hk)].append(mask)
    multi = [g for g in groups.values() if len(g) > 1]
    pairs = trans_pairs = 0
    collisions = []
    for g in multi:
        for m1, m2 in itertools.combinations(g, 2):
            pairs += 1
            x, y = D.mask_to_x(m1, k), D.mask_to_x(m2, k)
            if C.is_translate(x, y, k):
                trans_pairs += 1
            else:
                collisions.append(D.check_pair(x, y, k))
    # cross-check grouping method of stage1: reps 0 in support,
    # key (|alpha|, r), exact Hist inside
    reps = [(m, x) for m, x in half if m & 1]
    g2 = collections.defaultdict(list)
    for m, x in reps:
        g2[D.group_key(x, k)].append((m, x))
    cand_pairs2 = hist_eq2 = trans2 = 0
    coll2 = []
    for g in g2.values():
        if len(g) < 2:
            continue
        for (m1, x), (m2, y) in itertools.combinations(g, 2):
            cand_pairs2 += 1
            rec = D.check_pair(x, y, k)
            if rec['hist_equal']:
                hist_eq2 += 1
                if rec['translate_equivalent']:
                    trans2 += 1
                elif rec['collision']:
                    coll2.append(rec)
    case = {
        'k': k, 'half_tables_excl_empty': len(half),
        'half_tables_incl_empty': len(half) + 1,
        'by_N': dict(sorted(byN.items())),
        'exact_margin_hist_groups': len(groups),
        'multi_groups': len(multi),
        'hist_equal_equal_margin_pairs': pairs,
        'translate_pairs_among_them': trans_pairs,
        'nonconjugate_collisions': collisions,
        'rep_method': {
            'reps_0_in_support': len(reps),
            'alpha_autocorr_groups': len(g2),
            'candidate_pairs': cand_pairs2,
            'hist_equal_pairs': hist_eq2,
            'translate_pairs': trans2,
            'nonconjugate_collisions': coll2,
        },
    }
    res['cases'][f'k{k}'] = case
    log(f"k={k} half(excl empty)={len(half)} byN={dict(sorted(byN.items()))} "
        f"hist-eq equal-margin pairs={pairs} translate={trans_pairs} "
        f"collisions={len(collisions)} | rep-method cand={cand_pairs2} "
        f"hist_eq={hist_eq2} trans={trans2} coll={len(coll2)}")
    ckpt()

res['elapsed_s'] = round(time.time() - t0, 2)
ckpt()
log(f"STAGE0 DONE {res['elapsed_s']}s")
