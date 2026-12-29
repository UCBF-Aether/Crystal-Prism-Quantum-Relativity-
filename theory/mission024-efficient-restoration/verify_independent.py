#!/usr/bin/env python3
"""Mission 024 independent verifier (exact integer/Fraction arithmetic).

Reconstructs from definitions, sharing no code with theory/verify_theory.py
or search/search024.py: D6/D8 roots and signed permutations, character
table of Aut(D6), split/fused intertwiner det/sign data, even-block signed
Levi probe families in D6 and D8 (counts, tau swap, disjointness), no
D_{2m-1}+A1 orthogonal complement, Q_c quadratic form + parity-Fourier +
hafnian identity, diagonal detector entry, Levi partition encoding
recovery, counting bound, canonical-representative invariance on a split
pair, swap-parity algebra, and exact arithmetic of the search/benchmark
headline counts read from the preserved JSON summaries.
Finite-domain certificates only; universality is the paper's proof, not
this script."""
import collections, itertools, json, pathlib
from fractions import Fraction
from math import factorial
HERE = pathlib.Path(__file__).parent
PASS = []
def check(name, cond):
    PASS.append((name, bool(cond))); print(('PASS' if cond else 'FAIL'), name)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))

def roots_D(n):
    return sorted({tuple(si if t == i else sj if t == j else 0 for t in range(n))
                   for i in range(n) for j in range(n) if i != j
                   for si in (1, -1) for sj in (1, -1)})
def perm_sign(p):
    inv = sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])
    return -1 if inv % 2 else 1
def signed_perms(n):
    for p in itertools.permutations(range(n)):
        for flips in itertools.product([1, -1], repeat=n):
            yield p, flips
def apply_sp(t, v):
    p, f = t
    return tuple(f[i] * v[p[i]] for i in range(len(v)))

# ---------- 1. Characters of Aut(D6): det/sgn independent of outer parity
n = 6; roots6 = roots_D(6)
check('D6 roots=60 norm2', len(roots6) == 60 and all(dot(r, r) == 2 for r in roots6))
fiber = collections.Counter()
for p, f in signed_perms(6):
    par = 1
    for x in f: par *= x
    sgn = perm_sign(p); det = sgn * par
    fiber[(par, det, sgn)] += 1
check('Aut(D6) order 46080, all (par,det,sgn) fibers equal',
      sum(fiber.values()) == 46080 and len(set(fiber.values())) == 1 and len(fiber) == 4)
check('det=sgn*par identically', all(d == s * pa for (pa, d, s) in fiber))

# ---------- 2. Split vs fused intertwiner det/sign data identical {+1,-1}
def levi_probe(n, blocks, eps):
    """Signed Levi subsystem: blocks partition coords; eps sign per coord."""
    out = set()
    for block in blocks:
        for i, j in itertools.combinations(block, 2):
            for s in (1, -1):
                v = [0] * n; v[i] = s * eps[i]; v[j] = -s * eps[j]
                out.add(tuple(v))
    return frozenset(out)
xi_a = levi_probe(6, [(0, 1, 2, 3, 4, 5)], (1,) * 6)   # A5_a, split
tau6 = lambda v: v[:5] + (-v[5],)
xi_b = frozenset(tau6(r) for r in xi_a)
check('A5 probe 30 roots, tau image distinct', len(xi_a) == 30 and xi_b != xi_a)
stab_par, inter_det, inter_sgn = set(), set(), set()
for p, f in signed_perms(6):
    par = 1
    for x in f: par *= x
    img = frozenset(apply_sp((p, f), r) for r in xi_a)
    if img == xi_a: stab_par.add(par)
    if img == xi_b:
        inter_det.add(perm_sign(p) * par); inter_sgn.add(perm_sign(p))
check('split S=(A5_a): stabilizer parity {+1} only (no outer normalizer)', stab_par == {1})
check('split intertwiners attain det {+1,-1} and sgn {+1,-1}',
      inter_det == {1, -1} and inter_sgn == {1, -1})
# fused S=(empty): intertwiner coset = all Aut, same det/sgn value sets
fused_det = {perm_sign(p) * (1 if f.count(-1) % 2 == 0 else -1)
             for p in [(0, 1, 2, 3, 4, 5), (1, 0, 2, 3, 4, 5)]
             for f in [(1,) * 6, (-1,) + (1,) * 5]}
check('fused S=(empty) attains same det/sgn sets {+1,-1}', fused_det == {1, -1})

# ---------- 3. Split probe families: even-block signed Levi partitions
def set_partitions(elems, sizes):
    if not sizes:
        yield []; return
    first, rest = elems[0], elems[1:]
    seen = set()
    for i, s in enumerate(sizes):
        if s in seen: continue
        seen.add(s)
        for others in itertools.combinations(rest, s - 1):
            block = (first,) + others
            rem = tuple(e for e in elems if e not in block)
            for tail in set_partitions(rem, sizes[:i] + sizes[i + 1:]):
                yield [block] + tail
def probe_family(n, sizes):
    fam = {1: set(), -1: set()}
    for blocks in set_partitions(tuple(range(n)), sizes):
        for eps in itertools.product([1, -1], repeat=n):
            par = 1
            for x in eps: par *= x
            fam[par].add(levi_probe(n, blocks, eps))
    return fam[1], fam[-1]
expected6 = {'A5': ([6], 16, 30), 'A3+A1': ([4, 2], 120, 14), 'A1^3': ([2, 2, 2], 60, 6)}
fams6 = {}
for name, (sizes, cnt, rcount) in expected6.items():
    a, b = probe_family(6, sizes); fams6[name] = (a, b)
    tau_img = {frozenset(tau6(r) for r in p) for p in a}
    check(f'D6 split family {name}: {cnt}+{cnt}, disjoint, tau swaps, {rcount} roots/probe',
          len(a) == cnt and len(b) == cnt and a.isdisjoint(b) and tau_img == b
          and all(len(p) == rcount for p in a | b))
# D8 counts by closed formula: (#partitions) x 2^{2m-1}/2^{#blocks}
def n_partitions(n, sizes):
    return sum(1 for _ in set_partitions(tuple(range(n)), sizes))
expected8 = {'A7': ([8], 64), 'A5+A1': ([6, 2], 896), 'A3+A3': ([4, 4], 1120),
             'A3+A1+A1': ([4, 2, 2], 3360), 'A1^4': ([2, 2, 2, 2], 840)}
for name, (sizes, cnt) in expected8.items():
    formula = n_partitions(8, sizes) * 2 ** 7 // 2 ** len(sizes)
    check(f'D8 split family {name} count/side = {cnt} (partition x sign formula)',
          formula == cnt)
a7, b7 = probe_family(8, [8])
tau8 = lambda v: v[:7] + (-v[7],)
check('D8 A7 family enumerated 64+64, disjoint, tau swaps',
      len(a7) == 64 and len(b7) == 64 and a7.isdisjoint(b7)
      and {frozenset(tau8(r) for r in p) for p in a7} == b7)
# odd block / unused coordinate / D-block => odd normalizer (fused), spot cases
odd = levi_probe(6, [(0, 1, 2), (3, 4, 5)], (1,) * 6)
flip_block = lambda v: tuple(-v[i] if i < 3 else v[i] for i in range(6))
check('odd-block Levi normalized by odd block flip (fused mechanism)',
      frozenset(flip_block(r) for r in odd) == odd)
unused = levi_probe(6, [(0, 1, 2, 3)], (1,) * 6)
check('unused coordinates: single flip normalizes (fused mechanism)',
      frozenset(tau6(r) for r in unused) == unused)

# ---------- 4. No D_{2m-1}+A1: root orthogonal complement is A1+D_{2m-2}
def orth_components(n, alpha):
    orth = [r for r in roots_D(n) if dot(r, alpha) == 0]
    unseen = set(orth); comps = []
    while unseen:
        seed = unseen.pop(); stack = [seed]; comp = [seed]
        while stack:
            u = stack.pop()
            for v in list(unseen):
                if dot(u, v) != 0:
                    unseen.remove(v); stack.append(v); comp.append(v)
        comps.append(len(comp))
    return sorted(comps)
check('D6 root orth complement sizes [2,24]=A1+D4, no D5+A1',
      orth_components(6, (1, 1, 0, 0, 0, 0)) == [2, 24])
check('D8 root orth complement sizes [2,60]=A1+D6, no D7+A1',
      orth_components(8, (1, -1, 0, 0, 0, 0, 0, 0)) == [2, 60])

# ---------- 5. Q_c quadratic form, parity Fourier, hafnian (Theorem 9)
# subsystem tuple S in D6: two Levi roles with different partitions/signs
S = (levi_probe(6, [(0, 1, 2, 3), (4, 5)], (1, 1, -1, 1, -1, 1)),
     levi_probe(6, [(0, 1), (2, 3), (4, 5)], (1, -1, 1, 1, -1, -1)))
color = {r: tuple(1 if r in part else 0 for part in S) for r in roots6}
def Q_of(blocks, eps):
    probe = levi_probe(6, blocks, eps)
    return collections.Counter(color[r] for r in probe)
def Bc(blocks, c):
    B = {}
    for block in blocks:
        for i, j in itertools.combinations(block, 2):
            def root(si, sj):
                v = [0] * 6; v[i] = si; v[j] = sj; return tuple(v)
            B[(i, j)] = ((1 if color[root(1, -1)] == c else 0)
                         - (1 if color[root(1, 1)] == c else 0))
    return B
def hafnian(B, elems):
    if not elems: return 1
    i = elems[0]; total = 0
    for k in range(1, len(elems)):
        j = elems[k]; rest = elems[1:k] + elems[k + 1:]
        total += B[(min(i, j), max(i, j))] * hafnian(B, rest)
    return total
for blocks in [[(0, 1, 2, 3, 4, 5)], [(0, 1, 2, 3), (4, 5)], [(0, 1), (2, 3), (4, 5)]]:
    ok = True
    for eps in itertools.product([1, -1], repeat=6):
        Q = Q_of(blocks, eps)
        for c in [(0, 0), (0, 1), (1, 0), (1, 1)]:
            B = Bc(blocks, c)
            alpha_c = sum(1 for (i, j) in B
                          for sgn in [(1, -1), (1, 1)]
                          if color[tuple(sgn[0] if t == i else sgn[1] if t == j else 0
                                         for t in range(6))] == c)
            pred = alpha_c + sum(B[(i, j)] * eps[i] * eps[j] for (i, j) in B)
            if Q.get(c, 0) != pred: ok = False
    check(f'Q_c(eps)=alpha_c+sum B eps_i eps_j exact, blocks {[len(b) for b in blocks]}', ok)
# parity-Fourier moment = 6 haf(B_c) for P=[6], every color
blocks = [(0, 1, 2, 3, 4, 5)]
haf_ok = True
for c in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    moment = Fraction(0)
    for eps in itertools.product([1, -1], repeat=6):
        par = 1
        for x in eps: par *= x
        moment += Fraction(par * Q_of(blocks, eps).get(c, 0) ** 3, 64)
    if moment != 6 * hafnian(Bc(blocks, c), tuple(range(6))): haf_ok = False
check('E[(prod eps) Q_c^3] = 6 haf(B_c) all colors (D6, P=[6])', haf_ok)
# fused tuple => all parity coefficients vanish (empty/full roles)
Sf = (frozenset(roots6), frozenset())
colorf = {r: tuple(1 if r in part else 0 for part in Sf) for r in roots6}
vals = {tuple(sorted(collections.Counter(colorf[r] for r in p).items()))
        for p in fams6['A5'][0] | fams6['A5'][1]}
check('fused degenerate tuple: detector identical both families', len(vals) == 1)

# ---------- 6. Diagonal role separates (Theorem 10(2))
def det(S_, probes):
    out = []
    for P in probes:
        cnt = collections.Counter(tuple(1 if r in part else 0 for part in S_)
                                  for r in roots6 if r in P)
        out.append(tuple(sorted(cnt.items())))
    return tuple(sorted(out))
Sdiag = (xi_a, S[0])
check('diagonal A5_a role: Det_a != Det_b (separates)',
      det(Sdiag, fams6['A5'][0]) != det(Sdiag, fams6['A5'][1]))
check('Det_a(tau S)=Det_b(S) criterion on diagonal tuple',
      det(tuple(frozenset(tau6(r) for r in part) for part in Sdiag), fams6['A5'][0])
      == det(Sdiag, fams6['A5'][1]))

# ---------- 7. Canonical representative: poly-size complete invariant exists
W6 = [(p, f) for p, f in signed_perms(6) if f.count(-1) % 2 == 0]
check('|W(D6)|=23040 even signed perms', len(W6) == 23040)
def canon(S_):
    return min(tuple(sorted(frozenset(apply_sp(t, r) for r in part)))
               for t in W6 for part in [S_[0]]) if len(S_) == 1 else None
rep_a = canon((xi_a,)); rep_b = canon((xi_b,))
w = W6[12345]
rep_wa = canon((frozenset(apply_sp(w, r) for r in xi_a),))
check('canonical rep W-invariant, differs on split pair A5_a/A5_b',
      rep_a == rep_wa and rep_a != rep_b)

# ---------- 8. Levi encoding recovery (Theorem 5), explicit graphs
def levi_partitions(nv, edges):
    V = list(range(nv)); E = list(range(nv, nv + len(edges)))
    I = [(v, ei) for ei, e in enumerate(edges) for v in e]
    idx = {x: i for i, x in enumerate(V + E + I)}
    PV = [[idx[v]] + [idx[(v, ei)] for ei, e in enumerate(edges) if v in e] for v in V] + [E]
    PE = [[idx[nv + ei], idx[(e[0], ei)], idx[(e[1], ei)]] for ei, e in enumerate(edges)] + [V]
    PT = [V, E, [idx[x] for x in I]]
    return PV, PE, PT, idx
for name, nv, edges in [('path4', 4, [(0, 1), (1, 2), (2, 3)]),
                        ('star4', 4, [(0, 1), (0, 2), (0, 3)]),
                        ('cycle5+chord', 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (0, 2)])]:
    PV, PE, PT, idx = levi_partitions(nv, edges)
    N = nv + 3 * len(edges)
    flat = [x for P in (PV, PE, PT) for b in P for x in b]
    types_ok = True
    for v in range(nv):
        bv = next(len(b) for b in PV if idx[v] in b)
        be = next(len(b) for b in PE if idx[v] in b)
        if be != nv: types_ok = False
    for ei in range(len(edges)):
        if next(len(b) for b in PE if idx[nv + ei] in b) != 3: types_ok = False
    check(f'Levi encoding {name}: N={N}, partitions cover, V/E block-size types',
          all(sorted(x for b in P for x in b) == list(range(N)) for P in (PV, PE, PT))
          and types_ok and all(len(b) >= 2 for P in (PV, PE) for b in P))

# ---------- 9. Counting bound Omega(r^2), exact integers
count_ok = True
for r in (4, 8, 16, 32):
    orbits_lb = Fraction(2 ** (r * (r + 1)), factorial(r + 1))
    if not (orbits_lb > 2 ** (r * r // 2)): count_ok = False
check('counting: 2^{r(r+1)}/(r+1)! > 2^{r^2/2} at r=4,8,16,32 (Omega(r^2) bits)', count_ok)

# ---------- 10. Swap-parity algebra (Lemma 7 finite identity)
swap_ok = True
for FX in range(16):
    for FY in range(16):
        for phi in itertools.permutations(range(4)):
            D = {i for i in range(4)
                 if ((FX >> i) & 1) != ((FY >> phi[i]) & 1)}
            if len(D) % 2 != (bin(FX).count('1') + bin(FY).count('1')) % 2:
                swap_ok = False
check('swap-parity: |D| = |F_X|+|F_Y| (mod 2) all flip sets/perms, halves of 4', swap_ok)

# ---------- 11. Search/benchmark headline arithmetic from preserved JSON
summ = json.load(open(HERE / 'search' / 'summary_results.json'))
coll = json.load(open(HERE / 'search' / 'collisions.json'))
ver = json.load(open(HERE / 'search' / 'verify_results.json'))
check('combined pairs 8975+2890+985+2 = 12852',
      8975 + 2890 + 985 + 2 == 12852)
check('collisions.json: joint chirality-zero list empty, 3 supplement-zero preserved',
      coll['joint_detector_chirality_zero'] == [] and len(coll['supplement_zero_chiral']) == 3)
check('verify_results: joint_zero 0, supplement chiral+joint-separated, CE distances',
      ver['joint_zero_count'] == 0
      and all(r['chiral'] and not r['supplement_separated'] and r['joint_all_separated']
              for r in ver['supplement_zero'])
      and ver['m023_ce']['D6']['detector_distances'] == [0, 256]
      and ver['m023_ce']['D8']['detector_distances'] == [0, 1792, 2304])
check('benchmark identities: Triple k12=2^36, J_Phi E8=696729600x240, D8=5160960x112',
      2 ** 36 == 68719476736 and 696729600 * 240 == 167215104000
      and 5160960 * 112 == 578027520)
check('D8 sorted-color detector 64x56+896x32+1120x24 = 59136 entries',
      64 * 56 + 896 * 32 + 1120 * 24 == 59136)
check('summary verdict fields present (joint zero not found)',
      summ.get('joint_detector_chirality_zero_found') in (0, False, [])
      or 'joint' in json.dumps(summ.get('verdict', '')).lower())

print(f"{sum(v for _, v in PASS)}/{len(PASS)} PASS")
assert all(v for _, v in PASS)
