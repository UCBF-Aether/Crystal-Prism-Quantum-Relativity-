#!/usr/bin/env python3
"""Mission 017: genuine vs outer-fused separation; detector chirality."""
import collections, json
from pathlib import Path
import evaluate_layers as ev

HERE = Path(__file__).resolve().parent

def detector(sy, masks, fam_masks):
    """Multiset over Xi in a split W-orbit family of extended color sizes.
    W-invariant; outer image = same construction with tau-family."""
    k = len(masks); ncol = 1 << k; nr = sy.s.nroots
    color = [0] * nr
    for j, m in enumerate(masks):
        mm = m
        while mm:
            lsb = mm & -mm
            color[lsb.bit_length() - 1] |= 1 << j
            mm ^= lsb
    out = []
    for xi in fam_masks:
        v = [0] * (2 * ncol)
        mm = xi
        inside = set()
        while mm:
            lsb = mm & -mm
            inside.add(lsb.bit_length() - 1)
            mm ^= lsb
        for r in range(nr):
            v[color[r] + (ncol if r in inside else 0)] += 1
        out.append(tuple(v))
    return tuple(sorted(out))

def main():
    r = json.load(open(ev.M015 / 'results.json'))
    systems = {}
    totals = collections.Counter(); records = []
    for c in r['configs']:
        if not c['analyses']['full_energy']['collision_classes']:
            continue
        name = c['system']
        if name not in systems: systems[name] = ev.Sys(name)
        sy = systems[name]
        reps = c['expanded_collision_rows']
        groups = collections.defaultdict(list)
        for i, row in enumerate(reps): groups[tuple(row['energy'])].append(i)
        cache = {}
        def lay(i):
            if i not in cache:
                cache[i] = sy.layers([int(x, 16) for x in reps[i]['masks_hex']])
            return cache[i]
        det_fam = None
        if name == 'D6':
            det_fam = sy.s.families['A5_a']['masks']
        stats = collections.Counter(); fails = []
        for energy, idxs in groups.items():
            if len(idxs) < 2: continue
            rows = {reps[i]['row_index'] for i in idxs}
            outer_fused = all(('outer_image_row' in reps[i]) and
                              (not reps[i]['outer_same']) and
                              reps[i]['outer_image_row'] in rows for i in idxs)
            kind = 'pooled' if c['is_pooled'] else ('outer' if outer_fused else 'genuine')
            stats[kind + '_classes'] += 1
            def sep(keyfn):
                ks = [keyfn(i) for i in idxs]
                return len(set(ks)) == len(idxs)
            tests = {
                'labels': lambda i: tuple(reps[i].get('class_labels') or []),
                'B': lambda i: ev.h(lay(i)['B']),
                'hist': lambda i: ev.h(lay(i)['hist']),
                'cov': lambda i: ev.h(lay(i)['cov']),
                'step2': lambda i: ev.h(lay(i)['step2']),
                'triple': lambda i: ev.h(sy.triple_gram(lay(i))),
                'J': lambda i: ev.h((tuple(reps[i].get('class_labels') or []),
                                     lay(i)['B'], lay(i)['hist'], lay(i)['step2'])),
            }
            if det_fam is not None:
                tests['detector'] = lambda i: ev.h(detector(
                    sy, [int(x, 16) for x in reps[i]['masks_hex']], det_fam))
                tests['J+det'] = lambda i: ev.h((tests['J'](i), tests['detector'](i)))
            for tn, fn in tests.items():
                if sep(fn): stats[f'{kind}_{tn}_sep'] += 1
            # final J* : labels+B+hist+step2 (+detector where defined)
            final = 'J+det' if det_fam is not None else 'J'
            if sep(tests[final]): stats[kind + '_final_sep'] += 1
            else: fails.append({'kind': kind, 'reps': idxs,
                                'masks': [reps[i]['masks_hex'] for i in idxs]})
        records.append({'config_id': c['config_id'], 'system': name,
                        'roles': c['roles'], 'pooled': c['is_pooled'],
                        'stats': dict(stats), 'fails': fails})
        totals.update(stats)
        print(c['config_id'], name, c['roles'], dict(stats), 'fails', len(fails), flush=True)
    json.dump({'records': records, 'totals': dict(totals)},
              open(HERE / 'genuine_results.json', 'w'), indent=1)
    print('TOTALS', dict(totals))

if __name__ == '__main__':
    main()
