#!/usr/bin/env python3
"""Mission 021 structured families (adapted/extended from M020 stage2
gen_pool, which was capped before k=6,7 ever ran). Pool is a dict
mask -> set(family tags); generated counts are exact per family.
Caps are explicit in CAPS and recorded in stage JSON."""
import collections
import itertools

CAPS = {
    6: dict(quad_random=20000, cubic_sparse=15000, threshold_trials=3000,
            affine_coset=8000, product_trials_per_split=4000,
            random_half=12000, mcmc_snapshots=2500, switching_bases=6000,
            lift_trials=6000, mux_trials=6000),
    7: dict(quad_random=30000, cubic_sparse=15000, threshold_trials=3000,
            affine_coset=8000, product_trials_per_split=4000,
            random_half=12000, mcmc_snapshots=2500, switching_bases=6000,
            lift_trials=6000, mux_trials=6000),
    8: dict(quad_random=20000, cubic_sparse=8000, threshold_trials=1500,
            affine_coset=4000, product_trials_per_split=2000,
            random_half=6000, mcmc_snapshots=1500, switching_bases=3000,
            lift_trials=4000, mux_trials=4000),
}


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


def _rand_poly_mask(rng, mons, full, p):
    m = rng.getrandbits(1) * full
    for mon in mons:
        if rng.random() < p:
            m ^= mon
    return m


def gen_pool(k, rng, caps=None):
    caps = caps or CAPS[k]
    n = 1 << k
    full = (1 << n) - 1
    pool = collections.defaultdict(set)
    gen = collections.Counter()

    def add(mask, fam):
        gen[fam] += 1
        pool[mask & full].add(fam)

    vm = var_masks(k)
    quad_mons = [vm[i] & vm[j] for i, j in itertools.combinations(range(k), 2)]

    # --- quadratic ---
    if k == 6:
        # all Q (2^15), l=0, c=0/1 (M020 plan, never ran)
        for q in range(1 << len(quad_mons)):
            qm = 0
            for t, mon in enumerate(quad_mons):
                if (q >> t) & 1:
                    qm ^= mon
            add(qm, 'quad_allQ_k6')
            add(full ^ qm, 'quad_allQ_k6')
    elif k == 7:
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
    else:  # k=8 canonical rank forms, all linear
        for r in (0, 2, 4, 6, 8):
            qm = 0
            for j in range(r // 2):
                qm ^= vm[2 * j] & vm[2 * j + 1]
            for l in range(1 << k):
                m = qm
                for i in range(k):
                    if (l >> i) & 1:
                        m ^= vm[i]
                add(m, 'quad_canonical_k8')
                add(full ^ m, 'quad_canonical_k8')
    for _ in range(caps['quad_random']):
        add(_rand_poly_mask(rng, quad_mons + vm, full, 0.5),
            f'quad_random_k{k}')

    # --- cubic sparse + cyclic ---
    mons3 = monomial_masks(k, 3)
    for _ in range(caps['cubic_sparse']):
        add(_rand_poly_mask(rng, mons3, full, 0.18), 'cubic_sparse_random')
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
        add(sum(1 << a for a in range(n) if (W >> wt[a]) & 1), 'weight_bands')
    for _ in range(caps['threshold_trials']):
        w = [rng.randint(-3, 3) for _ in range(k)]
        vals = [sum(w[i] for i in range(k) if (a >> i) & 1) for a in range(n)]
        for t in sorted(set(vals)):
            add(sum(1 << a for a in range(n) if vals[a] >= t),
                'threshold_random')

    # --- affine subspaces / coset unions ---
    for coords in range(1 << k):
        basis = [1 << i for i in range(k) if (coords >> i) & 1]
        elems = [0]
        for b in basis:
            elems += [e ^ b for e in elems]
        for shift in range(n):
            add(sum(1 << (e ^ shift) for e in elems), 'affine_coord')
    for _ in range(caps['affine_coset']):
        d = rng.randint(1, k - 1)
        basis = []
        while len(basis) < d:
            v = rng.randrange(1, n)
            span = {0}
            for b in basis:
                span |= {e ^ b for e in span}
            if v not in span:
                basis.append(v)
        elems = [0]
        for b in basis:
            elems += [e ^ b for e in elems]
        m = 0
        for _ in range(rng.choice([1, 1, 2, 3, 4])):
            shift = rng.randrange(n)
            for e in elems:
                m |= 1 << (e ^ shift)
        add(m, 'affine_random_coset_union')

    # --- product / XOR / OR over splits ---
    for k1 in range(1, k):
        low = (1 << k1) - 1

        def lift1(fm, k1=k1, low=low):
            m = 0
            for a in range(n):
                if (fm >> (a & low)) & 1:
                    m |= 1 << a
            return m

        def lift2(fm, k1=k1):
            m = 0
            for a in range(n):
                if (fm >> (a >> k1)) & 1:
                    m |= 1 << a
            return m

        for _ in range(caps['product_trials_per_split']):
            f = rng.getrandbits(1 << k1)
            g = rng.getrandbits(1 << (k - k1))
            lf, lg = lift1(f), lift2(g)
            add(lf & lg, 'product_and')
            add(lf ^ lg, 'xor_sum')
            add(lf | lg, 'or_sum')

    # --- lifts of (k-1)-tables: dup / parity / AND / mux ---
    # f,g structured (k-1)-variable polynomials, lifted along coord k-1
    vm1 = var_masks(k - 1)
    quad1 = [vm1[i] & vm1[j]
             for i, j in itertools.combinations(range(k - 1), 2)]
    full1 = (1 << (1 << (k - 1))) - 1

    def lift_dup(fm):
        m = 0
        for a in range(n):
            if (fm >> (a & ((1 << (k - 1)) - 1))) & 1:
                m |= 1 << a
        return m

    for _ in range(caps['lift_trials']):
        f = _rand_poly_mask(rng, quad1 + vm1, full1, 0.5)
        lf = lift_dup(f)
        add(lf, 'lift_dup')
        add(lf ^ vm[k - 1], 'lift_parity')
        add(lf & vm[k - 1], 'lift_and')
        add(lf & (full ^ vm[k - 1]), 'lift_andnot')
    for _ in range(caps['mux_trials']):
        f = _rand_poly_mask(rng, quad1 + vm1, full1, 0.5)
        g = _rand_poly_mask(rng, quad1 + vm1, full1, 0.5)
        add((lift_dup(f) & (full ^ vm[k - 1])) | (lift_dup(g) & vm[k - 1]),
            'mux_quad')

    # --- random tables conditioned >=1 half (rejection) ---
    got = 0
    tries = 0
    while got < caps['random_half'] and tries < 40 * caps['random_half']:
        tries += 1
        m = rng.getrandbits(n)
        N = m.bit_count()
        if N % 2 == 0 and N > 0 and any(
                (m & vm[i]).bit_count() * 2 == N for i in range(k)):
            add(m, 'random_half_rejection')
            got += 1
    gen['random_half_rejection_tries'] = tries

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

    starts = {'mcmc_all_half': vm[0] ^ vm[1],
              'mcmc_kminus1_half': vm[0]}
    while True:
        m = rng.getrandbits(n)
        N = m.bit_count()
        if N % 2 == 0 and N > 0 and sum(
                (m & vm[i]).bit_count() * 2 == N for i in range(k)) == 1:
            starts['mcmc_exactly1_half'] = m
            break
    while True:
        m = rng.getrandbits(n)
        N = m.bit_count()
        if N % 2 == 0 and N > 0 and sum(
                (m & vm[i]).bit_count() * 2 == N for i in range(k)) == 2:
            starts['mcmc_exactly2_half'] = m
            break
    for fam, start in starts.items():
        mask = start
        add(mask, fam)
        for _ in range(caps['mcmc_snapshots']):
            mask = rectangle_steps(mask, 60)
            add(mask, fam)

    # --- switching: complement on {g=1} / halfspace ---
    bases = list(pool.keys())
    rng.shuffle(bases)
    bases = bases[:caps['switching_bases']]
    for base in bases:
        add(base, 'switching_base')
        for _ in range(3):
            g = _rand_poly_mask(rng, quad_mons + vm, full, 0.3)
            add(base ^ g, 'switching_quad')
            i = rng.randrange(k)
            add(base ^ (g & vm[i]), 'switching_halfspace')

    return pool, gen
