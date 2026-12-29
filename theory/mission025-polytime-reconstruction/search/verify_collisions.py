#!/usr/bin/env python3
"""Independent re-verification of Mission 025 preserved examples.

Reads collisions.json + chirality_results.json, rebuilds each system from
the M015 machinery (via search025.Sys), and checks from the preserved
masks alone:
  - masks match the named family/selection;
  - the two tuples have exactly equal invariant at the stated level
    (recomputed, exact arithmetic; fingerprint matches);
  - the two tuples are in distinct W-orbits: different ordered family
    pair => distinct component orbits; same family pair => distinct
    orbit labels in that config (exact label propagation);
  - split examples: tau masks are the tau images, ladder invariants all
    equal, distinct W-orbits (same test), detector R1/R2 separation
    flags recomputed.
Exit nonzero on any failure.  No grouping/hash decisions: equality is
exact tuple equality of recomputed invariants.
"""
import importlib.util, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('s025', HERE / 'search025.py')
s025 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s025)

_systems = {}
def get_sys(name):
    if name not in _systems:
        _systems[name] = s025.Sys(name)
    return _systems[name]

_label_cache = {}
def orbit_label(sy, families, sel):
    key = (sy.name, tuple(families))
    if key not in _label_cache:
        fam1, fam2 = sy.s.families[families[0]], sy.s.families[families[1]]
        labels, _, _, _ = s025.s015.orbit_labels_block(
            [fam1['count'], fam2['count']],
            [[fam1['gen_perms'][g], fam2['gen_perms'][g]]
             for g in range(sy.rank)])
        _label_cache[key] = labels
    fam2 = sy.s.families[families[1]]
    return int(_label_cache[key][sel[0] * fam2['count'] + sel[1]])

def distinct_orbits(sy, fam_a, sel_a, fam_b, sel_b):
    if fam_a != fam_b:
        return True   # component W-orbits (families) differ
    if len(fam_a) == 1:
        return False  # same family = same orbit
    return orbit_label(sy, fam_a, sel_a) != orbit_label(sy, fam_b, sel_b)

def invariants(sy, families, sel):
    if len(families) == 1:
        return s025.invariants_k1(sy, families[0], sel[0])
    return s025.invariants_k2(sy, families[0], sel[0], families[1], sel[1])

def check_masks(sy, families, sel, masks_hex):
    for f, i, h in zip(families, sel, masks_hex):
        assert sy.s.families[f]['masks'][i] == int(h, 16), (f, i)

def main():
    fails = []
    coll = json.load(open(HERE / 'collisions.json'))['examples']
    n_ok = 0
    for ex in coll:
        a, b = ex['pair']
        sy = get_sys(a['system'])
        try:
            check_masks(sy, a['families'], a['sel'], a['masks_hex'])
            check_masks(sy, b['families'], b['sel'], b['masks_hex'])
            inv_a = invariants(sy, a['families'], a['sel'])
            inv_b = invariants(sy, b['families'], b['sel'])
            lv = ex['level']
            assert inv_a[lv] == inv_b[lv], 'invariant differs'
            assert s025.key_fingerprint(inv_a[lv]) == ex['invariant_sha256']
            assert distinct_orbits(sy, a['families'], a['sel'],
                                   b['families'], b['sel']), 'same orbit'
            n_ok += 1
        except AssertionError as e:
            fails.append({'kind': 'collision', 'level': ex['level'],
                          'pair': ex['pair'], 'error': str(e)})
    print(f'collisions verified {n_ok}/{len(coll)}')

    chir = json.load(open(HERE / 'chirality_results.json'))
    n_ok = 0; n_split = 0
    for ex in chir['split_examples']:
        sy = get_sys(ex['system'])
        fam_a, sel_a = ex['families'], ex['sel']
        fam_b = ex.get('tau_families', fam_a)
        sel_b = ex['tau_sel']
        try:
            check_masks(sy, fam_a, sel_a, ex['masks_hex'])
            check_masks(sy, fam_b, sel_b, ex['tau_masks_hex'])
            masks = [int(h, 16) for h in ex['masks_hex']]
            tmasks = [int(h, 16) for h in ex['tau_masks_hex']]
            assert [s025.tau_mask(sy, m) for m in masks] == tmasks, 'not tau'
            inv_a = invariants(sy, fam_a, sel_a)
            inv_b = invariants(sy, fam_b, sel_b)
            for lv, eq in ex['ladder_equal'].items():
                assert (inv_a[lv] == inv_b[lv]) == eq, lv
            is_split = distinct_orbits(sy, fam_a, sel_a, fam_b, sel_b)
            if ex.get('distinct_w_orbits') is not None:
                assert is_split == ex['distinct_w_orbits']
            n_split += int(is_split)
            for pf, flags in ex['detector_probes'].items():
                pm = sy.s.families[pf]['masks']
                for order, key in ((1, 'R1_separates'), (2, 'R2_separates')):
                    if key in flags:
                        sep = s025.detector_R(sy, masks, pm, order) != \
                            s025.detector_R(sy, tmasks, pm, order)
                        assert sep == flags[key], (pf, key)
            n_ok += 1
        except AssertionError as e:
            fails.append({'kind': 'split', 'system': ex['system'],
                          'families': fam_a, 'error': str(e)})
    print(f'split examples verified {n_ok}/{len(chir["split_examples"])} '
          f'({n_split} genuinely split, rest tau-fused controls)')
    out = {'collisions_verified': f"{len(coll) - sum(1 for f in fails if f['kind']=='collision')}/{len(coll)}",
           'split_examples_verified': f"{n_ok}/{len(chir['split_examples'])}",
           'split_genuine': n_split, 'failures': fails}
    json.dump(out, open(HERE / 'verify_results.json', 'w'), indent=1)
    if fails:
        print('FAILURES', json.dumps(fails, indent=1)); sys.exit(1)
    print('ALL VERIFIED')

if __name__ == '__main__':
    main()
