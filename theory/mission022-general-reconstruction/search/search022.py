#!/usr/bin/env python3
"""Mission 022 bounded counterexample search.

(a) Chirality-zero outer pair: ordered tuple S of outer-invariant subsystem
    types in D8/D10/D12 (beyond M018 configs), S not W-conjugate tau S
    (distinct exact W-orbit labels), labels equal by construction,
    Hist/Step2/Triple auto-equal (Aut-invariance), Detector size-vector
    multiset equal.
(b) Genuine Hist/J* collision: two distinct W-orbits in same config, not
    tau-related, Hist equal (exact), then Step2/Triple/Detector checked exact.

Reuse: M015 System/orbit_labels_block, M018 detector definition,
M017 hist/step2/triple definitions. Exact integer arithmetic throughout;
hashes only for grouping, every candidate re-verified exactly.
Caps disclosed in README/log; checkpoint JSON after every config.
"""
import collections, hashlib, importlib.util, itertools, json, pickle, random, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
VM = HERE.parents[1]
M015 = VM / 'crew6084_mission015_conjecture_attack' / 'search'
spec = importlib.util.spec_from_file_location('s015', M015 / 'counterexample_search015.py')
s015 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s015)

T0 = time.time()
WALL_BUDGET_S = 1500
STATE_CAP = 12_000_000
TOTAL_STATE_BUDGET = 260_000_000
SEED = 22022

M018_CONFIGS = {
    ('D8', ('D7', 'D4+D4', 'D6+A1')),
    ('D8', ('D7', 'D4+D4', 'D6+A1', 'D5+A3')),
    ('D8', ('D4+D4',) * 4),
    ('D8', ('D7', 'D4+D4', 'D6+A1', 'D5+A3', 'D4+D4')),
    ('D10', ('D9', 'D5+D5', 'D8+A1+A1')),
    ('D6', ('D5', 'D4+A1+A1', 'A3+A3', 'D5', 'A3+A1+A1', 'D4+A1')),
    ('D8', ('D7', 'D5+A2', 'A5+A1+A1')),
    ('D8', ('D5+A2',) * 3),
    ('D8', ('A4+A3', 'D4+D4', 'D7')),
    ('D8', ('D5+A2', 'A4+A3', 'D4+D4')),
    ('D10', ('D9', 'D7+A2', 'D5+D5')),
    ('D10', ('D7+A2', 'D7+A2', 'D9')),
    ('D10', ('A7+A1+A1', 'D9', 'D5+D5')),
}
def norm_key(system, roles):
    return (system, tuple(sorted(roles)))

class Sys:
    def __init__(self, name):
        cfg = s015.d_system(int(name[1:]))
        self.s = s015.System(name, cfg)
        self.name = name
        Rm = np.array(self.s.roots, dtype=np.int64)
        self.ip = Rm @ np.array(self.s.A, dtype=np.int64) @ Rm.T
        self.plus = (self.ip == 1).astype(np.int64)
        self._ind = {}
        self._probe = {}
    def build_boundary_cached(self):
        cache = HERE / f'cache_{self.name}_boundary.pkl'
        if cache.exists():
            data = pickle.load(open(cache, 'rb'))
            for fname, fam in data.items():
                self.s.families[fname] = fam
                self.s.boundary_names.append(fname)
            print(self.name, 'boundary loaded from cache', len(data), flush=True)
            return
        self.s.build_boundary()
        data = {f: self.s.families[f] for f in self.s.boundary_names}
        pickle.dump(data, open(cache, 'wb'))
    def add_targeted_boundary(self, seeds_names):
        for seed, fname in seeds_names:
            if fname in self.s.families:
                continue
            self.s._build_family(fname, [seed], 'boundary-targeted')
            self.s.boundary_names.append(fname)
            fam = self.s.families[fname]
            print(self.name, 'targeted', fname, fam['count'],
                  'outer_inv', fam['outer_perm'] is not None, flush=True)
    def indicator(self, fname):
        if fname not in self._ind:
            fam = self.s.families[fname]
            ind = np.zeros((fam['count'], self.s.nroots), dtype=np.int64)
            for i, m in enumerate(fam['masks']):
                mm = m
                while mm:
                    lsb = mm & -mm
                    ind[i, lsb.bit_length() - 1] = 1
                    mm ^= lsb
            self._ind[fname] = ind
        return self._ind[fname]
    def probe_matrix(self, probe):
        if probe not in self._probe:
            self._probe[probe] = self.indicator(probe)
        return self._probe[probe]
    def color_oh(self, roles, sel):
        k = len(roles); ncol = 1 << k; nr = self.s.nroots
        color = np.zeros(nr, dtype=np.int64)
        for j, r in enumerate(roles):
            color += (1 << j) * self.indicator(r)[sel[j]]
        oh = np.zeros((nr, ncol), dtype=np.int64)
        oh[np.arange(nr), color] = 1
        return color, oh
    def detector_ext(self, roles, sel, probe):
        color, oh = self.color_oh(roles, sel)
        inter = self.probe_matrix(probe) @ oh
        sizes = oh.sum(0)
        return np.hstack([inter, sizes[None, :] - inter])
    def detector_hash(self, roles, sel, probe):
        ext = self.detector_ext(roles, sel, probe)
        idx = np.lexsort(ext[:, ::-1].T)
        return hashlib.sha256(ext[idx].tobytes()).hexdigest()
    def detector_exact(self, roles, sel, probe):
        ext = self.detector_ext(roles, sel, probe)
        return tuple(sorted(map(tuple, ext.tolist())))
    def hist_hash(self, roles, sel):
        color, oh = self.color_oh(roles, sel)
        counts = self.plus @ oh
        keys = tuple(counts[:, j] for j in range(counts.shape[1] - 1, -1, -1)) + (color,)
        idx = np.lexsort(keys)
        h = hashlib.sha256()
        h.update(oh.sum(0).tobytes())
        h.update(color[idx].tobytes())
        h.update(counts[idx].tobytes())
        return h.hexdigest()
    def layers_exact(self, masks):
        """M017 evaluate_layers.layers + triple_gram, exact tuples."""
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
        hist = tuple(tuple(sorted(map(tuple, counts[color == b].tolist())))
                     for b in range(ncol))
        sig = np.hstack([color.reshape(-1, 1), counts])
        _, ref = np.unique(sig, axis=0, return_inverse=True)
        K = int(ref.max()) + 1
        oh2 = np.zeros((nr, K), dtype=np.int64); oh2[np.arange(nr), ref] = 1
        counts2 = self.plus @ oh2
        step2 = tuple(sorted((int(color[i]), tuple(counts2[i].tolist()))
                             for i in range(nr)))
        T = np.zeros((ncol, ncol, ncol), dtype=np.int64)
        for b in range(ncol):
            Pb = np.diag(oh[:, b])
            S = self.ip @ Pb @ self.ip
            M = self.ip * S.T
            T[:, b, :] = oh.T @ M @ oh
        return {'hist': hist, 'step2': step2,
                'triple': tuple(T.flatten().tolist()),
                'sizes': tuple(map(int, oh.sum(0)))}

def outer_pool(sy, max_count, kinds=('maximal', 'boundary', 'boundary-targeted')):
    out = []
    for fname, fam in sy.s.families.items():
        if fam['kind'] not in kinds:
            continue
        if fam['outer_perm'] is None or fam['gen_perms'] is None:
            continue
        if fam['count'] > max_count:
            continue
        out.append(fname)
    return sorted(out, key=lambda f: (sy.s.families[f]['count'], f))

def states_of(sy, roles):
    p = 1
    for r in roles:
        p *= sy.s.families[r]['count']
    return p

def plan_configs(systems):
    rng = random.Random(SEED)
    plan = []   # (system, roles tuple, slice_name)
    seen = set()
    def add(system, roles, slice_name):
        roles = tuple(roles)
        key = norm_key(system, roles)
        if key in seen or key in M018_CONFIGS:
            return False
        sy = systems[system]
        st = states_of(sy, roles)
        if st > STATE_CAP:
            return False
        seen.add(key)
        plan.append((system, roles, slice_name, st))
        return True
    def multisets(pool, k):
        return itertools.combinations_with_replacement(pool, k)
    def sample(system, pool, k, n_want, slice_name, min_states=100_000):
        sy = systems[system]
        cands = [c for c in multisets(pool, k)
                 if min_states <= states_of(sy, c) <= STATE_CAP
                 and norm_key(system, c) not in seen
                 and norm_key(system, c) not in M018_CONFIGS]
        rng.shuffle(cands)
        # prefer generic: more distinct types, more A-containing/boundary roles
        def score(c):
            return (len(set(c)),
                    sum('A' in r for r in c),
                    sum(r.startswith('b:') for r in c))
        cands.sort(key=score, reverse=True)
        got = 0
        for c in cands[:n_want * 3]:
            if got >= n_want:
                break
            if add(system, c, slice_name):
                got += 1
        print('plan', slice_name, 'pool', len(pool), 'cands', len(cands),
              'added', got, flush=True)
    def all_of(system, pool, k, slice_name, max_states=3_500_000):
        sy = systems[system]
        got = 0
        for c in multisets(pool, k):
            if states_of(sy, c) <= max_states and add(system, c, slice_name):
                got += 1
        print('plan', slice_name, 'pool', len(pool), 'added', got, flush=True)

    d8, d10, d12 = systems['D8'], systems['D10'], systems['D12']
    all_of('D8', outer_pool(d8, 10**9, ('maximal',)), 4, 'D8-max-k4-all')
    sample('D8', outer_pool(d8, 900), 5, 40, 'D8-maxbnd-k5-sample')
    sample('D8', outer_pool(d8, 600), 6, 25, 'D8-maxbnd-k6-sample')
    all_of('D10', outer_pool(d10, 10**9, ('maximal',)), 4, 'D10-max-k4-all')
    sample('D10', outer_pool(d10, 3500), 5, 40, 'D10-maxbnd-k5-sample')
    sample('D10', outer_pool(d10, 900), 6, 15, 'D10-maxbnd-k6-sample')
    all_of('D12', outer_pool(d12, 10**9, ('maximal',)), 3, 'D12-max-k3-all')
    sample('D12', outer_pool(d12, 10**9), 4, 50, 'D12-maxbnd-k4-sample')
    sample('D12', outer_pool(d12, 900), 5, 30, 'D12-maxbnd-k5-sample')
    sample('D8', outer_pool(d8, 1120), 4, 30, 'D8-maxbnd-k4-sample')
    sample('D10', outer_pool(d10, 3360), 4, 30, 'D10-maxbnd-k4-sample')
    sample('D8', outer_pool(d8, 336), 7, 20, 'D8-maxbnd-k7-sample')
    sample('D12', outer_pool(d12, 500), 6, 20, 'D12-maxbnd-k6-sample')
    sample('D10', outer_pool(d10, 500), 7, 15, 'D10-maxbnd-k7-sample')
    # repeats of generic types
    for name, sy in systems.items():
        for r in outer_pool(sy, 4000):
            if 'A' in r:
                add(name, (r, r, r), f'{name}-repeat3')
                add(name, (r, r, r, r), f'{name}-repeat4')
    # order: interleave systems/slices so partial checkpoint covers all;
    # smaller states first within round-robin by slice
    by_slice = collections.defaultdict(list)
    for item in plan:
        by_slice[item[2]].append(item)
    for v in by_slice.values():
        v.sort(key=lambda x: x[3])
    ordered = []
    slices = list(by_slice)
    while any(by_slice.values()):
        for sl in slices:
            if by_slice[sl]:
                ordered.append(by_slice[sl].pop(0))
    return ordered

def run_config(sy, roles, probe):
    t0 = time.time()
    fams = [sy.s.families[r] for r in roles]
    sizes = [f['count'] for f in fams]
    gen_perms = [[fams[p]['gen_perms'][g] for p in range(len(roles))]
                 for g in range(sy.s.n)]
    labels, reps, osizes, passes = s015.orbit_labels_block(sizes, gen_perms)
    strides, acc = [], 1
    for x in reversed(sizes):
        strides.append(acc); acc *= x
    strides = list(reversed(strides))
    def decode(state):
        return [int(state // strides[i] % sizes[i]) for i in range(len(sizes))]
    def encode(sel):
        return sum(sel[i] * strides[i] for i in range(len(sel)))
    reps = [int(r) for r in reps]
    label_to_rep = {int(labels[r]): r for r in reps}
    sel_of = {r: decode(r) for r in reps}
    tau_rep = {}
    for r in reps:
        isel = [fams[p]['outer_perm'][sel_of[r][p]] for p in range(len(roles))]
        tau_rep[r] = label_to_rep[int(labels[encode(isel)])]
    outer_pairs = sorted({tuple(sorted((r, tau_rep[r])))
                          for r in reps if tau_rep[r] != r})
    det_hash = {r: sy.detector_hash(roles, sel_of[r], probe) for r in reps}
    hist_hash = {r: sy.hist_hash(roles, sel_of[r]) for r in reps}
    chirality_zero = []
    for a, b in outer_pairs:
        if det_hash[a] == det_hash[b]:
            # exact verification
            if sy.detector_exact(roles, sel_of[a], probe) == \
               sy.detector_exact(roles, sel_of[b], probe):
                chirality_zero.append((a, b))
    # genuine Hist collisions: same hist hash, distinct reps, not tau pair
    by_hist = collections.defaultdict(list)
    for r in reps:
        by_hist[hist_hash[r]].append(r)
    genuine = []
    hist_pairs_total = 0
    for hh, rs in by_hist.items():
        if len(rs) < 2:
            continue
        for a, b in itertools.combinations(sorted(rs), 2):
            hist_pairs_total += 1
            if tau_rep[a] == b:
                continue
            genuine.append((a, b))
    genuine_verified = []
    for a, b in genuine:
        masks_a = [fams[p]['masks'][sel_of[a][p]] for p in range(len(roles))]
        masks_b = [fams[p]['masks'][sel_of[b][p]] for p in range(len(roles))]
        la, lb = sy.layers_exact(masks_a), sy.layers_exact(masks_b)
        rec = {'rep_a': a, 'rep_b': b, 'sel_a': sel_of[a], 'sel_b': sel_of[b],
               'masks_a': [hex(m) for m in masks_a],
               'masks_b': [hex(m) for m in masks_b],
               'hist_equal_exact': la['hist'] == lb['hist'],
               'step2_equal_exact': la['step2'] == lb['step2'],
               'triple_equal_exact': la['triple'] == lb['triple'],
               'detector_equal_exact':
                   sy.detector_exact(roles, sel_of[a], probe) ==
                   sy.detector_exact(roles, sel_of[b], probe)}
        rec['Jstar_collision'] = all(rec[k] for k in
            ('hist_equal_exact', 'step2_equal_exact', 'triple_equal_exact',
             'detector_equal_exact'))
        genuine_verified.append(rec)
    cz_recs = []
    for a, b in chirality_zero:
        masks_a = [fams[p]['masks'][sel_of[a][p]] for p in range(len(roles))]
        masks_b = [fams[p]['masks'][sel_of[b][p]] for p in range(len(roles))]
        la, lb = sy.layers_exact(masks_a), sy.layers_exact(masks_b)
        cz_recs.append({'rep_a': a, 'rep_b': b, 'sel_a': sel_of[a],
                        'sel_b': sel_of[b],
                        'masks_a': [hex(m) for m in masks_a],
                        'masks_b': [hex(m) for m in masks_b],
                        'tau_of_a_is_b': tau_rep[a] == b,
                        'hist_equal_exact': la['hist'] == lb['hist'],
                        'step2_equal_exact': la['step2'] == lb['step2'],
                        'triple_equal_exact': la['triple'] == lb['triple'],
                        'detector_equal_exact': True})
    return {'system': sy.name, 'roles': list(roles), 'probe': probe,
            'sizes': sizes, 'states': int(acc), 'orbits': len(reps),
            'outer_pairs': len(outer_pairs),
            'chirality_zero': len(cz_recs), 'chirality_zero_pairs': cz_recs,
            'hist_collision_pairs_total': hist_pairs_total,
            'genuine_hist_pairs': len(genuine_verified),
            'genuine_hist_verified': genuine_verified,
            'genuine_Jstar_collisions':
                sum(1 for r in genuine_verified if r['Jstar_collision']),
            'seconds': round(time.time() - t0, 2)}

def self_test(systems):
    # detector vs M018 implementation; hist hash vs exact hist; tau sanity
    m018 = VM / 'crew6088_mission018_jstar_attack' / 'search'
    spec2 = importlib.util.spec_from_file_location('det018', m018 / 'detector018.py')
    det018 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(det018)
    rng = random.Random(7)
    for name, roles, probe in [('D8', ['D5+A2', 'b:A6', 'D4+D4'], 'A7_a'),
                               ('D10', ['D7+A2', 'D5+D5', 'b:D6+A3'], 'A9_a'),
                               ('D12', ['D9+A2', 'D6+D6', 'D11'], 'A11_a')]:
        sy = systems[name]
        for _ in range(5):
            sel = [rng.randrange(sy.s.families[r]['count']) for r in roles]
            masks = [sy.s.families[roles[p]]['masks'][sel[p]] for p in range(len(roles))]
            ref = det018.detector(sy.s, masks, sy.s.families[probe]['masks'])
            mine = sy.detector_exact(roles, sel, probe)
            assert ref == mine, (name, 'detector mismatch')
            # tau: hist equal, detector(tau S, F_a) == detector(S, F_b)
            isel = [sy.s.families[roles[p]]['outer_perm'][sel[p]]
                    for p in range(len(roles))]
            assert sy.hist_hash(roles, sel) == sy.hist_hash(roles, isel)
            probe_b = probe[:-1] + 'b'
            assert sy.detector_exact(roles, isel, probe) == \
                   sy.detector_exact(roles, sel, probe_b), (name, 'tau det')
            la = sy.layers_exact(masks)
            masks_t = [sy.s.families[roles[p]]['masks'][isel[p]]
                       for p in range(len(roles))]
            lb = sy.layers_exact(masks_t)
            assert la['hist'] == lb['hist'] and la['step2'] == lb['step2'] \
                and la['triple'] == lb['triple']
    print('SELF-TEST PASS: detector==M018, hist/step2/triple tau-invariant, '
          'det(tau S,F_a)==det(S,F_b)', flush=True)

def main():
    dry = '--dry-run' in sys.argv
    systems = {}
    for name in ['D8', 'D10', 'D12']:
        systems[name] = Sys(name)
    systems['D8'].build_boundary_cached()
    systems['D10'].build_boundary_cached()
    systems['D12'].add_targeted_boundary([
        (('s', (0, 1)), 'b:D10'), (('s', (0, 2)), 'b:D9+A1'),
        (('s', (1, 3)), 'b:D8+A1+A1'), (('s', (0, 10)), 'b:A10'),
        (('s', (0, 3)), 'b:D8+A2')])
    for name, sy in systems.items():
        pool = outer_pool(sy, 10**9)
        print(name, 'outer-invariant usable families:',
              [(f, sy.s.families[f]['count']) for f in pool], flush=True)
    self_test(systems)
    plan = plan_configs(systems)
    total_states = sum(p[3] for p in plan)
    print(f'PLAN configs={len(plan)} total_states={total_states} '
          f'cap/config={STATE_CAP} budget={TOTAL_STATE_BUDGET}', flush=True)
    by_slice = collections.Counter(p[2] for p in plan)
    print('PLAN slices', dict(by_slice), flush=True)
    if dry:
        for p in plan:
            print(p)
        return
    probes = {'D8': 'A7_a', 'D10': 'A9_a', 'D12': 'A11_a'}
    results, done_states = [], 0
    out_json = HERE / 'search022_results.json'
    for i, (system, roles, slice_name, st) in enumerate(plan):
        if done_states + st > TOTAL_STATE_BUDGET:
            print('SKIP state budget', system, roles, flush=True)
            continue
        if time.time() - T0 > WALL_BUDGET_S:
            print('STOP wall budget at config', i, flush=True)
            break
        rec = run_config(systems[system], list(roles), probes[system])
        rec['slice'] = slice_name
        results.append(rec)
        done_states += st
        print(f"[{i+1}/{len(plan)}] {system} {roles} states={st} "
              f"orbits={rec['orbits']} outer_pairs={rec['outer_pairs']} "
              f"chirality_zero={rec['chirality_zero']} "
              f"genuine_hist={rec['genuine_hist_pairs']} "
              f"genuine_Jstar={rec['genuine_Jstar_collisions']} "
              f"{rec['seconds']}s elapsed={round(time.time()-T0)}s", flush=True)
        json.dump({'results': results,
                   'totals': totals(results),
                   'plan_configs': len(plan), 'plan_states': total_states,
                   'done_states': done_states,
                   'caps': {'state_cap_per_config': STATE_CAP,
                            'total_state_budget': TOTAL_STATE_BUDGET,
                            'wall_budget_s': WALL_BUDGET_S, 'seed': SEED}},
                  open(out_json, 'w'), indent=1)
    print('TOTALS', totals(results), flush=True)
    print('done configs', len(results), 'of', len(plan),
          'states', done_states, 'elapsed', round(time.time() - T0), flush=True)

def totals(results):
    t = collections.Counter()
    for r in results:
        t['configs'] += 1
        t['states'] += r['states']
        t['orbits'] += r['orbits']
        t['outer_pairs'] += r['outer_pairs']
        t['chirality_zero'] += r['chirality_zero']
        t['hist_collision_pairs_total'] += r['hist_collision_pairs_total']
        t['genuine_hist_pairs'] += r['genuine_hist_pairs']
        t['genuine_Jstar_collisions'] += r['genuine_Jstar_collisions']
        t[f"configs_{r['system']}"] += 1
        t[f"outer_pairs_{r['system']}"] += r['outer_pairs']
        t[f"chirality_zero_{r['system']}"] += r['chirality_zero']
    return dict(t)

if __name__ == '__main__':
    main()
