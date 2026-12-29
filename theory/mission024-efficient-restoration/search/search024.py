#!/usr/bin/env python3
"""Mission 024 SEARCH arm: efficient restoration / joint split-probe detector.

Reuses M023 engine (Sys, chirality parity test, detector definition) and
M015 System/orbit_labels_block via M023 import; M022 layers definitions
(Hist/Step2/Triple) adapted for benchmarks.

Definitions
-----------
Split pair: two W-orbit subsystem families (F_a,F_b), tau F_a = F_b,
tau = odd sign flip.  Detector for a family: multiset over P in F_a of
extended color-size vectors ext_P (M018/M023).  Equivalent encoding used
here for speed and for any k: multiset over P in F_a of the *sorted list
of colors of roots in P*.  Equivalence: ext_P is determined by that list
(histogram) plus the color sizes |Phi_c|; conversely the list is the
histogram expanded; and color sizes are recoverable from the detector
multiset (sum over P of hist_P = (|F_a|*|P|/|Phi|) * sizes, root-transitive
family).  Detector equality F_a vs F_b is therefore exactly equality of
the sorted-color-list multisets (same sizes on both sides).  Self-test
checks this against M023 ext equality on random tuples.
Distance (annealing objective): lex-sort both sorted-color matrices,
sum of Hamming distances between matched color entries; 0 iff equal.
Joint detector: tuple of detectors over split pairs; "both" = first two
split pairs, "all" = every split pair among maximal+boundary families
(classified in stage `splitfull`).  Chirality-zero for joint detector:
joint distance 0 and S not W-conjugate tau S (parity test, M023).

Supplements tested on outer pairs (S vs tau S; separated = values differ):
 invariant coarsenings (multiset over P in F_a vs F_b, first family / all):
   Wsum   per-probe sum of colors; Wpop sum of popcount(color);
          W3     sum of sum_j 3^j bit_j(color)
   R1     per-probe role-intersection vector (|P cap Phi_j|)_j
   R2     pairwise (|P cap Phi_j cap Phi_l|)_{j<=l}
   R3     triple (j<=l<=m), only k<=8 (cap disclosed)
 fixed-probe, frame-dependent (NOT W-invariant functions; pair tests only):
   F_ext  sorted colors of P0 (first mask of first F_a) vs tau P0
   F_R1/F_R2, F_Wcmp (sum-color comparison), F_Wpopcmp
   F_m4/F_m8  ext comparison for first m probes of F_a vs tau images

Stages (each checkpointed to JSON + SUMMARY.log):
  splitfull  classify tau-images of all maximal+boundary families D6/D8/D10
  selftest   sorted-color detector == ext detector; CE joint distances
  pairs      joint+supplements on M023 exhaustive outer pairs (8975) + 2 CE
  exhaustive new configs (larger/repeated k, state cap) joint+supplements
  anneal     joint-detector annealing, larger k repeated types
  supp       supplement annealing (seek chiral supplement-zero) + random
             larger-k chiral sample separation rates
  bench      J_Phi frame vs Hist/J*/detector exact counts + times, E8/D8
Exact integer arithmetic; hashes only for grouping in splitfull (tau-image
matching additionally verified by exact set equality for split pairs).
Zero collisions = corroboration only, never a completeness proof.
"""
import collections, hashlib, importlib.util, itertools, json, math, random
import sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
VM = HERE.parents[1]
spec = importlib.util.spec_from_file_location(
    's023', VM / 'crew6093_mission023_chirality_outer' / 'search' /
    'search023.py')
s023 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s023)
s015 = s023.s015
T0 = time.time()
LOG = open(HERE / 'SUMMARY.log', 'a')
s023.LOG = LOG  # redirect M023 engine logging into this package

def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); LOG.write(s + '\n'); LOG.flush()

def dump(obj, name):
    json.dump(obj, open(HERE / name, 'w'), indent=1)
    log('checkpoint', name, 'elapsed', round(time.time() - T0, 1))

# ------------------------------------------------------------ split pairs
# maximal+boundary split pairs (verified in splitfull stage):
SPLIT = {
    'D6': [('A5_a', 'A5_b'), ('b:A3+A1_b', 'b:A3+A1_c')],
    'D8': [('A7_a', 'A7_b'), ('b:A5+A1_a', 'b:A5+A1_b'),
           ('b:A3+A3_b', 'b:A3+A3_c')],
    'D10': [('A9_a', 'A9_b'), ('b:A7+A1_a', 'b:A7+A1_b'),
            ('b:A5+A3_b', 'b:A5+A3_c')],
}
# D10 targeted seeds (from full boundary enumeration; see splitfull):
D10_TARGETED = [
    (('s', (0, 1)), 'b:D8'), (('s', (0, 3)), 'b:D6+A3'),
    (('s', (0, 9)), 'b:A8'),          # M023 role families, as in M023
    (('s', (1, 8)), 'b:A7+A1_a'), (('s', (1, 9)), 'b:A7+A1_b'),
    (('s', (3, 8)), 'b:A5+A3_b'), (('s', (3, 9)), 'b:A5+A3_c'),
]

def get_system(name):
    if name in ('D6', 'D8'):
        return s023.Sys(name, boundary=True)
    if name == 'D10':
        return s023.Sys('D10', targeted=D10_TARGETED)
    raise ValueError(name)

def get_systems(names=('D6', 'D8', 'D10')):
    return {n: get_system(n) for n in names}

# ------------------------------------------------------- probe machinery
POP = np.array([bin(i).count('1') for i in range(256)], dtype=np.int64)
def popcnt(x):
    return POP[x.view(np.uint8).reshape(x.shape + (8,))].sum(-1)

_proots = {}
def probe_roots(sy, fname):
    key = (sy.name, fname)
    if key not in _proots:
        fam = sy.s.families[fname]
        rows = []
        for m in fam['masks']:
            rows.append([i for i in range(sy.s.nroots) if (m >> i) & 1])
        _proots[key] = np.array(rows, dtype=np.int64)
    return _proots[key]

def sorted_colors(color, proots):
    M = color[proots]
    M.sort(axis=1)
    return M[np.lexsort(M[:, ::-1].T)]

def detector_dist_family(sy, color, fa, fb):
    A = sorted_colors(color, probe_roots(sy, fa))
    B = sorted_colors(color, probe_roots(sy, fb))
    return int(popcnt(A ^ B).sum())

def bits_matrix(color, k):
    return ((color[:, None] >> np.arange(k)[None, :]) & 1).astype(np.int64)

def sorted_rows(M):
    return M[np.lexsort(M[:, ::-1].T)] if M.shape[1] > 1 else np.sort(M, axis=0)

def multiset_equal(A, B):
    return A.shape == B.shape and bool(np.array_equal(sorted_rows(A),
                                                      sorted_rows(B)))

def evaluate(sy, roles, sel, want_r3=True):
    """Separation flags for outer pair (S, tau S), S given by roles/sel.
    All values compare F_a-side vs F_b-side (= value at tau S)."""
    k = len(roles)
    color = sy.color_of_sel(roles, sel)
    bits = bits_matrix(color, k)
    pairs = SPLIT[sy.name]
    out = {}
    dists = []
    # per-family data
    fam_data = []
    for fa, fb in pairs:
        A = sorted_colors(color, probe_roots(sy, fa))
        B = sorted_colors(color, probe_roots(sy, fb))
        d = int(popcnt(A ^ B).sum())
        dists.append(d)
        fam_data.append((fa, fb, A, B))
    for i, d in enumerate(dists):
        out[f'detector_family{i+1}_separated'] = d > 0
    out['detector_distances'] = dists
    out['joint_both_separated'] = any(d > 0 for d in dists[:2])
    out['joint_all_separated'] = any(d > 0 for d in dists)
    # invariant coarsenings
    def coarsen(kind):
        # returns list over families of separated flags
        flags = []
        if kind in ('R1', 'R2', 'R3'):
            if kind == 'R1':
                X = bits
            elif kind == 'R2':
                cols = [(j, l) for j in range(k) for l in range(j, k)]
                X = np.stack([bits[:, j] * bits[:, l] for j, l in cols],
                             axis=1)
            else:
                cols = [(j, l, m) for j in range(k) for l in range(j, k)
                        for m in range(l, k)]
                X = np.stack([bits[:, j] * bits[:, l] * bits[:, m]
                              for j, l, m in cols], axis=1)
            for fa, fb, A, B in fam_data:
                Ra = sy.indicator(fa) @ X
                Rb = sy.indicator(fb) @ X
                flags.append(not multiset_equal(Ra, Rb))
        else:  # weighted sums from sorted-color matrices
            if kind == 'Wsum':
                u = None
            elif kind == 'Wpop':
                u = None
            elif kind == 'W3':
                u = np.zeros(1 << k, dtype=np.int64)
                for c in range(1 << k):
                    u[c] = sum((3 ** j) for j in range(k) if (c >> j) & 1)
            for fa, fb, A, B in fam_data:
                if kind == 'Wsum':
                    va, vb = A.sum(1), B.sum(1)
                elif kind == 'Wpop':
                    va, vb = popcnt(A).sum(1), popcnt(B).sum(1)
                else:
                    va, vb = u[A].sum(1), u[B].sum(1)
                flags.append(not np.array_equal(np.sort(va), np.sort(vb)))
        return flags
    for kind in ('Wsum', 'Wpop', 'W3', 'R1', 'R2'):
        fl = coarsen(kind)
        out[f'{kind}_first_separated'] = bool(fl[0])
        out[f'{kind}_both_separated'] = bool(any(fl[:2]))
        out[f'{kind}_all_separated'] = bool(any(fl))
    if want_r3 and k <= 8:
        fl = coarsen('R3')
        out['R3_first_separated'] = bool(fl[0])
        out['R3_both_separated'] = bool(any(fl[:2]))
        out['R3_all_separated'] = bool(any(fl))
    # fixed-probe frame-dependent tests (first split family)
    fa, fb = pairs[0]
    tau = sy.s.outer_root_perm
    def tau_mask(m):
        o = 0
        while m:
            lsb = m & -m; o |= 1 << tau[lsb.bit_length() - 1]; m ^= lsb
        return o
    masks_a = sy.s.families[fa]['masks']
    proots_a = probe_roots(sy, fa)
    # tau image root lists for first m probes
    def tau_roots(m):
        tm = tau_mask(m)
        return np.array([i for i in range(sy.s.nroots) if (tm >> i) & 1],
                        dtype=np.int64)
    for m in (1, 4, 8):
        sep = False
        for t in range(m):
            ca = np.sort(color[proots_a[t]])
            cb = np.sort(color[tau_roots(masks_a[t])])
            if not np.array_equal(ca, cb):
                sep = True; break
        out[f'F_m{m}_ext_separated'] = sep
    out['F_ext_separated'] = out['F_m1_ext_separated']
    p0 = proots_a[0]; q0 = tau_roots(masks_a[0])
    out['F_R1_separated'] = not np.array_equal(bits[p0].sum(0),
                                               bits[q0].sum(0))
    cols2 = [(j, l) for j in range(k) for l in range(j, k)]
    X2 = np.stack([bits[:, j] * bits[:, l] for j, l in cols2], axis=1)
    out['F_R2_separated'] = not np.array_equal(X2[p0].sum(0), X2[q0].sum(0))
    out['F_Wcmp_separated'] = int(color[p0].sum()) != int(color[q0].sum())
    out['F_Wpopcmp_separated'] = int(popcnt(color[p0]).sum()) != \
        int(popcnt(color[q0]).sum())
    out['chiral'] = bool(s023.is_chiral(sy, color))
    return out

SEP_KEYS = None  # filled from first evaluate() call

def aggregate(records):
    """records: list of evaluate() dicts. Separation counts + denominators."""
    keys = [k for k in records[0] if k.endswith('_separated')] \
        if records else []
    agg = {'n': len(records)}
    for key in keys:
        vals = [r[key] for r in records if key in r]
        agg[key] = {'separated': int(sum(vals)), 'of': len(vals)}
    return agg

def masks_of(sy, roles, sel):
    return [hex(sy.s.families[roles[q]]['masks'][sel[q]])
            for q in range(len(roles))]

# ------------------------------------------------------------- collisions
def load_collisions():
    p = HERE / 'collisions.json'
    if p.exists():
        return json.load(open(p))
    return {'joint_detector_chirality_zero': [],
            'supplement_zero_chiral': [],
            'notes': 'Preserved counterexample masks; empty = none found '
                     'in searched domains (corroboration only).'}

def save_collisions(c):
    json.dump(c, open(HERE / 'collisions.json', 'w'), indent=1)

# ---------------------------------------------------------------- splitfull
def cmd_splitfull():
    out = {}
    for name in ('D6', 'D8', 'D10'):
        t = time.time()
        sy = s023.Sys(name, boundary=True)
        tau = sy.s.outer_root_perm
        def tm(m):
            o = 0
            while m:
                lsb = m & -m; o |= 1 << tau[lsb.bit_length() - 1]; m ^= lsb
            return o
        fams = sy.s.maximal_names + sy.s.boundary_names
        sets = {f: set(sy.s.families[f]['masks']) for f in fams}
        def h(s):
            return hashlib.sha256(b''.join(
                m.to_bytes(24, 'little') for m in sorted(s))).hexdigest()
        hashes = {h(sets[f]): f for f in fams}
        recs = {}
        split_pairs = []
        seen = set()
        for f in fams:
            fam = sy.s.families[f]
            img = {tm(m) for m in sets[f]}
            target = hashes.get(h(img), 'NONE')
            # exact verification for split / fixed claims
            exact = (target != 'NONE' and img == sets[target])
            recs[f] = {'type': fam['type'], 'count': fam['count'],
                       'subsystem_roots': fam['subsystem_roots'],
                       'seeds': fam['seeds'], 'tau_image': target,
                       'tau_image_exact_set_equal': bool(exact),
                       'outer_perm_flag_in_M015': fam['outer_perm'] is not None}
            if target != f and target != 'NONE' and f not in seen:
                split_pairs.append([f, target])
                seen.add(f); seen.add(target)
        out[name] = {'families': recs, 'split_pairs': split_pairs,
                     'build_seconds': round(time.time() - t, 1)}
        log('splitfull', name, 'families', len(fams), 'split_pairs',
            split_pairs, 'seconds', out[name]['build_seconds'])
        dump(out, 'split_families.json')
    # check SPLIT constant matches (as unordered pairs)
    for name in SPLIT:
        found = {tuple(sorted(p)) for p in out[name]['split_pairs']}
        expect = {tuple(sorted(p)) for p in SPLIT[name]}
        log('splitfull check', name, 'matches SPLIT constant:',
            found == expect, 'found', sorted(found))
        assert found == expect, name

# ---------------------------------------------------------------- selftest
CE = {
    'D8': (['D5+A2'] * 4 + ['A4+A3'] * 2 + ['D4+D4'] * 2,
           [170, 63, 77, 196, 52, 762, 3, 22]),
    'D6': (['A3+A1+A1'] * 4 + ['A3+A2'] * 2 + ['D4+A1'] * 2,
           [99, 102, 116, 4, 48, 54, 10, 15]),
}

def cmd_selftest():
    systems = get_systems()
    rng = random.Random(24024)
    out = {'sorted_color_vs_ext': {}, 'counterexamples_M023': {}}
    for name, sy in systems.items():
        roles_pool = [f for f in sy.s.maximal_names
                      if sy.s.families[f]['outer_perm'] is not None]
        agree = trials = 0
        for _ in range(60):
            k = rng.choice([3, 5, 8])
            roles = [rng.choice(roles_pool) for _ in range(k)]
            sel = [rng.randrange(sy.s.families[r]['count']) for r in roles]
            color = sy.color_of_sel(roles, sel)
            for fa, fb in SPLIT[name]:
                if sy.s.families[fa]['count'] > 1200:
                    continue  # ext matrix cap for selftest only
                ext_eq = sy.detector_exact(color, k, fa) == \
                    sy.detector_exact(color, k, fb)
                sc_eq = detector_dist_family(sy, color, fa, fb) == 0
                agree += (ext_eq == sc_eq); trials += 1
        out['sorted_color_vs_ext'][name] = {'agree': agree, 'trials': trials}
        log('selftest sorted-color==ext', name, agree, '/', trials)
        assert agree == trials
    for name, (roles, sel) in CE.items():
        sy = systems[name]
        ev = evaluate(sy, roles, sel)
        out['counterexamples_M023'][name] = {
            'roles': roles, 'sel': sel, 'masks': masks_of(sy, roles, sel),
            'evaluate': ev}
        log('selftest CE', name, 'chiral', ev['chiral'],
            'detector_distances', ev['detector_distances'],
            'joint_both', ev['joint_both_separated'],
            'joint_all', ev['joint_all_separated'])
    dump(out, 'selftest_results.json')

# ------------------------------------------------------------------- pairs
def cmd_pairs():
    systems = get_systems()
    data = json.load(open(VM / 'crew6093_mission023_chirality_outer' /
                          'search' / 'exhaustive_results.json'))
    out = {'source': 'M023 exhaustive outer pairs + M023 counterexamples',
           'by_system': {}, 'counterexamples': {}}
    all_recs = []
    for name in ('D6', 'D8', 'D10'):
        sy = systems[name]
        recs = []
        for rec in data['results']:
            if rec['system'] != name:
                continue
            for pr in rec['outer_pair_records']:
                recs.append(evaluate(sy, rec['roles'], pr['sel_a']))
        out['by_system'][name] = aggregate(recs)
        all_recs += recs
        log('pairs', name, 'outer_pairs', len(recs),
            'joint_both', out['by_system'][name]['joint_both_separated'],
            'joint_all', out['by_system'][name]['joint_all_separated'])
        dump(out, 'pairs_results.json')
    out['total'] = aggregate(all_recs)
    for name, (roles, sel) in CE.items():
        ev = evaluate(systems[name], roles, sel)
        out['counterexamples'][name] = {'roles': roles, 'sel': sel,
                                        'evaluate': ev}
    log('pairs total', json.dumps(out['total']))
    dump(out, 'pairs_results.json')
    if not (HERE / 'collisions.json').exists():
        save_collisions(load_collisions())

# -------------------------------------------------------------- exhaustive
EXH_PLAN = [
    ('D6', ['A3+A1+A1', 'A3+A2', 'D4+A1', 'D4+A1', 'A3+A3', 'D5']),
    ('D6', ['b:A2+A2', 'A3+A1+A1', 'D4+A1', 'A3+A3', 'D5']),
    ('D6', ['b:A4', 'A3+A1+A1', 'D4+A1', 'A3+A3', 'D5']),
    ('D6', ['A3+A2', 'A3+A2', 'D4+A1', 'A3+A3', 'D5']),
    ('D6', ['D5', 'D5', 'A3+A3', 'A3+A3', 'D4+A1+A1', 'D4+A1+A1', 'b:D4']),
    ('D6', ['A3+A3'] * 7),
    ('D8', ['D4+A3', 'D5+A2', 'D4+D4', 'D7']),
    ('D8', ['b:A6', 'D5+A2', 'D4+D4', 'D7']),
    ('D8', ['D7'] * 5 + ['D6+A1+A1', 'D4+D4']),
    ('D8', ['D7'] * 7),
    ('D10', ['D6+A3', 'D5+D5', 'D9', 'D9']),
    ('D10', ['D7+A2', 'D5+D5', 'D9', 'D8+A1']),
    ('D10', ['D9'] * 4 + ['D8+A1+A1', 'D7+A3']),
    ('D10', ['D9'] * 7),
]
EXH_STATE_CAP = 60_000_000
EXH_WALL_S = 700

def run_config(sy, roles):
    t0 = time.time()
    faml = [sy.s.families[r] for r in roles]
    assert all(f['outer_perm'] is not None for f in faml), roles
    sizes = [f['count'] for f in faml]
    states = int(np.prod(sizes, dtype=np.int64))
    gen_perms = [[faml[p]['gen_perms'][g] for p in range(len(roles))]
                 for g in range(sy.n)]
    labels, reps, osizes, passes = s015.orbit_labels_block(sizes, gen_perms)
    strides, acc = [], 1
    for x in reversed(sizes):
        strides.append(acc); acc *= x
    strides = list(reversed(strides))
    def decode(st):
        return [int(st // strides[i] % sizes[i]) for i in range(len(sizes))]
    def encode(sel):
        return sum(sel[i] * strides[i] for i in range(len(sel)))
    reps = [int(r) for r in reps]
    label_to_rep = {int(labels[r]): r for r in reps}
    tau_rep = {}
    for r in reps:
        sel = decode(r)
        isel = [faml[p]['outer_perm'][sel[p]] for p in range(len(roles))]
        tau_rep[r] = label_to_rep[int(labels[encode(isel)])]
    outer_pairs = sorted({tuple(sorted((r, tau_rep[r])))
                          for r in reps if tau_rep[r] != r})
    recs = []
    cz = []
    for a, b in outer_pairs:
        sel_a = decode(a)
        ev = evaluate(sy, roles, sel_a)
        recs.append(ev)
        if not ev['joint_all_separated']:
            cz.append({'system': sy.name, 'roles': roles, 'sel': sel_a,
                       'masks': masks_of(sy, roles, sel_a),
                       'evaluate': ev})
            log('!!! JOINT CHIRALITY-ZERO exhaustive', sy.name, roles, sel_a)
    return {'system': sy.name, 'roles': roles, 'k': len(roles),
            'sizes': sizes, 'states': states, 'orbits': len(reps),
            'outer_pairs': len(outer_pairs),
            'joint_both_zero': sum(1 for r in recs
                                   if not r['joint_both_separated']),
            'joint_all_zero': len(cz), 'joint_zero_pairs': cz,
            'separation': aggregate(recs) if recs else {'n': 0},
            'seconds': round(time.time() - t0, 2)}

def cmd_exhaustive():
    systems = get_systems()
    out = {'caps': {'state_cap_per_config': EXH_STATE_CAP,
                    'wall_budget_s': EXH_WALL_S},
           'results': []}
    if (HERE / 'exhaustive_results.json').exists():
        out = json.load(open(HERE / 'exhaustive_results.json'))
    done = {(r['system'], tuple(r['roles'])) for r in out['results']}
    coll = load_collisions()
    for name, roles in EXH_PLAN:
        if (name, tuple(roles)) in done:
            log('exhaustive skip done', name, roles); continue
        sy = systems[name]
        states = 1
        for r in roles:
            states *= sy.s.families[r]['count']
        if states > EXH_STATE_CAP:
            log('exhaustive SKIP over cap', name, roles, states); continue
        if time.time() - T0 > EXH_WALL_S:
            log('exhaustive STOP wall budget'); break
        rec = run_config(sy, roles)
        out['results'].append(rec)
        for cz in rec['joint_zero_pairs']:
            coll['joint_detector_chirality_zero'].append(
                {'source': 'exhaustive', **cz})
        save_collisions(coll)
        tot = collections.Counter()
        for r in out['results']:
            tot['configs'] += 1; tot['states'] += r['states']
            tot['orbits'] += r['orbits']; tot['outer_pairs'] += r['outer_pairs']
            tot['joint_both_zero'] += r['joint_both_zero']
            tot['joint_all_zero'] += r['joint_all_zero']
            tot[f"outer_pairs_{r['system']}"] += r['outer_pairs']
            tot[f"configs_{r['system']}"] += 1
        out['totals'] = dict(tot)
        log('exhaustive', name, roles, 'states', states, 'orbits',
            rec['orbits'], 'outer_pairs', rec['outer_pairs'],
            'joint_both_zero', rec['joint_both_zero'],
            'joint_all_zero', rec['joint_all_zero'], rec['seconds'], 's')
        dump(out, 'exhaustive_results.json')
    log('exhaustive totals', json.dumps(out.get('totals', {})))

# ------------------------------------------------------------------ anneal
def joint_objective(sy, roles, sel, npairs):
    color = sy.color_of_sel(roles, sel)
    total = 0.0; dists = []
    for fa, fb in SPLIT[sy.name][:npairs]:
        d = detector_dist_family(sy, color, fa, fb)
        dists.append(d)
        total += d / sy.s.families[fa]['count']
    return total, dists, color

def anneal(sy, roles, seconds, rng, label, objective):
    """objective(sy,roles,sel)->(value,color).  Value 0 + chiral = find.
    3 restarts inside the time cap; fused zero is a barrier."""
    sizes = [sy.s.families[r]['count'] for r in roles]
    k = len(roles)
    best = (float('inf'), None)
    zeros = []
    it_total = 0
    t_end = time.time() + seconds
    for restart in range(3):
        if time.time() >= t_end:
            break
        seg_end = min(t_end, time.time() + (t_end - time.time()) /
                      (3 - restart))
        sel = [rng.randrange(s) for s in sizes]
        cur, color = objective(sy, roles, sel)
        if cur == 0:
            cur = 1e6
        seg_best = (cur, list(sel))
        it = 0
        while time.time() < seg_end:
            it += 1; it_total += 1
            frac = max(0.0, (seg_end - time.time()) /
                       max(1e-9, seg_end - (seg_end - seconds / 3)))
            T = 3.0 * (0.05 / 3.0) ** (1 - frac) if frac < 1 else 0.05
            # move: 1 role usually, 2 roles sometimes
            nmove = 2 if rng.random() < 0.15 else 1
            ps = rng.sample(range(k), nmove)
            olds = [sel[p] for p in ps]
            for p in ps:
                sel[p] = rng.randrange(sizes[p])
            val, color = objective(sy, roles, sel)
            if val == 0:
                if s023.is_chiral(sy, color):
                    rec = {'label': label, 'system': sy.name,
                           'roles': roles, 'sel': list(sel),
                           'masks': masks_of(sy, roles, sel),
                           'chiral': True}
                    zeros.append(rec)
                    log('anneal ZERO chiral', label, 'sel', sel)
                    return {'label': label, 'system': sy.name,
                            'roles': roles, 'k': k, 'seconds_cap': seconds,
                            'iterations': it_total, 'best_objective': 0.0,
                            'best_sel': list(sel), 'zeros': zeros}
                val = 1e6  # fused barrier
            if val <= cur or rng.random() < math.exp(-(val - cur) / T):
                cur = val
                if val < seg_best[0]:
                    seg_best = (val, list(sel))
                    if val < best[0]:
                        best = (val, list(sel))
                        log('anneal', label, 'restart', restart,
                            'new best', round(val, 4), 'sel', sel, 'it', it)
            else:
                for p, o in zip(ps, olds):
                    sel[p] = o
            if it % 4000 == 0 and cur > seg_best[0] + 5:
                sel = list(seg_best[1]); cur = seg_best[0]
        log('anneal', label, 'restart', restart, 'seg_best',
            round(seg_best[0], 4), 'iters', it)
    # verify best exactly
    ev = evaluate(sy, roles, best[1]) if best[1] is not None else None
    return {'label': label, 'system': sy.name, 'roles': roles, 'k': k,
            'seconds_cap': seconds, 'iterations': it_total,
            'best_objective': best[0], 'best_sel': best[1],
            'best_masks': masks_of(sy, roles, best[1]) if best[1] else None,
            'best_evaluate': ev, 'zeros': zeros}

ANNEAL_JOBS = [
    # (system, roles, seconds, npairs) npairs=2 both, 99 all
    ('D6', CE['D6'][0], 30, 99),
    ('D6', ['A3+A1+A1'] * 6 + ['A3+A2'] * 3 + ['D4+A1'] * 3, 60, 99),
    ('D6', ['A3+A1+A1'] * 8 + ['A3+A2'] * 4 + ['D4+A1'] * 4, 60, 99),
    ('D6', ['b:A2+A2'] * 3 + ['b:A4'] * 3 + ['A3+A1+A1'] * 3 +
     ['A3+A2'] * 3, 45, 99),
    ('D8', CE['D8'][0], 45, 99),
    ('D8', ['D5+A2'] * 6 + ['A4+A3'] * 3 + ['D4+D4'] * 3, 75, 99),
    ('D8', ['D5+A2'] * 8 + ['A4+A3'] * 4 + ['D4+D4'] * 4, 75, 99),
    ('D8', ['A5+A1+A1'] * 4 + ['D4+A3'] * 4 + ['D5+A2'] * 4, 60, 99),
    ('D10', ['D7+A2'] * 3 + ['D5+D5'] * 2 + ['D9', 'D8+A1', 'b:A8'], 45, 2),
    ('D10', ['D7+A2'] * 6 + ['D5+D5'] * 3 + ['D8+A1'] * 3, 60, 2),
    ('D10', ['D7+A2'] * 8 + ['D5+D5'] * 4 + ['D8+A1'] * 4, 60, 2),
]

def cmd_anneal():
    systems = get_systems()
    rng = random.Random(24025)
    out = []
    if (HERE / 'anneal_results.json').exists():
        out = json.load(open(HERE / 'anneal_results.json'))
    done = {(r['system'], tuple(r['roles'])) for r in out}
    coll = load_collisions()
    for name, roles, secs, npairs in ANNEAL_JOBS:
        if (name, tuple(roles)) in done:
            log('anneal skip done', name, len(roles), roles[:2]); continue
        sy = systems[name]
        label = f'{name}-k{len(roles)}-joint' + \
            ('all' if npairs > 2 else 'both')
        log('anneal start', label, roles, secs, 's')
        def obj(sy_, roles_, sel_, npairs=npairs):
            val, dists, color = joint_objective(sy_, roles_, sel_, npairs)
            return val, color
        rec = anneal(sy, roles, secs, rng, label, obj)
        rec['npairs_objective'] = 'all' if npairs > 2 else 'both'
        out.append(rec)
        for z in rec['zeros']:
            coll['joint_detector_chirality_zero'].append(
                {'source': 'anneal', **z,
                 'evaluate': evaluate(sy, roles, z['sel'])})
        save_collisions(coll)
        log('anneal done', label, 'best_objective', rec['best_objective'],
            'best_distances',
            rec['best_evaluate']['detector_distances']
            if rec.get('best_evaluate') else None,
            'best_chiral',
            rec['best_evaluate']['chiral'] if rec.get('best_evaluate')
            else None, 'iters', rec['iterations'], 'zeros', len(rec['zeros']))
        dump(out, 'anneal_results.json')

# ------------------------------------------------------- supplements hunt
def supp_objective(kind):
    def obj(sy, roles, sel):
        k = len(roles)
        color = sy.color_of_sel(roles, sel)
        bits = bits_matrix(color, k)
        total = 0.0
        for fa, fb in SPLIT[sy.name]:
            if kind == 'R1':
                Ra = sorted_rows(sy.indicator(fa) @ bits)
                Rb = sorted_rows(sy.indicator(fb) @ bits)
                total += int(np.abs(Ra - Rb).sum()) / \
                    sy.s.families[fa]['count']
            elif kind == 'Wpop':
                A = sorted_colors(color, probe_roots(sy, fa))
                B = sorted_colors(color, probe_roots(sy, fb))
                va = np.sort(popcnt(A).sum(1)); vb = np.sort(popcnt(B).sum(1))
                total += int(np.abs(va - vb).sum()) / \
                    sy.s.families[fa]['count']
            elif kind == 'R2':
                cols = [(j, l) for j in range(k) for l in range(j, k)]
                X = np.stack([bits[:, j] * bits[:, l] for j, l in cols],
                             axis=1)
                Ra = sorted_rows(sy.indicator(fa) @ X)
                Rb = sorted_rows(sy.indicator(fb) @ X)
                total += int(np.abs(Ra - Rb).sum()) / \
                    sy.s.families[fa]['count']
        return total, color
    return obj

SUPP_JOBS = [
    ('D6', 'R1', CE['D6'][0], 25),
    ('D6', 'R2', ['A3+A1+A1'] * 6 + ['A3+A2'] * 3 + ['D4+A1'] * 3, 30),
    ('D6', 'Wpop', ['A3+A1+A1'] * 6 + ['A3+A2'] * 3 + ['D4+A1'] * 3, 25),
    ('D8', 'R1', CE['D8'][0], 35),
    ('D8', 'Wpop', ['D5+A2'] * 6 + ['A4+A3'] * 3 + ['D4+D4'] * 3, 35),
    ('D10', 'R1', ['D7+A2'] * 3 + ['D5+D5'] * 2 + ['D9', 'D8+A1', 'b:A8'],
     35),
]

def cmd_supp():
    systems = get_systems()
    rng = random.Random(24026)
    out = {'anneal': [], 'sample': []}
    if (HERE / 'supplements_results.json').exists():
        out = json.load(open(HERE / 'supplements_results.json'))
    done = {(r['system'], r['supplement'], tuple(r['roles']))
            for r in out['anneal']}
    coll = load_collisions()
    for name, kind, roles, secs in SUPP_JOBS:
        if (name, kind, tuple(roles)) in done:
            log('supp anneal skip done', name, kind); continue
        sy = systems[name]
        label = f'{name}-k{len(roles)}-{kind}'
        log('supp anneal start', label, roles, secs, 's')
        rec = anneal(sy, roles, secs, rng, label, supp_objective(kind))
        rec['supplement'] = kind
        out['anneal'].append(rec)
        for z in rec['zeros']:
            coll['supplement_zero_chiral'].append(
                {'source': 'supp-anneal', 'supplement': kind, **z,
                 'evaluate': evaluate(sy, roles, z['sel'])})
        save_collisions(coll)
        log('supp anneal done', label, 'best', rec['best_objective'],
            'zeros', len(rec['zeros']), 'iters', rec['iterations'])
        dump(out, 'supplements_results.json')
    # random larger-k chiral sample: separation rates
    if not out['sample']:
        jobs = [
            ('D6', ['A3+A1+A1'] * 6 + ['A3+A2'] * 3 + ['D4+A1'] * 3, 200),
            ('D6', ['A3+A1+A1'] * 8 + ['A3+A2'] * 4 + ['D4+A1'] * 4, 200),
            ('D8', ['D5+A2'] * 6 + ['A4+A3'] * 3 + ['D4+D4'] * 3, 200),
            ('D8', ['D5+A2'] * 8 + ['A4+A3'] * 4 + ['D4+D4'] * 4, 200),
            ('D10', ['D7+A2'] * 6 + ['D5+D5'] * 3 + ['D8+A1'] * 3, 150),
            ('D10', ['D7+A2'] * 8 + ['D5+D5'] * 4 + ['D8+A1'] * 4, 150),
        ]
        for name, roles, trials in jobs:
            sy = systems[name]
            sizes = [sy.s.families[r]['count'] for r in roles]
            recs = []; fused = 0
            for _ in range(trials):
                sel = [rng.randrange(s) for s in sizes]
                ev = evaluate(sy, roles, sel, want_r3=False)
                if ev['chiral']:
                    recs.append(ev)
                else:
                    fused += 1
                    assert not ev['joint_all_separated']
            rec = {'system': name, 'roles': roles, 'k': len(roles),
                   'trials': trials, 'chiral': len(recs), 'fused': fused,
                   'separation_on_chiral': aggregate(recs) if recs
                   else {'n': 0}}
            out['sample'].append(rec)
            log('supp sample', name, 'k', len(roles), 'trials', trials,
                'chiral', len(recs), 'fused', fused,
                'joint_all', rec['separation_on_chiral'].get(
                    'joint_all_separated'),
                'R1_all', rec['separation_on_chiral'].get('R1_all_separated'),
                'R2_all', rec['separation_on_chiral'].get('R2_all_separated'))
            dump(out, 'supplements_results.json')

# ------------------------------------------------------------------- bench
class BenchSys:
    """Generic (E8/D8) layers + frame, M022 definitions."""
    def __init__(self, name, boundary=False):
        self.name = name
        cfg = s015.SYSTEMS[name] if name in s015.SYSTEMS \
            else s015.d_system(int(name[1:]))
        self.s = s015.System(name, cfg)
        if boundary:
            self.s.build_boundary()
        Rm = np.array(self.s.roots, dtype=np.int64)
        self.ip = Rm @ np.array(self.s.A, dtype=np.int64) @ Rm.T
        self.plus = (self.ip == 1).astype(np.int64)
        self._ind = {}
        # simple basis root indices (unit coefficient vectors)
        self.simple_idx = [self.s.ridx[tuple(1 if i == j else 0
                                             for i in range(self.s.n))]
                           for j in range(self.s.n)]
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
    def color_of_sel(self, roles, sel):
        color = np.zeros(self.s.nroots, dtype=np.int64)
        for j, r in enumerate(roles):
            color += (1 << j) * self.indicator(r)[sel[j]]
        return color
    def hist_step2(self, color, k):
        ncol = 1 << k; nr = self.s.nroots
        oh = np.zeros((nr, ncol), dtype=np.int64)
        oh[np.arange(nr), color] = 1
        counts = self.plus @ oh
        hist = tuple(tuple(sorted(map(tuple, counts[color == b].tolist())))
                     for b in range(ncol))
        sig = np.hstack([color.reshape(-1, 1), counts])
        _, ref = np.unique(sig, axis=0, return_inverse=True)
        K = int(ref.max()) + 1
        oh2 = np.zeros((nr, K), dtype=np.int64)
        oh2[np.arange(nr), ref] = 1
        counts2 = self.plus @ oh2
        step2 = tuple(sorted((int(color[i]), tuple(counts2[i].tolist()))
                             for i in range(nr)))
        return hist, step2, K, tuple(map(int, oh.sum(0)))
    def triple(self, color, k):
        ncol = 1 << k; nr = self.s.nroots
        oh = np.zeros((nr, ncol), dtype=np.int64)
        oh[np.arange(nr), color] = 1
        T = np.zeros((ncol, ncol, ncol), dtype=np.int64)
        for b in range(ncol):
            Pb = np.diag(oh[:, b])
            S = self.ip @ Pb @ self.ip
            M = self.ip * S.T
            T[:, b, :] = oh.T @ M @ oh
        return T
    def detector_ext(self, color, k, probe):
        ncol = 1 << k
        oh = np.zeros((self.s.nroots, ncol), dtype=np.int64)
        oh[np.arange(self.s.nroots), color] = 1
        inter = self.indicator(probe) @ oh
        sizes = oh.sum(0)
        return np.hstack([inter, sizes[None, :] - inter])
    def frame(self, color, basis_idx):
        """E_w: sorted rows (color(rho), ((rho, w alpha0_i))_i)."""
        M = np.hstack([color.reshape(-1, 1), self.ip[:, basis_idx]])
        return M[np.lexsort(M[:, ::-1].T)]

def median_time(fn, reps):
    ts = []
    for _ in range(reps):
        t = time.time(); fn(); ts.append(time.time() - t)
    ts.sort()
    return ts[len(ts) // 2]

def cmd_bench():
    rng = random.Random(24027)
    jobs = [
        ('E8', ['D8', 'E7', 'A8']),
        ('E8', ['D8', 'E7', 'E7+A1', 'A8', 'E6+A2']),
        ('E8', ['D8', 'E7', 'E7+A1', 'A8', 'E6+A2', 'D7', 'A7', 'E6+A1']),
        ('D8', ['D5+A2', 'A4+A3', 'D4+D4']),
        ('D8', ['D5+A2', 'A4+A3', 'D4+D4', 'D7', 'D6+A1']),
        ('D8', CE['D8'][0]),
        ('D8', ['D5+A2'] * 6 + ['A4+A3'] * 3 + ['D4+D4'] * 3),
    ]
    systems = {'E8': BenchSys('E8'), 'D8': BenchSys('D8', boundary=True)}
    out = {'encoding': 'scalar counts exact; bytes = 8 bytes/scalar '
                       '(int64) unless bits stated; J_Phi bits: color k '
                       'bits + r inner products x 3 bits per root',
           'tuples': []}
    for name, roles in jobs:
        bs = systems[name]
        k = len(roles); ncol = 1 << k; nr = bs.s.nroots; r = bs.s.n
        sel = [rng.randrange(bs.s.families[rr]['count']) for rr in roles]
        color = bs.color_of_sel(roles, sel)
        hist, step2, K, sizes = bs.hist_step2(color, k)
        reps = 20 if k <= 5 else 5
        t_hs = median_time(lambda: bs.hist_step2(color, k), reps)
        # triple: time only under cap ncol<=64
        if ncol <= 64:
            t_triple = median_time(lambda: bs.triple(color, k), 5)
            triple_time = t_triple
        else:
            triple_time = None
        # detector (D8 only; E8 Aut=W, no split family)
        det = {}
        if name == 'D8':
            for fa, fb in SPLIT['D8']:
                ext = bs.detector_ext(color, k, fa)
                t_det = median_time(
                    lambda fa=fa: bs.detector_ext(color, k, fa),
                    20 if k <= 8 else 5)
                det[fa] = {'probes': int(ext.shape[0]),
                           'ext_entries': int(ext.size),
                           'sorted_color_entries':
                               int(ext.shape[0] *
                                   bs.s.families[fa]['subsystem_roots']),
                           'time_s_median': t_det}
        # frame per-w time: random Weyl elements via generator words
        basis_words = []
        for _ in range(200):
            basis = list(bs.simple_idx)
            for _ in range(30):
                g = bs.s.root_gens[rng.randrange(r)]
                basis = [g[b] for b in basis]
            basis_words.append(basis)
        t_frame = median_time(
            lambda: [bs.frame(color, b) for b in basis_words[:20]], 5) / 20
        W = bs.s.weyl
        hist_entries = nr * ncol
        step2_entries = nr * (K + 1)
        triple_entries = ncol ** 3
        det_entries = sum(d['ext_entries'] for d in det.values())
        det_sorted_entries = sum(d['sorted_color_entries']
                                 for d in det.values())
        rec = {
            'system': name, 'roles': roles, 'k': k, 'sel': sel,
            'nroots': nr, 'rank': r, 'weyl_order': W, 'ncol': ncol,
            'color_sizes_nonzero': int(sum(1 for s in sizes if s)),
            'hist_entries': hist_entries,
            'step2_K': K, 'step2_entries': step2_entries,
            'triple_entries': triple_entries,
            'detector_ext_entries_all_split': det_entries,
            'detector_sorted_color_entries_all_split': det_sorted_entries,
            'detector_by_family': det,
            'jstar_entries_hist_step2_triple_detector':
                hist_entries + step2_entries + triple_entries + det_entries,
            'jphi_frames': W,
            'jphi_root_entries': W * nr,
            'jphi_scalars_color_plus_inner': W * nr * (1 + r),
            'jphi_bits_fixed_width': W * nr * (k + 3 * r),
            'single_frame_root_entries': nr,
            'single_frame_scalars': nr * (1 + r),
            'single_frame_bits_fixed_width': nr * (k + 3 * r),
            'times_s_median': {
                'hist_plus_step2': t_hs,
                'triple': triple_time,
                'triple_cap': 'timed only ncol<=64; count exact always',
                'detector_all_split_sum_of_medians':
                    sum(d['time_s_median'] for d in det.values())
                    if det else None,
                'single_frame_Ew': t_frame,
                'jphi_full_extrapolated_per_frame_x_W': t_frame * W,
                'jphi_full_note': 'EXTRAPOLATED from 200 sampled frames '
                                  '(median of batches of 20), not a full '
                                  'enumeration; canonical min-frame search '
                                  'by naive enumeration has same order',
            },
        }
        out['tuples'].append(rec)
        log('bench', name, 'k', k, 'hist', hist_entries, 'step2',
            step2_entries, 'triple', triple_entries, 'det_ext',
            det_entries, 'det_sorted', det_sorted_entries,
            'jphi_root_entries', W * nr,
            't_hist_step2', round(t_hs, 5),
            't_frame', round(t_frame, 6),
            't_jphi_extrap_s', round(t_frame * W, 1))
        dump(out, 'benchmark_results.json')

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'selftest'
    {'splitfull': cmd_splitfull, 'selftest': cmd_selftest,
     'pairs': cmd_pairs, 'exhaustive': cmd_exhaustive,
     'anneal': cmd_anneal, 'supp': cmd_supp, 'bench': cmd_bench}[cmd]()
    log('stage done', cmd, 'elapsed', round(time.time() - T0, 1))
