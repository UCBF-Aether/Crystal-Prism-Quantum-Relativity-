#!/usr/bin/env python3
"""Stage 0: verify core021 primitives against M019/M020 definitions.
Checkpoint stage0_verify.json/.log. Seed 609100."""
import json
import random
import time
from pathlib import Path

import numpy as np

import core021 as E
import core019 as C
import core020 as D

HERE = Path(__file__).resolve().parent
res = {'stage': 0, 'seed': 609100, 'checks': {}}
logf = open(HERE / 'stage0_verify.log', 'w')


def log(m):
    print(m, flush=True)
    logf.write(m + '\n')
    logf.flush()


def ckpt():
    json.dump(res, open(HERE / 'stage0_verify.json', 'w'), indent=1,
              default=str)


def main():
    t0 = time.time()
    rng = random.Random(609100)

    # 1. translate_mask == core020.translate, is_translate_mask agrees
    cnt = 0
    for k in (6, 7, 8):
        for _ in range(60):
            m = rng.getrandbits(1 << k)
            s = rng.randrange(1 << k)
            x = E.mask_to_x(m, k)
            assert E.mask_to_x(E.translate_mask(m, s, k), k) == \
                D.translate(x, s, k), (k, s)
            assert E.is_translate_mask(m, E.translate_mask(m, s, k), k) \
                is not None
            cnt += 1
    res['checks']['translate_mask'] = cnt
    log(f'translate_mask vs core020.translate: OK ({cnt})')

    # 2. H-flip invariance: Hist + margins unchanged under H-flips;
    #    sketch equal for translates, group digest equal
    cnt = 0
    for k in (6, 7):
        got = 0
        while got < 40:
            x = [rng.randrange(2) for _ in range(1 << k)]
            tags = E.locus_tags(x, k)
            if not tags['H'] or tags['N'] < 4:
                continue
            s = 0
            for h in tags['H']:
                if rng.random() < 0.5:
                    s |= 1 << h
            y = D.translate(x, s, k)
            assert C.margins(y, k) == C.margins(x, k)
            assert C.hist_counter_fast(y, k) == C.hist_counter_fast(x, k)
            assert C.is_translate(x, y, k)
            got += 1
            cnt += 1
    res['checks']['hflip_invariance'] = cnt
    log(f'H-flip Hist/margin invariance: OK ({cnt})')

    # 3. sketch: equal for translates; digest: equal for translates
    for k in (6, 7, 8):
        masks, trans = [], []
        for _ in range(30):
            m = rng.getrandbits(1 << k)
            masks.append(m)
            trans.append(E.translate_mask(m, rng.randrange(1 << k), k))
        sk1 = E.hist_sketch(masks, k)
        sk2 = E.hist_sketch(trans, k)
        assert all(int(a) == int(b) for a, b in zip(sk1, sk2)), k
        for m, mt in zip(masks, trans):
            x, xt = E.mask_to_x(m, k), E.mask_to_x(mt, k)
            assert E.group_digest(E.locus_tags(x, k)['alpha'],
                                  E.hat_of_x(x)) == \
                E.group_digest(E.locus_tags(xt, k)['alpha'],
                               E.hat_of_x(xt))
    res['checks']['sketch_digest_translate'] = 'k6,7,8 x30'
    log('hist_sketch + group_digest translate-invariance: OK (k=6,7,8)')

    # 4. kernel excess: full support => excess 0; bent quad k6 and
    #    lifted/product examples recorded (not asserted beyond sanity)
    examples = {}
    checked = 0
    while checked < 30:
        x = [rng.randrange(2) for _ in range(64)]
        hat = E.hat_of_x(x)
        if np.all(hat != 0):
            rec = E.analyze_signflip(x, 6, rng=rng)
            # no half margin generally; H-flip rank 0, kernel must be 0
            # because u additive + u_{e_i}=0 all i
            assert rec['t3_dim'] == 0, rec['t3_dim']
            checked += 1
    res['checks']['full_support_kernel0'] = checked
    log(f'full support => T3 kernel 0: OK ({checked})')

    def add_example(name, x, k):
        rec = E.analyze_signflip(x, k, rng=rng)
        examples[name] = {
            'alpha': rec['tags']['alpha'], 'H': rec['tags']['H'],
            'N': rec['tags']['N'],
            'support_size': rec['tags']['support_size'],
            't3_dim': rec['t3_dim'], 't4_dim': rec['t4_dim'],
            'hflip_rank': rec['hflip_rank'],
            'excess_dim': rec['excess_dim'],
            'binary_flips': rec['binary_flips'],
            'binary_nontranslate': rec['binary_nontranslate_flips'],
            'collisions': len(rec['collisions']),
        }
        log(f"example {name}: {examples[name]}")

    # bent quadratic k6: a0a1+a2a3+a4a5 (all margins half expected)
    add_example('bent_quad_k6',
                [((a & 1) & (a >> 1 & 1)) ^ ((a >> 2 & 1) & (a >> 3 & 1))
                 ^ ((a >> 4 & 1) & (a >> 5 & 1)) for a in range(64)], 6)
    # parity lift of bent quad k6 -> k7: x xor a6 (all half expected)
    add_example('parity_lift_bent_k7',
                [(((a & 1) & (a >> 1 & 1)) ^ ((a >> 2 & 1) & (a >> 3 & 1))
                  ^ ((a >> 4 & 1) & (a >> 5 & 1)) ^ (a >> 6 & 1))
                 for a in range(128)], 7)
    # duplicate lift k6->k7 (a6 free): a6 half, others doubled alpha
    add_example('dup_lift_bent_k7',
                [((a & 1) & (a >> 1 & 1)) ^ ((a >> 2 & 1) & (a >> 3 & 1))
                 ^ ((a >> 4 & 1) & (a >> 5 & 1)) for a in range(128)], 7)
    # product split 3+3 random-ish fixed tables
    f = [1, 0, 1, 1, 0, 1, 0, 0]
    g = [0, 1, 1, 0, 1, 0, 0, 1]
    add_example('product_3_3_k6',
                [f[a & 7] & g[a >> 3] for a in range(64)], 6)
    add_example('xorsum_3_3_k6',
                [f[a & 7] ^ g[a >> 3] for a in range(64)], 6)
    res['examples'] = examples

    # 5. cluster_translates sanity
    k = 6
    base = [rng.getrandbits(64) for _ in range(10)]
    masks = base + [E.translate_mask(m, rng.randrange(64), k) for m in base]
    clusters = E.cluster_translates(masks, k)
    assert sum(len(c) for c in clusters) == 20
    assert len(clusters) <= 10
    res['checks']['cluster_translates'] = len(clusters)
    log(f'cluster_translates: OK ({len(clusters)} clusters / 20 masks)')

    res['elapsed_s'] = round(time.time() - t0, 2)
    res['collisions'] = []
    ckpt()
    log(f"STAGE0 DONE elapsed={res['elapsed_s']}s")


if __name__ == '__main__':
    main()
