#!/usr/bin/env python3
"""Independent verifier, Mission 004 triple census. No shared code with
generator: roots by bounded lattice enumeration, families by orbit under
all 240 root reflections / A2 enumeration, a DIFFERENT fixed A8 block,
component classification by adjacency-bitmask BFS, cycle constancy by
level-mask popcounts, distinct-set orbits by independently written
byte-table BFS. Usage: verify_independent.py [certificate.json]"""
import json, sys
from itertools import product, combinations
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
cert = json.loads(Path(sys.argv[1] if len(sys.argv) > 1
                       else HERE / "certificate.json").read_text())
checks = []
def check(name, cond):
    checks.append((name, bool(cond)))
    if not cond:
        print("FAIL", name); sys.exit(1)

# roots: bounded enumeration of x2-scaled E8 lattice vectors of norm^2 8:
# all coords integral or all half-integral (x2: all even or all odd),
# coordinate sum divisible by 4 (x2 scaling of even-sum condition).
roots = []
for v in product(range(-2, 3), repeat=8):
    if sum(x * x for x in v) != 8: continue
    if len({x % 2 for x in v}) != 1: continue
    if sum(v) % 4 != 0: continue
    roots.append(v)
roots = sorted(roots)
check("240 roots", len(roots) == 240)
idx = {r: i for i, r in enumerate(roots)}
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
# NOTE: generator root ordering may differ; certificate root indices are
# in generator order. Rebuild generator order independently from its
# stated construction (integer roots then spinor, sorted) for witness checks.
groots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((2, -2), repeat=2):
        v = [0] * 8; v[i] = si; v[j] = sj; groots.append(tuple(v))
for s in product((1, -1), repeat=8):
    if s.count(-1) % 2 == 0: groots.append(s)
groots = sorted(set(groots))
check("root sets agree", groots == roots)

def refl_perm(a):
    out = []
    for r in roots:
        d = dot(r, a) // 4
        out.append(idx[tuple(r[k] - d * a[k] for k in range(8))])
    return tuple(out)
ALL_PERMS = [refl_perm(a) for a in roots]
def apply_perm(p, m):
    out = 0
    while m:
        lsb = m & -m; out |= 1 << p[lsb.bit_length() - 1]; m -= lsb
    return out
def closure_mask(simples):
    S = set(simples); q = deque(simples)
    while q:
        r = q.popleft()
        for a in simples:
            d = dot(r, a) // 4
            s = tuple(r[k] - d * a[k] for k in range(8))
            if s not in S: S.add(s); q.append(s)
    m = 0
    for r in S: m |= 1 << idx[r]
    return m
def family_orbit(canon_mask):
    seen = {canon_mask}; q = deque([canon_mask])
    while q:
        cur = q.popleft()
        for p in ALL_PERMS:
            nxt = apply_perm(p, cur)
            if nxt not in seen: seen.add(nxt); q.append(nxt)
    return sorted(seen)
A8S = [(-2,-2,0,0,0,0,0,0),(0,2,-2,0,0,0,0,0),(0,0,2,-2,0,0,0,0),
       (0,0,0,2,-2,0,0,0),(0,0,0,0,2,-2,0,0),(0,0,0,0,0,2,-2,0),
       (0,0,0,0,0,0,2,-2),(1,-1,-1,-1,-1,-1,-1,1)]
D8S = [tuple(2 if k == i else -2 if k == i + 1 else 0 for k in range(8))
       for i in range(7)] + [(0,0,0,0,0,0,2,2)]
A = family_orbit(closure_mask(A8S)); D = family_orbit(closure_mask(D8S))
check("A8 family 960x72", len(A) == 960 and {m.bit_count() for m in A} == {72})
check("D8 family 135x112", len(D) == 135 and {m.bit_count() for m in D} == {112})
# E6: orthogonal complement of each A2 (found via adjacent root pairs)
e6 = set(); a2count = set()
for i, a in enumerate(roots):
    for b in roots:
        if dot(a, b) == -4:
            cm = closure_mask([a, b])
            if cm.bit_count() == 6 and cm not in a2count:
                a2count.add(cm)
                em = 0
                for k, r in enumerate(roots):
                    if all(dot(r, roots[j]) == 0
                           for j in range(240) if (cm >> j) & 1):
                        em |= 1 << k
                e6.add(em)
E = sorted(e6)
check("E6 family 1120x72", len(E) == 1120 and {m.bit_count() for m in E} == {72}
      and len(a2count) == 1120)
check("family sizes cert", cert["family_sizes"] == {"A8": 960, "D8": 135, "E6": 1120})
check("total triples", cert["total_triples"] == 960 * 135 * 1120 == 145152000
      and cert["per_block_triples"] == 135 * 1120)

# adjacency bitmasks for component classification
adj = [0] * 240
for i, a in enumerate(roots):
    for j, b in enumerate(roots):
        if i != j and dot(a, b) != 0: adj[i] |= 1 << j
def pattern(m):
    unseen = m; sizes = []
    while unseen:
        seed = (unseen & -unseen).bit_length() - 1
        comp = 1 << seed; frontier = comp
        while frontier:
            nxt = 0; f = frontier
            while f:
                lsb = f & -f; nxt |= adj[lsb.bit_length() - 1]; f -= lsb
            frontier = nxt & unseen & ~comp
            comp |= frontier
        sizes.append(comp.bit_count()); unseen &= ~comp
    return tuple(sorted(sizes, reverse=True))
COMP = {2: "A1", 6: "A2", 12: "A3", 20: "A4", 30: "A5"}
def tname(pat): return "+".join(COMP[s] for s in pat)

# DIFFERENT fixed A8 block: the 500th in sorted order, not canonical
canon_gen = 0
for i in cert["canonical_a8_roots"]: canon_gen |= 1 << i
block_a = A[500]
check("different block", block_a != canon_gen and block_a in set(A))
hist = Counter(); joint = Counter(); distinct = Counter()
for d in D:
    ad = block_a & d
    for e in E:
        t = ad & e; pat = pattern(t)
        hist[pat] += 1; distinct[t] += 1
        joint[((ad.bit_count(), (block_a & e).bit_count(),
                (d & e).bit_count()), pat)] += 1
check("block total", sum(hist.values()) == 151200)
census = {c["type"]: c for c in cert["census"]}
check("10 types", len(census) == 10 and len(hist) == 10)
ok = True
for pat, n in hist.items():
    c = census.get(tname(pat))
    if not c or c["per_block"] != n or c["global"] != n * 960 \
       or c["roots"] != sum(pat) or c["pattern"] != list(pat): ok = False
check("census counts", ok)
check("census global sum", sum(c["global"] for c in cert["census"]) == 145152000)
# distinct in block + closure
dbp = Counter(pattern(t) for t in distinct)
ok = all(census[tname(p)]["distinct_in_block"] == n for p, n in dbp.items())
check("distinct in block", ok)
closed = True
for t in distinct:
    bits = [i for i in range(240) if (t >> i) & 1]
    for i in bits:
        for j in bits:
            d = dot(roots[i], roots[j]) // 4
            s = tuple(roots[i][k] - d * roots[j][k] for k in range(8))
            if not (t >> idx[s]) & 1: closed = False
check("distinct sets reflection-closed", closed)
# representative geometry: pattern, rank via Gram-matrix rank
def gram_rank(bits):
    rows = [[Fraction(dot(roots[i], roots[j])) for j in bits] for i in bits]
    r = 0
    for c in range(len(bits)):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        pv = rows[r][c]; rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
ok = True
for c in cert["census"]:
    rep = c["representative"]; bits = rep["roots"]
    m = 0
    for i in bits: m |= 1 << i
    if pattern(m) != tuple(c["pattern"]) or gram_rank(bits) != c["rank"] \
       or rep["rank"] != c["rank"] or len(bits) != c["roots"]: ok = False
    dc = Counter(dot(roots[i], roots[j]) for i in bits for j in bits)
    if {str(k): v for k, v in dc.items()} != rep["dot_census"]: ok = False
check("representatives geometry", ok)
# joint table
sig_types = {}
for (sig, pat), n in joint.items():
    sig_types.setdefault(sig, {})[tname(pat)] = n * 960
cert_joint = {tuple(map(int, k.split(","))): v
              for k, v in cert["joint_signature_type_global"].items()}
check("joint table", cert_joint == sig_types)
check("determination verdict",
      cert["pairwise_determines_triple"] is False
      and cert["total_signatures"] == len(sig_types)
      and cert["ambiguous_signatures"] ==
          sum(1 for v in sig_types.values() if len(v) > 1) > 0)
# counterexamples: verify witnesses directly
ok = len(cert["counterexamples"]) >= 1
for ce in cert["counterexamples"]:
    sig = tuple(ce["signature_AD_AE_DE_sizes"]); types = set()
    for ex in ce["examples"]:
        dm = em = 0
        for i in ex["d8_roots"]: dm |= 1 << i
        for i in ex["e6_roots"]: em |= 1 << i
        check_sig = ((canon_gen & dm).bit_count(),
                     (canon_gen & em).bit_count(), (dm & em).bit_count())
        t = canon_gen & dm & em
        troots = [i for i in range(240) if (t >> i) & 1]
        if check_sig != sig or troots != ex["triple_roots"] \
           or tname(pattern(t)) != ex["type"]: ok = False
        types.add(ex["type"])
    if len(types) < 2: ok = False
check("counterexample witnesses", ok)
# global distinct: orbit BFS (byte tables, independently written)
E8S = [(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0),(-2,2,0,0,0,0,0,0),
       (0,-2,2,0,0,0,0,0),(0,0,-2,2,0,0,0,0),(0,0,0,-2,2,0,0,0),
       (0,0,0,0,-2,2,0,0),(0,0,0,0,0,-2,2,0)]
simple_perms = [refl_perm(a) for a in E8S]
tab = np.zeros((8, 30, 256, 4), dtype=np.uint64)
for pi, p in enumerate(simple_perms):
    for pos in range(30):
        for v in range(256):
            ch = [0, 0, 0, 0]
            for k in range(8):
                if (v >> k) & 1 and pos * 8 + k < 240:
                    b = p[pos * 8 + k]; ch[b // 64] |= 1 << (b % 64)
            tab[pi, pos, v] = ch
def orbit_of(rep):
    seen = {rep}; frontier = [rep]
    while frontier:
        ba = np.array([np.frombuffer(m.to_bytes(30, 'little'), dtype=np.uint8)
                       for m in frontier])
        cand = []
        for pi in range(8):
            out = np.bitwise_or.reduce(tab[pi][np.arange(30)[None, :], ba], axis=1)
            for row in out:
                mm = int.from_bytes(row.tobytes(), 'little')
                if mm not in seen: seen.add(mm); cand.append(mm)
        frontier = cand
    return seen
ok = True
for c in cert["census"]:
    pat = tuple(c["pattern"])
    rep = next(t for t in distinct if pattern(t) == pat)
    orb = orbit_of(rep)
    block_sets = {t for t in distinct if pattern(t) == pat}
    if len(orb) != c["global_distinct"] or not block_sets <= orb \
       or c["global"] // c["global_distinct"] != c["triples_per_distinct"] \
       or c["global"] % c["global_distinct"] != 0: ok = False
check("global distinct orbits + coverage", ok)
# cycle operators via level masks (stdlib)
def partners(fam1, fam2, size):
    return [sum(1 << j for j, b in enumerate(fam2)
                if (a & b).bit_count() == size) for a in fam1]
P_AD = partners(A, D, 56); P_DE = partners(D, E, 40); P_EA = partners(E, A, 30)
# partner masks in transposed direction
def transpose(P, n2):
    T = [0] * n2
    for i, m in enumerate(P):
        while m:
            lsb = m & -m; T[lsb.bit_length() - 1] |= 1 << i; m -= lsb
    return T
P_DA = transpose(P_AD, 135); P_ED = transpose(P_DE, 1120); P_AE = transpose(P_EA, 960)
def cycle_coeffs(fam, step1, step2, step3_back, sizes):
    """C[i,j] = sum over paths i->x->y->j; step masks: i->x, x->y, j->y
    (back mask over y). Level-mask popcount evaluation, all pairs."""
    coeff = {}
    for i in range(len(fam)):
        weights = Counter()
        m = step1[i]
        while m:
            lsb = m & -m; x = lsb.bit_length() - 1; m -= lsb
            mm = step2[x]
            while mm:
                l2 = mm & -mm; weights[l2.bit_length() - 1] += 1; mm -= l2
        maxw = max(weights.values()) if weights else 0
        levels = []
        for k in range(1, maxw + 1):
            lm = 0
            for y, w in weights.items():
                if w >= k: lm |= 1 << y
            levels.append(lm)
        for j in range(len(fam)):
            v = sum((lm & step3_back[j]).bit_count() for lm in levels)
            s = (fam[i] & fam[j]).bit_count()
            if s in coeff:
                if coeff[s] != v: return None
            else: coeff[s] = v
    return [coeff[s] for s in sizes]
CYC = {"A8": (A, P_AD, P_DE, P_AE), "D8": (D, P_DE, P_EA, P_DA),
       "E6": (E, P_EA, P_AD, P_ED)}
ok = True
for name, (fam, s1, s2, s3) in CYC.items():
    info = cert["cycle_operators"][name]
    coeffs = cycle_coeffs(fam, s1, s2, s3, info["relation_sizes"])
    if coeffs != info["coefficients"]: ok = False; continue
    # eigenvalues recomputed from coefficients need eigenmatrix: verify
    # rank/nullity arithmetic and that nonzero eigenvalues are as claimed
    # via trace identities: sum mult*eig = trace = n*coeff_diag
    eig, mult = info["eigenvalues"], info["multiplicities"]
    if sum(mult) != len(fam): ok = False
    if sum(m * e for m, e in zip(mult, eig)) != len(fam) * coeffs[0]: ok = False
    if sum(m for m, e in zip(mult, eig) if e != 0) != info["rank"]: ok = False
    if info["rank"] + info["nullity"] != len(fam): ok = False
    # second moment: sum mult*eig^2 = sum_ij C_ij^2 = n * sum_r val_r coeff_r^2
    # valencies from relation sizes via pair counts
    pair_counts = Counter((a & b).bit_count() for a in fam for b in fam)
    val = [pair_counts[s] // len(fam) for s in info["relation_sizes"]]
    if sum(m * e * e for m, e in zip(mult, eig)) != \
       len(fam) * sum(v * c * c for v, c in zip(val, coeffs)): ok = False
check("cycle operators exhaustive + spectral moments", ok)
check("pairwise operator lemmas arithmetic",
      cert["pairwise_operators_named_lemmas"]["A8_D8_rank"] == 85
      and cert["pairwise_operators_named_lemmas"]["A8_E6_rank"] == 785
      and cert["pairwise_operators_named_lemmas"]["D8_E6_rank"] == 85)

passed = sum(1 for _, c in checks if c)
print(f"{passed}/{len(checks)} PASS")
sys.exit(0 if passed == len(checks) else 1)
