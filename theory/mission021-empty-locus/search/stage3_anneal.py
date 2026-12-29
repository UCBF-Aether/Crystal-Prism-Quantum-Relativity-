#!/usr/bin/env python3
"""Stage 3: anneal arms, k>=6.
3a pair anneal (C, smooth spectral objective; see stage3_anneal.c):
   targets all/exactly1/exactly2/(k-1)-half, modes rect / rect+swap,
   best margin-equal y with min Hamming >=6 to translates of x,
   exact Hist/margin/translate/J* verification in Python.
3b sparse/vanishing anneal (numpy batch walkers, margin-preserving
   rectangle moves): minimise sum_{chi in Z} hat(chi)^2 for Z =
   weight-2 characters, resp. M020 L3 vanishing set for a fixed
   R={0,1,2,3}, H={0} (a=3,b=1 core case). Best distinct walkers
   get full T3/T4 sign-flip analysis (excess_dim, binary flips).
Checkpoint stage3_anneal.json/.log per sub-stage. Seed 609103."""
import collections
import json
import random
import subprocess
import time
from pathlib import Path

import numpy as np

import core021 as E
import core019 as C

HERE = Path(__file__).resolve().parent
PAIR_PLAN = [(6, 2_000_000, 12), (7, 1_500_000, 12), (8, 800_000, 12)]
TEMP = (2e-5, 2e-7)
res = {'stage': 3, 'seed': 609103,
       'pair_caps': {f'k{k}': {'steps_per_run': s, 'restarts': r,
                               'targets': 4, 'temp': TEMP}
                     for k, s, r in PAIR_PLAN},
       'pair_runs': [], 'sparse_configs': {}}
logf = open(HERE / 'stage3_anneal.log', 'w')


def log(m):
    print(m, flush=True)
    logf.write(m + '\n')
    logf.flush()


def ckpt():
    json.dump(res, open(HERE / 'stage3_anneal.json', 'w'), indent=1,
              default=str)


def support_to_x(supp, k):
    x = [0] * (1 << k)
    for a in supp:
        x[a] = 1
    return x


def pair_anneal():
    subprocess.run(['gcc', '-O3', '-march=native',
                    str(HERE / 'stage3_anneal.c'),
                    '-o', str(HERE / 'stage3_anneal'), '-lm'], check=True)
    collisions = []
    for k, steps, restarts in PAIR_PLAN:
        t0 = time.time()
        out = subprocess.run(
            [str(HERE / 'stage3_anneal'), str(k), str(steps),
             str(restarts), str(res['seed'] + k),
             str(TEMP[0]), str(TEMP[1])],
            check=True, capture_output=True, text=True)
        for line in out.stdout.strip().splitlines():
            run = json.loads(line)
            x = support_to_x(run['x_support'], k)
            y = support_to_x(run['y_best_support'], k)
            rec = E.check_pair_full(x, y, k)
            run['exact'] = {
                'hist_dist_ordered': rec['hist_dist'],
                'hist_equal': rec['hist_equal'],
                'margins_equal': rec['x_margins'] == rec['y_rep_margins'],
                'translate_equivalent': rec['translate_equivalent'],
                'collision': rec['collision'],
                'jstar_collision': rec['jstar_collision'],
                'x_margins': rec['x_margins'],
                'half_coords': E.locus_tags(x, k)['H'],
            }
            if rec['collision']:
                run['exact']['check_pair'] = rec
                collisions.append(rec)
            # sign-flip profile of x (excess necessary for partner)
            sf = E.analyze_signflip(x, k, rng=random.Random(609103 + k),
                                    flip_cap=2048, hist_cap=50)
            run['x_signflip'] = {
                'support_size': sf['tags']['support_size'],
                't3_dim': sf['t3_dim'], 't4_dim': sf['t4_dim'],
                'excess_dim': sf['excess_dim'],
                'binary_nontranslate_flips':
                    sf['binary_nontranslate_flips'],
                'collisions': len(sf['collisions']),
            }
            if sf['collisions']:
                collisions.extend(sf['collisions'])
            res['pair_runs'].append(run)
            log(f"k={k} {run['target']} {run['mode']} r{run['restart']} "
                f"N={run['N']} alpha={run['alpha_x']} "
                f"smooth {run['init_smooth']:.3g}->{run['best_smooth']:.3g} "
                f"exact_hist_dist={rec['hist_dist']} "
                f"min_ham={run['best_min_ham']} "
                f"x_excess={sf['excess_dim']} "
                f"collision={rec['collision']}")
        ckpt()
        log(f'k={k} pair anneal done {round(time.time()-t0,1)}s')
    res['pair_collisions'] = collisions
    best = min(res['pair_runs'], key=lambda r: r['best_smooth'])
    res['pair_best'] = {kk: best[kk] for kk in
                        ('k', 'target', 'mode', 'restart', 'best_smooth',
                         'best_min_ham')}
    res['pair_best']['exact'] = best['exact']
    ckpt()
    log(f"PAIR ANNEAL DONE runs={len(res['pair_runs'])} "
        f"collisions={len(collisions)} best_smooth={best['best_smooth']:.3g} "
        f"at k={best['k']} {best['target']}")


# ---------- 3b sparse / vanishing anneal ----------
def rect_proposals(X, hat, Z, rng_np, steps, temp0, temp1):
    """Batch margin-preserving rectangle anneal. X (W,n) int64 0/1,
    hat (W,n) int64. Objective sum_{chi in Z} hat^2 / n^2."""
    W, n = X.shape
    k = int(round(np.log2(n)))
    chi = np.arange(n)
    sign_tab = np.array([[1 if bin(c & b).count('1') % 2 == 0 else -1
                          for b in range(n)] for c in range(n)],
                        dtype=np.int64)
    Z = np.array(Z, dtype=np.int64)

    def obj(h):
        return (h[:, Z].astype(np.float64) ** 2).sum(axis=1) / (n * n)

    cur = obj(hat)
    best_obj = cur.copy()
    best_X = X.copy()
    accepted = 0
    valid_count = 0
    rows = np.arange(W)
    for step in range(steps):
        temp = temp0 * (temp1 / temp0) ** (step / steps)
        i = rng_np.integers(0, k, size=W)
        j = rng_np.integers(0, k, size=W)
        base = rng_np.integers(0, n, size=W) & ~(1 << i) & ~(1 << j)
        p0 = base
        p1 = base | (1 << i)
        p2 = base | (1 << j)
        p3 = base | (1 << i) | (1 << j)
        b0, b1, b2, b3 = X[rows, p0], X[rows, p1], X[rows, p2], X[rows, p3]
        sgn = np.zeros(W, dtype=np.int64)
        sgn[(b0 == 1) & (b1 == 0) & (b2 == 0) & (b3 == 1)] = -1
        sgn[(b0 == 0) & (b1 == 1) & (b2 == 1) & (b3 == 0)] = 1
        valid = (sgn != 0) & (i != j)
        if not valid.any():
            continue
        valid_count += int(valid.sum())
        mask_ij = (((chi[None, :] >> i[:, None]) & 1) &
                   ((chi[None, :] >> j[:, None]) & 1)).astype(np.int64)
        delta = (4 * sgn)[:, None] * mask_ij * sign_tab[chi[None, :],
                                                         base[:, None]]
        new_hat = hat + np.where(valid[:, None], delta, 0)
        new_obj = obj(new_hat)
        accept = valid & ((new_obj <= cur) |
                          (rng_np.random(W) <
                           np.exp(-(new_obj - cur) / temp)))
        if accept.any():
            accepted += int(accept.sum())
            idx = rows[accept]
            for p in (p0, p1, p2, p3):
                X[idx, p[idx]] ^= 1
            hat[idx] = new_hat[idx]
            cur[idx] = new_obj[idx]
            improved = cur < best_obj
            if improved.any():
                best_obj[improved] = cur[improved]
                best_X[improved] = X[improved]
    return best_X, best_obj, accepted, valid_count, X, hat


def start_walkers(k, kind, W, rng):
    n = 1 << k
    X = np.zeros((W, n), dtype=np.int64)
    for w in range(W):
        if kind == 'all_half':
            x = [(a & 1) ^ ((a >> 1) & 1) for a in range(n)]
        else:
            want = {'exactly1_half': 1, 'exactly2_half': 2,
                    'exactly1_half_h0': 1}[kind]
            while True:
                supp = rng.sample(range(n), n // 2)
                x = [0] * n
                for a in supp:
                    x[a] = 1
                alpha = E.locus_tags(x, k)['alpha']
                if sum(1 for a in alpha if a == 0) == want and \
                        (kind != 'exactly1_half_h0' or alpha[0] == 0):
                    break
        X[w] = x
    return X


def sparse_config(name, k, kind, Z, walkers=128, steps=20000,
                  analyze_cap=40):
    t0 = time.time()
    rng = random.Random(609103 + k + len(name))
    rng_np = np.random.default_rng(609103 + k)
    X = start_walkers(k, kind, walkers, rng)
    # shuffle walkers within margin fiber (always-accept rect moves:
    # temp=inf equivalent via huge temp, objective dummy Z=[0])
    hat = C.fwht(X)
    _, _, _, _, X, hat = rect_proposals(X, hat, [0], rng_np, 3000, 1e18, 1e18)
    hat = C.fwht(X)
    init_obj = (hat[:, Z].astype(np.float64) ** 2).sum(axis=1) / (1 << (2 * k))
    best_X, best_obj, accepted, valid, _, _ = rect_proposals(
        X, hat, Z, rng_np, steps, 0.02, 0.0002)
    order = np.argsort(best_obj)
    seen = {}
    for w in order:
        x = [int(v) for v in best_X[w]]
        m = E.x_to_mask(x)
        if m not in seen:
            seen[m] = (float(best_obj[w]), x)
        if len(seen) >= analyze_cap:
            break
    collisions = []
    excess_dist = collections.Counter()
    bin_nontrans = 0
    examples = []
    for ob, x in seen.values():
        sf = E.analyze_signflip(x, k, rng=rng, flip_cap=4096, hist_cap=100)
        excess_dist[sf['excess_dim']] += 1
        bin_nontrans += sf['binary_nontranslate_flips']
        collisions.extend(sf['collisions'])
        if len(examples) < 5:
            examples.append({
                'objective': ob, 'x': x, 'alpha': sf['tags']['alpha'],
                'H': sf['tags']['H'],
                'support_size': sf['tags']['support_size'],
                't3_dim': sf['t3_dim'], 't4_dim': sf['t4_dim'],
                'excess_dim': sf['excess_dim'],
                'binary_nontranslate_flips':
                    sf['binary_nontranslate_flips']})
    stats = {
        'k': k, 'kind': kind, 'Z': Z, 'walkers': walkers, 'steps': steps,
        'proposals': walkers * steps, 'valid_proposals': valid,
        'accepted': accepted,
        'init_obj_min': float(init_obj.min()),
        'best_obj_min': float(best_obj.min()),
        'best_obj_median': float(np.median(best_obj)),
        'analyzed_best': len(seen),
        'excess_dim_dist': {str(a): b for a, b in
                            sorted(excess_dist.items())},
        'binary_nontranslate_flips': bin_nontrans,
        'collisions': collisions,
        'examples': examples,
        'elapsed_s': round(time.time() - t0, 2),
    }
    res['sparse_configs'][name] = stats
    ckpt()
    log(f"sparse {name}: k={k} {kind} |Z|={len(Z)} walkers={walkers} "
        f"steps={steps} obj {stats['init_obj_min']:.4g}->"
        f"{stats['best_obj_min']:.4g} analyzed={len(seen)} "
        f"excess={dict(sorted(excess_dist.items()))} "
        f"bin_nontrans={bin_nontrans} collisions={len(collisions)} "
        f"({stats['elapsed_s']}s)")
    return stats


def main():
    pair_anneal()
    wt2 = lambda k: [c for c in range(1 << k) if bin(c).count('1') == 2]
    sparse_config('k6_allhalf_wt2', 6, 'all_half', wt2(6), steps=20000)
    sparse_config('k6_exactly1_wt2', 6, 'exactly1_half', wt2(6),
                  steps=20000)
    # M020 L3 vanishing, core case a=3,b=1: R={0,1,2,3}, H={0};
    # Z = proper U with {0} subset U subset R, |U|>=2
    Zvan = [0b0011, 0b0101, 0b1001, 0b0111, 0b1011, 0b1101]
    sparse_config('k6_exactly1_vanishing_R0123', 6, 'exactly1_half_h0',
                  Zvan, steps=20000)
    sparse_config('k7_allhalf_wt2', 7, 'all_half', wt2(7), steps=15000)
    sparse_config('k7_exactly2_wt2', 7, 'exactly2_half', wt2(7),
                  steps=15000)
    sparse_config('k7_exactly1_vanishing_R0123', 7, 'exactly1_half_h0',
                  Zvan, steps=15000)
    res['sparse_collisions'] = [c for s in res['sparse_configs'].values()
                                for c in s['collisions']]
    res['total_collisions'] = len(res.get('pair_collisions', [])) + \
        len(res['sparse_collisions'])
    res['total_jstar_collisions'] = sum(
        1 for c in res.get('pair_collisions', []) + res['sparse_collisions']
        if c.get('jstar_collision'))
    ckpt()
    log(f"STAGE3 DONE pair_runs={len(res['pair_runs'])} "
        f"sparse_configs={len(res['sparse_configs'])} "
        f"collisions={res['total_collisions']} "
        f"jstar={res['total_jstar_collisions']}")


if __name__ == '__main__':
    main()
