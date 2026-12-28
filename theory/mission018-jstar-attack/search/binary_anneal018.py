#!/usr/bin/env python3
"""Mission 018: binary partition tables are the gap in Hist recovery
(max x[a]>=2 => d=0 color reveals translate of x). Anneal y (binary,
same margins) to match Hist(x) for structured targets x, k=5,6."""
import collections, json, random, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent

def hist_counter(x, k):
    ncol = 1 << k
    idx = np.arange(ncol)
    # f[a,d,e] = x[a^e] + x[a^d^e] - 2[e=0] - 2[e=d]
    ae = idx[:, None] ^ idx[None, :]          # a^e
    base = x[ae]                              # [a,e]
    f = np.empty((ncol, ncol, ncol), dtype=np.int64)
    for d in range(ncol):
        f[:, d, :] = base + x[ae ^ d]
        f[:, d, 0] -= 2
        f[:, d, d] -= 2
    w = np.empty((ncol, ncol), dtype=np.int64)
    for d in range(ncol):
        w[:, d] = x * x[idx ^ d]
    w[:, 0] = x * (x - 1)
    rows = (f.astype(np.int8) + 2).reshape(ncol * ncol, ncol)
    dcol = np.repeat(np.arange(ncol, dtype=np.uint8), ncol)
    # rows indexed [a*ncol+d]; dcol above wrong order, rebuild:
    dcol = np.tile(np.arange(ncol, dtype=np.uint8), ncol)
    key = np.hstack([dcol[:, None], rows.view(np.uint8)])
    void = key.view(np.dtype((np.void, ncol + 1))).ravel()
    uniq, inv = np.unique(void, return_inverse=True)
    weights = np.bincount(inv, weights=w.ravel().astype(float))
    return {bytes(u): int(round(v)) for u, v in zip(uniq, weights) if v}

def dist(c1, c2):
    keys = set(c1) | set(c2)
    return sum(abs(c1.get(k, 0) - c2.get(k, 0)) for k in keys) // 2

def margins(x, k):
    return tuple(int(sum(x[a] for a in range(1 << k) if a >> i & 1)) for i in range(k))

def flips(x, k):
    return [tuple(x[a ^ s] for a in range(1 << k)) for s in range(1 << k)]

def anneal(x, k, steps, rng):
    target = hist_counter(x, k)
    ncol = 1 << k
    # start y random binary same margins via bit swaps from x shuffled
    y = x.copy()
    atoms = [a for a in range(ncol) if y[a]]
    # randomize by many margin-preserving swaps
    def swap(y):
        atoms = [a for a in range(ncol) if y[a]]
        for _ in range(50):
            p, q = rng.choice(atoms), rng.choice(atoms)
            if p == q: continue
            i = rng.randrange(k)
            if (p >> i & 1) == (q >> i & 1): continue
            p2, q2 = p ^ (1 << i), q ^ (1 << i)
            if y[p2] or y[q2]: continue
            y[p] = y[q] = 0; y[p2] = y[q2] = 1
            return True
        return False
    for _ in range(200): swap(y)
    flipset = set(flips(x, k))
    def score(yy):
        return dist(hist_counter(yy, k), target) + (10000 if tuple(yy) in flipset else 0)
    cur = score(y)
    best = (cur, y.copy())
    for step in range(steps):
        if cur == 0: break
        y2 = y.copy()
        if not swap(y2): continue
        d2 = score(y2)
        T = max(0.05, 2.0 * (1 - step / steps))
        if d2 <= cur or rng.random() < np.exp(-(d2 - cur) / T):
            y, cur = y2, d2
            if cur < best[0]: best = (cur, y.copy())
    return best

def main():
    rng = random.Random(6088)
    targets = []
    # k=5: even parity half (N=16, margins 8) ; quadratic; random N=12
    for name, k, fn in [
        ('parity5', 5, lambda a: bin(a).count('1') % 2 == 0),
        ('quad5', 5, lambda a: ((a & 1) & (a >> 1 & 1)) ^ ((a >> 2 & 1) & (a >> 3 & 1)) ^ (a >> 4 & 1) == 0),
        ('parity6', 6, lambda a: bin(a).count('1') % 2 == 0),
        ('quad6', 6, lambda a: ((a & 1) & (a >> 1 & 1)) ^ ((a >> 2 & 1) & (a >> 3 & 1)) ^ ((a >> 4 & 1) & (a >> 5 & 1)) == 0),
    ]:
        x = np.array([1 if fn(a) else 0 for a in range(1 << k)], dtype=np.int64)
        targets.append((name, k, x))
    # random binary k=5 N=10 margins unbalanced
    for t in range(3):
        x = np.zeros(32, dtype=np.int64)
        x[rng.sample(range(32), 10)] = 1
        targets.append((f'rand5_{t}', 5, x))
    out = []
    for name, k, x in targets:
        steps = 40000 if k == 5 else 20000
        d, y = anneal(x, k, steps, rng)
        same = tuple(y) in flips(x, k)
        rec = {'target': name, 'k': k, 'N': int(x.sum()),
               'margins': margins(x, k), 'best_hist_dist': int(d),
               'y_is_flip_of_x': bool(same),
               'x': [int(v) for v in x], 'y': [int(v) for v in y]}
        print(name, 'N', rec['N'], 'margins', rec['margins'],
              'best_dist', d, 'flip', same, flush=True)
        out.append(rec)
        json.dump(out, open(HERE / 'binary_anneal018_results.json', 'w'), indent=1)
    print('done')

if __name__ == '__main__':
    main()
