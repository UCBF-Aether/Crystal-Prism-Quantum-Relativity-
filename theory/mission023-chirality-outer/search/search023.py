#!/usr/bin/env python3
"""Mission 023 computation arm: detector chirality in D_{2m}.

Detector: split W-orbit probe family F_a (A_{2m-1,a}), tau F_a = F_b.
Det_a(S) = multiset over P in F_a of extended color-size vector of (S,P):
  ext_P = (|P cap Phi_c|)_c concatenated with (|Phi_c|-|P cap Phi_c|)_c,
  c ranging over 2^k membership colors of ordered tuple S.
Det_b(S) = Det_a(tau S). Outer pair S,tauS detector-separated iff
Det_a(S) != Det_b(S). Chirality-zero: equal but S not W-equivalent tauS.

Exact integer arithmetic; hashes only for grouping, candidates re-verified
exactly. Checkpoint JSON+log after every config. Bounded wall budget.

Subcommands: split | exhaustive | anneal | subsets | supplements
Reuse: M015 System/orbit_labels_block, M018 detector definition.
Independent chirality test: signed-permutation automorphism parity
(W(D_n) = even signed perms; tau = flip e_n; S fused iff S has an odd
signed-perm automorphism of its colored root pattern).
"""
import collections, hashlib, importlib.util, itertools, json, random, sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
VM = HERE.parents[1]
spec = importlib.util.spec_from_file_location(
    's015', VM / 'crew6084_mission015_conjecture_attack' / 'search' /
    'counterexample_search015.py')
s015 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s015)
T0 = time.time()
LOG = open(HERE / 'search023.log', 'a')

def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); LOG.write(s + '\n'); LOG.flush()

# ---------------------------------------------------------------- systems
class Sys:
    def __init__(self, name, boundary=False, targeted=()):
        self.name = name; self.n = int(name[1:])
        self.s = s015.System(name, s015.d_system(self.n))
        if boundary:
            self.s.build_boundary()
        for seed, fname in targeted:
            if fname not in self.s.families:
                self.s._build_family(fname, [seed], 'boundary-targeted')
                self.s.boundary_names.append(fname)
                fam = self.s.families[fname]
                log(name, 'targeted', fname, 'type', fam['type'],
                    'count', fam['count'],
                    'outer_inv', fam['outer_perm'] is not None)
        self._ind = {}
        # e-coordinate model: a_i=e_{i+1}-e_{i+2} (i<=n-3),
        # a_{n-2}=e_{n-1}-e_n, a_{n-1}=e_{n-1}+e_n (0-based e indices)
        n = self.n
        M = np.zeros((n, n), dtype=np.int64)
        for i in range(n - 2):
            M[i, i] += 1; M[i + 1, i] -= 1
        M[n - 2, n - 2] += 1; M[n - 1, n - 2] -= 1
        M[n - 2, n - 1] += 1; M[n - 1, n - 1] += 1
        Rm = np.array(self.s.roots, dtype=np.int64)
        E = Rm @ M.T   # rows: e-coords of each root
        assert np.all(np.sum(np.abs(E), axis=1) == 2), name
        self.E = E
        self.eidx = {tuple(E[i]): i for i in range(self.s.nroots)}
        # tau = flip e_n must equal M015 outer root perm
        for i in range(self.s.nroots):
            v = E[i].copy(); v[n - 1] *= -1
            assert self.eidx[tuple(v)] == self.s.outer_root_perm[i], name
        # edge root indices: minus[i,j]=idx(e_i-e_j), plus[i,j]=idx(e_i+e_j)
        self.minus = np.zeros((n, n), dtype=int); self.plus_ = np.zeros((n, n), dtype=int)
        for i in range(n):
            for j in range(n):
                if i == j: continue
                v = np.zeros(n, dtype=np.int64); v[i] = 1; v[j] = -1
                self.minus[i, j] = self.eidx[tuple(v)]
                v = np.zeros(n, dtype=np.int64); v[i] = 1; v[j] = 1
                self.plus_[i, j] = self.eidx[tuple(v)]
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
    def color_of_masks(self, masks):
        color = np.zeros(self.s.nroots, dtype=np.int64)
        for j, m in enumerate(masks):
            mm = m
            while mm:
                lsb = mm & -mm
                color[lsb.bit_length() - 1] |= 1 << j
                mm ^= lsb
        return color
    def color_of_sel(self, roles, sel):
        color = np.zeros(self.s.nroots, dtype=np.int64)
        for j, r in enumerate(roles):
            color += (1 << j) * self.indicator(r)[sel[j]]
        return color
    def detector_ext(self, color, k, probe):
        ncol = 1 << k
        oh = np.zeros((self.s.nroots, ncol), dtype=np.int64)
        oh[np.arange(self.s.nroots), color] = 1
        inter = self.indicator(probe) @ oh
        sizes = oh.sum(0)
        return np.hstack([inter, sizes[None, :] - inter])
    def detector_exact(self, color, k, probe):
        ext = self.detector_ext(color, k, probe)
        return tuple(sorted(map(tuple, ext.tolist())))
    def detector_hash(self, color, k, probe):
        ext = self.detector_ext(color, k, probe)
        idx = np.lexsort(ext[:, ::-1].T)
        return hashlib.sha256(ext[idx].tobytes()).hexdigest()
    def detector_dist(self, color, k, probe_a, probe_b):
        """L1 between lex-sorted ext matrices; 0 iff multisets equal."""
        ea = self.detector_ext(color, k, probe_a)
        eb = self.detector_ext(color, k, probe_b)
        ea = ea[np.lexsort(ea[:, ::-1].T)]; eb = eb[np.lexsort(eb[:, ::-1].T)]
        return int(np.abs(ea - eb).sum())

# ------------------------------------------------- chirality (independent)
def has_odd_automorphism(sy, color):
    """True iff colored root pattern has an odd signed-perm automorphism,
    i.e. S is W-equivalent to tau S (fused). Exact backtracking over pi."""
    n = sy.n
    cm = color[sy.minus]   # cm[i,j]=color(e_i-e_j)
    cp = color[sy.plus_]   # cp[i,j]=color(e_i+e_j)
    # unordered edge label
    lo = np.minimum(cm, cp); hi = np.maximum(cm, cp)
    # vertex invariant: sorted incident unordered labels
    vinv = []
    for i in range(n):
        vinv.append(tuple(sorted((int(lo[i, j]), int(hi[i, j]))
                                 for j in range(n) if j != i)))
    cand = [[j for j in range(n) if vinv[j] == vinv[i]] for i in range(n)]
    order = sorted(range(n), key=lambda i: len(cand[i]))
    pi = [-1] * n; used = [False] * n
    def sign_parity_odd_possible():
        # forced relative signs from edges with cm!=cp
        adj = [[] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if cm[i, j] != cp[i, j]:
                    rel = 0 if cm[pi[i], pi[j]] == cm[i, j] else 1  # s_i^s_j
                    adj[i].append((j, rel)); adj[j].append((i, rel))
        sign = [-1] * n; parity = 0; comp_sizes = []
        for s0 in range(n):
            if sign[s0] >= 0: continue
            sign[s0] = 0; stack = [s0]; comp = []
            while stack:
                x = stack.pop(); comp.append(x); parity ^= sign[x]
                for y, rel in adj[x]:
                    want = sign[x] ^ rel
                    if sign[y] < 0:
                        sign[y] = want; stack.append(y)
                    elif sign[y] != want:
                        return None  # inconsistent pi
            comp_sizes.append(len(comp))
        # odd achievable iff base parity odd or some component odd-sized
        return bool(parity) or any(c % 2 == 1 for c in comp_sizes)
    def bt(t):
        if t == n:
            r = sign_parity_odd_possible()
            return bool(r)
        i = order[t]
        for j in cand[i]:
            if used[j]: continue
            ok = True
            for t2 in range(t):
                i2 = order[t2]; j2 = pi[i2]
                if lo[i, i2] != lo[j, j2] or hi[i, i2] != hi[j, j2]:
                    ok = False; break
            if not ok: continue
            pi[i] = j; used[j] = True
            if bt(t + 1): return True
            pi[i] = -1; used[j] = False
        return False
    return bt(0)

def is_chiral(sy, color):
    return not has_odd_automorphism(sy, color)

# ------------------------------------------------------------------- split
def cmd_split():
    out = {}
    # D4 triality: three A3 orbits, tau fixes a swaps b,c (for this tau);
    # S3 triality permutes all three. Ordered triple splits into 6 W-classes.
    sy4 = Sys('D4', boundary=True)
    fams = {f: sy4.s.families[f] for f in sy4.s.maximal_names + sy4.s.boundary_names}
    out['D4_families'] = {f: {'count': fam['count'],
                              'outer_inv': fam['outer_perm'] is not None}
                          for f, fam in fams.items()}
    a, b, c = (set(sy4.s.families[x]['masks']) for x in ('A3_a', 'A3_b', 'A3_c'))
    out['D4_A3'] = {'counts': [len(a), len(b), len(c)],
                    'pairwise_disjoint': not (a & b or a & c or b & c),
                    'pooled': len(a | b | c)}
    # tau action on pooled A3 masks
    tau = sy4.s.outer_root_perm
    def tau_mask(m):
        o = 0; mm = m
        while mm:
            lsb = mm & -mm; o |= 1 << tau[lsb.bit_length() - 1]; mm ^= lsb
        return o
    out['D4_tau_on_A3'] = {
        'a_to_a': all(tau_mask(m) in a for m in a),
        'b_to_c': all(tau_mask(m) in c for m in b),
        'c_to_b': all(tau_mask(m) in b for m in c)}
    # ordered triple (A3_a,A3_b,A3_c): W-orbits via orbit_labels_block
    roles = ['A3_a', 'A3_b', 'A3_c']
    faml = [sy4.s.families[r] for r in roles]
    sizes = [f['count'] for f in faml]
    gen_perms = [[faml[p]['gen_perms'][g] for p in range(3)] for g in range(4)]
    labels, reps, osizes, passes = s015.orbit_labels_block(sizes, gen_perms)
    out['D4_ordered_triple'] = {'roles': roles, 'states': int(np.prod(sizes)),
                                'W_orbits': len(reps),
                                'orbit_sizes': sorted(osizes.values())}
    # detector (probe A3_a) values across the 6 classes: insufficiency count
    dets = []
    for r in reps:
        sel = [int(r // 16 % 4), int(r // 4 % 4), int(r % 4)]
        color = sy4.color_of_sel(roles, sel)
        dets.append(sy4.detector_exact(color, 3, 'A3_a'))
    out['D4_ordered_triple']['detector_probe_A3a_distinct_values'] = \
        len(set(dets))
    out['D4_ordered_triple']['detector_value_multiplicities'] = \
        sorted(collections.Counter(dets).values(), reverse=True)
    log('D4 split', json.dumps(out['D4_A3']), json.dumps(out['D4_tau_on_A3']),
        json.dumps(out['D4_ordered_triple']))
    # D6: A5_a/A5_b split pair; b:A3+A1 a fixed, b/c swapped
    sy6 = Sys('D6', boundary=True)
    def split_info(sy, names):
        sets = {x: set(sy.s.families[x]['masks']) for x in names}
        tau = sy.s.outer_root_perm
        def tm(m):
            o = 0; mm = m
            while mm:
                lsb = mm & -mm; o |= 1 << tau[lsb.bit_length() - 1]; mm ^= lsb
            return o
        info = {'counts': {x: len(sets[x]) for x in names},
                'pooled': len(set().union(*sets.values())),
                'tau_image': {}}
        for x in names:
            img = {tm(m) for m in sets[x]}
            info['tau_image'][x] = [y for y in names if img == sets[y]]
        return info
    out['D6_A5'] = split_info(sy6, ['A5_a', 'A5_b'])
    out['D6_bA3A1'] = split_info(sy6, ['b:A3+A1_a', 'b:A3+A1_b', 'b:A3+A1_c'])
    # W-orbit count of pooled A5 (32 masks) by generator BFS on masks
    def mask_orbits(sy, masks):
        gens = sy.s.root_gens; seen = set(); norb = 0; sizes_o = []
        for m0 in masks:
            if m0 in seen: continue
            norb += 1; front = [m0]; seen.add(m0); cnt = 0
            while front:
                m = front.pop(); cnt += 1
                mem = []; mm = m
                while mm:
                    lsb = mm & -mm; mem.append(lsb.bit_length() - 1); mm ^= lsb
                for g in gens:
                    nm = 0
                    for i in mem: nm |= 1 << g[i]
                    if nm not in seen:
                        seen.add(nm); front.append(nm)
            sizes_o.append(cnt)
        return norb, sorted(sizes_o)
    pooled = sorted(set(sy6.s.families['A5_a']['masks']) |
                    set(sy6.s.families['A5_b']['masks']))
    out['D6_A5']['W_orbits_in_pooled'] = mask_orbits(sy6, pooled)
    pooled4 = sorted(set(sy4.s.families['A3_a']['masks']) |
                     set(sy4.s.families['A3_b']['masks']) |
                     set(sy4.s.families['A3_c']['masks']))
    out['D4_A3']['W_orbits_in_pooled'] = mask_orbits(sy4, pooled4)
    log('D6 A5', json.dumps(out['D6_A5']))
    log('D6 b:A3+A1', json.dumps(out['D6_bA3A1']))
    # cross-validate chirality test vs orbit tau-fusion on random D6 tuples
    rng = random.Random(23023)
    roles6 = ['D5', 'A3+A3', 'D4+A1+A1', 'D4+A1', 'A3+A2']
    faml = [sy6.s.families[r] for r in roles6]
    sizes = [f['count'] for f in faml]
    gen_perms = [[faml[p]['gen_perms'][g] for p in range(len(roles6))]
                 for g in range(6)]
    labels, reps, osizes, passes = s015.orbit_labels_block(sizes, gen_perms)
    strides, acc = [], 1
    for x in reversed(sizes):
        strides.append(acc); acc *= x
    strides = list(reversed(strides))
    agree = chiral_ct = 0; trials = 300
    for _ in range(trials):
        sel = [rng.randrange(s) for s in sizes]
        isel = [faml[p]['outer_perm'][sel[p]] for p in range(len(roles6))]
        fused_orbit = int(labels[sum(sel[i] * strides[i] for i in range(5))]) == \
            int(labels[sum(isel[i] * strides[i] for i in range(5))])
        color = sy6.color_of_sel(roles6, sel)
        fused_parity = has_odd_automorphism(sy6, color)
        agree += (fused_orbit == fused_parity)
        chiral_ct += (not fused_parity)
    out['chirality_test_validation'] = {
        'config': roles6, 'trials': trials, 'agree': agree,
        'chiral_in_sample': chiral_ct}
    log('chirality validation', json.dumps(out['chirality_test_validation']))
    json.dump(out, open(HERE / 'split_results.json', 'w'), indent=1)
    log('split done elapsed', round(time.time() - T0, 1))

# -------------------------------------------------------------- exhaustive
# (system, roles, slice) -- larger k, repeated, balanced, boundary; small
# families to maximize outer pairs per state. Caps in README/results.
PLAN = [
 # Revised after pilot: 12 small-family configs, 0 outer pairs (all fused).
 # Generic large families (small subsystems) pin chirality; anchors small.
 # D6
 ('D6', ['D5','A3+A3','D4+A1','A3+A1+A1','A3+A2'], 'D6-k5-generic'),
 ('D6', ['D5','D5','A3+A3','A3+A1+A1','b:A2+A2'], 'D6-k5-generic-boundary'),
 ('D6', ['A3+A1+A1','A3+A2','b:A4','D5','A3+A3'], 'D6-k5-generic2'),
 ('D6', ['b:A2+A1+A1','D5','A3+A3','D4+A1+A1','D4+A1'], 'D6-k5-boundary-generic'),
 ('D6', ['A3+A1+A1','A3+A1+A1','D5','A3+A3','D4+A1+A1'], 'D6-k5-repeat-generic'),
 ('D6', ['A3+A1+A1']*3 + ['D5'], 'D6-k4-repeat-generic'),
 ('D6', ['A3+A1+A1']*2 + ['A3+A2','D5','A3+A3'], 'D6-k5-repeat-generic2'),
 ('D6', ['b:A1+A1+A1+A1','A3+A1+A1','D5','D4+A1+A1','A3+A3'], 'D6-k5-boundary2'),
 ('D6', ['b:A3+A1_a','A3+A2','D5','D5','A3+A3','D4+A1+A1'], 'D6-k6-boundary-generic'),
 ('D6', ['D5','D4+A1+A1','A3+A3','A3+A1+A1','D4+A1','b:D4'], 'D6-k6-m018variant'),
 ('D6', ['A3+A2','A3+A2','D5','A3+A3','D4+A1+A1'], 'D6-k5-repeat-generic3'),
 ('D6', ['A3+A1+A1','A3+A2','A3+A1+A1','A3+A2','D5'], 'D6-k5-balanced-generic'),
 ('D6', ['b:A2+A1+A1','b:A2+A2','D5','A3+A3','D4+A1+A1'], 'D6-k5-boundary3'),
 ('D6', ['D5']*10, 'D6-k10-pure-repeat'),
 # D8
 ('D8', ['D7','D4+D4','D5+A3','A5+A1+A1'], 'D8-k4-generic'),
 ('D8', ['D7','D7','D6+A1+A1','D4+D4','A5+A1+A1'], 'D8-k5-generic'),
 ('D8', ['D7','D5+A2','A4+A3','D4+D4'], 'D8-k4-generic2'),
 ('D8', ['A5+A1+A1','A4+A3','D7'], 'D8-k3-generic-pair'),
 ('D8', ['A5+A1+A1','D4+A3','D7'], 'D8-k3-generic3'),
 ('D8', ['b:A6','D5+A2','D7','D4+D4'], 'D8-k4-boundary-generic'),
 ('D8', ['b:A6','b:D4+A3','D7','D5+A3'], 'D8-k4-boundary-generic2'),
 ('D8', ['D5+A2','A4+A3','D7','D7'], 'D8-k4-generic4'),
 ('D8', ['A4+A3','A4+A3','D7'], 'D8-k3-repeat-generic'),
 ('D8', ['A4+A3','D5+A2','D6+A1'], 'D8-k3-generic5'),
 ('D8', ['b:A3+A3+A1','D5+A2','D7','D4+D4'], 'D8-k4-boundary3'),
 ('D8', ['b:D5+A1','A4+A3','D7','D6+A1+A1'], 'D8-k4-boundary4'),
 ('D8', ['D4+A3','D5+A2','D7','D6+A1+A1'], 'D8-k4-generic6'),
 ('D8', ['D4+A3','D4+A3','D7'], 'D8-k3-repeat-generic2'),
 # D10
 ('D10', ['D9','D9','D8+A1+A1','D6+A3'], 'D10-k4-generic'),
 ('D10', ['D9','D8+A1+A1','D6+A3','D5+D5'], 'D10-k4-generic2'),
 ('D10', ['A7+A1+A1','D9','D9','D8+A1+A1'], 'D10-k4-generic3'),
 ('D10', ['D6+A3','D7+A2','D9','D9'], 'D10-k4-generic4'),
 ('D10', ['b:A8','D7+A2','D9'], 'D10-k3-boundary-generic'),
 ('D10', ['A5+D4','D9','D8+A1+A1'], 'D10-k3-generic5'),
 ('D10', ['A6+A3','D7+A2','D9'], 'D10-k3-generic6'),
 ('D10', ['D7+A2','D7+A2','D9','D8+A1+A1'], 'D10-k4-repeat-generic'),
 ('D10', ['D6+A3','D5+D5','D9','D9'], 'D10-k4-generic7'),
 ('D10', ['b:D6+A3','D6+A3','D9'], 'D10-k3-boundary2'),
 ('D10', ['b:D6+A3','D5+D5','D9','D9'], 'D10-k4-boundary3'),
 ('D10', ['A7+A1+A1','D7+A2','D9'], 'D10-k3-generic8'),
]
PROBES = {'D6': ('A5_a', 'A5_b'), 'D8': ('A7_a', 'A7_b'), 'D10': ('A9_a', 'A9_b')}
# second split probe families for one-bit supplement test
PROBE2 = {'D6': ('b:A3+A1_b', 'b:A3+A1_c'), 'D8': ('b:A5+A1_a', 'b:A5+A1_b'),
          'D10': None}
STATE_CAP = 120_000_000
WALL_BUDGET_S = 1100

def get_systems():
    systems = {}
    systems['D6'] = Sys('D6', boundary=True)
    systems['D8'] = Sys('D8', boundary=True)
    systems['D10'] = Sys('D10', targeted=[(('s', (0, 1)), 'b:D8'), (('s', (0, 3)), 'b:D6+A3'), (('s', (0, 9)), 'b:A8')])
    return systems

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
    probe_a, probe_b = PROBES[sy.name]
    k = len(roles)
    cz = []; pair_recs = []
    for a, b in outer_pairs:
        sel_a, sel_b = decode(a), decode(b)
        col_a = sy.color_of_sel(roles, sel_a)
        # Det_a(S) vs Det_b(S)=Det_a(tau S); rep b is W-conj to tau(rep a)
        ha = sy.detector_hash(col_a, k, probe_a)
        hb = sy.detector_hash(col_a, k, probe_b)
        sep = ha != hb
        if not sep:
            ea = sy.detector_exact(col_a, k, probe_a)
            eb = sy.detector_exact(col_a, k, probe_b)
            sep = ea != eb
            if not sep:
                cz.append({'rep_a': a, 'rep_b': b, 'sel_a': sel_a,
                           'sel_b': sel_b,
                           'masks_a': [hex(faml[p]['masks'][sel_a[p]])
                                       for p in range(k)],
                           'masks_b': [hex(faml[p]['masks'][sel_b[p]])
                                       for p in range(k)],
                           'detector_exact_equal': True,
                           'chiral_by_parity_test': bool(is_chiral(sy, col_a))})
                log('!!! CHIRALITY-ZERO', sy.name, roles, sel_a, sel_b)
        pair_recs.append({'rep_a': a, 'rep_b': b, 'sel_a': sel_a,
                          'detector_separated': bool(sep)})
    return {'system': sy.name, 'roles': roles, 'probe': probe_a,
            'sizes': sizes, 'states': states, 'orbits': len(reps),
            'outer_pairs': len(outer_pairs),
            'chirality_zero': len(cz), 'chirality_zero_pairs': cz,
            'outer_pair_records': pair_recs,
            'seconds': round(time.time() - t0, 2)}

def totals(results):
    t = collections.Counter()
    for r in results:
        t['configs'] += 1; t['states'] += r['states']
        t['orbits'] += r['orbits']; t['outer_pairs'] += r['outer_pairs']
        t['chirality_zero'] += r['chirality_zero']
        t[f"configs_{r['system']}"] += 1
        t[f"outer_pairs_{r['system']}"] += r['outer_pairs']
        t[f"chirality_zero_{r['system']}"] += r['chirality_zero']
        t[f"states_{r['system']}"] += r['states']
        t[f"orbits_{r['system']}"] += r['orbits']
    return dict(t)

def cmd_exhaustive():
    systems = get_systems()
    out_json = HERE / 'exhaustive_results.json'
    results = []
    if out_json.exists():
        results = json.load(open(out_json))['results']
    done = {(r['system'], tuple(r['roles'])) for r in results}
    # interleave systems, smallest states first within system
    plan = []
    for name, roles, sl in PLAN:
        sy = systems[name]
        st = 1
        for r in roles: st *= sy.s.families[r]['count']
        plan.append((name, roles, sl, st))
    by_sys = collections.defaultdict(list)
    for item in plan: by_sys[item[0]].append(item)
    for v in by_sys.values(): v.sort(key=lambda x: x[3])
    ordered = []
    while any(by_sys.values()):
        for name in ('D6', 'D8', 'D10'):
            if by_sys[name]: ordered.append(by_sys[name].pop(0))
    log('PLAN configs', len(ordered), 'total_states',
        sum(p[3] for p in ordered), 'cap', STATE_CAP,
        'wall_budget_s', WALL_BUDGET_S)
    for i, (name, roles, sl, st) in enumerate(ordered):
        if (name, tuple(roles)) in done:
            log('skip done', name, roles); continue
        if st > STATE_CAP:
            log('SKIP over cap', name, roles, st); continue
        if time.time() - T0 > WALL_BUDGET_S:
            log('STOP wall budget at plan index', i); break
        rec = run_config(systems[name], roles)
        rec['slice'] = sl
        results.append(rec)
        log(f"[{i+1}/{len(ordered)}] {name} {roles} states={st} "
            f"orbits={rec['orbits']} outer_pairs={rec['outer_pairs']} "
            f"chirality_zero={rec['chirality_zero']} {rec['seconds']}s "
            f"elapsed={round(time.time()-T0)}s")
        json.dump({'results': results, 'totals': totals(results),
                   'caps': {'state_cap_per_config': STATE_CAP,
                            'wall_budget_s': WALL_BUDGET_S,
                            'plan_configs': len(ordered),
                            'plan_states': sum(p[3] for p in ordered)}},
                  open(out_json, 'w'), indent=1)
    log('EXHAUSTIVE TOTALS', json.dumps(totals(results)))
    log('exhaustive done elapsed', round(time.time() - T0, 1))

# ------------------------------------------------------------------ anneal
def anneal_subsystem(sy, roles, seconds, rng, label):
    """Minimize detector distance over tuple selections; report best and
    any distance-0 chiral tuple (chirality-zero)."""
    probe_a, probe_b = PROBES[sy.name]; k = len(roles)
    sizes = [sy.s.families[r]['count'] for r in roles]
    sel = [rng.randrange(s) for s in sizes]
    def dist(sel):
        return sy.detector_dist(sy.color_of_sel(roles, sel), k, probe_a, probe_b)
    cur = dist(sel)
    if cur == 0: cur = 10**6
    best = (cur, list(sel)); t_end = time.time() + seconds
    it = 0; zeros = []
    while time.time() < t_end:
        it += 1
        T = max(0.05, 2.0 * (t_end - time.time()) / seconds)
        p = rng.randrange(k); old = sel[p]
        sel[p] = rng.randrange(sizes[p])
        d_raw = dist(sel)
        d = d_raw
        if d_raw == 0:
            col0 = sy.color_of_sel(roles, sel)
            if is_chiral(sy, col0):
                rec = {'label': label, 'system': sy.name, 'roles': roles,
                       'sel': list(sel), 'chiral': True,
                       'masks': [hex(sy.s.families[roles[q]]['masks'][sel[q]])
                                 for q in range(k)]}
                zeros.append(rec)
                log('anneal CHIRALITY-ZERO', label, 'sel', sel)
                return {'label': label, 'best_dist': 0, 'best_sel': list(sel),
                        'iterations': it, 'zeros': zeros}
            d = 10**6  # fused zero: barrier, not a find
        if d <= cur or rng.random() < np.exp(-(d - cur) / (8 * T)):
            cur = d
            if d < best[0]:
                best = (d, list(sel))
                log('anneal', label, 'new best dist', d, 'sel', sel, 'it', it)
            if d == 0:
                col = sy.color_of_sel(roles, sel)  # unreachable: barrier above
                ch = is_chiral(sy, col)
                rec = {'label': label, 'system': sy.name, 'roles': roles,
                       'sel': list(sel), 'chiral': bool(ch),
                       'masks': [hex(sy.s.families[roles[q]]['masks'][sel[q]])
                                 for q in range(k)]}
                zeros.append(rec)
                log('anneal ZERO dist', label, 'chiral', ch, 'sel', sel)
                if ch:
                    return {'label': label, 'best_dist': 0, 'best_sel': list(sel),
                            'iterations': it, 'zeros': zeros}
                # restart away from fused zero
                sel = [rng.randrange(s) for s in sizes]; cur = dist(sel)
        else:
            sel[p] = old
        if it % 20000 == 0 and cur > best[0] + 40:
            sel = list(best[1]); cur = best[0]
    col = sy.color_of_sel(roles, best[1])
    return {'label': label, 'system': sy.name, 'roles': roles,
            'best_dist': best[0], 'best_sel': best[1],
            'best_chiral': bool(is_chiral(sy, col)),
            'iterations': it, 'zeros': zeros}

def cmd_anneal():
    systems = get_systems()
    rng = random.Random(23024)
    jobs = [
        ('D8', ['D5+A2','A4+A3','D4+D4','D7','b:A6','D5+A3','D6+A1','b:D4+A3'], 70),
        ('D8', ['D5+A2']*4 + ['A4+A3']*2 + ['D4+D4']*2, 50),
        ('D10', ['D7+A2','D5+D5','D9','D8+A1','b:D6+A3','D6+D4','D7+A3','D8+A1+A1'], 70),
        ('D10', ['D7+A2']*3 + ['D5+D5']*2 + ['D9','D8+A1','b:D7+A1+A1'], 50),
        ('D6', ['A3+A2','A3+A1+A1','D4+A1','A3+A3','D5','b:A4','b:A2+A2','D4+A1+A1'], 40),
        ('D6', ['A3+A1+A1']*4 + ['A3+A2']*2 + ['D4+A1']*2, 40),
    ]
    # D10 targeted boundary families used above
    systems['D10'] = Sys('D10', targeted=[(('s', (0, 1)), 'b:D8'),
                                          (('s', (0, 3)), 'b:D6+A3'),
                                          (('s', (1, 3)), 'b:D7+A1+A1')])
    out = []
    for name, roles, secs in jobs:
        missing = [r for r in roles
                   if r not in systems[name].s.families or
                   systems[name].s.families[r]['outer_perm'] is None]
        if missing:
            log('anneal skip missing/nonouter', name, roles, missing); continue
        log('anneal start', name, roles, secs, 's')
        rec = anneal_subsystem(systems[name], roles, secs, rng,
                               f'{name}-k{len(roles)}')
        out.append(rec)
        log('anneal done', rec['label'], 'best_dist', rec['best_dist'],
            'best_chiral', rec.get('best_chiral'), 'iters', rec['iterations'],
            'zeros', len(rec['zeros']))
        json.dump(out, open(HERE / 'anneal_results.json', 'w'), indent=1)
    log('anneal all done elapsed', round(time.time() - T0, 1))

# ----------------------------------------------------------------- subsets
def cmd_subsets():
    """Arbitrary antipode-closed subset tuples (not subsystems): is the
    detector insufficient there? Random sample breakdown + annealing."""
    rng = random.Random(23025)
    out = {}
    for name, k, trials in [('D6', 1, 200), ('D6', 2, 200), ('D6', 3, 200),
                            ('D8', 2, 100), ('D8', 3, 100)]:
        sy = Sys(name, boundary=(name == 'D6'))
        probe_a, probe_b = PROBES[name]
        # antipodal root pairs
        pairs = []; seen = set()
        for i in range(sy.s.nroots):
            if i in seen: continue
            j = sy.s.antipode[i]; pairs.append((i, j)); seen.add(i); seen.add(j)
        stats = collections.Counter()
        examples = []
        for _ in range(trials):
            color = np.zeros(sy.s.nroots, dtype=np.int64)
            for (i, j) in pairs:
                c = rng.randrange(1 << k)
                color[i] = c; color[j] = c
            ch = is_chiral(sy, color)
            sep = sy.detector_hash(color, k, probe_a) != \
                sy.detector_hash(color, k, probe_b)
            stats[(bool(ch), bool(sep))] += 1
            if ch and not sep and len(examples) < 3:
                examples.append({'color': color.tolist()})
        key = f'{name}-k{k}'
        out[key] = {'trials': trials,
                    'chiral_separated': stats[(True, True)],
                    'chiral_zero': stats[(True, False)],
                    'fused_separated': stats[(False, True)],
                    'fused_unseparated': stats[(False, False)],
                    'chirality_zero_examples': examples}
        log('subsets random', key, json.dumps(
            {kk: vv for kk, vv in out[key].items()
             if kk != 'chirality_zero_examples'}))
    # anneal subsets D6 k=2,3 and D8 k=3: flip root-pair colors
    for name, k, secs in [('D6', 2, 40), ('D6', 3, 40), ('D8', 3, 60)]:
        sy = Sys(name, boundary=(name == 'D6'))
        probe_a, probe_b = PROBES[name]
        pairs = []; seen = set()
        for i in range(sy.s.nroots):
            if i in seen: continue
            j = sy.s.antipode[i]; pairs.append((i, j)); seen.add(i); seen.add(j)
        col_pair = [rng.randrange(1 << k) for _ in pairs]
        def build(cp):
            color = np.zeros(sy.s.nroots, dtype=np.int64)
            for idx, (i, j) in enumerate(pairs):
                color[i] = cp[idx]; color[j] = cp[idx]
            return color
        cur = sy.detector_dist(build(col_pair), k, probe_a, probe_b)
        if cur == 0: cur = 10**6
        best = (cur, list(col_pair)); t_end = time.time() + secs; it = 0
        found = None
        while time.time() < t_end and found is None:
            it += 1
            T = max(0.05, 2.0 * (t_end - time.time()) / secs)
            p = rng.randrange(len(pairs)); old = col_pair[p]
            col_pair[p] = rng.randrange(1 << k)
            d = sy.detector_dist(build(col_pair), k, probe_a, probe_b)
            if d == 0 and not is_chiral(sy, build(col_pair)):
                d = 10**6  # fused zero barrier
            if d <= cur or rng.random() < np.exp(-(d - cur) / (8 * T)):
                cur = d
                if d < best[0]:
                    best = (d, list(col_pair))
                    log('subset anneal', name, k, 'best', d, 'it', it)
                if d == 0:
                    color = build(col_pair)
                    if is_chiral(sy, color):
                        found = {'color': color.tolist(),
                                 'detector_exact_equal':
                                     sy.detector_exact(color, k, probe_a) ==
                                     sy.detector_exact(color, k, probe_b)}
                        log('subset anneal CHIRALITY-ZERO', name, k)
                    else:
                        col_pair = [rng.randrange(1 << k) for _ in pairs]
                        cur = sy.detector_dist(build(col_pair), k,
                                               probe_a, probe_b)
            else:
                col_pair[p] = old
        out[f'{name}-k{k}-anneal'] = {
            'seconds': secs, 'iterations': it, 'best_dist': best[0],
            'best_chiral': bool(is_chiral(sy, build(best[1]))),
            'chirality_zero_found': found}
        log('subset anneal done', name, k, 'best', best[0], 'iters', it,
            'found', found is not None)
        json.dump(out, open(HERE / 'subsets_results.json', 'w'), indent=1)
    json.dump(out, open(HERE / 'subsets_results.json', 'w'), indent=1)
    log('subsets done elapsed', round(time.time() - T0, 1))


def cmd_sample():
    """Random generic subsystem tuples: chiral/fused x detector-separated."""
    systems = get_systems()
    systems['D10'] = Sys('D10', targeted=[(('s', (0, 1)), 'b:D8'),
                                          (('s', (0, 3)), 'b:D6+A3'),
                                          (('s', (1, 3)), 'b:D7+A1+A1')])
    rng = random.Random(23026)
    jobs = [
        ('D6', ['A3+A1+A1','A3+A2','b:A4','D5','A3+A3'], 200),
        ('D8', ['D5+A2','A4+A3','D4+D4','D7','b:A6','D5+A3','D6+A1','b:D4+A3'], 200),
        ('D8', ['A5+A1+A1','A4+A3','D5+A2','b:A6','D4+A3','D7'], 200),
        ('D10', ['D7+A2','D5+D5','D9','D8+A1','b:D6+A3','D6+D4','D7+A3','D8+A1+A1'], 200),
        ('D10', ['A7+A1+A1','D6+A3','D7+A2','D9','D5+D5','b:D7+A1+A1'], 200),
    ]
    out = []
    for name, roles, trials in jobs:
        sy = systems[name]; probe_a, probe_b = PROBES[name]; k = len(roles)
        sizes = [sy.s.families[r]['count'] for r in roles]
        stats = collections.Counter(); min_dist_chiral = None
        for _ in range(trials):
            sel = [rng.randrange(s) for s in sizes]
            color = sy.color_of_sel(roles, sel)
            ch = is_chiral(sy, color)
            d = sy.detector_dist(color, k, probe_a, probe_b)
            stats[(bool(ch), d > 0)] += 1
            if ch and (min_dist_chiral is None or d < min_dist_chiral):
                min_dist_chiral = d
        rec = {'system': name, 'roles': roles, 'trials': trials,
               'chiral_separated': stats[(True, True)],
               'chiral_zero': stats[(True, False)],
               'fused_separated': stats[(False, True)],
               'fused_unseparated': stats[(False, False)],
               'min_detector_dist_chiral': min_dist_chiral}
        out.append(rec); log('sample', json.dumps(rec))
    json.dump(out, open(HERE / 'sample_results.json', 'w'), indent=1)
    log('sample done elapsed', round(time.time() - T0, 1))

# ------------------------------------------------------------- supplements
def cmd_supplements():
    """One-bit supplement tests on every outer pair from exhaustive search.
    Bits (each is a single bit / single fixed-probe value compared S vs tauS):
      B1 second split-probe detector equality (full multiset, other family)
      B2 fixed probe P0 in F_a: ext_{P0}(S) vs ext_{P0}(tau S) equality
      B3 parity of |P0 cap Phi_fullcolor|
      B4 comparison bit |P0 cap Phi_full| > |tauP0 cap Phi_full|
      B5 parity of sum_c c*|P0 cap Phi_c|  (weighted, fixed probe)
    A bit 'separates' a pair if its value differs between S and tau S.
    Also: Hist equality check on sample (Aut-invariance sanity)."""
    systems = get_systems()
    data = json.load(open(HERE / 'exhaustive_results.json'))
    out = {}
    for name in ('D6', 'D8', 'D10'):
        sy = systems[name]
        probe_a, probe_b = PROBES[name]
        p2 = PROBE2[name]
        stats = collections.Counter(); total = 0
        det_sep = 0
        for rec in data['results']:
            if rec['system'] != name: continue
            roles = rec['roles']; k = len(roles)
            P0 = sy.indicator(probe_a)[0]
            tauP0_mask = 0
            mm = sy.s.families[probe_a]['masks'][0]
            tau = sy.s.outer_root_perm
            while mm:
                lsb = mm & -mm; tauP0_mask |= 1 << tau[lsb.bit_length() - 1]
                mm ^= lsb
            tauP0 = np.zeros(sy.s.nroots, dtype=np.int64)
            mm = tauP0_mask
            while mm:
                lsb = mm & -mm; tauP0[lsb.bit_length() - 1] = 1; mm ^= lsb
            for pr in rec['outer_pair_records']:
                sel = pr['sel_a']; total += 1
                det_sep += pr['detector_separated']
                color = sy.color_of_sel(roles, sel)
                ncol = 1 << k
                oh = np.zeros((sy.s.nroots, ncol), dtype=np.int64)
                oh[np.arange(sy.s.nroots), color] = 1
                sizes = oh.sum(0)
                ext0 = np.concatenate([P0 @ oh, sizes - P0 @ oh])
                ext0_tau = np.concatenate([tauP0 @ oh, sizes - tauP0 @ oh])
                # B2: ext_{P0}(tauS) = ext_{tauP0}(S)
                if not np.array_equal(ext0, ext0_tau): stats['B2_fixed_probe_ext'] += 1
                full = ncol - 1
                a_full = int((P0 @ oh)[full]); b_full = int((tauP0 @ oh)[full])
                if (a_full % 2) != (b_full % 2): stats['B3_parity_full'] += 1
                if (a_full > b_full) != (b_full > a_full) and a_full != b_full:
                    stats['B4_compare_full'] += 1
                wa = int(sum(c * int((P0 @ oh)[c]) for c in range(ncol)))
                wb = int(sum(c * int((tauP0 @ oh)[c]) for c in range(ncol)))
                if (wa % 2) != (wb % 2): stats['B5_parity_weighted'] += 1
                if p2 is not None:
                    if sy.detector_hash(color, k, p2[0]) != \
                       sy.detector_hash(color, k, p2[1]):
                        stats['B1_second_probe_detector'] += 1
                # combined detector OR bit (only matters if detector failed)
                if pr['detector_separated']:
                    stats['detector_or_any_bit'] += 1
        out[name] = {'outer_pairs': total, 'detector_separated': det_sep,
                     'bit_separation_counts': dict(stats)}
        log('supplements', name, json.dumps(out[name]))
    json.dump(out, open(HERE / 'supplements_results.json', 'w'), indent=1)
    log('supplements done elapsed', round(time.time() - T0, 1))

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'split'
    {'split': cmd_split, 'exhaustive': cmd_exhaustive,
     'anneal': cmd_anneal, 'subsets': cmd_subsets,
     'supplements': cmd_supplements,
     'sample': cmd_sample}[cmd]()
