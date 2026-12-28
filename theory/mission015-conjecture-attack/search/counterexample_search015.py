#!/usr/bin/env python3
"""Mission 015 child A: harder counterexample hunt for the M014 conjecture.

Full color energy E_b = tr(P_b A D A) (one-step 1-WL histogram energy over
all 2^k membership colors) vs W-orbits of ordered subsystem configurations.
Domains/caps/budgets preregistered in PREREG_SEARCH.md (written before run):
  validation (M013/M014 known counts), k=5 maximal multisets in
  E6/E7/D8/A7/A8/D6/D7, larger systems E8/A9/A10/D9/D10 (k=3,4 + k=5 spot),
  pooled outer classes + parity label, nonmaximal boundary families
  (delete-two-node seeds) in E6/E7/D8/A8.
Machinery adapted from crew6083 search/counterexample_search.py: roots by
reflection closure, families = W-orbits of diagram-deletion seed subsystems,
exact integer arithmetic, 1-WL (plus-graph = signed WL by antipode symmetry;
pair-discrete is the ceiling).  Orbit partition here is blockwise label
propagation (int32 labels only, convergence by exact label-sum invariance),
cross-validated against the M014 reference implementation on small configs.
Every collision is preserved exactly (selection indices + masks hex + block
counts).  Skipped configs (over cap / budget / time) are listed exactly.
"""
import argparse
import collections
import gc
import pickle
import hashlib
import itertools
import json
import math
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
STATE_CAP = 40_000_000
WALL_BUDGET_S = 25 * 60
T0 = time.time()


def cartan(n, edges):
    A = [[0] * n for _ in range(n)]
    for i in range(n):
        A[i][i] = 2
    for i, j in edges:
        A[i][j] = A[j][i] = -1
    return A


def a_system(n):
    return {'A': cartan(n, [(i, i + 1) for i in range(n - 1)]),
            'theta': [1] * n, 'weyl': math.factorial(n + 1),
            'outer': list(reversed(range(n)))}


def d_system(n):
    edges = [(i, i + 1) for i in range(n - 3)] + [(n - 3, n - 2), (n - 3, n - 1)]
    outer = list(range(n))
    outer[n - 2], outer[n - 1] = n - 1, n - 2
    return {'A': cartan(n, edges),
            'theta': [1] + [2] * (n - 3) + [1, 1],
            'weyl': 2 ** (n - 1) * math.factorial(n), 'outer': outer}


SYSTEMS = {
    'E6': {'A': cartan(6, [(0, 2), (2, 3), (3, 4), (4, 5), (1, 3)]),
           'theta': [1, 2, 2, 3, 2, 1], 'weyl': 51840,
           'outer': [5, 1, 4, 3, 2, 0]},
    'E7': {'A': cartan(7, [(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (1, 3)]),
           'theta': [2, 2, 3, 4, 3, 2, 1], 'weyl': 2903040, 'outer': None},
    'E8': {'A': cartan(8, [(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7),
                           (1, 3)]),
           'theta': [2, 3, 4, 6, 5, 4, 3, 2], 'weyl': 696729600,
           'outer': None},
    'D8': d_system(8), 'D9': d_system(9), 'D10': d_system(10),
    'D6': d_system(6), 'D7': d_system(7),
    'A7': a_system(7), 'A8': a_system(8), 'A9': a_system(9),
    'A10': a_system(10),
}
# M014 d_system check: D8 edges chain 0-1-2-3-4, fork 5-6/5-7 in M014;
# here chain 0..4 (i,i+1 for i<5), fork (5,6),(5,7): identical.  D6/D7 same.

BASE_TRIPLES = {
    'E6': ('D5', 'A5+A1', 'A2+A2+A2'),
    'E7': ('E6', 'D6+A1', 'A7'),
    'D8': ('D7', 'A7_a', 'D4+D4'),
    'A7': ('A6', 'A5+A1', 'A4+A2'),
    'A8': ('A7', 'A6+A1', 'A5+A2'),
    'D6': ('D5', 'A5_a', 'D4+A1+A1'),
    'D7': ('D6', 'A6', 'D5+A1+A1'),
    'A9': ('A8', 'A7+A1', 'A6+A2'),
    'A10': ('A9', 'A8+A1', 'A7+A2'),
    # D9/D10/E8: three smallest maximal families, resolved at runtime.
}
POOLED_SPECS = {
    # system: (pool_name, seeds, base_triple, extension_families)
    'D6': ('A5_pool', [('s', (4,)), ('s', (5,))],
           ('D5', 'A5_pool', 'D4+A1+A1'),
           ['D5', 'A5_pool', 'D4+A1+A1', 'A3+A3', 'D4+A1']),
    'D8': ('A7_pool', [('s', (6,)), ('s', (7,))],
           ('D7', 'A7_pool', 'D4+D4'),
           ['D7', 'A7_pool', 'D4+D4', 'D6+A1+A1', 'D5+A3']),
    'D7': ('A6_pool', [('s', (5,)), ('s', (6,))],
           ('D6', 'A6_pool', 'D5+A1+A1'),
           ['D6', 'A6_pool', 'D5+A1+A1', 'D4+A3', 'D5+A1']),
    'D9': ('A8_pool', [('s', (7,)), ('s', (8,))],
           ('D8', 'A8_pool', 'D7+A1+A1'),
           ['D8', 'A8_pool', 'D7+A1+A1', 'D6+A3', 'D7+A1']),
    'D10': ('A9_pool', [('s', (8,)), ('s', (9,))],
            ('D9', 'A9_pool', 'D8+A1+A1'),
            ['D9', 'A9_pool', 'D8+A1+A1', 'D7+A3', 'D8+A1']),
}
E6_POOLED = [('D5_pool', [('s', (0,)), ('s', (5,))]),
             ('A5+A1_pool', [('e', (1,)), ('e', (2,)), ('e', (4,))])]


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
            assert all(A[s[i]][s[j]] == A[i][j]
                       for i in range(n) for j in range(n))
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
        theta = tuple(cfg['theta'])
        assert theta in self.ridx, (name, 'theta not a root')
        # affine node adjacency: (theta, alpha_i) >= 0, =1 for exactly the
        # neighbours of the affine node in the extended diagram.
        ips = [self.ip_vec(theta, tuple(1 if i == j else 0
                                         for j in range(n)))
               for i in range(n)]
        assert all(x >= 0 for x in ips) and max(ips) == 1, (name, ips)
        self.ext = [tuple(1 if i == j else 0 for i in range(n))
                    for j in range(n)] + [tuple(-x for x in theta)]
        self.root_gens = []
        for i in range(n):
            perm = []
            for r in self.roots:
                pair = sum(r[j] * A[j][i] for j in range(n))
                w = list(r)
                w[i] -= pair
                perm.append(self.ridx[tuple(w)])
            self.root_gens.append(perm)
        Am = np.array(A, dtype=np.int64)
        Rm = np.array(self.roots, dtype=np.int64)
        ip = Rm @ Am @ Rm.T
        assert set(np.unique(ip).tolist()) <= {-2, -1, 0, 1, 2}
        self.plus = (ip == 1).astype(np.float64)
        self.antipode = [self.ridx[tuple(-x for x in r)] for r in self.roots]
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
        self.families = {}          # name -> family dict (all kinds)
        self.maximal_names = []
        self.boundary_names = []
        self._build_maximal()
        print(f"{name}: roots={self.nroots} |W|={self.weyl} maximal "
              f"families: " + ', '.join(
                  f"{f}={self.families[f]['count']}"
                  for f in self.maximal_names), flush=True)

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

    def seed_orbit(self, kind, removed):
        """W-orbit (set of root-bitmasks) of subsystem seeded by deleting
        nodes `removed` (tuple) from extended ('e', nodes 0..n) or simple
        ('s', nodes 0..n-1) diagram."""
        key = (kind, tuple(removed))
        if key in self._seed_cache:
            return self._seed_cache[key]
        n = self.n
        if kind == 'e':
            vecs = [self.ext[i] for i in range(n + 1) if i not in removed]
        else:
            vecs = [self.ext[i] for i in range(n) if i not in removed]
        subset, front = set(vecs), list(vecs)
        while front:
            v = front.pop()
            for s in vecs:
                p = self.ip_vec(v, s)
                if p:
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
            mem = []
            mm = mask
            while mm:
                lsb = mm & -mm
                mem.append(lsb.bit_length() - 1)
                mm ^= lsb
            for g in self.root_gens:
                nm = 0
                for i in mem:
                    nm |= 1 << g[i]
                if nm not in seen:
                    seen.add(nm)
                    front.append(nm)
        out = {'type': self.classify(vecs),
               'subsystem_roots': len(subset),
               'seed_mask': seed_mask, 'orbit': seen}
        assert out['subsystem_roots'] == sum(type_roots(t)
                                             for t in out['type']), \
            (self.name, kind, removed, out['type'], out['subsystem_roots'])
        self._seed_cache[key] = out
        return out

    def _build_family(self, fname, seeds, kind_label):
        orbit_sets, subroots, typ = [], None, None
        for kind, rem in seeds:
            so = self.seed_orbit(kind, rem)
            if typ is None:
                typ, subroots = so['type'], so['subsystem_roots']
            assert so['type'] == typ and so['subsystem_roots'] == subroots
            orbit_sets.append(so['orbit'])
        union = set().union(*orbit_sets)
        masks = sorted(union)
        pos = {m: i for i, m in enumerate(masks)}
        class_label = [next(i for i, os_ in enumerate(orbit_sets)
                            if m in os_) for m in masks]
        overlaps = [len(orbit_sets[i] & orbit_sets[j])
                    for i in range(len(seeds))
                    for j in range(i + 1, len(seeds))]
        if len(masks) > 20000:
            # Never usable in a k>=3 config under the state cap (other
            # families are >=100 in such systems); skip perms/bits to
            # bound memory.  Masks omitted from results.json as well.
            fam = {'name': fname, 'kind': kind_label,
                   'seeds': [[k, list(r)] for k, r in seeds],
                   'type': list(typ), 'subsystem_roots': subroots,
                   'count': len(masks), 'masks': masks,
                   'class_label': class_label,
                   'seed_orbit_counts': [len(o) for o in orbit_sets],
                   'seed_overlaps': overlaps, 'gen_perms': None,
                   'outer_perm': None, 'is_pool': len(seeds) > 1}
            self.families[fname] = fam
            return fam
        bits = []
        for m in masks:
            mem, mm = [], m
            while mm:
                lsb = mm & -mm
                mem.append(lsb.bit_length() - 1)
                mm ^= lsb
            bits.append(mem)
        gen_perms = []
        for g in self.root_gens:
            perm = []
            for mem in bits:
                nm = 0
                for i in mem:
                    nm |= 1 << g[i]
                perm.append(pos[nm])
            gen_perms.append(np.array(perm, dtype=np.int32))
        outer_perm = None
        if self.outer_root_perm is not None:
            op = self.outer_root_perm
            img, ok = [], True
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
        fam = {'name': fname, 'kind': kind_label,
               'seeds': [[k, list(r)] for k, r in seeds],
               'type': list(typ), 'subsystem_roots': subroots,
               'count': len(masks), 'masks': masks,
               'class_label': class_label,
               'seed_orbit_counts': [len(o) for o in orbit_sets],
               'seed_overlaps': overlaps, 'gen_perms': gen_perms,
               'outer_perm': outer_perm, 'is_pool': len(seeds) > 1}
        self.families[fname] = fam
        return fam

    def _dedupe_seeds(self, seed_list, exclude_mask_sets=()):
        """Yield (seed, seed_orbit) for seeds whose orbit is new and not
        contained in any excluded mask set."""
        known = []
        for kind, rem in seed_list:
            so = self.seed_orbit(kind, rem)
            if any(so['seed_mask'] in ex for ex in exclude_mask_sets):
                continue
            if any(so['seed_mask'] in korbit for korbit in known):
                continue
            known.append(so['orbit'])
            yield (kind, rem), so

    def _name_families(self, items, prefix=''):
        """items: list of (seed, seed_orbit).  Names by type, _a/_b suffix
        when several orbits share a type.  Returns list of names."""
        type_counts = collections.Counter(
            '+'.join(so['type']) for _, so in items)
        seen = collections.Counter()
        names = []
        for seed, so in items:
            t = '+'.join(so['type'])
            if type_counts[t] > 1:
                suffix = '_' + chr(ord('a') + seen[t])
                seen[t] += 1
            else:
                suffix = ''
            names.append(prefix + t + suffix)
        return names

    def _build_maximal(self):
        n = self.n
        seeds = [('e', (r,)) for r in range(n + 1)] + \
                [('s', (r,)) for r in range(n)]
        items = []
        for seed, so in self._dedupe_seeds(seeds):
            if so['subsystem_roots'] == self.nroots:
                continue  # full system
            items.append((seed, so))
        names = self._name_families(items)
        for (seed, so), fname in zip(items, names):
            self._build_family(fname, [seed], 'maximal')
            self.maximal_names.append(fname)

    def build_boundary(self):
        n = self.n
        seeds = [('s', pair) for pair in itertools.combinations(range(n), 2)] \
            + [('e', pair)
               for pair in itertools.combinations(range(n + 1), 2)]
        maximal_sets = [set(self.families[f]['masks'])
                        for f in self.maximal_names]
        items = list(self._dedupe_seeds(seeds, maximal_sets))
        names = self._name_families(items, prefix='b:')
        for (seed, so), fname in zip(items, names):
            self._build_family(fname, [seed], 'boundary')
            self.boundary_names.append(fname)
        print(f"{self.name}: boundary families: " + ', '.join(
            f"{f}={self.families[f]['count']}"
            for f in self.boundary_names), flush=True)

    def build_pool(self, pool_name, seeds):
        if pool_name not in self.families:
            self._build_family(pool_name, seeds, 'pool')
        return self.families[pool_name]


def orbit_labels_block(sizes, gen_perms, block_elems=2_000_000):
    """Exact orbit partition by label propagation, blockwise.
    gen_perms[g][p] = perm of position p under generator g.
    Labels only decrease (min with generator-neighbour labels, pointer
    shortcut); a full pass with unchanged exact label sum proves every
    label <= all generator-neighbour labels and idempotence, hence labels
    are constant on orbits and each label value is an orbit member.
    Returns (labels, reps, orbit_sizes dict, passes)."""
    total = 1
    for s in sizes:
        total *= s
    labels = np.arange(total, dtype=np.int32)
    shape = tuple(sizes)
    rest = total // sizes[0]
    rows_per_block = max(1, block_elems // rest)
    passes = 0
    while True:
        passes += 1
        s_before = int(labels.sum(dtype=np.int64))
        lab = labels.reshape(shape)
        for gp in gen_perms:
            for r0 in range(0, sizes[0], rows_per_block):
                r1 = min(sizes[0], r0 + rows_per_block)
                nb = np.take(lab, gp[0][r0:r1], axis=0)
                for p in range(1, len(sizes)):
                    nb = np.take(nb, gp[p], axis=p)
                blk = lab[r0:r1]
                np.minimum(blk, nb, out=blk)
            for b0 in range(0, total, block_elems):
                b1 = min(total, b0 + block_elems)
                labels[b0:b1] = labels[labels[b0:b1]]
        if int(labels.sum(dtype=np.int64)) == s_before:
            break
        assert passes < 200
    reps = np.flatnonzero(labels == np.arange(total, dtype=np.int32))
    counts = np.bincount(labels, minlength=total)
    osizes = {int(r): int(counts[r]) for r in reps}
    assert sum(osizes.values()) == total
    return labels, reps.tolist(), osizes, passes


def orbit_labels_reference(sizes, gen_perms):
    """M014 reference implementation, for cross-validation on small configs."""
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
    """masks in role order.  Returns sizes, energy, block counts + hash, WL."""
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
    counts = sys_.plus @ onehot
    assert np.all(counts == np.round(counts))
    rowsq = np.sum(counts ** 2, axis=1)
    energy = np.bincount(color, weights=rowsq, minlength=ncol)
    assert np.all(energy == np.round(energy))
    block = onehot.T @ counts
    assert np.all(block == np.round(block))
    block_i = np.round(block).astype(np.int64)
    block_hash = hashlib.sha256(block_i.tobytes()).hexdigest()[:16]
    colors = color.copy()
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
    assert np.all(colors == colors[sys_.antipode])
    return {
        'sizes': [int(x) for x in sizes],
        'energy': [int(x) for x in energy],
        'block': block_i.tolist(),
        'block_hash': block_hash,
        'wl_classes': int(len(class_sizes)),
        'wl_max_class': int(class_sizes.max()),
        'wl_pair_discrete': bool(len(class_sizes) == sys_.nroots // 2
                                 and class_sizes.max() == 2),
        'wl_iterations': iterations,
    }


def collision_analysis(rows, key_fn):
    by = collections.defaultdict(list)
    for idx, r in enumerate(rows):
        by[key_fn(r)].append(idx)
    coll = [v for v in by.values() if len(v) > 1]
    return {'orbits': len(rows), 'distinct': len(by),
            'collision_classes': len(coll),
            'orbits_in_collisions': sum(len(v) for v in coll),
            'max_collision_size': max((len(v) for v in coll), default=0),
            'collisions': coll}


# ------------------------------------------------------------------ planning
def resolve_bases(systems):
    bases = dict(BASE_TRIPLES)
    for name in ('D9', 'D10', 'E8'):
        s = systems[name]
        smallest = sorted(s.maximal_names,
                          key=lambda f: (s.families[f]['count'], f))[:3]
        bases[name] = tuple(smallest)
    for name, base in bases.items():
        for f in base:
            assert f in systems[name].families, (name, f,
                                                 systems[name].maximal_names)
    return bases


def tier_of(roles, base):
    if len(set(roles)) == len(roles) or len(set(roles)) == 1:
        return 1
    if base is not None:
        c = collections.Counter(roles)
        if all(c[f] >= n for f, n in collections.Counter(base).items()):
            return 1
    return 2


def multiset_candidates(domain, system, family_names, k, base,
                        tier1_only=False):
    out = []
    for roles in itertools.combinations_with_replacement(family_names, k):
        t = tier_of(roles, base)
        if tier1_only and t > 1:
            continue
        out.append({'domain': domain, 'system': system, 'roles': roles,
                    'tier': t})
    return out


def build_plan(systems, bases):
    """Returns ordered list of groups; each group: candidates + budget_id.
    Budgets in states; validation budget_id None = always run."""
    groups = []
    budgets = {}

    def add_group(cands, budget_id=None, budget=None):
        if budget_id is not None:
            budgets.setdefault(budget_id, budget)
        groups.append({'candidates': cands, 'budget_id': budget_id})

    # 1 validation
    val = []
    m013 = [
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
    for system, roles, orbits in m013:
        val.append({'domain': 'validation', 'system': system,
                    'roles': roles, 'tier': 0, 'expected_orbits': orbits})
    pooled_spot = [
        ('D6', ('D5', 'A5_pool', 'D4+A1+A1'),
         ['D5', 'A5_pool', 'D4+A1+A1', 'A3+A3']),
        ('D8', ('D7', 'A7_pool', 'D4+D4'),
         ['D7', 'A7_pool', 'D4+D4', 'D6+A1+A1', 'D5+A3']),
        ('E6', ('D5_pool', 'A5+A1_pool', 'A2+A2+A2'),
         ['D5_pool', 'A5+A1_pool', 'A2+A2+A2']),
    ]
    for system, base, fourths in pooled_spot:
        for f in fourths:
            val.append({'domain': 'validation', 'system': system,
                        'roles': tuple(base) + (f,), 'tier': 0})
    add_group(val)

    # 2 k=5 maximal
    k5_budgets = {'E6': 130, 'E7': 70, 'D8': 110, 'A7': 70, 'A8': 60,
                  'D6': 160, 'D7': 110}
    for system in ('E6', 'E7', 'D8', 'A7', 'A8', 'D6', 'D7'):
        s = systems[system]
        cands = multiset_candidates('k5_maximal', system, s.maximal_names,
                                    5, bases[system])
        add_group(cands, f'k5_{system}', k5_budgets[system] * 1_000_000)

    # 2b omitted maximal families (in maximal list but not in M014 lists),
    # k=3/k=4 multisets containing at least one omitted family
    m014_families = {
        'E6': {'D5', 'A5+A1', 'A2+A2+A2', 'A5'},
        'E7': {'E6', 'D6+A1', 'A7', 'A5+A2', 'A3+A3+A1'},
        'D8': {'D7', 'A7_a', 'A7_b', 'D4+D4', 'D6+A1+A1', 'D5+A3'},
        'D6': {'D5', 'A5_a', 'A5_b', 'D4+A1+A1', 'A3+A3', 'D4+A1'},
        'D7': {'D6', 'A6', 'D5+A1+A1', 'D4+A3', 'D5+A1'},
    }
    omitted_budgets = {'E6': 40, 'E7': 50, 'D8': 40, 'D6': 30, 'D7': 40}
    for system in ('E6', 'E7', 'D8', 'D6', 'D7'):
        s = systems[system]
        omitted = [f for f in s.maximal_names
                   if f not in m014_families[system]]
        assert omitted, system
        by_k = {}
        for k in (3, 4):
            cands = multiset_candidates('omitted_maximal', system,
                                        s.maximal_names, k, bases[system])
            by_k[k] = [c for c in cands
                       if any(r in omitted for r in c['roles'])]
        for k, tier in ((4, 1), (3, 1), (4, 2), (3, 2)):
            add_group([c for c in by_k[k] if c['tier'] == tier],
                      f'omitted_{system}',
                      omitted_budgets[system] * 1_000_000)

    # 3 larger systems
    larger_budgets = {'E8': 90, 'A9': 120, 'A10': 120, 'D9': 110,
                      'D10': 110}
    for system in ('E8', 'A9', 'A10', 'D9', 'D10'):
        s = systems[system]
        by_k = {k: multiset_candidates('larger', system, s.maximal_names,
                                       k, bases[system],
                                       tier1_only=(k == 5))
                for k in (3, 4, 5)}
        for k, tier in ((4, 1), (3, 1), (5, 1), (4, 2), (3, 2)):
            add_group([c for c in by_k[k] if c['tier'] == tier],
                      f'larger_{system}', larger_budgets[system] * 1_000_000)

    # 4 pooled outer + parity
    pooled = []
    for system, (pool_name, seeds, base, exts) in POOLED_SPECS.items():
        pooled.append({'domain': 'pooled', 'system': system,
                       'roles': tuple(base), 'tier': 1})
        for f in exts:
            pooled.append({'domain': 'pooled', 'system': system,
                           'roles': tuple(base) + (f,), 'tier': 1})
        for pair in itertools.combinations_with_replacement(exts, 2):
            pooled.append({'domain': 'pooled', 'system': system,
                           'roles': tuple(base) + pair, 'tier': 1})
    add_group(pooled, 'pooled', 60_000_000)

    # 5 boundary
    boundary_budgets = {'E6': 50, 'E7': 60, 'D8': 50, 'A8': 60}
    for system in ('E6', 'E7', 'D8', 'A8'):
        s = systems[system]
        by_k = {k: multiset_candidates('boundary', system,
                                       s.boundary_names, k, None)
                for k in (3, 4)}
        for k, tier in ((4, 1), (3, 1), (4, 2), (3, 2)):
            add_group([c for c in by_k[k] if c['tier'] == tier],
                      f'boundary_{system}',
                      boundary_budgets[system] * 1_000_000)
    return groups, budgets


def prepare_plan(systems, groups):
    """Dedupe by (system, sorted roles), compute states, sort each group
    tier asc / states desc / roles lex.  Returns flat ordered candidates."""
    seen = set()
    flat = []
    for group in groups:
        cands = []
        for c in group['candidates']:
            key = (c['system'], tuple(sorted(c['roles'])))
            if key in seen:
                continue
            seen.add(key)
            s = systems[c['system']]
            sizes = [s.families[r]['count'] for r in c['roles']]
            states = 1
            for x in sizes:
                states *= x
            c = dict(c)
            c['sizes'] = sizes
            c['states'] = states
            c['budget_id'] = group['budget_id']
            cands.append(c)
        cands.sort(key=lambda c: (c['tier'], -c['states'], c['roles']))
        flat.extend(cands)
    return flat


# -------------------------------------------------------------------- runner
def run_config(systems, cand, config_id):
    s = systems[cand['system']]
    roles, sizes = cand['roles'], cand['sizes']
    fams = [s.families[r] for r in roles]
    assert all(f['gen_perms'] is not None for f in fams), roles
    gen_perms = [[fams[p]['gen_perms'][g] for p in range(len(roles))]
                 for g in range(s.n)]
    labels, reps, osizes, passes = orbit_labels_block(sizes, gen_perms)
    crosscheck = None
    if cand['domain'] == 'validation' and cand['states'] <= 2_000_000:
        _, rreps, rosizes, _ = orbit_labels_reference(sizes, gen_perms)
        crosscheck = bool(rreps == reps and rosizes == osizes)
        assert crosscheck, (cand['system'], roles)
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
    rep_to_row = {rep: i for i, rep in enumerate(reps)}
    rows, outer_same, outer_diff = [], 0, 0
    for rep in reps:
        sel = decode(rep)
        masks = [fams[p]['masks'][sel[p]] for p in range(len(roles))]
        feat = features_and_wl(s, masks)
        osize = osizes[rep]
        assert s.weyl % osize == 0, (cand['system'], roles, osize)
        row = {'selection': sel,
               'class_labels': [fams[p]['class_label'][sel[p]]
                                for p in range(len(roles))],
               'masks_hex': [hex(m) for m in masks],
               'orbit_size': osize,
               'stabilizer_order': s.weyl // osize,
               'sizes': feat['sizes'], 'energy': feat['energy'],
               'block_hash': feat['block_hash'],
               'wl_classes': feat['wl_classes'],
               'wl_max_class': feat['wl_max_class'],
               'wl_pair_discrete': feat['wl_pair_discrete'],
               'wl_iterations': feat['wl_iterations'],
               'outer_same': None}
        if outer_ok:
            isel = [fams[p]['outer_perm'][sel[p]]
                    for p in range(len(roles))]
            img_rep = int(labels[encode(isel)])
            same = img_rep == int(labels[rep])
            row['outer_same'] = bool(same)
            row['outer_image_selection'] = isel
            row['outer_image_row'] = rep_to_row[img_rep]
            outer_same += bool(same)
            outer_diff += not same
        rows.append(row)
    del labels
    k = len(roles)
    analyses = {
        'full_energy': collision_analysis(rows, lambda r: tuple(r['energy'])),
        'outside_half_energy': collision_analysis(
            rows, lambda r: tuple(r['energy'][:1 << (k - 1)])),
        'sizes': collision_analysis(rows, lambda r: tuple(r['sizes'])),
        'block_counts': collision_analysis(rows, lambda r: r['block_hash']),
        'energy_plus_block': collision_analysis(
            rows, lambda r: (tuple(r['energy']), r['block_hash'])),
        'energy_plus_classlabels': collision_analysis(
            rows, lambda r: (tuple(r['energy']), tuple(r['class_labels']))),
    }
    # expand rows in any full-energy or block-count collision, with the
    # exact block matrix recomputed from masks
    expand_idx = set()
    for ana in ('full_energy', 'block_counts'):
        for coll in analyses[ana]['collisions']:
            expand_idx.update(coll)
    expanded = []
    for idx in sorted(expand_idx):
        r = rows[idx]
        masks = [int(h, 16) for h in r['masks_hex']]
        feat = features_and_wl(s, masks)
        assert feat['energy'] == r['energy']
        expanded.append({'row_index': idx, **r, 'block': feat['block']})
    entry = {
        'config_id': config_id, 'domain': cand['domain'],
        'system': cand['system'], 'roles': list(roles), 'k': k,
        'tier': cand['tier'], 'family_sizes': sizes,
        'states': cand['states'], 'label_passes': passes,
        'orbits': len(rows),
        'is_pooled': any(f['is_pool'] for f in fams),
        'analyses': analyses,
        'wl': {'pair_discrete_reps': sum(r['wl_pair_discrete'] for r in rows),
               'classes_min': min(r['wl_classes'] for r in rows),
               'classes_max': max(r['wl_classes'] for r in rows),
               'max_class_max': max(r['wl_max_class'] for r in rows)},
        'outer': ({'invariant': True, 'reps_image_same_orbit': outer_same,
                   'reps_image_different_orbit': outer_diff}
                  if outer_ok else {'invariant': False}),
        'crosscheck_reference': crosscheck,
        'row_fields': ['selection', 'orbit_size', 'energy', 'sizes',
                       'wl_classes', 'wl_max_class', 'wl_pair_discrete',
                       'block_hash', 'outer_same', 'class_labels'],
        'rows': [[r['selection'], r['orbit_size'], r['energy'], r['sizes'],
                  r['wl_classes'], r['wl_max_class'],
                  int(r['wl_pair_discrete']), r['block_hash'],
                  (-1 if r['outer_same'] is None else int(r['outer_same'])),
                  r['class_labels']] for r in rows],
        'expanded_collision_rows': expanded,
    }
    if 'expected_orbits' in cand:
        entry['expected_orbits'] = cand['expected_orbits']
        assert len(rows) == cand['expected_orbits'], \
            (cand['system'], roles, len(rows), cand['expected_orbits'])
        assert analyses['full_energy']['collision_classes'] == 0
    return entry


def aggregate_pools(systems, entries):
    """System-wide pools by (system,k) over non-pooled configs, and
    pooled-by-base aggregates.  Collision classes expanded exactly."""
    pools = []
    by_key = collections.defaultdict(list)
    for e in entries:
        if not e['is_pooled']:
            by_key[(e['system'], e['k'])].append(e)
    for (system, k), es in sorted(by_key.items()):
        s = systems[system]
        refs = []
        for e in es:
            fams = [s.families[r] for r in e['roles']]
            for idx, row in enumerate(e['rows']):
                sel = row[0]
                refs.append({'config_id': e['config_id'], 'row_index': idx,
                             'roles': e['roles'], 'selection': sel,
                             'energy': row[2],
                             'masks_hex': [hex(fams[p]['masks'][sel[p]])
                                           for p in range(k)]})
        ana = collision_analysis(refs, lambda r: tuple(r['energy']))
        pools.append({'kind': 'system_wide', 'system': system, 'k': k,
                      'configs': len(es), **ana,
                      'collision_rows': [refs[i] for coll in ana['collisions']
                                         for i in coll]})
    by_base = collections.defaultdict(list)
    for e in entries:
        if e['is_pooled'] and e['k'] >= 4:
            by_base[(e['system'], tuple(e['roles'][:3]), e['k'])].append(e)
    for (system, base, k), es in sorted(by_base.items()):
        refs = []
        for e in es:
            for idx, row in enumerate(e['rows']):
                refs.append({'config_id': e['config_id'], 'row_index': idx,
                             'roles': e['roles'], 'selection': row[0],
                             'energy': row[2], 'class_labels': row[9]})
        ana = collision_analysis(refs, lambda r: tuple(r['energy']))
        ana_par = collision_analysis(
            refs, lambda r: (tuple(r['energy']), tuple(r['class_labels'])))
        pools.append({'kind': 'pooled_by_base', 'system': system,
                      'base': list(base), 'k': k, 'configs': len(es),
                      **ana, 'energy_plus_parity': ana_par})
    return pools



def classify_collisions(entry, has_outer=True):
    """Classify full-energy collision classes exactly:
    outer_fused: closed under outer image, every row paired with a
      distinct partner in the class (known Aut obstruction);
    genuine_outer_fixed: every row's outer image is its own orbit
      (collision not explained by outer fusion);
    genuine_no_outer: system has no outer automorphism;
    mixed: closed but some rows fixed, some paired;
    outer_not_invariant: a role family is moved by the outer
      automorphism (fusion across configs / role swap)."""
    ana = entry['analyses']['full_energy']
    cats = ('outer_fused', 'genuine_outer_fixed', 'genuine_no_outer',
            'mixed', 'outer_not_invariant')
    out = {c: 0 for c in cats}
    if not ana['collision_classes']:
        return out
    if not has_outer:
        out['genuine_no_outer'] = ana['collision_classes']
        return out
    if not entry['outer']['invariant']:
        out['outer_not_invariant'] = ana['collision_classes']
        return out
    by_idx = {r['row_index']: r for r in entry['expanded_collision_rows']}
    for coll in ana['collisions']:
        imgs = [by_idx[idx].get('outer_image_row') for idx in coll]
        if all(im in coll and im != idx for im, idx in zip(imgs, coll)):
            out['outer_fused'] += 1
        elif all(im == idx for im, idx in zip(imgs, coll)):
            out['genuine_outer_fixed'] += 1
        elif all(im in coll for im in imgs):
            out['mixed'] += 1
        else:
            out['mixed'] += 1
    return out


# ------------------------------------------------------------------- summary
def fmt(n):
    return f"{n:,}"


def write_summary(results, path):
    entries = results['configs']
    skipped = results['skipped_configs']
    nonpool_coll = [e for e in entries if not e['is_pooled']
                    and e['analyses']['full_energy']['collision_classes'] > 0]
    pool_coll = [e for e in entries if e['is_pooled']
                 and e['analyses']['full_energy']['collision_classes'] > 0]
    total_orbits = sum(e['orbits'] for e in entries)
    total_states = sum(e['states'] for e in entries)
    L = []
    L.append('# Mission 015 Child A — Counterexample Hunt Summary\n')
    L.append('Preregistered in `PREREG_SEARCH.md` before running. '
             'Atlas 1.0 frozen, DOI 10.5281/zenodo.25718183. '
             'Conjecture (M014): full color energy separates ordered '
             'maximal-subsystem configurations within single Weyl-class '
             'families in simply-laced systems.\n')
    L.append('## Headline\n')
    if nonpool_coll:
        L.append(f"**COUNTEREXAMPLE FOUND**: {len(nonpool_coll)} non-pooled "
                 f"config(s) with full-energy collisions between distinct "
                 f"W-orbits (details below, preserved exactly in "
                 f"`results.json`). The conjecture as stated is falsified.\n")
    else:
        L.append(f"**Zero non-pooled full-energy collisions** across "
                 f"{fmt(len(entries))} configs, {fmt(total_orbits)} orbit "
                 f"representatives, {fmt(total_states)} tuple states "
                 f"searched exactly. Finite completeness on the tested "
                 f"domain only — not universality. Pooled outer-class "
                 f"collisions: {len(pool_coll)} config(s) (known "
                 f"obstruction, parity label checked below).\n")
    cls_tot = collections.Counter()
    for e in entries:
        if not e['is_pooled']:
            cls_tot.update(classify_collisions(
                e, results['systems'][e['system']]['outer_sigma'] is not None))
    L.append(f"Non-pooled collision-class classification (exact outer-image "
             f"analysis): {dict(cls_tot)}. Genuine classes (outer-fixed or "
             f"no outer automorphism) are not explained by outer fusion "
             f"and falsify the conjecture even modulo Out. Outer-fused "
             f"classes are the known Aut obstruction (M014 theorem 1) "
             f"appearing inside single-class families. "
             f"Outer-not-invariant configs have a role family moved by "
             f"the outer automorphism.\n")
    L.append(f"Final assembly invocation {results['runtime_seconds']:.1f}s (search ran in checkpointed chunks after an external kill; see run.log); config loop "
             f"{results['config_loop_seconds']:.1f}s. Per-config state cap "
             f"{fmt(STATE_CAP)}; wall guard {WALL_BUDGET_S // 60} min. "
             f"Skipped configs: {fmt(len(skipped))} "
             f"({collections.Counter(s['reason'] for s in skipped)}), "
             f"listed exactly in `results.json`.\n")

    L.append('## Validation (M013/M014 known counts)\n')
    L.append('| system | roles | expected orbits | orbits | full distinct | '
             'reference cross-check |')
    L.append('|---|---|---:|---:|---:|---|')
    for e in entries:
        if e['domain'] == 'validation' and 'expected_orbits' in e:
            L.append(f"| {e['system']} | {'|'.join(e['roles'])} | "
                     f"{e['expected_orbits']} | {e['orbits']} | "
                     f"{e['analyses']['full_energy']['distinct']} | "
                     f"{e['crosscheck_reference']} |")
    for chk in results['validation_checks']:
        L.append(f"- {chk['label']}: orbits {chk['orbits']}, full distinct "
                 f"{chk['full_distinct']}, expected {chk['expected']} — "
                 f"{'OK' if chk['ok'] else 'MISMATCH'}")
    L.append('')

    L.append('## Domain aggregates\n')
    L.append('| domain | system | k | configs | states | orbits | full '
             'distinct | full coll. classes | max coll. | outside-half '
             'coll. | block coll. | WL pair-discrete reps |')
    L.append('|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
    agg = collections.defaultdict(list)
    for e in entries:
        agg[(e['domain'], e['system'], e['k'])].append(e)
    for key in sorted(agg):
        es = agg[key]
        L.append(
            f"| {key[0]} | {key[1]} | {key[2]} | {len(es)} | "
            f"{fmt(sum(e['states'] for e in es))} | "
            f"{fmt(sum(e['orbits'] for e in es))} | "
            f"{fmt(sum(e['analyses']['full_energy']['distinct'] for e in es))} | "
            f"{sum(e['analyses']['full_energy']['collision_classes'] for e in es)} | "
            f"{max(e['analyses']['full_energy']['max_collision_size'] for e in es)} | "
            f"{sum(e['analyses']['outside_half_energy']['collision_classes'] for e in es)} | "
            f"{sum(e['analyses']['block_counts']['collision_classes'] for e in es)} | "
            f"{sum(e['wl']['pair_discrete_reps'] for e in es)}/"
            f"{fmt(sum(e['orbits'] for e in es))} |")
    L.append('')
    L.append('Full distinct summed over configs; per-config distinct = '
             'orbits iff zero collision classes in that config. '
             'Outside-half = energy restricted to colors with last bit 0 '
             '(M013 outside-8 for k=4). Block = block-count matrix comparator (sha256 hash; exact matrix derivable from masks + root list).\n')

    L.append('## Collisions\n')
    if nonpool_coll:
        L.append('### Non-pooled full-energy collisions (counterexamples)\n')
        for e in nonpool_coll:
            ana = e['analyses']['full_energy']
            L.append(f"- config {e['config_id']} {e['system']} "
                     f"{'|'.join(e['roles'])}: {e['orbits']} orbits, "
                     f"{ana['distinct']} distinct, "
                     f"{ana['collision_classes']} collision class(es), "
                     f"max size {ana['max_collision_size']}")
            by_idx = {r['row_index']: r
                      for r in e['expanded_collision_rows']}
            for coll in ana['collisions'][:3]:
                for idx in coll:
                    r = by_idx[idx]
                    L.append(f"  - row {idx} selection {r['selection']} "
                             f"masks {r['masks_hex']} orbit_size "
                             f"{r['orbit_size']} energy {r['energy']} "
                             f"sizes {r['sizes']} WL classes "
                             f"{r['wl_classes']}")
            if ana['collision_classes'] > 3:
                L.append(f"  - ... {ana['collision_classes'] - 3} further "
                         f"class(es) preserved exactly in results.json")
    else:
        L.append('No non-pooled full-energy collisions in any config.\n')
    L.append('### Pooled configs (outer-class fusions expected)\n')
    L.append('| system | roles | orbits | full distinct | coll. classes | '
             'max coll. | energy+parity distinct | outer image '
             'same/different |')
    L.append('|---|---|---:|---:|---:|---:|---:|---|')
    for e in entries:
        if e['is_pooled']:
            ana = e['analyses']['full_energy']
            par = e['analyses']['energy_plus_classlabels']['distinct']
            outer = (f"{e['outer']['reps_image_same_orbit']}/"
                     f"{e['outer']['reps_image_different_orbit']}"
                     if e['outer']['invariant'] else 'n/a')
            L.append(f"| {e['system']} | {'|'.join(e['roles'])} | "
                     f"{e['orbits']} | {ana['distinct']} | "
                     f"{ana['collision_classes']} | "
                     f"{ana['max_collision_size']} | {par} | {outer} |")
    L.append('')
    L.append('Energy+parity distinct = orbits means the parity (seed-class) '
             'label resolves every pooled collision in that config.\n')

    L.append('## System-wide pools (exploratory, across role assignments)\n')
    L.append('| kind | system | k/base | configs | orbit-rows | distinct | '
             'coll. classes | max coll. |')
    L.append('|---|---|---|---:|---:|---:|---:|---:|')
    for p in results['pools']:
        kb = p['k'] if p['kind'] == 'system_wide' else \
            f"k={p['k']} {'|'.join(p['base'])}"
        L.append(f"| {p['kind']} | {p['system']} | {kb} | {p['configs']} | "
                 f"{fmt(p['orbits'])} | {fmt(p['distinct'])} | "
                 f"{p['collision_classes']} | {p['max_collision_size']} |")
    L.append('')
    L.append('System-wide collisions fuse outer classes across configs '
             '(e.g. A7_a-role vs A7_b-role configs in D8) and do not '
             'falsify the single-class conjecture; exact rows in '
             '`results.json`.\n')

    L.append('## Families\n')
    for name, sdata in results['systems'].items():
        L.append(f"### {name} (roots {sdata['roots']}, |W| "
                 f"{fmt(sdata['weyl_order'])})\n")
        L.append('| family | kind | type | seeds | count | subsystem roots |')
        L.append('|---|---|---|---|---:|---:|')
        for fname, fam in sdata['families'].items():
            seeds = ','.join(f"{k}{''.join(map(str, r))}"
                             for k, r in fam['seeds'])
            L.append(f"| {fname} | {fam['kind']} | "
                     f"{'+'.join(fam['type'])} | {seeds} | {fam['count']} | "
                     f"{fam['subsystem_roots']} |")
        L.append('')

    L.append('## Skipped configs\n')
    sk_agg = collections.Counter((s['domain'], s['system'], s['k'],
                                  s['reason']) for s in skipped)
    L.append('| domain | system | k | reason | configs |')
    L.append('|---|---|---:|---|---:|')
    for key in sorted(sk_agg):
        L.append(f"| {key[0]} | {key[1]} | {key[2]} | {key[3]} | "
                 f"{sk_agg[key]} |")
    L.append('')
    L.append('Every skipped config with exact roles/sizes/states is listed '
             'in `results.json` (`skipped_configs`). No completeness claim '
             'covers skipped configs.\n')
    L.append('## Budgets spent\n')
    L.append('| budget | cap (states) | spent (states) |')
    L.append('|---|---:|---:|')
    for bid, b in sorted(results['budgets'].items()):
        L.append(f"| {bid} | {fmt(b['cap'])} | {fmt(b['spent'])} |")
    L.append('')
    path.write_text('\n'.join(L) + '\n')


# ---------------------------------------------------------------------- main
def build_systems():
    cache = HERE / 'families_cache.pkl'
    if cache.exists():
        with open(cache, 'rb') as fh:
            systems = pickle.load(fh)
        print(f'loaded families cache ({len(systems)} systems)', flush=True)
        return systems
    systems = {}
    for name in ('E6', 'E7', 'E8', 'D8', 'D9', 'D10', 'A7', 'A8', 'A9',
                 'A10', 'D6', 'D7'):
        systems[name] = System(name, SYSTEMS[name])
    for name in ('E6', 'E7', 'D8', 'A8'):
        systems[name].build_boundary()
    for system, (pool_name, seeds, base, exts) in POOLED_SPECS.items():
        systems[system].build_pool(pool_name, seeds)
    for pool_name, seeds in E6_POOLED:
        systems['E6'].build_pool(pool_name, seeds)
    with open(cache, 'wb') as fh:
        pickle.dump(systems, fh)
    return systems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--deadline-seconds', type=float, default=300)
    ap.add_argument('--final', action='store_true',
                    help='mark remaining configs over_time and assemble')
    args = ap.parse_args()
    systems = build_systems()
    bases = resolve_bases(systems)
    print('bases:', bases, flush=True)

    # M014 family-size spot checks
    spot = {'E6': {'D5': 27, 'A5+A1': 36, 'A2+A2+A2': 40, 'A5': 36},
            'E7': {'E6': 28, 'D6+A1': 63, 'A7': 36, 'A5+A2': 336,
                   'A3+A3+A1': 630},
            'D8': {'D7': 8, 'A7_a': 64, 'A7_b': 64, 'D4+D4': 35,
                   'D6+A1+A1': 28, 'D5+A3': 56},
            'A7': {'A6': 8, 'A5+A1': 28, 'A4+A2': 56, 'A3+A3': 35},
            'A8': {'A7': 9, 'A6+A1': 36, 'A5+A2': 84, 'A4+A3': 126},
            'D6': {'D5': 6, 'A5_a': 16, 'A5_b': 16, 'D4+A1+A1': 15,
                   'A3+A3': 10, 'D4+A1': 30},
            'D7': {'D6': 7, 'A6': 64, 'D5+A1+A1': 21, 'D4+A3': 35,
                   'D5+A1': 42}}
    for system, fams in spot.items():
        for fname, count in fams.items():
            got = systems[system].families[fname]['count']
            assert got == count, (system, fname, got, count)
    print('M014 family-size spot checks: OK', flush=True)

    groups, budgets = build_plan(systems, bases)
    plan = prepare_plan(systems, groups)
    remaining = dict(budgets)
    spent = collections.Counter()
    print(f"candidate configs (deduped): {len(plan)}", flush=True)

    results = {
        'mission': '015 child A counterexample hunt',
        'prereg': 'PREREG_SEARCH.md',
        'state_cap': STATE_CAP, 'wall_budget_seconds': WALL_BUDGET_S,
        'definitions': {
            'energy': 'E_b = sum_{r in color b} sum_c n(r,c)^2, '
                      'n(r,c)=#{s in color c:(r,s)=1}, color=membership '
                      'bitmask in role order',
            'outside_half': 'energy restricted to colors with last bit 0',
            'block_counts': 'B_{b,c}=sum_{r in b} n(r,c); stored as '
                            'sha256[:16] of int64 matrix, exact matrix for '
                            'collision rows',
            'wl': '1-WL from membership colors, plus-neighbour signatures '
                  '(= signed WL by antipode symmetry); pair-discrete = '
                  'R/2 classes of size 2 (discrete impossible)',
            'family': 'W-orbit of diagram-deletion seed subsystem '
                      '(maximal: single deletion; boundary: delete-two; '
                      'pool: union of outer-fused classes)',
            'masks': 'subsystem root sets as hex bitmasks over sorted '
                     'root list',
            'roles': 'multiset representatives; other orderings related '
                     'by bit permutation (collision existence covered)',
        },
        'bases': {k: list(v) for k, v in bases.items()},
        'systems': {}, 'configs': [], 'skipped_configs': [],
        'validation_checks': [], 'pools': [],
    }
    for name, s in systems.items():
        results['systems'][name] = {
            'roots': s.nroots, 'root_list': [list(r) for r in s.roots],
            'weyl_order': s.weyl, 'outer_sigma': s.outer,
            'maximal_names': s.maximal_names,
            'boundary_names': s.boundary_names,
            'families': {
                f: {kk: fam[kk] for kk in
                    ('kind', 'seeds', 'type', 'subsystem_roots', 'count',
                     'seed_orbit_counts', 'seed_overlaps', 'is_pool')}
                | ({'masks_hex': [hex(m) for m in fam['masks']],
                    'class_label': fam['class_label']}
                   if fam['count'] <= 20000 else
                   {'masks_hex': None, 'class_label': None,
                    'masks_omitted_huge_family': True}) | {
                   'outer_invariant': fam['outer_perm'] is not None}
                for f, fam in s.families.items()},
        }

    done = {}
    ckpt_path = HERE / 'checkpoint.jsonl'
    if ckpt_path.exists():
        for line in open(ckpt_path):
            if line.strip():
                e = json.loads(line)
                done[(e['system'], tuple(sorted(e['roles'])))] = e
    print(f"checkpoint: {len(done)} configs already done", flush=True)
    checkpoint = open(ckpt_path, 'a')
    loop_t0 = time.time()
    config_id = 0
    partial = False
    for cand in plan:
        key = (cand['system'], tuple(sorted(cand['roles'])))
        if key in done:
            entry = done[key]
            entry['config_id'] = config_id
            config_id += 1
            if cand['budget_id'] is not None:
                remaining[cand['budget_id']] -= cand['states']
                spent[cand['budget_id']] += cand['states']
            results['configs'].append(entry)
            continue
        reason = None
        if cand['states'] > STATE_CAP:
            reason = 'over_cap'
        elif cand['budget_id'] is not None and \
                cand['states'] > remaining[cand['budget_id']]:
            reason = 'over_budget'
        elif time.time() - loop_t0 > args.deadline_seconds:
            if not args.final:
                partial = True
                break
            reason = 'over_time'
        if reason:
            results['skipped_configs'].append(
                {'domain': cand['domain'], 'system': cand['system'],
                 'roles': list(cand['roles']), 'k': len(cand['roles']),
                 'tier': cand['tier'], 'family_sizes': cand['sizes'],
                 'states': cand['states'], 'reason': reason,
                 'budget_id': cand['budget_id']})
            continue
        entry = run_config(systems, cand, config_id)
        config_id += 1
        if cand['budget_id'] is not None:
            remaining[cand['budget_id']] -= cand['states']
            spent[cand['budget_id']] += cand['states']
        results['configs'].append(entry)
        checkpoint.write(json.dumps(entry, sort_keys=True) + '\n')
        checkpoint.flush()
        ana = entry['analyses']['full_energy']
        print(f"[{time.time()-T0:7.1f}s] {entry['domain']} {entry['system']} "
              f"{'|'.join(entry['roles'])} states={entry['states']} "
              f"orbits={entry['orbits']} full_distinct={ana['distinct']} "
              f"full_coll={ana['collision_classes']} "
              f"block_coll={entry['analyses']['block_counts']['collision_classes']} "
              f"wl_pairdisc={entry['wl']['pair_discrete_reps']}/{entry['orbits']}"
              + (' POOLED' if entry['is_pooled'] else ''), flush=True)
        if config_id % 50 == 0:
            gc.collect()
    checkpoint.close()
    if partial:
        print(f"PARTIAL: {len(results['configs'])} configs done total; "
              f"rerun to continue, --final to assemble", flush=True)
        return
    for e in results['configs']:
        for r in e['expanded_collision_rows']:
            r.pop('block', None)
    results['config_loop_seconds'] = round(time.time() - loop_t0, 2)
    results['budgets'] = {bid: {'cap': budgets[bid],
                                'spent': int(spent[bid])}
                          for bid in budgets}

    # pooled spot validation vs M014 known totals
    def pooled_total(system, base):
        es = [e for e in results['configs']
              if e['system'] == system and tuple(e['roles'][:3]) == base
              and e['k'] == 4 and e['domain'] == 'validation']
        orbits = sum(e['orbits'] for e in es)
        energies = [tuple(row[2]) for e in es for row in e['rows']]
        return orbits, len(set(energies))

    for system, base, exp in [
            ('D6', ('D5', 'A5_pool', 'D4+A1+A1'), (84, 42)),
            ('D8', ('D7', 'A7_pool', 'D4+D4'), (78, 39)),
            ('E6', ('D5_pool', 'A5+A1_pool', 'A2+A2+A2'), (204, 204))]:
        orbits, distinct = pooled_total(system, base)
        ok = (orbits, distinct) == exp
        results['validation_checks'].append(
            {'label': f"M014 pooled spot {system} {'|'.join(base)} + fourth",
             'orbits': orbits, 'full_distinct': distinct,
             'expected': list(exp), 'ok': bool(ok)})
        assert ok, results['validation_checks'][-1]
    print('M014 pooled spot checks: OK', flush=True)

    results['pools'] = aggregate_pools(systems, results['configs'])
    for p in results['pools']:
        print(f"POOL {p['kind']} {p['system']} k={p['k']}: "
              f"orbit-rows={p['orbits']} distinct={p['distinct']} "
              f"coll={p['collision_classes']}", flush=True)

    results['runtime_seconds'] = round(time.time() - T0, 2)
    out = HERE / 'results.json'
    out.write_text(json.dumps(results, sort_keys=True,
                              separators=(',', ':')) + '\n')
    write_summary(results, HERE / 'SUMMARY.md')
    nonpool_coll = sum(
        e['analyses']['full_energy']['collision_classes']
        for e in results['configs'] if not e['is_pooled'])
    print(f"DONE configs={len(results['configs'])} "
          f"skipped={len(results['skipped_configs'])} "
          f"orbits={sum(e['orbits'] for e in results['configs'])} "
          f"nonpooled_full_collision_classes={nonpool_coll} "
          f"results={out.stat().st_size/1e6:.2f}MB "
          f"runtime={results['runtime_seconds']}s", flush=True)


if __name__ == '__main__':
    main()
