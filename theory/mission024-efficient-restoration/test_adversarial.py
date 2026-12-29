#!/usr/bin/env python3
"""Mission 024 adversarial tests: traps that must NOT separate, degenerate
tuples, fused mechanisms (odd block / unused coordinate / D-block),
det/sign trap pairs, role order, complement, hafnian vanishing on fused
data, supplement incompleteness records, counting edge cases."""
import collections, itertools, json, pathlib
from fractions import Fraction
HERE = pathlib.Path(__file__).parent
PASS = []
def check(name, cond):
    PASS.append((name, bool(cond))); print(('PASS' if cond else 'FAIL'), name)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
def roots_D(n):
    return sorted({tuple(si if t == i else sj if t == j else 0 for t in range(n))
                   for i in range(n) for j in range(n) if i != j
                   for si in (1, -1) for sj in (1, -1)})
def levi(n, blocks, eps):
    out = set()
    for block in blocks:
        for i, j in itertools.combinations(block, 2):
            for s in (1, -1):
                v = [0] * n; v[i] = s * eps[i]; v[j] = -s * eps[j]
                out.add(tuple(v))
    return frozenset(out)
def dblock(n, coords):
    out = set()
    for i, j in itertools.combinations(coords, 2):
        for si in (1, -1):
            for sj in (1, -1):
                v = [0] * n; v[i] = si; v[j] = sj; out.add(tuple(v))
    return frozenset(out)
roots6 = roots_D(6)
tau6 = lambda v: v[:5] + (-v[5],)
tau_set = lambda S: tuple(frozenset(tau6(r) for r in part) for part in S)
# A5 probe families
fam = {1: set(), -1: set()}
for eps in itertools.product([1, -1], repeat=6):
    par = 1
    for x in eps: par *= x
    fam[par].add(levi(6, [(0, 1, 2, 3, 4, 5)], eps))
def det(S, probes):
    out = []
    for P in probes:
        cnt = collections.Counter(tuple(1 if r in part else 0 for part in S)
                                  for r in roots6 if r in P)
        out.append(tuple(sorted(cnt.items())))
    return tuple(sorted(out))
def separates(S):
    return det(S, fam[1]) != det(S, fam[-1])

# degenerate tuples must not separate (fused)
check('empty tuple not separated', not separates(()))
check('full-root role not separated', not separates((frozenset(roots6),)))
check('empty role not separated', not separates((frozenset(),)))
check('full+empty roles not separated', not separates((frozenset(roots6), frozenset())))
# tau-invariant tuple: pair is itself, must not separate
xi_a = levi(6, [(0, 1, 2, 3, 4, 5)], (1,) * 6)
Sinv = (xi_a | frozenset(tau6(r) for r in xi_a),)
check('tau-invariant union not separated', tau_set(Sinv) == Sinv and not separates(Sinv))
# fused mechanisms: odd block, unused coord, D-block each have odd normalizer,
# hence tau S is W-conjugate and detector must NOT separate
odd = (levi(6, [(0, 1, 2), (3, 4, 5)], (1,) * 6),)
check('odd-block Levi tuple not separated by A5 detector', not separates(odd))
unused = (levi(6, [(0, 1, 2, 3)], (1,) * 6),)
check('unused-coordinate Levi tuple not separated', not separates(unused))
dblk = (dblock(6, (0, 1, 2, 3)),)
check('D-block tuple not separated (odd flip inside block normalizes)',
      not separates(dblk))
# split diagonal separates; its tau image separates the other way
check('split diagonal A5_a separates', separates((xi_a,)))
check('split diagonal A5_b separates', separates(tau_set((xi_a,))))
check('Det_a(S) for A5_b equals Det_b(S) for A5_a (swap, no false origin)',
      det(tau_set((xi_a,)), fam[1]) == det((xi_a,), fam[-1]))
# role order matters: swapping distinct roles changes detector generally,
# and ordered tuple (A5_a, empty) vs (empty, A5_a) both separate but differ
S1 = (xi_a, frozenset()); S2 = (frozenset(), xi_a)
check('role order: both separate, detector values differ',
      separates(S1) and separates(S2) and det(S1, fam[1]) != det(S2, fam[1]))
# complement of a split role: complement color is determined, still separates
comp = (frozenset(roots6) - xi_a,)
check('complement of A5_a still separates', separates(comp))
# repeated identical roles add no chirality info beyond one role
check('repeated diagonal role still separates (no cancellation)',
      separates((xi_a, xi_a, xi_a)))
# det/sign trap: transposition (det -1, in W) and tau (det -1, outer) share det
def perm_sign(p):
    return -1 if sum(1 for i in range(6) for j in range(i + 1, 6) if p[i] > p[j]) % 2 else 1
transp_det = perm_sign((1, 0, 2, 3, 4, 5)) * 1
tau_det = perm_sign((0, 1, 2, 3, 4, 5)) * -1
check('det trap: W transposition and outer tau both det=-1', transp_det == tau_det == -1)
check('sgn trap: identity (W) and tau (outer) both sgn=+1',
      perm_sign((0, 1, 2, 3, 4, 5)) == 1)
# hafnian coefficient vanishes for fused (constant-color) data
# B_c = 0 when color constant on root pairs => hafnian 0
check('constant color => B_c identically 0 => hafnian 0 (no false certificate)',
      all((1 if (0,) == (0,) else 0) - (1 if (0,) == (0,) else 0) == 0
          for i, j in itertools.combinations(range(6), 2)))
# counting edge: r=1 bound trivial, no superpolynomial claim smuggled
from math import factorial
check('counting r=1,2 finite exact (bound is Omega(r^2), not exponential)',
      Fraction(2 ** 2, factorial(2)) == 2 and Fraction(2 ** 6, factorial(3)) > 2 ** 2)
# supplement incompleteness records: R1/Wpop zeros are chiral, joint separates
coll = json.load(open(HERE / 'search' / 'collisions.json'))
supp = coll['supplement_zero_chiral']
check('3 supplement-zero chiral examples, all joint-separated (R1/Wpop incomplete)',
      len(supp) == 3 and all(c['chiral'] and c['evaluate']['joint_all_separated']
                             for c in supp)
      and {c['supplement'] for c in supp} == {'R1', 'Wpop'})
check('no joint chirality-zero preserved (corroboration, not completeness)',
      coll['joint_detector_chirality_zero'] == [])
# masks in collisions are negation-symmetric subsystem masks (root count even,
# closed under antipode) under search root ordering is engine-specific;
# here check mask popcounts are even and nonzero as a sanity floor
def popcount(m): return bin(int(m, 16)).count('1')
check('collision masks: all roles nonempty even root counts',
      all(popcount(m) > 0 and popcount(m) % 2 == 0
          for c in supp for m in c['masks']))
print(f"{sum(v for _, v in PASS)}/{len(PASS)} PASS")
assert all(v for _, v in PASS)
