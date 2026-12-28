#!/usr/bin/env python3
"""Mission 014 child B: counterexample search beyond M013.

Extends M013 (E6/E7/D8 selected families, full-16 energy separates quadruples,
outside-8 fails E6/E7) to:
  * omitted families A5+A2 (E7, + A3+A3+A1 triples), D6+2A1 and D5+A3 (D8),
  * pooled outer-automorphism classes (D8 A7_a+A7_b, D6 A5_a+A5_b,
    E6 D5 / A5+A1 outer seed pairs),
  * other simply-laced systems A7, A8, D6, D7 (maximal subsystem families
    from extended-diagram / simple-deletion seeds),
hunting full-energy collisions between distinct W-orbits of ordered triples
(full 8) and quadruples (full 16).  Collisions are preserved exactly
(selection indices + subsystem masks as hex, root list included).

Also computes 1-WL stable coloring for every orbit representative.
WL here: initial color = membership bitmask; refinement signature =
(old color, plus-neighbour counts by current class), plus = inner product 1.
Signed WL (all t in -2..2) gives the identical partition: initial colors are
antipode-symmetric (c(-r)=c(r), subsystems symmetric), inductively so are all
WL colors, and then n_{-1,c}(r)=n_{1,c}(r), n_{2,c}=n_{-2,c}=[c=c(r)],
n_{0,c}=|class c|-2 n_{1,c}-2[c=c(r)].  Hence signed signatures are functions
of plus signatures.  In particular WL can NEVER be discrete on roots:
r and -r have identical signatures at every round.  The ceiling is
pair-discreteness: R/2 classes, each exactly {r,-r}.  We report that.

Exact integer arithmetic throughout (float64 only inside matmuls whose
entries are small integers, exactly representable; results rounded/checked).
Orbit partition: vectorized label propagation with pointer shortcutting
(validated against M013 orbit counts 61/49/10 etc. in-script).
Runtime bounded by a per-config state cap; skipped configs are recorded.
"""
import collections
import itertools
import json
import math
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
STATE_CAP = 25_000_000
T0 = time.time()


def cartan(n, edges):
    A = [[0] * n for _ in range(n)]
    for i in range(n):
        A[i][i] = 2
    for i, j in edges:
        A[i][j] = A[j][i] = -1
    return A


# Family seed spec: ('e', r) = extended diagram minus node r (node n = affine
# root -theta); ('s', r) = simple diagram minus node r.  A family may pool
# several seeds (union of their W-orbits).
SYSTEMS = {
    'E6': {
        'A': cartan(6, [(0, 2), (2, 3), (3, 4), (4, 5), (1, 3)]),
        'theta': [1, 2, 2, 3, 2, 1], 'weyl': 51840,
        'outer': [5, 1, 4, 3, 2, 0],
        'families': {
            'D5': ([('s', 5)], ('D5',)),
            'D5_pool': ([('s', 5), ('s', 0)], ('D5',)),
            'A5+A1': ([('e', 1)], ('A5', 'A1')),
            'A5+A1_pool': ([('e', 1), ('e', 2), ('e', 4)], ('A5', 'A1')),
            'A2+A2+A2': ([('e', 3)], ('A2', 'A2', 'A2')),
            'A5': ([('s', 1)], ('A5',)),
        },
    },
    'E7': {
        'A': cartan(7, [(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (1, 3)]),
        'theta': [2, 2, 3, 4, 3, 2, 1], 'weyl': 2903040,
        'outer': None,
        'families': {
            'E6': ([('s', 6)], ('E6',)),
            'D6+A1': ([('e', 0)], ('D6', 'A1')),
            'A7': ([('e', 1)], ('A7',)),
            'A5+A2': ([('e', 2)], ('A5', 'A2')),
            'A3+A3+A1': ([('e', 3)], ('A3', 'A3', 'A1')),
        },
    },
    'D8': {
        'A': cartan(8, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (5, 7)]),
        'theta': [1, 2, 2, 2, 2, 2, 1, 1], 'weyl': 5160960,
        'outer': [0, 1, 2, 3, 4, 5, 7, 6],
        'families': {
            'D7': ([('s', 0)], ('D7',)),
            'A7_a': ([('s', 7)], ('A7',)),
            'A7_b': ([('s', 6)], ('A7',)),
            'A7_pool': ([('s', 7), ('s', 6)], ('A7',)),
            'D4+D4': ([('e', 3)], ('D4', 'D4')),
            'D6+2A1': ([('e', 1)], ('D6', 'A1', 'A1')),
            'D5+A3': ([('e', 2)], ('D5', 'A3')),
        },
    },
    'A7': {
        'A': cartan(7, [(i, i + 1) for i in range(6)]),
        'theta': [1] * 7, 'weyl': math.factorial(8),
        'outer': [6, 5, 4, 3, 2, 1, 0],
        'families': {
            'A6': ([('s', 0)], ('A6',)),
            'A5+A1': ([('s', 1)], ('A5', 'A1')),
            'A4+A2': ([('s', 2)], ('A4', 'A2')),
            'A3+A3': ([('s', 3)], ('A3', 'A3')),
        },
    },
    'A8': {
        'A': cartan(8, [(i, i + 1) for i in range(7)]),
        'theta': [1] * 8, 'weyl': math.factorial(9),
        'outer': [7, 6, 5, 4, 3, 2, 1, 0],
        'families': {
            'A7': ([('s', 0)], ('A7',)),
            'A6+A1': ([('s', 1)], ('A6', 'A1')),
            'A5+A2': ([('s', 2)], ('A5', 'A2')),
            'A4+A3': ([('s', 3)], ('A4', 'A3')),
        },
    },
    'D6': {
        'A': cartan(6, [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5)]),
        'theta': [1, 2, 2, 2, 1, 1], 'weyl': 2 ** 5 * math.factorial(6),
        'outer': [0, 1, 2, 3, 5, 4],
        'families': {
            'D5': ([('s', 0)], ('D5',)),
            'A5_a': ([('s', 4)], ('A5',)),
            'A5_b': ([('s', 5)], ('A5',)),
            'A5_pool': ([('s', 4), ('s', 5)], ('A5',)),
            'D4+2A1': ([('e', 1)], ('D4', 'A1', 'A1')),
            'A3+A3': ([('e', 2)], ('A3', 'A3')),
            'D4+A1': ([('s', 1)], ('D4', 'A1')),
        },
    },
    'D7': {
        'A': cartan(7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (4, 6)]),
        'theta': [1, 2, 2, 2, 2, 1, 1], 'weyl': 2 ** 6 * math.factorial(7),
        'outer': [0, 1, 2, 3, 4, 6, 5],
        'families': {
            'D6': ([('s', 0)], ('D6',)),
            'A6': ([('s', 5)], ('A6',)),
            'D5+2A1': ([('e', 1)], ('D5', 'A1', 'A1')),
            'D4+A3': ([('e', 2)], ('D4', 'A3')),
            'D5+A1': ([('s', 1)], ('D5', 'A1')),
        },
    },
}


def type_roots(t):
    k = int(t[1:])
    if t[0] == 'A':
        return k * (k + 1)
    if t[0] == 'D':
        return 2 * k * (k - 1)
    return {'E6': 72, 'E7': 126, 'E8': 240}[t]


class System:
    def __init__(self, name, cfg):
        self.name = name
        self.A = cfg['A']
        self.n = len(self.A)
        self.weyl = cfg['weyl']
        self.outer = cfg['outer']
        A, n = self.A, self.n
        if self.outer is not None:
            s = self.outer
            assert all(A[s[i]][s[j]] == A[i][j] for i in range(n) for j in range(n))
        # roots by reflection closure (as M013)
        R = {tuple(1 if i == j else 0 for i in range(n)) for j in range(n)}
        front = list(R)
        while front:
            v = front.pop()
            for i in range(n):
                pair = sum(v[j] * A[j][i] for j in range(n))
                w = list(v)
                w[i] -= pair
                w = tuple(w)
                if w not in R:
                    R.add(w)
                    front.append(w)
        self.roots = sorted(R)
        self.ridx = {r: i for i, r in enumerate(self.roots)}
        self.nroots = len(self.roots)
        self.ext = [tuple(1 if i == j else 0 for i in range(n)) for j in range(n)] + \
                   [tuple(-x for x in cfg['theta'])]
        # simple reflection perms on roots
        self.root_gens = []
        for i in range(n):
            perm = []
            for r in self.roots:
                pair = sum(r[j] * A[j][i] for j in range(n))
                w = list(r)
                w[i] -= pair
                perm.append(self.ridx[tuple(w)])
            self.root_gens.append(perm)
        # inner products / plus adjacency
        ip = np.zeros((self.nroots, self.nroots), dtype=np.int64)
        Am = np.array(A, dtype=np.int64)
        Rm = np.array(self.roots, dtype=np.int64)
        ip = Rm @ Am @ Rm.T
        assert set(np.unique(ip).tolist()) <= {-2, -1, 0, 1, 2}
        self.plus = (ip == 1).astype(np.float64)
        # antipode index
        self.antipode = [self.ridx[tuple(-x for x in r)] for r in self.roots]
        # outer automorphism perm on roots: alpha_i -> alpha_{sigma(i)}
        if self.outer is not None:
            s = self.outer
            self.outer_root_perm = []
            for r in self.roots:
                w = [0] * n
                for i in range(n):
                    w[s[i]] = r[i]
                self.outer_root_perm.append(self.ridx[tuple(w)])
        else:
            self.outer_root_perm = None
        self._seed_cache = {}
        self.families = {}
        for fname, (seeds, expected) in cfg['families'].items():
            self.families[fname] = self._build_family(fname, seeds, expected)

    def ip_vec(self, v, w):
        A, n = self.A, self.n
        return sum(v[a] * A[a][b] * w[b] for a in range(n) for b in range(n))

    def classify(self, vecs):
        m = len(vecs)
        adj = [[] for _ in range(m)]
        for i in range(m):
            for j in range(m):
                if i != j and self.ip_vec(vecs[i], vecs[j]) == -1:
                    adj[i].append(j)
        seen, comps = set(), []
        for i in range(m):
            if i in seen:
                continue
            stack, comp = [i], []
            while stack:
                x = stack.pop()
                if x in seen:
                    continue
                seen.add(x)
                comp.append(x)
                stack += adj[x]
            k = len(comp)
            degs = [len(adj[x]) for x in comp]
            if k == 1:
                t = 'A1'
            elif max(degs) <= 2:
                t = f'A{k}'
            else:
                branch = [x for x in comp if len(adj[x]) == 3]
                assert len(branch) == 1, (self.name, comp, degs)
                b, arms = branch[0], []
                for nb in adj[b]:
                    length, prev, cur = 1, b, nb
                    while len(adj[cur]) == 2:
                        nxt = [y for y in adj[cur] if y != prev][0]
                        prev, cur = cur, nxt
                        length += 1
                    arms.append(length)
                arms = tuple(sorted(arms))
                if arms[0] == 1 and arms[1] == 1:
                    t = f'D{k}'
                elif arms == (1, 2, 2):
                    t = 'E6'
                elif arms == (1, 2, 3):
                    t = 'E7'
                elif arms == (1, 2, 4):
                    t = 'E8'
                else:
                    raise AssertionError((self.name, arms))
            comps.append(t)
        return tuple(sorted(comps, key=lambda t: (-int(t[1:]), t)))

    def seed_orbit(self, kind, rem):
        """W-orbit (set of root-bitmasks) of the subsystem seeded by deleting
        node `rem` from the extended ('e') or simple ('s') diagram."""
        key = (kind, rem)
        if key in self._seed_cache:
            return self._seed_cache[key]
        n = self.n
        if kind == 'e':
            vecs = [self.ext[i] for i in range(n + 1) if i != rem]
        else:
            vecs = [self.ext[i] for i in range(n) if i != rem]
        # subsystem closure under reflections in seed vectors
        subset, front = set(vecs), list(vecs)
        while front:
            v = front.pop()
            for s in vecs:
                p = self.ip_vec(v, s)
                w = tuple(v[k] - p * s[k] for k in range(n))
                if w not in subset:
                    subset.add(w)
                    front.append(w)
        seed_mask = 0
        for r in subset:
            seed_mask |= 1 << self.ridx[r]
        seen, front = {seed_mask}, [seed_mask]
        while front:
            mask = front.pop()
            mem = [i for i in range(self.nroots) if mask >> i & 1]
            for g in self.root_gens:
                nm = 0
                for i in mem:
                    nm |= 1 << g[i]
                if nm not in seen:
                    seen.add(nm)
                    front.append(nm)
        out = {'type': self.classify(vecs), 'subsystem_roots': len(subset),
               'seed_mask': seed_mask, 'orbit': seen}
        self._seed_cache[key] = out
        return out

    def _build_family(self, fname, seeds, expected):
        orbit_sets, subroots = [], None
        for kind, rem in seeds:
            so = self.seed_orbit(kind, rem)
            assert so['type'] == expected, (self.name, fname, so['type'], expected)
            assert so['subsystem_roots'] == sum(type_roots(t) for t in expected)
            subroots = so['subsystem_roots']
            orbit_sets.append(so['orbit'])
        union = set().union(*orbit_sets)
        masks = sorted(union)
        pos = {m: i for i, m in enumerate(masks)}
        class_label = []
        for m in masks:
            lab = next(i for i, os_ in enumerate(orbit_sets) if m in os_)
            class_label.append(lab)
        overlaps = [len(orbit_sets[i] & orbit_sets[j])
                    for i in range(len(seeds)) for j in range(i + 1, len(seeds))]
        # generator perms on the family
        gen_perms = []
        bits = [[i for i in range(self.nroots) if m >> i & 1] for m in masks]
        for g in self.root_gens:
            perm = []
            for mem in bits:
                nm = 0
                for i in mem:
                    nm |= 1 << g[i]
                perm.append(pos[nm])
            gen_perms.append(np.array(perm, dtype=np.int32))
        # outer-automorphism perm on family, if invariant as a set
        outer_perm = None
        if self.outer_root_perm is not None:
            op = self.outer_root_perm
            img = []
            ok = True
            for mem in bits:
                nm = 0
                for i in mem:
                    nm |= 1 << op[i]
                if nm not in pos:
                    ok = False
                    break
                img.append(pos[nm])
            if ok:
                outer_perm = img
        return {'name': fname, 'seeds': [list(s) for s in seeds],
                'type': list(expected), 'subsystem_roots': subroots,
                'count': len(masks), 'masks': masks, 'bits': bits,
                'class_label': class_label, 'seed_orbit_counts':
                [len(o) for o in orbit_sets], 'seed_overlaps': overlaps,
                'gen_perms': gen_perms, 'outer_perm': outer_perm,
                'is_pool': len(seeds) > 1}

    def seed_landscape(self):
        """All extended/simple deletion seeds: type, subsystem roots, W-orbit
        count, and which earlier seed generates the same orbit (if any)."""
        out, known = [], []
        for kind, rng in (('e', range(self.n + 1)), ('s', range(self.n))):
            for rem in rng:
                so = self.seed_orbit(kind, rem)
                same = None
                for kkind, krem, korbit in known:
                    if so['seed_mask'] in korbit:
                        same = [kkind, krem]
                        break
                if same is None:
                    known.append((kind, rem, so['orbit']))
                out.append({'kind': kind, 'remove': rem,
                            'type': list(so['type']),
                            'subsystem_roots': so['subsystem_roots'],
                            'orbit_count': len(so['orbit']),
                            'same_orbit_as': same})
        return out


def orbit_labels(sizes, gen_perms):
    """gen_perms[g][p] = perm of position p under generator g.
    Returns labels (component min index), reps, orbit sizes, passes."""
    total = 1
    for s in sizes:
        total *= s
    labels = np.arange(total, dtype=np.int32)
    shape = tuple(sizes)
    passes = 0
    while True:
        old = labels.copy()
        passes += 1
        for gp in gen_perms:
            nb = labels.reshape(shape)
            for p in range(len(sizes)):
                nb = np.take(nb, gp[p], axis=p)
            np.minimum(labels, nb.ravel(), out=labels)
        for _ in range(3):
            labels = labels[labels]
        if np.array_equal(labels, old):
            break
        assert passes < 1000
    reps = np.flatnonzero(labels == np.arange(total, dtype=np.int32))
    counts = np.bincount(labels, minlength=total)
    return labels, reps.tolist(), {int(r): int(counts[r]) for r in reps}, passes


def features_and_wl(sys_, masks):
    """masks: subsystem bitmasks in role order.  Returns sizes, energy, WL."""
    k = len(masks)
    ncol = 1 << k
    color = np.zeros(sys_.nroots, dtype=np.int64)
    for j, m in enumerate(masks):
        mm = m
        while mm:
            lsb = mm & -mm
            color[lsb.bit_length() - 1] |= 1 << j
            mm ^= lsb
    sizes = np.bincount(color, minlength=ncol)
    onehot = np.zeros((sys_.nroots, ncol))
    onehot[np.arange(sys_.nroots), color] = 1.0
    counts = sys_.plus @ onehot            # n(r,c), exact small integers
    assert np.all(counts == np.round(counts))
    rowsq = np.sum(counts ** 2, axis=1)
    energy = np.bincount(color, weights=rowsq, minlength=ncol)
    assert np.all(energy == np.round(energy))
    # 1-WL refinement (plus-graph; = signed WL, see module docstring)
    colors = color.copy()
    # compress initial colors to 0..K-1 preserving identity via unique
    _, colors = np.unique(colors, return_inverse=True)
    iterations = 0
    while True:
        iterations += 1
        K = int(colors.max()) + 1
        oh = np.zeros((sys_.nroots, K))
        oh[np.arange(sys_.nroots), colors] = 1.0
        cnt = sys_.plus @ oh
        sig = np.hstack([colors.reshape(-1, 1).astype(np.float64), cnt])
        _, new_colors = np.unique(sig, axis=0, return_inverse=True)
        if int(new_colors.max()) + 1 == K:
            colors = new_colors
            break
        colors = new_colors
        assert iterations < 100
    class_sizes = np.bincount(colors)
    # antipode pairs must share a class (sanity)
    assert np.all(colors == colors[sys_.antipode])
    return {
        'sizes': [int(x) for x in sizes],
        'energy': [int(x) for x in energy],
        'wl_classes': int(len(class_sizes)),
        'wl_max_class': int(class_sizes.max()),
        'wl_pair_discrete': bool(len(class_sizes) == sys_.nroots // 2
                                 and class_sizes.max() == 2),
        'wl_iterations': iterations,
    }


def collision_analysis(rows, key_fn):
    by = collections.defaultdict(list)
    for r in rows:
        by[key_fn(r)].append(r['row_id'])
    coll = [v for v in by.values() if len(v) > 1]
    return {'orbits': len(rows), 'distinct': len(by),
            'collision_classes': len(coll),
            'orbits_in_collisions': sum(len(v) for v in coll),
            'max_collision_size': max((len(v) for v in coll), default=0),
            'collisions': coll}


# ---------------------------------------------------------------- config plan
def triples_all(fams):
    return [tuple(c) for c in itertools.combinations(fams, 3)]


def quad_distinct(fams):
    return [tuple(c) for c in itertools.combinations(fams, 4)]


def base_plus_fourth(base, fourths):
    return [tuple(base) + (f,) for f in fourths]


def config_plan():
    """Returns (plan, pooled_groups).  plan: list of (system, group, roles).
    pooled_groups: list of (label, system, [roles,...]) pooled by base triple
    across fourth-family choices."""
    plan, pooled = [], []

    def add(system, group, roles_list):
        for roles in roles_list:
            plan.append((system, group, tuple(roles)))

    # E6: M013 base, pooled outer seeds, + A5 family
    base = ['D5', 'A5+A1', 'A2+A2+A2']
    add('E6', 'm013_base', [tuple(base)] + base_plus_fourth(base, base))
    pooled.append(('E6 m013 base, fourth in base', 'E6',
                   base_plus_fourth(base, base)))
    pbase = ['D5_pool', 'A5+A1_pool', 'A2+A2+A2']
    add('E6', 'pooled_outer', [tuple(pbase)] + base_plus_fourth(pbase, pbase))
    pooled.append(('E6 pooled-outer base, fourth in base', 'E6',
                   base_plus_fourth(pbase, pbase)))
    fams = base + ['A5']
    add('E6', 'with_A5', triples_all(fams) + quad_distinct(fams)
        + base_plus_fourth(base, ['A5']))

    # E7: omitted A5+A2 (all triples; quadruples with first three distinct,
    # fourth arbitrary, subject to state cap) + A3+A3+A1 triples
    base = ['E6', 'D6+A1', 'A7']
    fams = base + ['A5+A2']
    quads = [tuple(c) + (f,) for c in itertools.combinations(fams, 3)
             for f in fams]
    add('E7', 'omitted_A5+A2', triples_all(fams) + quads)
    pooled.append(('E7 m013 base, fourth in base+A5+A2', 'E7',
                   base_plus_fourth(base, fams)))
    add('E7', 'omitted_A3+A3+A1_triples',
        [('E6', 'D6+A1', 'A3+A3+A1'), ('E6', 'A7', 'A3+A3+A1'),
         ('D6+A1', 'A7', 'A3+A3+A1')]
        + base_plus_fourth(base, ['A3+A3+A1']))  # quad exceeds cap: recorded

    # D8: omitted D6+2A1 / D5+A3, both A7 classes, pooled A7
    base = ['D7', 'A7_a', 'D4+D4']
    fams = ['D7', 'A7_a', 'A7_b', 'D4+D4', 'D6+2A1', 'D5+A3']
    add('D8', 'omitted_and_A7_classes',
        triples_all(fams) + quad_distinct(fams) + base_plus_fourth(base, fams))
    pooled.append(('D8 m013 base, fourth in all six families', 'D8',
                   base_plus_fourth(base, fams)))
    pbase = ['D7', 'A7_pool', 'D4+D4']
    pfourths = ['D7', 'A7_pool', 'D4+D4', 'D6+2A1', 'D5+A3']
    add('D8', 'pooled_A7', [tuple(pbase)] + base_plus_fourth(pbase, pfourths))
    pooled.append(('D8 pooled-A7 base, fourth varies', 'D8',
                   base_plus_fourth(pbase, pfourths)))

    # A7 / A8: maximal (rank n-1) subsystem families
    for sysname, fams in [('A7', ['A6', 'A5+A1', 'A4+A2', 'A3+A3']),
                          ('A8', ['A7', 'A6+A1', 'A5+A2', 'A4+A3'])]:
        base = fams[:3]
        add(sysname, 'maximal_families',
            triples_all(fams) + quad_distinct(fams)
            + base_plus_fourth(base, fams))
        pooled.append((f'{sysname} base {base}, fourth varies', sysname,
                       base_plus_fourth(base, fams)))

    # D6: main families, A5_b variant, pooled A5
    main = ['D5', 'A5_a', 'D4+2A1', 'A3+A3', 'D4+A1']
    base = main[:3]
    add('D6', 'maximal_families',
        triples_all(main) + quad_distinct(main) + base_plus_fourth(base, main))
    pooled.append(('D6 base, fourth varies', 'D6',
                   base_plus_fourth(base, main)))
    add('D6', 'A5_b_variant',
        [('D5', 'A5_b', 'D4+2A1'), ('D5', 'A5_b', 'D4+2A1', 'A3+A3')])
    pbase = ['D5', 'A5_pool', 'D4+2A1']
    pfourths = ['D5', 'A5_pool', 'D4+2A1', 'A3+A3']
    add('D6', 'pooled_A5', [tuple(pbase)] + base_plus_fourth(pbase, pfourths))
    pooled.append(('D6 pooled-A5 base, fourth varies', 'D6',
                   base_plus_fourth(pbase, pfourths)))

    # D7
    main = ['D6', 'A6', 'D5+2A1', 'D4+A3', 'D5+A1']
    base = main[:3]
    add('D7', 'maximal_families',
        triples_all(main) + quad_distinct(main) + base_plus_fourth(base, main))
    pooled.append(('D7 base, fourth varies', 'D7',
                   base_plus_fourth(base, main)))
    return plan, pooled


def main():
    systems = {name: System(name, cfg) for name, cfg in SYSTEMS.items()}
    for name, s in systems.items():
        fam = ', '.join(f"{f}={s.families[f]['count']}"
                        for f in s.families)
        print(f"{name}: roots={s.nroots} |W|={s.weyl} families: {fam}",
              flush=True)

    plan, pooled_groups = config_plan()
    # dedupe by (system, roles), keep first group label
    seen, configs, skipped = {}, [], []
    for system, group, roles in plan:
        key = (system, roles)
        if key in seen:
            continue
        seen[key] = group
        sizes = [systems[system].families[r]['count'] for r in roles]
        states = 1
        for x in sizes:
            states *= x
        if states > STATE_CAP:
            skipped.append({'system': system, 'group': group,
                            'roles': list(roles), 'sizes': sizes,
                            'states': states,
                            'reason': f'states > cap {STATE_CAP}'})
            continue
        configs.append({'system': system, 'group': group, 'roles': roles,
                        'sizes': sizes, 'states': states})
    print(f"configs to run: {len(configs)}, skipped over cap: {len(skipped)}",
          flush=True)
    for sk in skipped:
        print('  SKIPPED', sk['system'], sk['roles'], sk['states'], flush=True)

    results = {
        'mission': '014 child B counterexample search',
        'state_cap': STATE_CAP,
        'definitions': {
            'energy': 'E_b = sum_{r in color b} sum_c n(r,c)^2, n(r,c) = '
                      '#{s in color c : (r,s)=1}; color = membership bitmask '
                      'in role order (bit j = role j)',
            'full_key': 'all 2^k energies (k=3: full8, k=4: full16)',
            'outside8': 'quadruples only: E_0..E_7 (fourth bit 0)',
            'wl': '1-WL, initial color = membership bitmask, signature = '
                  '(old color, plus-neighbour counts by class); equals signed '
                  'WL partition (antipode symmetry); discrete impossible, '
                  'pair-discrete = R/2 classes of size 2',
            'family': 'W-orbit of seed subsystem (extended/simple deletion), '
                      'or union of seed orbits for *_pool families',
            'masks': 'subsystem root sets as hex bitmasks over the system '
                     'root list (sorted coordinate tuples)',
        },
        'systems': {},
        'configs': [],
        'pooled_by_base': [],
        'system_wide_pools': [],
        'skipped_configs': skipped,
    }
    for name, s in systems.items():
        results['systems'][name] = {
            'roots': s.nroots, 'root_list': [list(r) for r in s.roots],
            'weyl_order': s.weyl,
            'outer_sigma': s.outer,
            'seed_landscape': s.seed_landscape(),
            'families': {
                f: {k: fam[k] for k in ('seeds', 'type', 'subsystem_roots',
                                        'count', 'seed_orbit_counts',
                                        'seed_overlaps', 'is_pool')}
                | {'masks_hex': [hex(m) for m in fam['masks']],
                   'class_label': fam['class_label'],
                   'outer_invariant': fam['outer_perm'] is not None}
                for f, fam in s.families.items()},
        }

    row_id = 0
    config_rows = {}   # (system, roles) -> rows
    for ci, cfg in enumerate(configs):
        s = systems[cfg['system']]
        roles, sizes = cfg['roles'], cfg['sizes']
        fams = [s.families[r] for r in roles]
        gen_perms = [[fams[p]['gen_perms'][g] for p in range(len(roles))]
                     for g in range(s.n)]
        labels, reps, osizes, passes = orbit_labels(sizes, gen_perms)
        assert sum(osizes.values()) == cfg['states']
        strides, acc = [], 1
        for x in reversed(sizes):
            strides.append(acc)
            acc *= x
        strides = list(reversed(strides))

        def decode(state):
            return [int(state // strides[i] % sizes[i])
                    for i in range(len(sizes))]

        def encode(sel):
            return sum(sel[i] * strides[i] for i in range(len(sel)))

        outer_ok = all(f['outer_perm'] is not None for f in fams)
        rows, outer_same, outer_diff = [], 0, 0
        for rep in reps:
            sel = decode(rep)
            masks = [fams[p]['masks'][sel[p]] for p in range(len(roles))]
            feat = features_and_wl(s, masks)
            osize = osizes[rep]
            assert s.weyl % osize == 0
            row = {'row_id': row_id, 'config_id': ci, 'selection': sel,
                   'selection_classes': [fams[p]['class_label'][sel[p]]
                                         for p in range(len(roles))],
                   'masks_hex': [hex(m) for m in masks],
                   'orbit_size': osize,
                   'stabilizer_order': s.weyl // osize, **feat}
            row_id += 1
            if outer_ok:
                isel = [fams[p]['outer_perm'][sel[p]]
                        for p in range(len(roles))]
                same = int(labels[encode(isel)]) == int(labels[rep])
                row['outer_image_same_orbit'] = bool(same)
                outer_same += bool(same)
                outer_diff += not same
            rows.append(row)
        del labels
        full = collision_analysis(rows, lambda r: tuple(r['energy']))
        entry = {'config_id': ci, 'system': cfg['system'],
                 'group': cfg['group'], 'roles': list(roles),
                 'sizes': sizes, 'states': cfg['states'],
                 'label_passes': passes, 'orbits': len(rows),
                 'full_energy': full,
                 'wl': {
                     'pair_discrete_reps': sum(r['wl_pair_discrete']
                                               for r in rows),
                     'classes_min': min(r['wl_classes'] for r in rows),
                     'classes_max': max(r['wl_classes'] for r in rows),
                     'max_class_max': max(r['wl_max_class'] for r in rows),
                     'discrete_reps': sum(r['wl_classes'] == s.nroots
                                          for r in rows),
                 },
                 'outer': ({'invariant': True,
                            'reps_image_same_orbit': outer_same,
                            'reps_image_different_orbit': outer_diff}
                           if outer_ok else {'invariant': False}),
                 'rows': rows}
        if len(roles) == 4:
            entry['outside8_energy'] = collision_analysis(
                rows, lambda r: tuple(r['energy'][:8]))
        results['configs'].append(entry)
        config_rows[(cfg['system'], roles)] = rows
        print(f"[{time.time()-T0:6.1f}s] {cfg['system']} {'|'.join(roles)} "
              f"states={cfg['states']} orbits={len(rows)} "
              f"full_distinct={full['distinct']} "
              f"full_coll_classes={full['collision_classes']} "
              f"wl_pairdisc={entry['wl']['pair_discrete_reps']}/{len(rows)} "
              f"wl_classes=[{entry['wl']['classes_min']},"
              f"{entry['wl']['classes_max']}]"
              + (f" outer_diff={outer_diff}" if outer_ok else ''),
              flush=True)

    # pooled by base triple across fourth-family choices (M013-style pooling)
    for label, system, roles_list in pooled_groups:
        rows = []
        missing = []
        for roles in roles_list:
            if (system, tuple(roles)) in config_rows:
                rows += config_rows[(system, tuple(roles))]
            else:
                missing.append(list(roles))
        entry = {'label': label, 'system': system,
                 'roles_list': [list(r) for r in roles_list],
                 'missing_over_cap': missing,
                 'full16_energy': collision_analysis(
                     rows, lambda r: tuple(r['energy'])),
                 'outside8_energy': collision_analysis(
                     rows, lambda r: tuple(r['energy'][:8]))}
        results['pooled_by_base'].append(entry)
        print(f"POOLED {label}: orbits={len(rows)} "
              f"full16_distinct={entry['full16_energy']['distinct']} "
              f"full16_coll={entry['full16_energy']['collision_classes']} "
              f"outside8_distinct={entry['outside8_energy']['distinct']} "
              f"outside8_coll={entry['outside8_energy']['collision_classes']}",
              flush=True)

    # system-wide pools (non-pool families only; roles differ across configs,
    # exploratory: energy vectors compared across role assignments)
    for system in systems:
        for k in (3, 4):
            rows = []
            for entry in results['configs']:
                if entry['system'] != system or len(entry['roles']) != k:
                    continue
                if any(systems[system].families[r]['is_pool']
                       for r in entry['roles']):
                    continue
                rows += entry['rows']
            if not rows:
                continue
            ana = collision_analysis(rows, lambda r: tuple(r['energy']))
            results['system_wide_pools'].append(
                {'system': system, 'k': k, **ana})
            print(f"SYSTEM-WIDE {system} k={k}: orbit-rows={len(rows)} "
                  f"distinct={ana['distinct']} "
                  f"coll_classes={ana['collision_classes']}", flush=True)

    # M013 validation: orbit counts and separation on the original domain
    def find(system, roles):
        for e in results['configs']:
            if e['system'] == system and tuple(e['roles']) == tuple(roles):
                return e
        raise KeyError((system, roles))

    checks = []
    expect = [
        ('E6', ('D5', 'A5+A1', 'A2+A2+A2'), 6),
        ('E6', ('D5', 'A5+A1', 'A2+A2+A2', 'D5'), 61),
        ('E6', ('D5', 'A5+A1', 'A2+A2+A2', 'A5+A1'), 77),
        ('E6', ('D5', 'A5+A1', 'A2+A2+A2', 'A2+A2+A2'), 66),
        ('E7', ('E6', 'D6+A1', 'A7'), 5),
        ('E7', ('E6', 'D6+A1', 'A7', 'E6'), 27),
        ('E7', ('E6', 'D6+A1', 'A7', 'D6+A1'), 49),
        ('E7', ('E6', 'D6+A1', 'A7', 'A7'), 27),
        ('D8', ('D7', 'A7_a', 'D4+D4'), 1),
        ('D8', ('D7', 'A7_a', 'D4+D4', 'D7'), 3),
        ('D8', ('D7', 'A7_a', 'D4+D4', 'A7_a'), 10),
        ('D8', ('D7', 'A7_a', 'D4+D4', 'D4+D4'), 4),
    ]
    for system, roles, orbits in expect:
        e = find(system, roles)
        ok = (e['orbits'] == orbits
              and e['full_energy']['collision_classes'] == 0)
        checks.append({'system': system, 'roles': list(roles),
                       'expected_orbits': orbits, 'orbits': e['orbits'],
                       'full_distinct': e['full_energy']['distinct'],
                       'ok': bool(ok)})
        assert ok, checks[-1]
    results['m013_validation'] = checks
    print('M013 validation: all orbit counts match, full energy separates',
          flush=True)

    results['runtime_seconds'] = round(time.time() - T0, 2)
    out = HERE / 'results.json'
    out.write_text(json.dumps(results, sort_keys=True,
                              separators=(',', ':')) + '\n')
    print(f"wrote {out} ({out.stat().st_size/1e6:.2f} MB) "
          f"in {results['runtime_seconds']}s", flush=True)


if __name__ == '__main__':
    main()
