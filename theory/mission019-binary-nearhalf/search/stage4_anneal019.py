#!/usr/bin/env python3
"""Mission 019 Stage 4: anneal Hist distance, margins preserved exactly.
Targets x binary in locus (all-bad margins where parity allows; plus
Stage-1 best in-locus examples with binary flips if available).
y moves by margin-preserving double swaps (flip coord i in two atoms
with opposite i-bits; M018 swap). Objective: Hist distance to x,
+10000 if y is a translate (per-bit flip) of x, +1000 if Hamming(x,y)
below threshold (forces genuinely different y). Inits: random
margin-preserving randomization of x, and binary sign-flip partner of x
when one exists. Checkpoint stage4_anneal.json/.log per run. Seed 6089.
Rerunnable: python3 stage4_anneal019.py
"""
import json, random, time
from pathlib import Path
import numpy as np
import core019 as C

HERE = Path(__file__).resolve().parent
OUT = HERE / 'stage4_anneal.json'
LOG = HERE / 'stage4_anneal.log'
rng = random.Random(6089)


def mask_to_x(mask, k):
    return [(mask >> a) & 1 for a in range(1 << k)]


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
results = {'stage': 4, 'seed': 6089, 'runs': {}}
_logf = open(LOG, 'w')


def log(msg):
    print(msg, flush=True)
    _logf.write(msg + '\n'); _logf.flush()


def checkpoint():
    json.dump(results, open(OUT, 'w'), indent=1, default=str)


def swap_once(y, k, rng):
    """Margin-preserving double swap in place; return True if applied."""
    n = 1 << k
    atoms = [a for a in range(n) if y[a]]
    for _ in range(60):
        p, q = rng.choice(atoms), rng.choice(atoms)
        if p == q:
            continue
        i = rng.randrange(k)
        if (p >> i & 1) == (q >> i & 1):
            continue
        p2, q2 = p ^ (1 << i), q ^ (1 << i)
        if y[p2] or y[q2]:
            continue
        y[p] = y[q] = 0
        y[p2] = y[q2] = 1
        return True
    return False


def anneal_hist(x, k, steps, init_y, hamming_min):
    target = C.hist_counter_fast(x, k)
    flips = {tuple(x[a ^ s] for a in range(1 << k)) for s in range(1 << k)}

    def score(y):
        d = C.hist_dist(C.hist_counter_fast(y, k), target)
        pen = 0
        if tuple(y) in flips:
            pen += 10000
        ham = sum(1 for a in range(1 << k) if y[a] != x[a])
        if ham < hamming_min:
            pen += 1000
        return d + pen, d, ham

    y = list(init_y)
    cur, cur_d, cur_ham = score(y)
    init_d = cur_d
    best = (cur, cur_d, cur_ham, list(y))
    accepted = 0
    for step in range(steps):
        if best[1] == 0 and best[0] == 0:
            break
        y2 = list(y)
        if not swap_once(y2, k, rng):
            continue
        if rng.random() < 0.1:
            swap_once(y2, k, rng)
        s2, d2, ham2 = score(y2)
        T = max(0.05, 3.0 * (1 - step / steps))
        if s2 <= cur or rng.random() < np.exp(-(s2 - cur) / T):
            y, cur, cur_d, cur_ham = y2, s2, d2, ham2
            accepted += 1
            if cur < best[0]:
                best = (cur, cur_d, cur_ham, list(y))
    return {'init_hist_dist': init_d, 'best_hist_dist': best[1],
            'best_hamming': best[2], 'best_y': best[3],
            'best_is_translate': tuple(best[3]) in flips,
            'accepted': accepted, 'steps': steps}


def run_target(name, x, k, steps, restarts=2):
    t0 = time.time()
    info = C.locus_info(x, k)
    assert info['in_locus'], (name, info)
    rec = C.analyze_table(x, k, rng=rng)
    hamming_min = 12 if k == 5 else 16
    runs = []
    for r in range(restarts):
        y0 = list(x)
        for _ in range(300):
            swap_once(y0, k, rng)
        runs.append(dict(init='randomized', **anneal_hist(x, k, steps, y0, hamming_min)))
    if rec['binary_flip_examples']:
        y0 = rec['binary_flip_examples'][0]['y']
        runs.append(dict(init='binary_flip_partner',
                         **anneal_hist(x, k, steps, y0, hamming_min)))
    best = min(runs, key=lambda d: d['best_hist_dist'])
    stats = {'k': k, 'x': x, 'margins': info['margins'], 'alpha': info['alpha'],
             'bad': info['bad'], 'support_size': rec['support_size'],
             't3_kernel_dim': rec['t3_kernel_dim'],
             'binary_flips': rec['binary_flips'],
             'hamming_min': hamming_min, 'runs': runs,
             'best_hist_dist': best['best_hist_dist'],
             'hist_collisions': rec['hist_collisions'],
             'seconds': round(time.time() - t0, 1)}
    if best['best_hist_dist'] == 0 and not best['best_is_translate']:
        stats['collision_layers'] = C.layer_equalities(x, best['best_y'], k)
    results['runs'][name] = stats
    checkpoint()
    log(f"{name}: k{k} margins={info['margins']} supp={rec['support_size']} "
        f"t3dim={rec['t3_kernel_dim']} binflips={rec['binary_flips']} "
        f"best_hist_dist={best['best_hist_dist']} (init {best['init']}, "
        f"ham {best['best_hamming']}) runs={len(runs)}x{steps} "
        f"({stats['seconds']}s)")


def main():
    cases = [
        ('anneal_k5_N16_allbad', 5, 16, (7, 9, 7, 9, 7), 60000),
        ('anneal_k5_N14_allbad', 5, 14, (6, 8, 6, 8, 6), 60000),
        ('anneal_k5_N18_allbad', 5, 18, (8, 10, 8, 10, 8), 60000),
        ('anneal_k6_N32_allbad', 6, 32, (15, 17, 15, 17, 15, 17), 30000),
        ('anneal_k6_N30_allbad', 6, 30, (14, 16, 14, 16, 14, 16), 30000),
    ]
    for name, k, N, marg, steps in cases:
        mask = construct_margins_N(k, N, marg, rng)
        run_target(name, mask_to_x(mask, k), k, steps)
    # Stage-1 best in-locus examples (kernel dim>0 or binary flips), if present
    s1 = HERE / 'stage1_structured.json'
    if s1.exists():
        data = json.load(open(s1))
        added = 0
        for fam, st in data.get('subfamilies', {}).items():
            be = st.get('best_example')
            if be and (be['t3_kernel_dim'] > 0 or be['binary_flips'] > 0) and added < 4:
                k = st['k']
                if k > 6:
                    continue
                run_target(f'anneal_stage1best_{fam}', be['x'], k,
                           60000 if k == 5 else 30000)
                added += 1
    results['total_hist_collisions'] = sum(
        len(s['hist_collisions']) + (1 if s.get('collision_layers') else 0)
        for s in results['runs'].values())
    checkpoint()
    log(f"STAGE4 DONE hist_collisions={results['total_hist_collisions']}")


if __name__ == '__main__':
    main()
