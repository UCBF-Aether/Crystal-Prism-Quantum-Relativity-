#!/usr/bin/env python3
"""Mission 018 arm C: J* attack in root systems beyond M015 domains.
Random sampling k=4..7 in E6/E7/E8/D8/D10/A10 maximal families, J* hash
grouping; collisions preserved with masks. Conjugate duplicates expected;
candidates certified later by canonical form / extra invariants."""
import collections, hashlib, importlib.util, json, random, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
M015 = HERE.parents[1] / 'crew6084_mission015_conjecture_attack' / 'search'
spec = importlib.util.spec_from_file_location('s015', M015 / 'counterexample_search015.py')
s015 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s015)

def h(obj):
    return hashlib.sha256(repr(obj).encode()).hexdigest()[:20]

class Sys:
    def __init__(self, name, cfg=None):
        self.s = s015.System(name, cfg or s015.SYSTEMS[name])
        Rm = np.array(self.s.roots, dtype=np.int64)
        self.ip = Rm @ np.array(self.s.A, dtype=np.int64) @ Rm.T
        self.plus = (self.ip == 1).astype(np.int64)
    def layers(self, masks):
        k = len(masks); ncol = 1 << k; nr = self.s.nroots
        color = np.zeros(nr, dtype=np.int64)
        for j, m in enumerate(masks):
            mm = m
            while mm:
                lsb = mm & -mm
                color[lsb.bit_length() - 1] |= 1 << j
                mm ^= lsb
        oh = np.zeros((nr, ncol), dtype=np.int64); oh[np.arange(nr), color] = 1
        counts = self.plus @ oh
        sizes = oh.sum(0)
        hist = tuple(tuple(sorted(map(tuple, counts[color == b].tolist())))
                     for b in range(ncol))
        sig = np.hstack([color.reshape(-1, 1), counts])
        _, ref = np.unique(sig, axis=0, return_inverse=True)
        K = int(ref.max()) + 1
        oh2 = np.zeros((nr, K), dtype=np.int64); oh2[np.arange(nr), ref] = 1
        counts2 = self.plus @ oh2
        step2 = tuple(sorted((int(color[i]), tuple(counts2[i].tolist()))
                             for i in range(nr)))
        # Triple tensor
        Ip = self.ip
        T = np.zeros((ncol, ncol, ncol), dtype=np.int64)
        for b in range(ncol):
            Pb = np.diag(oh[:, b])
            S = Ip @ Pb @ Ip
            M = Ip * S.T
            T[:, b, :] = oh.T @ M @ oh
        triple = tuple(T.flatten().tolist())
        return {'sizes': tuple(map(int, sizes)), 'hist': hist,
                'step2': step2, 'triple': triple, 'color': color}

def sample_config(sy, roles, trials, rng, fix_first=True):
    fams = [sy.s.families[r] for r in roles]
    seen = {}
    collisions = []
    for t in range(trials):
        sel = [0 if (fix_first and p == 0) else rng.randrange(f['count'])
               for p, f in enumerate(fams)]
        masks = [fams[p]['masks'][sel[p]] for p in range(len(roles))]
        labels = tuple(fams[p]['class_label'][sel[p]] for p in range(len(roles)))
        lay = sy.layers(masks)
        key = h((labels, lay['hist'], lay['step2'], lay['triple']))
        if key in seen:
            prev = seen[key]
            if prev['sel'] != sel:
                collisions.append({'sel_a': prev['sel'], 'sel_b': sel,
                                   'masks_a': prev['masks'], 'masks_b': [hex(m) for m in masks],
                                   'labels': list(labels)})
        else:
            seen[key] = {'sel': sel, 'masks': [hex(m) for m in masks]}
    return {'roles': roles, 'trials': trials, 'distinct_Jstar': len(seen),
            'collision_pairs': len(collisions), 'collisions': collisions[:50]}

def main():
    rng = random.Random(6088)
    plan = [
        ('E6', ['D5']*6, 3000),
        ('E6', ['D5','A5+A1','A2+A2+A2','D5','A5+A1','A2+A2+A2'], 3000),
        ('E6', ['D5']*7, 1500),
        ('E7', ['E6']*5, 2000),
        ('E7', ['E6','D6+A1','A7','E6','D6+A1','A7'], 1500),
        ('D8', ['D7','A7_a','D4+D4','D7','A7_a','D4+D4'], 1500),
        ('E8', ['D8','D8','D8','D8'], 800),
        ('E8', ['D8','E6+A2','E7','D8'], 800),
        ('D10', ['D9','A9_a','D5+D5','D9','A9_a'], 1000),
        ('A10', ['A9','A8+A1','A7+A2','A9','A8+A1','A7+A2'], 1000),
    ]
    out = []
    systems = {}
    for name, roles, trials in plan:
        if name not in systems:
            systems[name] = Sys(name)
            print(name, 'families', [(f, systems[name].s.families[f]['count'])
                  for f in systems[name].s.maximal_names], flush=True)
        sy = systems[name]
        missing = [r for r in roles if r not in sy.s.families]
        if missing:
            print(name, roles, 'MISSING families', missing, flush=True)
            out.append({'system': name, 'roles': roles, 'missing': missing})
            continue
        t0 = time.time()
        rec = sample_config(sy, roles, trials, rng)
        rec['system'] = name; rec['seconds'] = round(time.time()-t0, 1)
        print(name, roles, 'trials', trials, 'distinct', rec['distinct_Jstar'],
              'collpairs', rec['collision_pairs'], rec['seconds'], 's', flush=True)
        out.append(rec)
        json.dump(out, open(HERE/'root018_results.json','w'), indent=1)
    print('done')

if __name__ == '__main__':
    main()
