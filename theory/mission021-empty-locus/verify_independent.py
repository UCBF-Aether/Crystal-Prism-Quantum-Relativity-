#!/usr/bin/env python3
"""Mission 021 independent verifier. Brute-force Hist from definition;
no imports from theory/ or search/ arms."""
import itertools, json, pathlib, random
from collections import Counter, defaultdict
P = pathlib.Path(__file__).parent
fails = []
def check(name, cond):
    print(('PASS' if cond else 'FAIL'), name)
    if not cond: fails.append(name)

def hist(A, k):
    # A: set of patterns (ints, bit i = coordinate i). Per fiber d!=0,
    # multiset of v(e)=x[a^e]+x[b^e]-2[e=0]-2[e=d], b=a^d, ordered a!=b in A.
    x = [1 if a in A else 0 for a in range(1 << k)]
    fibers = defaultdict(Counter)
    for a in A:
        for b in A:
            if a == b: continue
            d = a ^ b
            v = tuple(x[a ^ e] + x[b ^ e] - (2 if e == 0 else 0) - (2 if e == d else 0)
                      for e in range(1 << k))
            fibers[d][v] += 1
    return tuple(sorted((d, tuple(sorted(c.items()))) for d, c in fibers.items()))

def margins(A, k):
    return tuple(sum(1 for a in A if (a >> i) & 1) for i in range(k))

def hat(A, k):
    return [sum(((-1) ** bin(chi & a).count('1')) for a in A) for chi in range(1 << k)]

def moment(A, k, E, psi):
    # M(E,psi) from Hist fibers directly.
    x = [1 if a in A else 0 for a in range(1 << k)]
    total = 0
    for a in A:
        for b in A:
            if a == b: continue
            d = a ^ b
            if any(bin(eta & d).count('1') % 2 for eta in E): continue
            v = [x[a ^ e] + x[b ^ e] - (2 if e == 0 else 0) - (2 if e == d else 0)
                 for e in range(1 << k)]
            prod = 1
            for eta in E:
                L = sum(((-1) ** bin(eta & e).count('1')) * v[e] for e in range(1 << k))
                assert L % 2 == 0
                prod *= L // 2
            total += ((-1) ** bin(psi & d).count('1')) * prod
    return total

# 1. Explicit length-4 bad-relation pair (THEORY021 section 5)
A = {6,7,10,11,12,13,14,15,17,19,21,22,25,26,28,30}
B = {3,5,6,7,10,12,14,15,17,22,25,26,27,28,29,30}
check('CE pair margins equal (8,10,10,10,8)', margins(A,5)==margins(B,5)==(8,10,10,10,8))
check('CE pair |hat| equal', [abs(v) for v in hat(A,5)]==[abs(v) for v in hat(B,5)])
check('CE pair Hist differ', hist(A,5)!=hist(B,5))
check('CE pair not translates', all({a^t for a in A}!=B for t in range(32)))
mA, mB = moment(A,5,[2,8],18), moment(B,5,[2,8],18)
prod = 1
for t in (2,8,18,24): prod *= hat(A,5)[t]
check(f'CE moment M=160 vs -96 diff=-prod (got {mA},{mB},prod {prod})',
      (mA,mB)==(160,-96) and mB-mA==-prod)
check('CE shifted hats 16,26 vanish', hat(A,5)[16]==0 and hat(A,5)[26]==0)

# 2. Exhaustive k=4, N=8 (all-half margins possible): Hist classes = translates
groups = defaultdict(list)
for comb in itertools.combinations(range(16), 8):
    S = set(comb)
    groups[hist(S,4)].append(S)
bad = 0
for members in groups.values():
    base = members[0]
    for S in members:
        if all({a^t for a in base} != S for t in range(16)): bad += 1
check(f'k=4 N=8 exhaustive: {sum(len(v) for v in groups.values())} tables, '
      f'{len(groups)} Hist classes, non-translate collisions {bad}', bad==0)

# 3. Random binary tables k=6,7 half margins: Hist equal exactly for flips
rng = random.Random(6091)
ok = True; trials = 0
for k in (6,7):
    for _ in range(25):
        # random table with coordinate 0 exactly half: choose half of each side
        side0 = list(range(0,1<<k,2)); side1 = list(range(1,1<<k,2))
        n = rng.choice([8,12,16])
        A = set(rng.sample(side0,n//2)) | set(rng.sample(side1,n//2))
        hA = hist(A,k)
        for t in range(1<<k):
            trials += 1
            if hist({a^t for a in A},k) != hA: ok = False
        # random same-margin-ish perturbation: swap two patterns, Hist must differ
        # unless result is a translate (checked explicitly)
        for _ in range(10):
            a = rng.choice(sorted(A)); b = rng.randrange(1<<k)
            if b in A: continue
            C = (A-{a})|{b}
            if margins(C,k)==margins(A,k) and hist(C,k)==hA and \
               all({x^t for x in A}!=C for t in range(1<<k)):
                ok = False
check(f'random half-margin k=6,7 flips Hist-invariant + no swap collision ({trials} flips)', ok)

# 4. Search summary consistency
summ = json.loads((P/'search/SUMMARY021.json').read_text())
coll = json.loads((P/'search/collisions.json').read_text())
check('search collisions.json empty', coll==[])
check('search summary total collisions 0', summ.get('total_collisions',0)==0 or
      'TOTAL collisions=0' in (P/'search/SUMMARY021.log').read_text())

print(f"{'ALL PASS' if not fails else 'FAILURES: '+str(fails)}")
raise SystemExit(1 if fails else 0)
