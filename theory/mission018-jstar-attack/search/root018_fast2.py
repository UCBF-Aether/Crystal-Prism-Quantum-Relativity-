#!/usr/bin/env python3
"""Mission 018 arm C fast: Hist-first sampling beyond M015 domains.
J* collision => Hist collision. Every Hist collision canon-checked for
conjugacy; nonconjugate candidates then checked Step2/Triple/Detector."""
import hashlib, importlib.util, json, random, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from canon018 import Canon, color_of
from detector018 import detector
M015 = HERE.parents[1] / 'crew6084_mission015_conjecture_attack' / 'search'
spec = importlib.util.spec_from_file_location('s015', M015 / 'counterexample_search015.py')
s015 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s015)

class Sys:
    def __init__(self, name):
        self.s = s015.System(name, s015.SYSTEMS[name])
        Rm = np.array(self.s.roots, dtype=np.int64)
        self.ip = Rm @ np.array(self.s.A, dtype=np.int64) @ Rm.T
        self.plus = (self.ip == 1).astype(np.int64)
        self.canon = Canon(self.ip)
    def hist_key(self, masks):
        k = len(masks); ncol = 1 << k; nr = self.s.nroots
        color = color_of(masks, nr)
        oh = np.zeros((nr, ncol), dtype=np.int64); oh[np.arange(nr), color] = 1
        counts = self.plus @ oh
        sig = np.hstack([color.reshape(-1, 1), counts]).astype(np.int64)
        uniq, cnt = np.unique(sig, axis=0, return_counts=True)
        return hashlib.sha256(uniq.tobytes() + cnt.tobytes()).hexdigest()[:20], color
    def signed_key(self, masks):
        k = len(masks); ncol = 1 << k; nr = self.s.nroots
        color = color_of(masks, nr)
        oh = np.zeros((nr, ncol), dtype=np.int64); oh[np.arange(nr), color] = 1
        counts = self.plus @ oh
        sig = np.hstack([color.reshape(-1, 1), counts])
        _, ref = np.unique(sig, axis=0, return_inverse=True)
        K = int(ref.max()) + 1
        oh2 = np.zeros((nr, K), dtype=np.int64); oh2[np.arange(nr), ref] = 1
        parts = [color.reshape(-1, 1)]
        for v in (-1, 0, 1, 2):
            parts.append((self.ip == v).astype(np.int64) @ oh2)
        sig2 = np.hstack(parts)
        uniq, cnt = np.unique(sig2, axis=0, return_counts=True)
        return hashlib.sha256(uniq.tobytes() + cnt.tobytes()).hexdigest()[:20]
    def full_layers(self, masks):
        # Step2 + Triple hashes (M017 definitions)
        k = len(masks); ncol = 1 << k; nr = self.s.nroots
        color = color_of(masks, nr)
        oh = np.zeros((nr, ncol), dtype=np.int64); oh[np.arange(nr), color] = 1
        counts = self.plus @ oh
        sig = np.hstack([color.reshape(-1, 1), counts])
        _, ref = np.unique(sig, axis=0, return_inverse=True)
        K = int(ref.max()) + 1
        oh2 = np.zeros((nr, K), dtype=np.int64); oh2[np.arange(nr), ref] = 1
        counts2 = self.plus @ oh2
        step2 = tuple(sorted((int(color[i]), tuple(counts2[i].tolist())) for i in range(nr)))
        Ip = self.ip
        T = np.zeros((ncol, ncol, ncol), dtype=np.int64)
        for b in range(ncol):
            S = Ip @ np.diag(oh[:, b]) @ Ip
            T[:, b, :] = oh.T @ (Ip * S.T) @ oh
        return (hashlib.sha256(repr(step2).encode()).hexdigest()[:20],
                hashlib.sha256(T.tobytes()).hexdigest()[:20])

def sample(sy, name, roles, trials, rng, probe=None):
    fams = [sy.s.families[r] for r in roles]
    seen = {}; coll = 0; conj = 0; nonconj = []
    for t in range(trials):
        sel = [0 if p == 0 else rng.randrange(f['count']) for p, f in enumerate(fams)]
        masks = [fams[p]['masks'][sel[p]] for p in range(len(roles))]
        labels = tuple(fams[p]['class_label'][sel[p]] for p in range(len(roles)))
        key, color = sy.hist_key(masks)
        key = (labels, key)
        if key in seen:
            prev = seen[key]
            if prev['sel'] == sel:
                continue
            coll += 1
            if sy.signed_key(prev['masks']) == sy.signed_key(masks) and conj >= 50:
                conj += 1  # signed-equal, canon spot-check cap reached
                continue
            ca = sy.canon.canon(color_of(prev['masks'], sy.s.nroots))
            cb = sy.canon.canon(color)
            if ca == cb:
                conj += 1
            else:
                la = sy.full_layers(prev['masks']); lb = sy.full_layers(masks)
                rec = {'sel_a': prev['sel'], 'sel_b': sel,
                       'masks_a': [hex(m) for m in prev['masks']],
                       'masks_b': [hex(m) for m in masks],
                       'step2_equal': la[0] == lb[0], 'triple_equal': la[1] == lb[1]}
                if probe:
                    pm = sy.s.families[probe]['masks']
                    rec['detector_equal'] = detector(sy.s, prev['masks'], pm) == detector(sy.s, masks, pm)
                nonconj.append(rec)
                print('NONCONJUGATE Hist collision', name, roles, rec, flush=True)
        else:
            seen[key] = {'sel': sel, 'masks': masks}
    return {'system': name, 'roles': roles, 'trials': trials,
            'distinct_hist': len(seen), 'hist_collision_pairs': coll,
            'conjugate': conj, 'nonconjugate': nonconj}

def main():
    rng = random.Random(6088)
    plan = [
        ('E6', ['D5']*6, 3000, None),
        ('E6', ['D5','A5+A1','A2+A2+A2','D5','A5+A1','A2+A2+A2'], 3000, None),
        ('E6', ['D5']*7, 6000, None),
        ('E7', ['E6']*5, 6000, None),
        ('E7', ['E6','D6+A1','A7','E6','D6+A1','A7'], 3000, None),
        ('E8', ['D8']*4, 3000, None),
        ('E8', ['D8','E6+A2','E7+A1','D8'], 3000, None),
        ('D8', ['D7','A7_a','D4+D4','D7','A7_a','D4+D4'], 3000, 'A7_a'),
        ('D8', ['A5+A1+A1','D5+A2','D4+D4','A5+A1+A1'], 3000, 'A7_a'),
        ('D10', ['D9','A9_a','D5+D5','D9','A9_a'], 3000, 'A9_a'),
        ('A10', ['A9','A8+A1','A7+A2','A9','A8+A1','A7+A2'], 3000, None),
    ]
    out = []; systems = {}
    for name, roles, trials, probe in plan:
        if name not in systems:
            systems[name] = Sys(name)
        sy = systems[name]
        missing = [r for r in roles if r not in sy.s.families]
        if missing:
            print(name, roles, 'MISSING', missing, flush=True)
            out.append({'system': name, 'roles': roles, 'missing': missing}); continue
        t0 = time.time()
        rec = sample(sy, name, roles, trials, rng, probe)
        rec['seconds'] = round(time.time() - t0, 1)
        print(name, roles, 'trials', trials, 'distinct', rec['distinct_hist'],
              'coll', rec['hist_collision_pairs'], 'conj', rec['conjugate'],
              'nonconj', len(rec['nonconjugate']), rec['seconds'], 's', flush=True)
        out.append(rec)
        json.dump(out, open(HERE / 'root018_fast_results.json', 'w'), indent=1)
    print('done')

if __name__ == '__main__':
    main()
