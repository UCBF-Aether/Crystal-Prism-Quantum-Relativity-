#!/usr/bin/env python3
"""Mission 018: near-half binary partition attack (theory theorem locus).
Binary tables k=5,6, margins with >=2 bad coords |N-2s_i|=2. Anneal y
(same margins, not a flip of x) to match Hist(x)."""
import json, random
from pathlib import Path
import numpy as np
import importlib.util
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ba', HERE / 'binary_anneal018.py')
ba = importlib.util.module_from_spec(spec); spec.loader.exec_module(ba)

def construct(k, N, margins, rng):
    ncol = 1 << k
    x = np.zeros(ncol, dtype=np.int64)
    x[rng.sample(range(ncol), N)] = 1
    def err(x):
        return sum(abs(a - b) for a, b in zip(ba.margins(x, k), margins))
    cur = err(x)
    for step in range(200000):
        if cur == 0:
            return x
        atoms = [a for a in range(ncol) if x[a]]
        empty = [a for a in range(ncol) if not x[a]]
        p, q = rng.choice(atoms), rng.choice(empty)
        x[p] = 0; x[q] = 1
        e = err(x)
        if e <= cur or rng.random() < 0.01:
            cur = e
        else:
            x[p] = 1; x[q] = 0
    raise RuntimeError('construct failed')

def main():
    rng = random.Random(6088)
    cases = [
        ('k5_N16_m7_9', 5, 16, (7, 9, 7, 9, 8)),
        ('k5_N14_m6_8', 5, 14, (6, 8, 6, 8, 7)),
        ('k5_N18_m8_10', 5, 18, (8, 10, 8, 10, 9)),
        ('k6_N32_m15_17', 6, 32, (15, 17, 15, 17, 16, 16)),
        ('k6_N30_m14_16', 6, 30, (14, 16, 14, 16, 15, 15)),
    ]
    out = []
    for name, k, N, margins in cases:
        for trial in range(3):
            x = construct(k, N, margins, rng)
            assert ba.margins(x, k) == margins
            d, y = ba.anneal(x, k, 40000 if k == 5 else 20000, rng)
            rec = {'case': name, 'trial': trial, 'k': k, 'N': N,
                   'margins': margins, 'best_hist_dist': int(d),
                   'y_is_flip': bool(tuple(y) in ba.flips(x, k)),
                   'x': [int(v) for v in x], 'y': [int(v) for v in y]}
            print(name, trial, 'dist', d, 'flip', rec['y_is_flip'], flush=True)
            out.append(rec)
            json.dump(out, open(HERE / 'binary_nearhalf018_results.json', 'w'), indent=1)
    print('done')

if __name__ == '__main__':
    main()
