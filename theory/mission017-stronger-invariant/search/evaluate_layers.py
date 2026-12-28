#!/usr/bin/env python3
"""Mission 017: evaluate candidate invariant layers on M015 collision reps."""
import collections, hashlib, importlib.util, itertools, json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
M015 = HERE.parents[1] / 'crew6084_mission015_conjecture_attack' / 'search'
spec = importlib.util.spec_from_file_location('s015', M015 / 'counterexample_search015.py')
s015 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s015)

def h(obj):
    return hashlib.sha256(repr(obj).encode()).hexdigest()[:16]

class Sys:
    def __init__(self, name):
        self.s = s015.System(name, s015.SYSTEMS[name])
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
        counts = self.plus @ oh                      # nr x ncol histograms
        block = oh.T @ counts
        sizes = oh.sum(0)
        energy = np.array([int((counts[color == b] ** 2).sum()) if sizes[b] else 0
                           for b in range(ncol)])
        # L2 histogram distribution per color
        hist = []
        for b in range(ncol):
            rows = sorted(map(tuple, counts[color == b].tolist()))
            hist.append(tuple(rows))
        hist = tuple(hist)
        # L3 covariance of Q_I per fiber (scaled integer)
        subsets = list(range(1 << k))
        inter = []
        for I in subsets:
            m = (1 << nr) - 1
            for j in range(k):
                if I >> j & 1: m &= masks[j]
            inter.append([i for i in range(nr) if m >> i & 1])
        ip2 = self.ip ** 2
        Q = np.zeros((nr, len(subsets)), dtype=np.int64)
        for idx, mem in enumerate(inter):
            if mem: Q[:, idx] = ip2[:, mem].sum(1)
        cov = []
        for b in range(ncol):
            Qb = Q[color == b]; n = len(Qb)
            if n == 0: cov.append(()); continue
            C = n * (Qb.T @ Qb) - np.outer(Qb.sum(0), Qb.sum(0))
            cov.append(tuple(map(tuple, C.tolist())))
        cov = tuple(cov)
        # L5 two-step: refine colors by histogram, then hist dist of refined
        sig = np.hstack([color.reshape(-1, 1), counts])
        _, ref = np.unique(sig, axis=0, return_inverse=True)
        K = int(ref.max()) + 1
        oh2 = np.zeros((nr, K), dtype=np.int64); oh2[np.arange(nr), ref] = 1
        counts2 = self.plus @ oh2
        # distribution keyed by (orig color, refined signature class sizes...) :
        # multiset over roots of (color, counts2 row) sorted -- but refined
        # labels are canonical via np.unique sorting of sig, comparable.
        step2 = tuple(sorted((int(color[i]), tuple(counts2[i].tolist()))
                             for i in range(nr)))
        return {'sizes': tuple(map(int, sizes)), 'energy': tuple(map(int, energy)),
                'B': tuple(map(tuple, block.tolist())), 'hist': hist,
                'cov': cov, 'step2': step2, 'color': color, 'inter': inter}

    def triple_gram(self, lay):
        """T_abc tensor hashed; tr(G_I G_J G_K) determined by T via superset sums,
        and T recoverable from traces by Moebius: equivalent data."""
        color = lay['color']; ncol = int(color.max()) + 1
        # use full ncol from sizes
        ncol = len(lay['sizes']); nr = self.s.nroots
        oh = np.zeros((nr, ncol), dtype=np.int64); oh[np.arange(nr), color] = 1
        Ip = self.ip
        T = np.zeros((ncol, ncol, ncol), dtype=np.int64)
        for b in range(ncol):
            Pb = np.diag(oh[:, b])
            S = Ip @ Pb @ Ip          # S[tau,rho]=sum_sigma ip[tau,sigma]ip[sigma,rho]
            # T[a,b,c]=sum_{rho in a, tau in c} ip[rho,tau]*S[tau,rho]
            M = Ip * S.T              # M[rho,tau]
            T[:, b, :] = oh.T @ M @ oh
        return tuple(T.flatten().tolist())

def main():
    r = json.load(open(M015 / 'results.json'))
    systems = {}
    out = {'configs': [], 'totals': collections.Counter()}
    for c in r['configs']:
        a = c['analyses']
        if not a['full_energy']['collision_classes']:
            continue
        name = c['system']
        if name not in systems: systems[name] = Sys(name)
        sy = systems[name]
        reps = c['expanded_collision_rows']
        # group reps into E-collision classes by energy+sizes? expanded rows
        # are exactly orbits in E collisions; group by energy tuple.
        groups = collections.defaultdict(list)
        for i, row in enumerate(reps):
            groups[tuple(row['energy'])].append(i)
        layer_names = ['B', 'hist', 'cov', 'step2']
        stats = {ln: {'classes': 0, 'separated': 0} for ln in layer_names + ['B+hist', 'hist+cov', 'J_noL4']}
        fails = []
        cache = {}
        def lay(i):
            if i not in cache:
                masks = [int(x, 16) for x in reps[i]['masks_hex']]
                cache[i] = sy.layers(masks)
            return cache[i]
        for energy, idxs in groups.items():
            if len(idxs) < 2: continue
            # subdivide by orbit identity: each rep is distinct orbit
            keys = {ln: [h(lay(i)[ln]) for i in idxs] for ln in layer_names}
            keys['B+hist'] = [h((lay(i)['B'], lay(i)['hist'])) for i in idxs]
            keys['hist+cov'] = [h((lay(i)['hist'], lay(i)['cov'])) for i in idxs]
            keys['J_noL4'] = keys['B+hist']
            for ln in stats:
                stats[ln]['classes'] += 1
                if len(set(keys[ln])) == len(idxs): stats[ln]['separated'] += 1
                elif ln == 'J_noL4':
                    fails.append({'energy': list(energy), 'reps': idxs,
                                  'masks': [reps[i]['masks_hex'] for i in idxs],
                                  'class_labels': [reps[i].get('class_labels') for i in idxs]})
        rec = {'config_id': c['config_id'], 'system': name, 'roles': c['roles'],
               'k': c['k'], 'pooled': c['is_pooled'], 'orbits': c['orbits'],
               'E_classes': a['full_energy']['collision_classes'],
               'H_classes': a['energy_plus_block']['collision_classes'],
               'stats': stats, 'J_noL4_fails': fails}
        out['configs'].append(rec)
        for ln in stats:
            out['totals'][ln + '_classes'] += stats[ln]['classes']
            out['totals'][ln + '_separated'] += stats[ln]['separated']
        print(rec['config_id'], name, c['roles'], 'pooled' if c['is_pooled'] else '',
              'Eclasses', rec['E_classes'],
              {ln: f"{stats[ln]['separated']}/{stats[ln]['classes']}" for ln in stats},
              flush=True)
    out['totals'] = dict(out['totals'])
    json.dump(out, open(HERE / 'layers_results.json', 'w'), indent=1)
    print('TOTALS', out['totals'])

if __name__ == '__main__':
    main()
