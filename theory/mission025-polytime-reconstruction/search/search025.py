#!/usr/bin/env python3
"""Mission 025 SEARCH arm: scoped poly-time reconstruction, k<=2 + fixed rank.

Context (M024): J_Phi complete but |W| frames; J* incomplete in general;
chirality quasipoly (Babai); k=3 subsystem conjugacy in A_n GI-complete, so
a general poly-time complete invariant would put GI in P.  Scoped regimes
where poly-time reconstruction is not blocked: (i) k<=2, rank varying;
(ii) fixed rank, k varying (|W| constant).  This arm tests candidate
poly-size canonical invariants for collisions on brute-force W-orbits of
small A/D/E subsystem tuples with k<=2, measures fixed-rank frame cost,
exhibits chirality split examples at k<=2, and tests algebraic-moment
degree truncations.  Collisions are preserved; caps disclosed; no census
claim (maximal+boundary+deep-targeted family universe only, small ranks).

Candidate invariant ladder (ordered tuple S=(S1,S2); k=1 analogues):
  L0 type        (type S1, type S2)
  L1 inter       L0 + |S1 cap S2|            (= Hist, given types)
  L2 intertype   L1 + type(S1 cap S2) + type(<S1 cup S2>) + dim span(S1 cup S2)
  L3 gram12      L2 + #{(a,b) in S1xS2 : (a,b)=v}, v=-2..2
  L4 step2       L2 + color-pair Gram counts #{a in Phi_c, b in Phi_d:(a,b)=v}
  L5 projprof    L4 + sorted multiset over a in Phi of
                 (color a, |P1 a|^2, |P2 a|^2, (P1 a,P2 a))  exact Fractions,
                 Pi = orthogonal projection onto span Si
  L6 wl          L2 + stable Gram-WL signature multiset (edge labels =
                 inner products, initial colors = membership pattern)
  L7 full        L5 + L6 data combined
Moment families (degree truncations):
  Pmom_d         L0 + (tr((P1P2)^m))_{m=1..d}, d=1,2,3,full(=r)
  Emom_d         L0 + (1_c^T A_+^m 1_d)_{m=0..d}, d=0..4,
                 A_+ = plus-graph adjacency [(a,b)=1] (M014 convention).
                 (Gram-matrix moments 1_c^T G^m 1_d vanish identically for
                 m>=1: color classes are antipode-symmetric, so G 1_c = 0;
                 verified in selftest.  Algebraic moment failure, any degree.)
All ladder/moment invariants are Aut(Phi)-invariant by construction, hence
cannot separate a chirality split pair S vs tau S; the split-probe detector
(R1/R2, M024) is evaluated on split examples separately.

Ground truth: exact W-orbit partition per ordered family-pair config
(M015 orbit_labels_block, generator label propagation).  Invariants are
evaluated on orbit representatives only (W-invariance by construction,
spot-checked against generator images in selftest).  Two collision scopes:
within-config (same ordered family pair) and pooled-by-type (same ordered
type pair, any families; split families pool together).  Exact integer /
Fraction arithmetic throughout; SHA-256 used only to fingerprint invariant
values in preserved examples, never for grouping decisions (grouping keys
are the exact tuples).

Stages (checkpoint JSON each): selftest | exhaustive | chirality |
framebench.  Reuses M015 System/orbit machinery by import; no other writes.
"""
import collections, hashlib, importlib.util, itertools, json, math, random
import sys, time
from fractions import Fraction
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
VM = HERE.parents[1]
spec = importlib.util.spec_from_file_location(
    's015', VM / 'crew6084_mission015_conjecture_attack' / 'search' /
    'counterexample_search015.py')
s015 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s015)
T0 = time.time()
LOG = open(HERE / 'SUMMARY.log', 'a')

def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); LOG.write(s + '\n'); LOG.flush()

def dump(obj, name):
    json.dump(obj, open(HERE / name, 'w'), indent=1, default=str)
    log('checkpoint', name, 'elapsed', round(time.time() - T0, 1))

CAPS = {
    'systems_exhaustive': ['A2', 'A3', 'A4', 'A5', 'A6', 'D4', 'D5', 'D6', 'E6'],
    'family_universe': 'maximal (delete-1) + boundary (delete-2) + deep '
                       'targeted (keep-1/2/3 node seeds, deduped)',
    'family_count_cap': 2000,
    'config_state_cap': 1_200_000,
    'k': [1, 2],
    'examples_per_level_system_scope': 3,
    'emom_max_degree': 4,
    'framebench_systems': ['A4', 'A5', 'A6', 'A7', 'A8', 'D4', 'D5', 'D6',
                           'D7', 'D8', 'E6', 'E7', 'E8'],
    'frame_enumeration_cap_W': 51840,
    'frame_sample_count': 2000,
}

def system_cfg(name):
    if name[0] == 'A':
        return s015.a_system(int(name[1:]))
    if name[0] == 'D':
        return s015.d_system(int(name[1:]))
    return s015.SYSTEMS[name]

# ------------------------------------------------------------- exact helpers
def frac_mat_inv(M):
    """Inverse of small integer matrix as Fractions; returns (adj, det)
    with adj integer matrix, M^{-1} = adj/det, det>0."""
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] +
         [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] != 0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]; det = -det
        det *= A[c][c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    inv = [row[n:] for row in A]
    assert det.denominator == 1 and det != 0
    d = int(det)
    adj = [[int(inv[i][j] * d) for j in range(n)] for i in range(n)]
    assert all(inv[i][j] * d == adj[i][j] for i in range(n) for j in range(n))
    if d < 0:
        d = -d; adj = [[-x for x in row] for row in adj]
    return adj, d

def rank_int(rows):
    """Exact rank over Q of integer row list (Fraction elimination)."""
    M = [[Fraction(x) for x in row] for row in rows if any(row)]
    if not M:
        return 0
    ncols = len(M[0]); r = 0
    for c in range(ncols):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r

def mask_bits(mask):
    out = []
    while mask:
        lsb = mask & -mask
        out.append(lsb.bit_length() - 1); mask ^= lsb
    return out

def permute_mask(mask, perm):
    out = 0
    for i in mask_bits(mask):
        out |= 1 << perm[i]
    return out

# ------------------------------------------------------------------- system
class Sys:
    """M015 System + boundary + deep families + exact per-member caches."""
    def __init__(self, name, deep=True, boundary=True):
        self.name = name
        self.s = s015.System(name, system_cfg(name))
        if boundary:
            self.s.build_boundary()
        self.rank = self.s.n
        self.N = self.s.nroots
        self.roots = self.s.roots
        Am = np.array(self.s.A, dtype=np.int64)
        Rm = np.array(self.roots, dtype=np.int64)
        self.A = Am; self.Rm = Rm
        self.G = Rm @ Am @ Rm.T          # Gram (inner products), int64
        assert set(np.unique(self.G).tolist()) <= {-2, -1, 0, 1, 2}
        self.Bv = {v: (self.G == v).astype(np.int64)
                   for v in (-2, -1, 0, 1, 2)}
        # reflection perms s_alpha for every root alpha
        self.refl = []
        for a in range(self.N):
            perm = []
            for b in range(self.N):
                ip = int(self.G[b, a])
                w = tuple(self.roots[b][i] - ip * self.roots[a][i]
                          for i in range(self.rank))
                perm.append(self.s.ridx[w])
            self.refl.append(perm)
        self.deep_names = []
        self.skipped_families = []
        if deep:
            self._build_deep()
        self.family_names = [f for f in (self.s.maximal_names +
                                         self.s.boundary_names +
                                         self.deep_names)
                             if self.s.families[f]['subsystem_roots'] > 0]
        self.empty_families = [f for f in (self.s.maximal_names +
                                           self.s.boundary_names +
                                           self.deep_names)
                               if self.s.families[f]['subsystem_roots'] == 0]
        self._member_cache = {}

    def _build_deep(self):
        s = self.s; n = self.rank
        existing = [set(s.families[f]['masks'])
                    for f in s.maximal_names + s.boundary_names]
        seeds = []
        for keep in (1, 2, 3):
            if keep >= n - 1:
                continue
            for kind, tot in (('s', n), ('e', n + 1)):
                for kept in itertools.combinations(range(tot), keep):
                    removed = tuple(i for i in range(tot) if i not in kept)
                    seeds.append((kind, removed))
        items = list(s._dedupe_seeds(seeds, existing))
        # name by type with suffixes, prefix deep:
        names = s._name_families(items, prefix='deep:')
        for (seed, so), fname in zip(items, names):
            if len(so['orbit']) > CAPS['family_count_cap']:
                self.skipped_families.append(
                    {'name': fname, 'count': len(so['orbit']),
                     'reason': 'family_count_cap'})
                continue
            s._build_family(fname, [seed], 'deep-targeted')
            self.deep_names.append(fname)
        log(self.name, 'deep families:',
            ', '.join(f"{f}={s.families[f]['count']}"
                      for f in self.deep_names) or '(none)',
            'skipped:', self.skipped_families)

    # ---- subsystem structure from a mask
    def simple_roots(self, mask):
        """Indecomposable positive roots of the subsystem given by mask."""
        pos = [self.roots[i] for i in mask_bits(mask)
               if sum(self.roots[i]) > 0]
        posset = set(pos)
        simples = []
        for a in pos:
            decomp = False
            for b in pos:
                if b == a:
                    continue
                c = tuple(a[i] - b[i] for i in range(self.rank))
                if c in posset:
                    decomp = True; break
            if not decomp:
                simples.append(a)
        return simples

    def mask_type(self, mask):
        if mask == 0:
            return ()
        simples = self.simple_roots(mask)
        typ = self.s.classify(simples)
        assert sum(s015.type_roots(t) for t in typ) == bin(mask).count('1'), \
            (self.name, typ, bin(mask).count('1'))
        return typ

    def generated_mask(self, masks, simple_idx_lists):
        """Smallest closed subsystem containing union of masks: orbit of the
        union under simple reflections of the components."""
        cur = 0
        for m in masks:
            cur |= m
        gens = [self.refl[i] for lst in simple_idx_lists for i in lst]
        while True:
            new = cur
            for g in gens:
                new |= permute_mask(cur, g)
            if new == cur:
                return cur
            cur = new

    # ---- per-member cache: basis, projection data
    def member(self, fname, idx):
        key = (fname, idx)
        if key in self._member_cache:
            return self._member_cache[key]
        fam = self.s.families[fname]
        mask = fam['masks'][idx]
        simples = self.simple_roots(mask)
        typ = tuple(fam['type'])
        assert self.s.classify(simples) == typ, (fname, idx)
        rsub = len(simples)
        # B: rank x rsub, columns = simple root coords
        B = [[simples[j][i] for j in range(rsub)] for i in range(self.rank)]
        # GB = B^T A B (Cartan matrix of the subsystem)
        GB = [[sum(B[a][i] * self.s.A[a][b] * B[b][j]
                   for a in range(self.rank) for b in range(self.rank))
               for j in range(rsub)] for i in range(rsub)]
        assert all(GB[i][i] == 2 for i in range(rsub))
        assert all(GB[i][j] in (0, -1) for i in range(rsub)
                   for j in range(rsub) if i != j)
        adj, det = frac_mat_inv(GB)
        # Np = B adj B^T A  (rank x rank integer); P = Np/det
        BA = [[sum(B[a][i] * self.s.A[a][b] for a in range(self.rank))
               for b in range(self.rank)] for i in range(rsub)]  # B^T A
        tmp = [[sum(adj[i][j] * BA[j][b] for j in range(rsub))
                for b in range(self.rank)] for i in range(rsub)]
        Np = np.array([[sum(B[a][i] * tmp[i][b] for i in range(rsub))
                        for b in range(self.rank)]
                       for a in range(self.rank)], dtype=np.int64)
        # V[alpha] = (Np x_alpha)^T  (scaled projection coords, row form)
        V = self.Rm @ Np.T
        norm_num = np.einsum('ij,jk,ik->i', V, self.A, V)
        simple_idx = [self.s.ridx[v] for v in simples]
        out = {'mask': mask, 'type': typ, 'rank_sub': rsub,
               'simples': simples, 'simple_idx': simple_idx,
               'Np': Np, 'det': det, 'V': V, 'norm_num': norm_num,
               'roots_idx': mask_bits(mask)}
        self._member_cache[key] = out
        return out

    def color_of(self, masks):
        color = np.zeros(self.N, dtype=np.int64)
        for j, m in enumerate(masks):
            for i in mask_bits(m):
                color[i] |= 1 << j
        return color

# ------------------------------------------------------------- invariants
def wl_signature(sy, color):
    """Stable Gram-WL: sorted tuple of (class size, final signature)."""
    colors = color.copy()
    # canonical initial ids are the membership values themselves
    for _ in range(30):
        K = int(colors.max()) + 1
        oh = np.zeros((sy.N, K), dtype=np.int64)
        oh[np.arange(sy.N), colors] = 1
        blocks = [colors.reshape(-1, 1)]
        for v in (-2, -1, 0, 1, 2):
            blocks.append(sy.Bv[v] @ oh)
        sig = np.hstack(blocks)
        uniq, new = np.unique(sig, axis=0, return_inverse=True)
        if len(uniq) == K:
            # stable: classes are signature fibers; sig rows per class
            sizes = np.bincount(colors, minlength=K)
            return tuple(sorted((int(sizes[c]),
                                 tuple(int(x) for x in uniq[c]))
                                for c in range(K)))
        colors = new
    raise AssertionError('WL did not stabilize')

def step2_counts(sy, color, ncol):
    oh = np.zeros((sy.N, ncol), dtype=np.int64)
    oh[np.arange(sy.N), color] = 1
    out = []
    for v in (-2, -1, 0, 1, 2):
        out.append(tuple(int(x) for x in (oh.T @ sy.Bv[v] @ oh).ravel()))
    return tuple(out)

def energy_moments(sy, color, ncol, dmax=4):
    """Plus-graph moments mu_m(c,d) = 1_c^T A_+^m 1_d, A_+ = [(a,b)=1]."""
    oh = np.zeros((ncol, sy.N), dtype=np.int64)   # rows = color indicators
    oh[color, np.arange(sy.N)] = 1
    U = oh.copy(); out = []
    for m in range(dmax + 1):
        if m:
            U = U @ sy.Bv[1]
            assert np.abs(U).max() < 2**62, (sy.name, m, 'emom overflow risk')
        out.append(tuple(int(x) for x in (U @ oh.T).ravel()))
    return out  # out[m] = mu_m flattened (c,d)

def invariants_k2(sy, f1, i1, f2, i2):
    """Full ladder + moments for ordered pair. Returns dict level->key."""
    m1 = sy.member(f1, i1); m2 = sy.member(f2, i2)
    mask1, mask2 = m1['mask'], m2['mask']
    inter = mask1 & mask2
    inter_n = bin(inter).count('1')
    inter_type = sy.mask_type(inter)
    gen = sy.generated_mask([mask1, mask2],
                            [m1['simple_idx'], m2['simple_idx']])
    gen_type = sy.mask_type(gen)
    span_dim = rank_int(m1['simples'] + m2['simples'])
    color = sy.color_of([mask1, mask2])
    L0 = (m1['type'], m2['type'])
    L1 = L0 + (inter_n,)
    L2 = L1 + (inter_type, gen_type, span_dim)
    # gram12
    sub = sy.G[np.ix_(m1['roots_idx'], m2['roots_idx'])]
    gram12 = tuple(int((sub == v).sum()) for v in (-2, -1, 0, 1, 2))
    L3 = L2 + (gram12,)
    st2 = step2_counts(sy, color, 4)
    L4 = L2 + (st2,)
    # projection profile
    cross_num = np.einsum('ij,jk,ik->i', m1['V'], sy.A, m2['V'])
    d1, d2 = m1['det'], m2['det']
    prof = tuple(sorted(
        (int(color[a]),
         Fraction(int(m1['norm_num'][a]), d1 * d1),
         Fraction(int(m2['norm_num'][a]), d2 * d2),
         Fraction(int(cross_num[a]), d1 * d2))
        for a in range(sy.N)))
    L5 = L4 + (prof,)
    wl = wl_signature(sy, color)
    L6 = L2 + (wl,)
    L7 = L5 + (wl,)
    # projection moments tr((P1P2)^m), exact
    M = (m1['Np'] @ m2['Np']).astype(object)
    denom = d1 * d2
    pmom = []
    Mp = np.eye(sy.rank, dtype=object)
    for mm in range(1, sy.rank + 1):
        Mp = Mp @ M
        pmom.append(Fraction(int(sum(Mp[i, i] for i in range(sy.rank))),
                             denom ** mm))
    assert Fraction(0) <= pmom[0] <= min(m1['rank_sub'], m2['rank_sub'])
    emom = energy_moments(sy, color, 4)
    out = {'L0_type': L0, 'L1_inter': L1, 'L2_intertype': L2,
           'L3_gram12': L3, 'L4_step2': L4, 'L5_projprof': L5,
           'L6_wl': L6, 'L7_full': L7}
    for d in (1, 2, 3):
        out[f'Pmom{d}'] = L0 + tuple(pmom[:d])
    out['Pmom_full'] = L0 + tuple(pmom)
    for d in range(5):
        out[f'Emom{d}'] = L0 + tuple(emom[:d + 1])
    out['_aux'] = {'inter_n': inter_n, 'inter_type': inter_type,
                   'gen_type': gen_type, 'span_dim': span_dim,
                   'pmom': [str(x) for x in pmom]}
    return out

def invariants_k1(sy, f1, i1):
    m1 = sy.member(f1, i1)
    color = sy.color_of([m1['mask']])
    L0 = (m1['type'],)
    st2 = step2_counts(sy, color, 2)
    d1 = m1['det']
    prof = tuple(sorted(
        (int(color[a]), Fraction(int(m1['norm_num'][a]), d1 * d1))
        for a in range(sy.N)))
    wl = wl_signature(sy, color)
    emom = energy_moments(sy, color, 2)
    out = {'L0_type': L0, 'L1_inter': L0 + (bin(m1['mask']).count('1'),),
           'L2_intertype': L0 + (m1['type'], m1['type'], m1['rank_sub']),
           'L3_gram12': L0 + (tuple(int((sy.G[np.ix_(m1['roots_idx'],
                                                     m1['roots_idx'])] == v).sum())
                                    for v in (-2, -1, 0, 1, 2)),),
           'L4_step2': L0 + (st2,), 'L5_projprof': L0 + (st2, prof),
           'L6_wl': L0 + (wl,), 'L7_full': L0 + (st2, prof, wl)}
    for d in range(5):
        out[f'Emom{d}'] = L0 + tuple(emom[:d + 1])
    return out

LEVELS = ['L0_type', 'L1_inter', 'L2_intertype', 'L3_gram12', 'L4_step2',
          'L5_projprof', 'L6_wl', 'L7_full',
          'Pmom1', 'Pmom2', 'Pmom3', 'Pmom_full',
          'Emom0', 'Emom1', 'Emom2', 'Emom3', 'Emom4']

def key_fingerprint(key):
    return hashlib.sha256(repr(key).encode()).hexdigest()

def collision_stats(rows, level, scope_key):
    """rows: list of dicts with 'inv' and scope fields. Group by
    (scope_key(row), inv[level]); count collision pairs/classes among
    distinct orbit rows. Returns (stats, example index pairs)."""
    groups = collections.defaultdict(list)
    for idx, row in enumerate(rows):
        if level not in row['inv']:
            continue
        groups[(scope_key(row), row['inv'][level])].append(idx)
    pairs = 0; classes = 0; examples = []
    for g in groups.values():
        if len(g) > 1:
            classes += 1
            pairs += len(g) * (len(g) - 1) // 2
            if len(examples) < CAPS['examples_per_level_system_scope']:
                examples.append((g[0], g[1]))
    return {'collision_pairs': pairs, 'collision_classes': classes,
            'orbits': sum(len(g) for g in groups.values())}, examples

def example_record(sy, rows, pair, level, scope):
    recs = []
    for idx in pair:
        r = rows[idx]
        recs.append({'system': sy.name, 'k': r['k'],
                     'families': r['families'], 'sel': r['sel'],
                     'masks_hex': r['masks_hex'],
                     'orbit_size': r['orbit_size']})
    return {'level': level, 'scope': scope, 'pair': recs,
            'invariant_sha256': key_fingerprint(rows[pair[0]]['inv'][level]),
            'invariant_repr_trunc': repr(rows[pair[0]]['inv'][level])[:400]}

# ------------------------------------------------------------------ selftest
def cmd_selftest():
    out = {'checks': []}
    def check(name, ok, detail=''):
        out['checks'].append({'name': name, 'ok': bool(ok), 'detail': detail})
        log('selftest', name, ok, detail)
        assert ok, name
    rng = random.Random(25025)
    # orbit labels vs brute W enumeration (A4, D4)
    for name in ('A4', 'D4'):
        sy = Sys(name)
        # BFS W root perms
        ident = tuple(range(sy.N))
        seen = {ident}; front = [ident]
        while front:
            p = front.pop()
            for g in sy.s.root_gens:
                q = tuple(g[p[i]] for i in range(sy.N))
                if q not in seen:
                    seen.add(q); front.append(q)
        check(f'{name} |W| BFS', len(seen) == sy.s.weyl, str(len(seen)))
        f1, f2 = sy.family_names[0], sy.family_names[-1]
        fam1, fam2 = sy.s.families[f1], sy.s.families[f2]
        labels, reps, osizes, _ = s015.orbit_labels_block(
            [fam1['count'], fam2['count']],
            [[fam1['gen_perms'][g], fam2['gen_perms'][g]]
             for g in range(sy.rank)])
        # brute partition
        pos1 = {m: i for i, m in enumerate(fam1['masks'])}
        pos2 = {m: i for i, m in enumerate(fam2['masks'])}
        brute = {}
        for a in range(fam1['count']):
            for b in range(fam2['count']):
                imgs = {(pos1[permute_mask(fam1['masks'][a], list(p))],
                         pos2[permute_mask(fam2['masks'][b], list(p))])
                        for p in seen}
                brute[(a, b)] = frozenset(imgs)
        ok = True
        for a in range(fam1['count']):
            for b in range(fam2['count']):
                lab = labels[a * fam2['count'] + b]
                for (a2, b2) in brute[(a, b)]:
                    if labels[a2 * fam2['count'] + b2] != lab:
                        ok = False
                if osizes[lab] != len(brute[(a, b)]):
                    ok = False
        check(f'{name} orbit labels == brute W orbits ({f1},{f2})', ok,
              f'orbits={len(reps)}')
    # invariant W-invariance under generator images + projection sanity
    for name in ('A5', 'D6', 'E6'):
        sy = Sys(name)
        fams = sy.family_names
        for trial in range(12):
            f1, f2 = rng.choice(fams), rng.choice(fams)
            i1 = rng.randrange(sy.s.families[f1]['count'])
            i2 = rng.randrange(sy.s.families[f2]['count'])
            inv = invariants_k2(sy, f1, i1, f2, i2)
            g = rng.randrange(sy.rank)
            j1 = int(sy.s.families[f1]['gen_perms'][g][i1])
            j2 = int(sy.s.families[f2]['gen_perms'][g][i2])
            inv2 = invariants_k2(sy, f1, j1, f2, j2)
            for lv in LEVELS:
                assert inv[lv] == inv2[lv], (name, lv, f1, f2)
        check(f'{name} ladder/moments generator-invariant (12 trials)', True)
        # projection: P alpha = alpha for alpha in S; tr P = rank
        f1 = fams[0]; m1 = sy.member(f1, 0)
        ok = True
        for a in m1['roots_idx']:
            if tuple(m1['V'][a]) != tuple(m1['det'] * x
                                          for x in sy.roots[a]):
                ok = False
        tr = Fraction(int(sum(m1['Np'][i, i] for i in range(sy.rank))),
                      m1['det'])
        check(f'{name} projection fixes S, tr P = rank',
              ok and tr == m1['rank_sub'], f'tr={tr}')
        # Hist from intersection: color sizes
        f2 = fams[-1]
        inv = invariants_k2(sy, f1, 0, f2, 0)
        mu0 = inv['Emom0'][2]
        check(f'{name} Emom0 diag = color sizes',
              mu0[0] + mu0[5] + mu0[10] + mu0[15] == sy.N)
        # Gram moments vanish: color classes antipode-symmetric => G 1_c = 0
        color = sy.color_of([sy.s.families[f1]['masks'][0],
                             sy.s.families[f2]['masks'][0]])
        oh = np.zeros((4, sy.N), dtype=np.int64)
        oh[color, np.arange(sy.N)] = 1
        check(f'{name} Gram moments vanish (G 1_c = 0 all colors)',
              bool(np.all(oh @ sy.G == 0)))
    dump(out, 'selftest_results.json')
    return out

# ---------------------------------------------------------------- exhaustive
def build_rows(sy):
    """Orbit-representative rows k=1,2 + config accounting for one system."""
    fams = sy.family_names
    rows1, rows2 = [], []
    skipped_configs = []
    total_states = 0; n_configs = 0
    if True:
        # k=1: one config per family (orbits = 1 each by construction, but
        # verify via orbit labels); pooled analysis is the content.
        for f1 in fams:
            fam1 = sy.s.families[f1]
            labels, reps, osizes, _ = s015.orbit_labels_block(
                [fam1['count']],
                [[fam1['gen_perms'][g]] for g in range(sy.rank)])
            assert len(reps) == 1, (sy.name, f1, len(reps))
            inv = invariants_k1(sy, f1, reps[0])
            rows1.append({'k': 1, 'families': [f1], 'sel': [int(reps[0])],
                          'masks_hex': [format(fam1['masks'][reps[0]], 'x')],
                          'orbit_size': int(osizes[reps[0]]), 'inv': inv})
        # k=2: all ordered family pairs under state cap
        for f1 in fams:
            for f2 in fams:
                fam1, fam2 = sy.s.families[f1], sy.s.families[f2]
                states = fam1['count'] * fam2['count']
                if states > CAPS['config_state_cap']:
                    skipped_configs.append(
                        {'families': [f1, f2], 'states': states})
                    continue
                n_configs += 1; total_states += states
                labels, reps, osizes, _ = s015.orbit_labels_block(
                    [fam1['count'], fam2['count']],
                    [[fam1['gen_perms'][g], fam2['gen_perms'][g]]
                     for g in range(sy.rank)])
                for rep in reps:
                    i1, i2 = divmod(int(rep), fam2['count'])
                    inv = invariants_k2(sy, f1, i1, f2, i2)
                    rows2.append({
                        'k': 2, 'families': [f1, f2], 'sel': [i1, i2],
                        'masks_hex': [format(fam1['masks'][i1], 'x'),
                                      format(fam2['masks'][i2], 'x')],
                        'orbit_size': int(osizes[rep]), 'inv': inv})
    return rows1, rows2, {'configs': n_configs, 'states': total_states,
                           'skipped_configs': skipped_configs}

def cmd_exhaustive():
    results = {'caps': CAPS, 'systems': {}, 'collisions': []}
    for name in CAPS['systems_exhaustive']:
        t0 = time.time()
        sy = Sys(name)
        fams = sy.family_names
        rows1, rows2, acct = build_rows(sy)
        n_configs = acct['configs']; total_states = acct['states']
        skipped_configs = acct['skipped_configs']
        sys_rec = {
            'rank': sy.rank, 'roots': sy.N, 'weyl': sy.s.weyl,
            'families': {f: {'count': sy.s.families[f]['count'],
                             'type': list(sy.s.families[f]['type']),
                             'kind': sy.s.families[f]['kind']}
                         for f in fams},
            'empty_families_excluded': sy.empty_families,
            'skipped_families': sy.skipped_families,
            'k1': {'configs': len(fams), 'orbits': len(rows1)},
            'k2': {'configs': n_configs, 'states': total_states,
                   'orbits': len(rows2),
                   'skipped_configs': skipped_configs},
            'levels': {},
        }
        for k, rows in ((1, rows1), (2, rows2)):
            for lv in LEVELS:
                if k == 1 and lv.startswith('Pmom'):
                    continue
                within, ex_w = collision_stats(
                    rows, lv, lambda r: tuple(r['families']))
                pooled, ex_p = collision_stats(
                    rows, lv, lambda r: (r['k'],))
                # pooled grouping already includes types via L0 in every key
                sys_rec['levels'].setdefault(lv, {})[f'k{k}'] = {
                    'within_config': within, 'pooled_by_type': pooled}
                for scope, exs in (('within_config', ex_w),
                                   ('pooled_by_type', ex_p)):
                    for pair in exs:
                        results['collisions'].append(
                            example_record(sy, rows, pair, lv, scope))
        sys_rec['runtime_s'] = round(time.time() - t0, 1)
        results['systems'][name] = sys_rec
        log(name, 'k2 configs', n_configs, 'states', total_states,
            'orbits', len(rows2), 'skipped', len(skipped_configs),
            'runtime', sys_rec['runtime_s'])
        for lv in ('L1_inter', 'L2_intertype', 'L4_step2', 'L5_projprof',
                   'L6_wl', 'L7_full', 'Pmom1', 'Pmom_full', 'Emom1',
                   'Emom4'):
            rec = sys_rec['levels'][lv]['k2']
            log(' ', lv, 'within pairs', rec['within_config']['collision_pairs'],
                'pooled pairs', rec['pooled_by_type']['collision_pairs'])
        dump(results, 'exhaustive_results.json')
    # collisions file separate (preserved examples)
    dump({'note': 'Preserved collision example pairs (distinct W-orbits, '
                  'equal invariant), capped per level/system/scope; counts '
                  'in exhaustive_results.json. Re-verify with '
                  'verify_collisions.py.',
          'examples': results['collisions']}, 'collisions.json')
    return results

# ---------------------------------------------------------------- chirality
def tau_mask(sy, mask):
    return permute_mask(mask, sy.s.outer_root_perm)

def detector_R(sy, masks, probe_masks, order=2):
    """R1/R2 multiset over probes: intersection sizes with role subsets."""
    k = len(masks)
    subsets = []
    for r in range(1, order + 1):
        subsets += list(itertools.combinations(range(k), r))
    inter_masks = []
    for sub in subsets:
        m = None
        for j in sub:
            m = masks[j] if m is None else (m & masks[j])
        inter_masks.append(m)
    rows = []
    for p in probe_masks:
        rows.append(tuple(bin(p & m).count('1') for m in inter_masks))
    return tuple(sorted(rows))

def cmd_chirality():
    out = {'systems': {}, 'split_examples': []}
    # (a) tau action on families, k=1 split families
    for name in ('A4', 'A5', 'A6', 'D4', 'D5', 'D6', 'E6'):
        sy = Sys(name)
        fam_by_maskset = {frozenset(sy.s.families[f]['masks']): f
                          for f in sy.family_names}
        tau_image = {}
        for f in sy.family_names:
            img = frozenset(tau_mask(sy, m) for m in sy.s.families[f]['masks'])
            tau_image[f] = fam_by_maskset.get(img, 'NOT-IN-UNIVERSE')
        split_pairs = sorted({tuple(sorted((f, tau_image[f])))
                              for f in sy.family_names
                              if tau_image[f] not in (f, 'NOT-IN-UNIVERSE')})
        out['systems'][name] = {
            'tau_image': tau_image, 'split_family_pairs': split_pairs,
            'tau_fixed_families': [f for f in sy.family_names
                                   if tau_image[f] == f]}
        log(name, 'split family pairs', split_pairs)
    # (b) k=2 split orbits in outer-invariant family-pair configs:
    # S vs tau S in same config; split iff orbit labels differ.
    for name in ('A4', 'A5', 'A6', 'D4', 'D5', 'D6', 'E6'):
        sy = Sys(name)
        fixed = out['systems'][name]['tau_fixed_families']
        rec = {'configs': 0, 'states': 0, 'orbits': 0,
               'split_orbits': 0, 'split_states': 0, 'per_config': {}}
        for f1 in fixed:
            for f2 in fixed:
                fam1, fam2 = sy.s.families[f1], sy.s.families[f2]
                states = fam1['count'] * fam2['count']
                if states > CAPS['config_state_cap']:
                    continue
                labels, reps, osizes, _ = s015.orbit_labels_block(
                    [fam1['count'], fam2['count']],
                    [[fam1['gen_perms'][g], fam2['gen_perms'][g]]
                     for g in range(sy.rank)])
                pos1 = {m: i for i, m in enumerate(fam1['masks'])}
                pos2 = {m: i for i, m in enumerate(fam2['masks'])}
                split_reps = []
                for rep in reps:
                    i1, i2 = divmod(int(rep), fam2['count'])
                    t1 = pos1[tau_mask(sy, fam1['masks'][i1])]
                    t2 = pos2[tau_mask(sy, fam2['masks'][i2])]
                    if labels[t1 * fam2['count'] + t2] != labels[rep]:
                        split_reps.append((i1, i2, t1, t2))
                rec['configs'] += 1; rec['states'] += states
                rec['orbits'] += len(reps)
                rec['split_orbits'] += len(split_reps)
                rec['split_states'] += sum(
                    osizes[int(r)] for r in reps
                    if any(r == a * fam2['count'] + b
                           for a, b, _, _ in split_reps))
                if split_reps:
                    rec['per_config'][f'{f1}|{f2}'] = {
                        'orbits': len(reps),
                        'split_orbits': len(split_reps)}
                    # preserve first split example per config (cap 2/system)
                    if sum(1 for e in out['split_examples']
                           if e['system'] == name) < 2:
                        i1, i2, t1, t2 = split_reps[0]
                        masks = [fam1['masks'][i1], fam2['masks'][i2]]
                        tmasks = [fam1['masks'][t1], fam2['masks'][t2]]
                        inv = invariants_k2(sy, f1, i1, f2, i2)
                        tinv = invariants_k2(sy, f1, t1, f2, t2)
                        ladder_equal = {lv: inv[lv] == tinv[lv]
                                        for lv in LEVELS}
                        probes = {}
                        for pf in sy.family_names:
                            if out['systems'][name]['tau_image'][pf] \
                                    not in (pf, 'NOT-IN-UNIVERSE'):
                                pm = sy.s.families[pf]['masks']
                                probes[pf] = {
                                    'R1_separates':
                                        detector_R(sy, masks, pm, 1) !=
                                        detector_R(sy, tmasks, pm, 1),
                                    'R2_separates':
                                        detector_R(sy, masks, pm, 2) !=
                                        detector_R(sy, tmasks, pm, 2)}
                        out['split_examples'].append({
                            'system': name, 'kind': 'k2_outer_invariant_roles',
                            'families': [f1, f2], 'sel': [i1, i2],
                            'tau_sel': [t1, t2],
                            'masks_hex': [format(m, 'x') for m in masks],
                            'tau_masks_hex': [format(m, 'x') for m in tmasks],
                            'ladder_equal': ladder_equal,
                            'detector_probes': probes})
        out['systems'][name]['k2_outer_invariant'] = rec
        log(name, 'k2 outer-invariant configs', rec['configs'],
            'orbits', rec['orbits'], 'split orbits', rec['split_orbits'])
        dump(out, 'chirality_results.json')
    # (c) k=1 split-family examples + detector; k=2 with a split role (D6/D4)
    for name, fa, fb in (('D6', 'A5_a', 'A5_b'), ('D4', 'A3_a', 'A3_b'),
                         ('D4', 'A3_b', 'A3_c')):
        sy = Sys(name)
        fam_a, fam_b = sy.s.families[fa], sy.s.families[fb]
        # tau maps fa->fb or fixes/swaps within triality; take P in fa,
        # tau P wherever it lands; find its family
        p_mask = fam_a['masks'][0]
        tp = tau_mask(sy, p_mask)
        tp_fam = next(f for f in sy.family_names
                      if tp in set(sy.s.families[f]['masks']))
        tp_idx = sy.s.families[tp_fam]['masks'].index(tp)
        inv = invariants_k1(sy, fa, 0)
        tinv = invariants_k1(sy, tp_fam, tp_idx)
        probes = {}
        for pf in sy.family_names:
            if out['systems'][name]['tau_image'][pf] not in (pf, 'NOT-IN-UNIVERSE'):
                pm = sy.s.families[pf]['masks']
                probes[pf] = {
                    'R1_separates': detector_R(sy, [p_mask], pm, 1) !=
                                    detector_R(sy, [tp], pm, 1)}
        out['split_examples'].append({
            'system': name, 'kind': 'k1_split_family',
            'families': [fa], 'sel': [0], 'tau_families': [tp_fam],
            'tau_sel': [tp_idx],
            'masks_hex': [format(p_mask, 'x')],
            'tau_masks_hex': [format(tp, 'x')],
            'distinct_w_orbits': tp_fam != fa,
            'ladder_equal': {lv: inv[lv] == tinv[lv] for lv in inv},
            'detector_probes': probes})
        log(name, 'k1 split example', fa, '->tau', tp_fam, probes)
    # D6 k=2, roles (A5_a, F) F outer-invariant: pool orbit test for split
    sy = Sys('D6')
    pool_masks = sorted(set(sy.s.families['A5_a']['masks']) |
                        set(sy.s.families['A5_b']['masks']))
    pool_pos = {m: i for i, m in enumerate(pool_masks)}
    pool_gens = []
    for g in range(sy.rank):
        perm = [0] * len(pool_masks)
        for m, i in pool_pos.items():
            perm[i] = pool_pos[permute_mask(m, sy.s.root_gens[g])]
        pool_gens.append(np.array(perm, dtype=np.int32))
    rec = {}
    for f2 in out['systems']['D6']['tau_fixed_families']:
        fam2 = sy.s.families[f2]
        if len(pool_masks) * fam2['count'] > CAPS['config_state_cap']:
            continue
        labels, reps, osizes, _ = s015.orbit_labels_block(
            [len(pool_masks), fam2['count']],
            [[pool_gens[g], fam2['gen_perms'][g]] for g in range(sy.rank)])
        pos2 = {m: i for i, m in enumerate(fam2['masks'])}
        split = 0; total_a = 0; example = None
        for m in sy.s.families['A5_a']['masks']:
            for j in range(fam2['count']):
                total_a += 1
                s_idx = pool_pos[m] * fam2['count'] + j
                t_idx = (pool_pos[tau_mask(sy, m)] * fam2['count'] +
                         pos2[tau_mask(sy, fam2['masks'][j])])
                if labels[s_idx] != labels[t_idx]:
                    split += 1
                    if example is None:
                        example = (m, j)
        rec[f2] = {'a_side_states': total_a, 'split_states': split,
                   'pool_orbits': len(reps)}
        if example and split:
            m, j = example
            i1 = sy.s.families['A5_a']['masks'].index(m)
            tm = tau_mask(sy, m)
            ti1 = sy.s.families['A5_b']['masks'].index(tm)
            tj = pos2[tau_mask(sy, fam2['masks'][j])]
            inv = invariants_k2(sy, 'A5_a', i1, f2, j)
            tinv = invariants_k2(sy, 'A5_b', ti1, f2, tj)
            probes = {}
            for pf in ('A5_a', 'b:A3+A1_b'):
                pm = sy.s.families[pf]['masks']
                probes[pf] = {
                    'R1_separates': detector_R(sy, [m, fam2['masks'][j]], pm, 1)
                                    != detector_R(sy, [tm, fam2['masks'][tj]], pm, 1),
                    'R2_separates': detector_R(sy, [m, fam2['masks'][j]], pm, 2)
                                    != detector_R(sy, [tm, fam2['masks'][tj]], pm, 2)}
            out['split_examples'].append({
                'system': 'D6', 'kind': 'k2_split_role',
                'families': ['A5_a', f2], 'sel': [i1, j],
                'tau_families': ['A5_b', f2], 'tau_sel': [ti1, tj],
                'masks_hex': [format(m, 'x'), format(fam2['masks'][j], 'x')],
                'tau_masks_hex': [format(tm, 'x'),
                                  format(fam2['masks'][tj], 'x')],
                'ladder_equal': {lv: inv[lv] == tinv[lv] for lv in LEVELS},
                'detector_probes': probes})
    out['systems']['D6']['k2_split_role_A5a'] = rec
    log('D6 k2 split-role per F:', {k: v['split_states'] for k, v in rec.items()})
    dump(out, 'chirality_results.json')
    return out

# ----------------------------------------------------------------- autcheck
def outer_reps(sy):
    """Root perms representing Aut(Phi)/W (identity included)."""
    reps = [list(range(sy.N))]
    if sy.s.outer_root_perm is not None:
        reps.append(list(sy.s.outer_root_perm))
    if sy.name == 'D4':
        # triality: permute outer diagram nodes {0,2,3}, fix center 1
        for p in itertools.permutations((0, 2, 3)):
            coord = [0, 1, 0, 0]
            coord[0], coord[2], coord[3] = p
            perm = []
            for r in sy.roots:
                w = [0] * 4
                for i in range(4):
                    w[coord[i]] = r[i]
                perm.append(sy.s.ridx[tuple(w)])
            if perm not in reps:
                reps.append(perm)
    return reps

def cmd_autcheck():
    """Are pooled collisions at strong levels explained by outer
    automorphisms (S' W-conjugate to gS, g in Aut reps)?  Unexplained =
    genuine invariant failure beyond chirality/triality."""
    out = {'systems': {}, 'unexplained_examples': []}
    levels = ['L4_step2', 'L5_projprof', 'L6_wl', 'L7_full',
              'Pmom_full', 'Emom4']
    for name in ('A5', 'A6', 'D4', 'D5', 'D6', 'E6'):
        sy = Sys(name)
        rows1, rows2, _ = build_rows(sy)
        reps_g = outer_reps(sy)
        fam_of_mask = {}
        for f in sy.family_names:
            for i, m in enumerate(sy.s.families[f]['masks']):
                fam_of_mask[m] = (f, i)
        label_cache = {}
        def orbit_label(fams_pair, sel_pair):
            key = tuple(fams_pair)
            if key not in label_cache:
                fam1, fam2 = (sy.s.families[key[0]], sy.s.families[key[1]])
                labels, _, _, _ = s015.orbit_labels_block(
                    [fam1['count'], fam2['count']],
                    [[fam1['gen_perms'][g], fam2['gen_perms'][g]]
                     for g in range(sy.rank)])
                label_cache[key] = labels
            fam2 = sy.s.families[key[1]]
            return int(label_cache[key][sel_pair[0] * fam2['count'] +
                                        sel_pair[1]])
        def explained(row_a, row_b):
            masks_a = [int(h, 16) for h in row_a['masks_hex']]
            for g in reps_g:
                gm = [permute_mask(m, g) for m in masks_a]
                loc = [fam_of_mask.get(m) for m in gm]
                if any(x is None for x in loc):
                    continue
                if [x[0] for x in loc] != row_b['families']:
                    continue
                if row_a['k'] == 1:
                    return True   # same family => same W-orbit
                if orbit_label(row_b['families'],
                               [x[1] for x in loc]) == \
                        orbit_label(row_b['families'], row_b['sel']):
                    return True
            return False
        rec = {'outer_reps': len(reps_g), 'levels': {}}
        for k, rows in ((1, rows1), (2, rows2)):
            for lv in levels:
                if lv not in rows[0]['inv']:
                    continue
                groups = collections.defaultdict(list)
                for idx, row in enumerate(rows):
                    groups[row['inv'][lv]].append(idx)
                pairs = expl = 0
                for gidx in groups.values():
                    for a, b in itertools.combinations(gidx, 2):
                        pairs += 1
                        if explained(rows[a], rows[b]):
                            expl += 1
                        elif len([e for e in out['unexplained_examples']
                                  if e['system'] == name and
                                  e['level'] == lv]) < 3:
                            out['unexplained_examples'].append(
                                dict(example_record(sy, rows, (a, b), lv,
                                                    'pooled_by_type'),
                                     system=name))
                rec['levels'].setdefault(lv, {})[f'k{k}'] = {
                    'pooled_collision_pairs': pairs,
                    'aut_explained_pairs': expl,
                    'unexplained_pairs': pairs - expl}
                log(name, lv, f'k{k}', 'pairs', pairs, 'aut-explained', expl,
                    'unexplained', pairs - expl)
        out['systems'][name] = rec
        dump(out, 'autcheck_results.json')
    return out

# --------------------------------------------------------------- frame bench
def encode_frame(sy, color, frame_idx):
    """E_w(S): sorted tuple of (color alpha, ((alpha, frame_i))_i)."""
    ips = sy.G[:, list(frame_idx)]
    return tuple(sorted((int(color[a]), tuple(int(x) for x in ips[a]))
                        for a in range(sy.N)))

def all_frames(sy):
    """W-orbit of ordered simple basis (root indices 0..r-1 in M015 root
    ordering? simple roots are unit coord vectors; find their indices)."""
    simples = tuple(sy.s.ridx[tuple(1 if i == j else 0
                                   for i in range(sy.rank))]
                    for j in range(sy.rank))
    seen = {simples}; front = [simples]
    while front:
        fr = front.pop()
        for g in sy.s.root_gens:
            q = tuple(g[i] for i in fr)
            if q not in seen:
                seen.add(q); front.append(q)
    return sorted(seen)

def sampled_frames(sy, count, rng):
    simples = tuple(sy.s.ridx[tuple(1 if i == j else 0
                                   for i in range(sy.rank))]
                    for j in range(sy.rank))
    frames = []
    for _ in range(count):
        fr = list(simples)
        for _ in range(60):
            g = sy.s.root_gens[rng.randrange(sy.rank)]
            fr = [g[i] for i in fr]
        frames.append(tuple(fr))
    return frames

def cmd_framebench():
    rng = random.Random(25025)
    out = {'caps': {k: CAPS[k] for k in ('frame_enumeration_cap_W',
                                         'frame_sample_count')},
           'systems': {}}
    for name in CAPS['framebench_systems']:
        sy = Sys(name, deep=False, boundary=False)  # frame cost needs no families beyond maximal
        W = sy.s.weyl
        # tuple: k subsystems = seeded members of largest maximal family
        fam_name = max(sy.s.maximal_names,
                       key=lambda f: sy.s.families[f]['count'])
        fam = sy.s.families[fam_name]
        rec = {'rank': sy.rank, 'roots': sy.N, 'weyl': W,
               'tuple_family': fam_name, 'by_k': {}}
        enumerate_frames = W <= CAPS['frame_enumeration_cap_W']
        frames = all_frames(sy) if enumerate_frames else \
            sampled_frames(sy, CAPS['frame_sample_count'], rng)
        rec['frames_enumerated'] = len(frames) if enumerate_frames else None
        rec['frames_sampled'] = None if enumerate_frames else len(frames)
        if enumerate_frames:
            assert len(frames) == W, (name, len(frames), W)
        for k in (2, 8, 32):
            masks = [fam['masks'][rng.randrange(fam['count'])]
                     for _ in range(k)]
            color = sy.color_of(masks)
            # per-frame encode time (median of 3 passes over <=2000 frames)
            probe = frames[:2000]
            times = []
            for _ in range(3):
                t0 = time.perf_counter()
                for fr in probe:
                    encode_frame(sy, color, fr)
                times.append((time.perf_counter() - t0) / len(probe))
            per_frame = sorted(times)[1]
            bits = sy.N * (k + 3 * sy.rank)
            entry = {'encoding_bits': bits,
                     'per_frame_encode_s_median': per_frame,
                     'naive_minframe_s_extrapolated': per_frame * W,
                     'frames': W}
            if enumerate_frames and k == 2:
                t0 = time.perf_counter()
                mn = min(encode_frame(sy, color, fr) for fr in frames)
                entry['naive_minframe_s_measured'] = time.perf_counter() - t0
                entry['minframe_sha256'] = hashlib.sha256(
                    repr(mn).encode()).hexdigest()
            rec['by_k'][str(k)] = entry
        out['systems'][name] = rec
        log(name, 'W', W, 'frames',
            'enumerated' if enumerate_frames else 'sampled',
            'k2 bits', rec['by_k']['2']['encoding_bits'],
            'per-frame us', round(rec['by_k']['2']
                                  ['per_frame_encode_s_median'] * 1e6, 1),
            'naive min-frame s (extrap)',
            round(rec['by_k']['2']['naive_minframe_s_extrapolated'], 3))
        dump(out, 'framebench_results.json')
    return out

if __name__ == '__main__':
    stages = sys.argv[1:] or ['selftest', 'exhaustive', 'chirality',
                              'autcheck', 'framebench']
    for st in stages:
        log('STAGE', st)
        {'selftest': cmd_selftest, 'exhaustive': cmd_exhaustive,
         'chirality': cmd_chirality, 'autcheck': cmd_autcheck,
         'framebench': cmd_framebench}[st]()
    log('DONE elapsed', round(time.time() - T0, 1))
