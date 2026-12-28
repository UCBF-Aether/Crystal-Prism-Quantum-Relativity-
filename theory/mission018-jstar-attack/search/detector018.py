#!/usr/bin/env python3
"""Mission 018: chirality-zero outer pair hunt in D8/D10 (detector limits).
Exhaustive orbit reps for tau-stable role configs; detector = multiset over
A_{2m-1,a} probe family of (|Phi_b cap Xi|)_b. Outer pair separated by
detector iff detector(S) != detector(tau S). Equal + nonconjugate = J*
collision (all other layers Aut-invariant, labels tau-stable)."""
import collections, hashlib, importlib.util, json, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
M015 = HERE.parents[1] / 'crew6084_mission015_conjecture_attack' / 'search'
spec = importlib.util.spec_from_file_location('s015', M015 / 'counterexample_search015.py')
s015 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s015)

def permute_mask(mask, perm):
    out = 0
    m = mask
    while m:
        lsb = m & -m
        out |= 1 << perm[lsb.bit_length() - 1]
        m ^= lsb
    return out

def detector(sy, masks, probe_masks):
    k = len(masks); ncol = 1 << k; nr = sy.nroots
    color = np.zeros(nr, dtype=np.int64)
    for j, m in enumerate(masks):
        mm = m
        while mm:
            lsb = mm & -mm
            color[lsb.bit_length() - 1] |= 1 << j
            mm ^= lsb
    oh = np.zeros((nr, ncol), dtype=np.int64); oh[np.arange(nr), color] = 1
    P = np.zeros((len(probe_masks), nr), dtype=np.int64)
    for i, pm in enumerate(probe_masks):
        mm = pm
        while mm:
            lsb = mm & -mm
            P[i, lsb.bit_length() - 1] = 1
            mm ^= lsb
    inter = P @ oh          # |Xi cap Phi_b|
    sizes = oh.sum(0)
    ext = np.hstack([inter, sizes[None, :] - inter])
    return tuple(sorted(map(tuple, ext.tolist())))

def run(sy, roles, probe_name):
    fams = [sy.families[r] for r in roles]
    sizes = [f['count'] for f in fams]
    gen_perms = [[fams[p]['gen_perms'][g] for p in range(len(roles))]
                 for g in range(sy.n)]
    labels, reps, osizes, passes = s015.orbit_labels_block(sizes, gen_perms)
    strides, acc = [], 1
    for x in reversed(sizes):
        strides.append(acc); acc *= x
    strides = list(reversed(strides))
    def decode(state):
        return [int(state // strides[i] % sizes[i]) for i in range(len(sizes))]
    def encode(sel):
        return sum(sel[i] * strides[i] for i in range(len(sel)))
    probe_masks = sy.families[probe_name]['masks']
    outer_pairs = 0; chirality_zero = []; det_collisions = []
    det_by_rep = {}
    for rep in reps:
        sel = decode(rep)
        masks = [fams[p]['masks'][sel[p]] for p in range(len(roles))]
        det = detector(sy, masks, probe_masks)
        det_by_rep[rep] = det
        # outer image selection
        isel = [fams[p]['outer_perm'][sel[p]] if fams[p]['outer_perm'] is not None
                else None for p in range(len(roles))]
        if any(v is None for v in isel):
            continue
        img_rep = int(labels[encode(isel)])
        if img_rep == int(labels[rep]):
            continue
        if rep < img_rep:  # count each pair once (rep is min state of orbit?)
            outer_pairs += 1
    # second pass: compare detector across outer pairs using rep dets
    seen_pairs = set()
    for rep in reps:
        sel = decode(rep)
        isel = [fams[p]['outer_perm'][sel[p]] for p in range(len(roles))]
        img_rep = int(labels[encode(isel)])
        # find rep state of img orbit: reps are representative states
        # labels[state] = orbit id? check: rep_to_row mapping needed
        seen_pairs.add((rep, img_rep))
    return {'roles': roles, 'sizes': sizes, 'states': int(acc),
            'orbits': len(reps), 'outer_pair_reps': outer_pairs,
            '_reps': reps, '_labels': labels, '_decode': decode,
            '_encode': encode, '_det': det_by_rep, '_fams': fams}

def main():
    out = []
    plan = [
        ('D8', ['D7', 'D4+D4', 'D6+A1'], 'A7_a'),
        ('D8', ['D7', 'D4+D4', 'D6+A1', 'D5+A3'], 'A7_a'),
        ('D8', ['D4+D4', 'D4+D4', 'D4+D4', 'D4+D4'], 'A7_a'),
        ('D8', ['D7', 'D4+D4', 'D6+A1', 'D5+A3', 'D4+D4'], 'A7_a'),
        ('D10', ['D9', 'D5+D5', 'D8+A1+A1'], 'A9_a'),
        ('D6', ['D5', 'D4+A1+A1', 'A3+A3', 'D5', 'A3+A1+A1', 'D4+A1'], 'A5_a'),
        ('D8', ['D7', 'D5+A2', 'A5+A1+A1'], 'A7_a'),
        ('D8', ['D5+A2', 'D5+A2', 'D5+A2'], 'A7_a'),
        ('D8', ['A4+A3', 'D4+D4', 'D7'], 'A7_a'),
        ('D8', ['D5+A2', 'A4+A3', 'D4+D4'], 'A7_a'),
        ('D10', ['D9', 'D7+A2', 'D5+D5'], 'A9_a'),
        ('D10', ['D7+A2', 'D7+A2', 'D9'], 'A9_a'),
        ('D10', ['A7+A1+A1', 'D9', 'D5+D5'], 'A9_a'),
    ]
    systems = {}
    for name, roles, probe in plan:
        if name not in systems:
            systems[name] = s015.System(name, s015.SYSTEMS[name])
            print(name, [(f, systems[name].families[f]['count'])
                         for f in systems[name].maximal_names], flush=True)
        sy = systems[name]
        missing = [r for r in roles + [probe] if r not in sy.families]
        if missing:
            print(name, roles, 'MISSING', missing, flush=True)
            out.append({'system': name, 'roles': roles, 'missing': missing})
            continue
        t0 = time.time()
        fams = [sy.families[r] for r in roles]
        sizes = [f['count'] for f in fams]
        gen_perms = [[fams[p]['gen_perms'][g] for p in range(len(roles))]
                     for g in range(sy.n)]
        labels, reps, osizes, passes = s015.orbit_labels_block(sizes, gen_perms)
        strides, acc = [], 1
        for x in reversed(sizes):
            strides.append(acc); acc *= x
        strides = list(reversed(strides))
        def decode(state, sizes=sizes, strides=strides):
            return [int(state // strides[i] % sizes[i]) for i in range(len(sizes))]
        def encode(sel, strides=strides):
            return sum(sel[i] * strides[i] for i in range(len(sel)))
        # labels[state] -> representative state? verify with reps set
        rep_set = set(int(r) for r in reps)
        probe_masks = sy.families[probe]['masks']
        det_cache = {}
        def det_of_rep(rep):
            if rep not in det_cache:
                sel = decode(rep)
                masks = [fams[p]['masks'][sel[p]] for p in range(len(roles))]
                det_cache[rep] = detector(sy, masks, probe_masks)
            return det_cache[rep]
        outer_pairs = 0; zero = []; checked = set()
        for rep in reps:
            rep = int(rep)
            sel = decode(rep)
            if any(fams[p]['outer_perm'] is None for p in range(len(roles))):
                continue
            isel = [fams[p]['outer_perm'][sel[p]] for p in range(len(roles))]
            img_label = int(labels[encode(isel)])
            # representative of img orbit: the rep whose label == img_label
            # labels[rep] is orbit id of rep; build map once outside loop
            checked.add((rep, img_label))
        label_to_rep = {int(labels[int(r)]): int(r) for r in reps}
        pairs = set()
        for rep, img_label in checked:
            img_rep = label_to_rep[img_label]
            if img_rep == rep:
                continue
            pairs.add(tuple(sorted((rep, img_rep))))
        for a, b in sorted(pairs):
            outer_pairs += 1
            if det_of_rep(a) == det_of_rep(b):
                zero.append({'rep_a': a, 'rep_b': b,
                             'sel_a': decode(a), 'sel_b': decode(b),
                             'masks_a': [hex(fams[p]['masks'][decode(a)[p]])
                                         for p in range(len(roles))],
                             'masks_b': [hex(fams[p]['masks'][decode(b)[p]])
                                         for p in range(len(roles))]})
        rec = {'system': name, 'roles': roles, 'probe': probe,
               'sizes': sizes, 'states': int(acc), 'orbits': len(reps),
               'outer_pairs': outer_pairs, 'chirality_zero': len(zero),
               'zero_pairs': zero[:20], 'seconds': round(time.time() - t0, 1)}
        print(name, roles, 'states', acc, 'orbits', len(reps),
              'outer_pairs', outer_pairs, 'chirality_zero', len(zero),
              rec['seconds'], 's', flush=True)
        out.append(rec)
        json.dump(out, open(HERE / 'detector018_results.json', 'w'), indent=1)
    print('done')

if __name__ == '__main__':
    main()
