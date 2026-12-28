#!/usr/bin/env python3
"""Stage 2: structured / sign-flip / switching / quadratic / bent /
product families, k=5..7. Pool per k deduped by exact table, filtered
>=1 half margin, grouped by (|alpha|, |hat|^2) [equiv. (|alpha|, r)],
exact Hist inside groups, nonconjugate collision check with
equal-margin translate + Step2/Triple. Plus sign-flip kernel analysis
(M019 T3 kernel) on a capped sample of half tables per k: binary flips
checked for Hist equality. Checkpoint stage2_structured.json/.log.
Seeded, caps stated in JSON.
"""
import collections, itertools, json, random, time
from pathlib import Path
import numpy as np
import core020 as D
import core019 as C

HERE = Path(__file__).resolve().parent
res = {'stage': 2, 'seed': 609002, 'cases': {}}
logf = open(HERE / 'stage2_structured.log', 'w')
def log(m):
    print(m, flush=True); logf.write(m + '\n'); logf.flush()
def ckpt():
    json.dump(res, open(HERE / 'stage2_structured.json', 'w'), indent=1, default=str)

def var_masks(k):
    n = 1 << k
    return [sum(1 << a for a in range(n) if (a >> i) & 1) for i in range(k)]

def monomial_masks(k, maxdeg=3):
    vm = var_masks(k)
    out = []
    for deg in range(1, maxdeg + 1):
        for comb in itertools.combinations(range(k), deg):
            m = (1 << (1 << k)) - 1
            for i in comb:
                m &= vm[i]
            out.append(m)
    return out

def gen_pool(k, rng):
    """Return (pool dict mask->set(families), generated counts)."""
    n = 1 << k
    full = (1 << n) - 1
    pool = collections.defaultdict(set)
    gen = collections.Counter()
    def add(mask, fam):
        gen[fam] += 1
        pool[mask & full].add(fam)
    vm = var_masks(k)
    quad_mons = [vm[i] & vm[j] for i, j in itertools.combinations(range(k), 2)]
    # --- quadratic / bent ---
    if k == 5:
        # all Q, all linear, both constants: 2^10*32*2
        lin_masks = [0] * (1 << k)
        for l in range(1 << k):
            m = 0
            for i in range(k):
                if (l >> i) & 1:
                    m ^= vm[i]
            lin_masks[l] = m
        for q in range(1 << len(quad_mons)):
            qm = 0
            for t, mon in enumerate(quad_mons):
                if (q >> t) & 1:
                    qm ^= mon
            for lm in lin_masks:
                add(qm ^ lm, 'quad_all_k5')
                add(full ^ qm ^ lm, 'quad_all_k5')
    elif k == 6:
        for q in range(1 << len(quad_mons)):  # all Q, l=0, c=0/1
            qm = 0
            for t, mon in enumerate(quad_mons):
                if (q >> t) & 1:
                    qm ^= mon
            add(qm, 'quad_allQ_k6')
            add(full ^ qm, 'quad_allQ_k6')
        for _ in range(20000):
            m = rng.getrandbits(1) * full
            for mon in quad_mons + vm:
                if rng.random() < 0.5:
                    m ^= mon
            add(m, 'quad_random_k6')
    else:  # k=7 canonical rank forms, all linear; + random
        for r in (0, 2, 4, 6):
            qm = 0
            for j in range(r // 2):
                qm ^= vm[2 * j] & vm[2 * j + 1]
            for l in range(1 << k):
                m = qm
                for i in range(k):
                    if (l >> i) & 1:
                        m ^= vm[i]
                add(m, 'quad_canonical_k7')
                add(full ^ m, 'quad_canonical_k7')
        for _ in range(30000):
            m = rng.getrandbits(1) * full
            for mon in quad_mons + vm:
                if rng.random() < 0.5:
                    m ^= mon
            add(m, 'quad_random_k7')
    # --- cubic / higher random sparse polynomials ---
    mons3 = monomial_masks(k, 3)
    for _ in range(15000):
        m = rng.getrandbits(1) * full
        for mon in mons3:
            if rng.random() < 0.18:
                m ^= mon
        add(m, 'cubic_sparse_random')
    # cyclic cubic + all linear
    cyc = 0
    for i in range(k):
        cyc ^= vm[i] & vm[(i + 1) % k] & vm[(i + 2) % k]
    for l in range(1 << k):
        m = cyc
        for i in range(k):
            if (l >> i) & 1:
                m ^= vm[i]
        add(m, 'cubic_cyclic')
        add(full ^ m, 'cubic_cyclic')
    # --- weight bands / thresholds ---
    wt = [bin(a).count('1') for a in range(n)]
    for W in range(1 << (k + 1)):
        m = sum(1 << a for a in range(n) if (W >> wt[a]) & 1)
        add(m, 'weight_bands')
    for _ in range(3000):
        w = [rng.randint(-3, 3) for _ in range(k)]
        vals = [sum(w[i] for i in range(k) if (a >> i) & 1) for a in range(n)]
        for t in sorted(set(vals)):
            add(sum(1 << a for a in range(n) if vals[a] >= t), 'threshold_random')
    # --- affine subspace supports / unions of cosets ---
    for coords in range(1 << k):  # coordinate subspaces + cosets
        basis = [1 << i for i in range(k) if (coords >> i) & 1]
        elems = [0]
        for b in basis:
            elems += [e ^ b for e in elems]
        for shift in range(n):
            add(sum(1 << (e ^ shift) for e in elems), 'affine_coord')
    for _ in range(8000):
        d = rng.randint(1, k - 1)
        basis = []
        while len(basis) < d:
            v = rng.randrange(1, n)
            # independence check
            span = {0}
            for b in basis:
                span |= {e ^ b for e in span}
            if v not in span:
                basis.append(v)
        elems = [0]
        for b in basis:
            elems += [e ^ b for e in elems]
        ncos = rng.choice([1, 1, 2, 3, 4])
        m = 0
        for _ in range(ncos):
            shift = rng.randrange(n)
            for e in elems:
                m |= 1 << (e ^ shift)
        add(m, 'affine_random_coset_union')
    # --- product / XOR / AND / OR over splits ---
    for k1 in range(1, k):
        k2 = k - k1
        # lift tables: function mask on part -> full mask
        def lift1(fm):
            m = 0
            for a in range(n):
                if (fm >> (a & ((1 << k1) - 1))) & 1:
                    m |= 1 << a
            return m
        def lift2(fm):
            m = 0
            for a in range(n):
                if (fm >> (a >> k1)) & 1:
                    m |= 1 << a
            return m
        trials = 4000
        for _ in range(trials):
            f = rng.getrandbits(1 << k1)
            g = rng.getrandbits(1 << k2)
            lf, lg = lift1(f), lift2(g)
            add(lf & lg, 'product_and')
            add(lf ^ lg, 'xor_sum')
            add(lf | lg, 'or_sum')
    # --- random tables conditioned >=1 half (rejection) ---
    got = 0
    while got < 12000:
        m = rng.getrandbits(n)
        x = D.mask_to_x(m, k) if k <= 6 else None
        if k <= 6:
            if D.half_coords(x, k):
                add(m, 'random_half_rejection'); got += 1
        else:
            N = bin(m).count('1')
            if N % 2 == 0 and any(
                    bin(m & vm[i]).count('1') * 2 == N for i in range(k)):
                add(m, 'random_half_rejection'); got += 1
    # --- margin-preserving MCMC snapshots (rectangle swaps) ---
    def rectangle_steps(mask, steps):
        for _ in range(steps):
            i, j = rng.sample(range(k), 2)
            base = rng.randrange(n) & ~(1 << i) & ~(1 << j)
            p = [base, base | (1 << i), base | (1 << j),
                 base | (1 << i) | (1 << j)]
            bits = [(mask >> q) & 1 for q in p]
            if bits == [1, 0, 0, 1] or bits == [0, 1, 1, 0]:
                for q in p:
                    mask ^= 1 << q
        return mask
    starts = {}
    starts['mcmc_all_half'] = vm[0] ^ vm[1]          # x=a0 xor a1
    starts['mcmc_kminus1_half'] = vm[0]              # x=a0
    # exactly-one-half start by rejection
    while True:
        m = rng.getrandbits(n)
        N = bin(m).count('1')
        if N % 2 == 0 and N > 0 and sum(
                bin(m & vm[i]).count('1') * 2 == N for i in range(k)) == 1:
            starts['mcmc_exactly1_half'] = m
            break
    for fam, start in starts.items():
        mask = start
        add(mask, fam)
        for _ in range(2500):
            mask = rectangle_steps(mask, 60)
            add(mask, fam)
    # --- switching: complement on {g=1}, g linear/quadratic ---
    bases = list(pool.keys())
    rng.shuffle(bases)
    bases = bases[:6000]
    for base in bases:
        add(base, 'switching_base')
        for _ in range(3):
            g = rng.getrandbits(1) * full
            for mon in quad_mons + vm:
                if rng.random() < 0.3:
                    g ^= mon
            add(base ^ g, 'switching_quad')
            # Seidel-style: switch only inside a coordinate half
            i = rng.randrange(k)
            add(base ^ (g & vm[i]), 'switching_halfspace')
    return pool, gen


def _mix64(x):
    x = x ^ (x >> np.uint64(33)); x = x * np.uint64(0xff51afd7ed558ccd)
    x = x ^ (x >> np.uint64(33)); x = x * np.uint64(0xc4ceb9fe1a85ec53)
    return x ^ (x >> np.uint64(33))

def hist_sketch(masks, k):
    """Batch Hist multiset sketch hash (uint64) per mask.
    H_t(a,b)=sum_e rho_t[e] v_{a,b}(e)=R_t[a]+R_t[b]-2rho_t[0]-2rho_t[d],
    R_t[a]=sum_e rho_t[e] x[a^e], via FWHT: Rhat=xhat*rhohat.
    Hash=sum over unordered root pairs mix(H_1,H_2,d).
    Hist-equal => hash equal; collisions only add exact checks."""
    n = 1 << k
    rng = np.random.default_rng(609002)
    rho = rng.integers(-1000, 1001, size=(2, n)).astype(np.int64)
    rhohat = C.fwht(rho)
    out = np.zeros(len(masks), dtype=np.uint64)
    # chunk by support size estimate
    idx = 0
    masks = list(masks)
    while idx < len(masks):
        chunk = masks[idx:idx + 4000]
        T = len(chunk)
        lo = np.array([m & ((1 << 64) - 1) for m in chunk], dtype=np.uint64)
        if n <= 64:
            X = ((lo[:, None] >> np.arange(n, dtype=np.uint64)[None, :])
                 & np.uint64(1)).astype(np.int64)
        else:
            hi = np.array([m >> 64 for m in chunk], dtype=np.uint64)
            X = np.hstack([
                ((lo[:, None] >> np.arange(64, dtype=np.uint64)[None, :])
                 & np.uint64(1)).astype(np.int64),
                ((hi[:, None] >> np.arange(n - 64, dtype=np.uint64)[None, :])
                 & np.uint64(1)).astype(np.int64)])
        hat = C.fwht(X)
        R = [C.fwht(hat * rhohat[t][None, :]) // n for t in range(2)]
        Ns = X.sum(axis=1)
        Nmax = int(Ns.max()) if T else 0
        if Nmax >= 2:
            order = np.argsort(-X, axis=1, kind='stable')[:, :Nmax]
            valid = np.arange(Nmax)[None, :] < Ns[:, None]
            ii, jj = np.triu_indices(Nmax, 1)
            a = order[:, ii]; b = order[:, jj]
            d = a ^ b
            vp = valid[:, ii] & valid[:, jj]
            rows = np.arange(T)[:, None]
            with np.errstate(over='ignore'):
                H = []
                for t in range(2):
                    H.append(R[t][rows, a] + R[t][rows, b]
                             - 2 * rho[t][0] - 2 * rho[t][d])
                key = (_mix64(H[0].astype(np.uint64)
                              ^ (np.uint64(0x9e3779b97f4a7c15)
                                 * (d.astype(np.uint64) + 1)))
                       + _mix64(H[1].astype(np.uint64)
                                + np.uint64(0xbf58476d1ce4e5b9)
                                * (d.astype(np.uint64) + 7)))
                out[idx:idx + T] = np.where(vp, key, np.uint64(0)).sum(axis=1)
        idx += T
    return out

def process_k(k, rng):
    t0 = time.time()
    pool, gen = gen_pool(k, rng)
    log(f'k={k} pool generated unique={len(pool)} gen={dict(gen)} elapsed={round(time.time()-t0,1)}s')
    masks = sorted(pool)
    n = 1 << k
    # batch hat for half filter + grouping key
    half_masks = []
    keys = {}
    B = 8000
    for s0 in range(0, len(masks), B):
        chunk = masks[s0:s0 + B]
        X = np.array([[ (m >> a) & 1 for a in range(n)] for m in chunk],
                     dtype=np.int64)
        H = C.fwht(X)
        for idx, m in enumerate(chunk):
            hat = H[idx]
            alpha = tuple(int(hat[1 << i]) for i in range(k))
            if 0 in alpha and int(hat[0]) > 0:
                half_masks.append(m)
                keys[m] = (tuple(abs(a) for a in alpha),
                           tuple(int(v) * int(v) for v in hat))
    groups = collections.defaultdict(list)
    for m in half_masks:
        groups[keys[m]].append(m)
    multi = [g for g in groups.values() if len(g) > 1]
    log(f'k={k} half={len(half_masks)} groups={len(groups)} multi={len(multi)} '
        f'cand_tables={sum(len(g) for g in multi)} elapsed={round(time.time()-t0,1)}s')
    cand_pairs = sum(len(g) * (len(g) - 1) // 2 for g in multi)
    hist_eq = trans = 0
    collisions = []
    min_dist = None
    min_dist_pairs = 0
    hist_hash_pairs = 0
    cand_masks = [m for g in multi for m in g]
    gid = np.array([i for i, g in enumerate(multi) for _ in g], dtype=np.int64)
    if cand_masks:
        hh = hist_sketch(cand_masks, k)
        order = np.lexsort((hh, gid))
        g_s, h_s = gid[order], hh[order]
        cand_arr = [cand_masks[i] for i in order]
        same = np.r_[False, (g_s[1:] == g_s[:-1]) & (h_s[1:] == h_s[:-1])]
        bounds = np.flatnonzero(np.r_[True, ~same[1:], True])
        for lo_, hi_ in zip(bounds[:-1], bounds[1:]):
            if hi_ - lo_ < 2:
                continue
            for m1, m2 in itertools.combinations(cand_arr[lo_:hi_], 2):
                hist_hash_pairs += 1
                x, y = D.mask_to_x(m1, k), D.mask_to_x(m2, k)
                rec = D.check_pair(x, y, k)
                if rec['hist_equal']:
                    hist_eq += 1
                if rec['translate_equivalent']:
                    trans += 1
                elif rec['collision']:
                    rec['families_x'] = sorted(pool[m1])
                    rec['families_y'] = sorted(pool[m2])
                    collisions.append(rec)
        # min exact Hist dist over capped sample of candidate pairs
        for g in multi:
            if min_dist_pairs >= 3000:
                break
            for m1, m2 in itertools.combinations(g, 2):
                if min_dist_pairs >= 3000:
                    break
                x, y = D.mask_to_x(m1, k), D.mask_to_x(m2, k)
                if C.is_translate(x, y, k):
                    continue
                min_dist_pairs += 1
                d = C.hist_dist(C.hist_counter_fast(x, k),
                                C.hist_counter_fast(y, k))
                if min_dist is None or d < min_dist['dist']:
                    min_dist = {'dist': d, 'mask1': str(m1), 'mask2': str(m2)}
    log(f'k={k} hist_hash_pairs={hist_hash_pairs} hist_eq={hist_eq} '
        f'elapsed={round(time.time()-t0,1)}s')
    # sign-flip kernel sample
    sample = half_masks[:]
    rng.shuffle(sample)
    cap = 500
    sample = sample[:cap]
    dim_dist = collections.Counter()
    t4_dist = collections.Counter()
    bin_flips = flips_tested = hist_checked = 0
    kernel_collisions = []
    max_dim = 0
    for m in sample:
        x = D.mask_to_x(m, k)
        rec = C.analyze_table(x, k, rng=rng, flip_cap=1024,
                              hist_check_cap=50)
        dim_dist[rec['t3_kernel_dim']] += 1
        t4_dist[rec['t4_kernel_dim']] += 1
        max_dim = max(max_dim, rec['t3_kernel_dim'])
        bin_flips += rec['binary_flips']
        flips_tested += rec['flips_tested']
        hist_checked += rec['hist_checked_binary_flips']
        for hc in rec['hist_collisions']:
            y = hc['y']
            if not C.is_translate(x, y, k):
                full = D.check_pair(x, y, k)
                full['families_x'] = sorted(pool[m])
                kernel_collisions.append(full)
    stats = {
        'k': k, 'generated': dict(gen), 'unique_pool': len(masks),
        'half_unique': len(half_masks),
        'groups': len(groups), 'multi_groups': len(multi),
        'candidate_pairs': cand_pairs,
        'hist_hash_pairs': hist_hash_pairs,
        'hist_equal_pairs': hist_eq, 'translate_pairs': trans,
        'collisions': collisions,
        'min_hist_dist_nontranslate_in_groups': min_dist,
        'min_dist_pairs_checked': min_dist_pairs,
        'signflip_sample': {
            'sampled': len(sample), 'cap': cap, 'flip_cap': 1024, 'hist_check_cap': 50,
            't3_dim_dist': dict(sorted(dim_dist.items())),
            't4_dim_dist': dict(sorted(t4_dist.items())),
            'max_t3_dim': max_dim, 'flips_tested': flips_tested,
            'binary_flips': bin_flips,
            'hist_checked_binary_flips': hist_checked,
            'nonconjugate_collisions': kernel_collisions,
        },
        'elapsed_s': round(time.time() - t0, 2),
    }
    log(f"k={k} pool={len(masks)} half={len(half_masks)} multi_groups="
        f"{len(multi)} cand_pairs={cand_pairs} hist_eq={hist_eq} "
        f"trans={trans} collisions={len(collisions)} min_dist={min_dist}")
    log(f"k={k} signflip sampled={len(sample)} t3dims={dict(sorted(dim_dist.items()))} "
        f"flips_tested={flips_tested} binary={bin_flips} "
        f"kernel_collisions={len(kernel_collisions)}")
    return stats

def main():
    rng = random.Random(res['seed'])
    for k in (5, 6, 7):
        res['cases'][f'k{k}'] = process_k(k, rng)
        ckpt()
    log('STAGE2 DONE')

if __name__ == '__main__':
    main()
