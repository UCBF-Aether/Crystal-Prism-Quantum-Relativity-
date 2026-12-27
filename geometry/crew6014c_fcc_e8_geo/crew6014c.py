#!/usr/bin/env python3
"""Crew 6014C: FCC/E8 joint geometry -- projection crystal alignment, exact search.

Builds on Crew 6013A (E8 phi-projection 240 roots -> 137 positions, 12 shells)
and Crew 6013C (FCC shells / cuboctahedron NN / BCC dual). Conventions identical:
E8 roots x2 integers; projection p_k=(x_k+phi*x_{k+4})/sqrt(2+phi), k=0,1,2,
x=root/2. Direction work uses unnormalized exact Q(phi) numerators (positive
scalar dropped). FCC points (i,j,k)/2 with i+j+k even, a=1.

Every equality/count/coincidence claim is exact arithmetic in Q(phi)
(Fraction pairs a+b*phi, phi^2=phi+1). Floats are used only as a candidate
prefilter in the alignment search, with the cos^2 gap printed; every claimed
coincidence is exact-verified, and best frames are fully exact-rescored with
no float prefilter. Stdlib only. Prior art credited in REPORT.md.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
import itertools as it, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
PHI = (1 + math.sqrt(5)) / 2

# ---------- exact Q(phi) arithmetic: element = (a, b) meaning a + b*phi ----------
def qadd(x, y): return (x[0] + y[0], x[1] + y[1])
def qneg(x): return (-x[0], -x[1])
def qmul(x, y):  # phi^2 = phi + 1
    return (x[0]*y[0] + x[1]*y[1], x[0]*y[1] + x[1]*y[0] + x[1]*y[1])
def qscale(x, s): return (x[0]*s, x[1]*s)
def qdiv(x, y):  # norm N(a+b phi) = a^2 + a b - b^2 ; conjugate a + b(1-phi)
    n = y[0]*y[0] + y[0]*y[1] - y[1]*y[1]
    assert n != 0
    conj = (y[0] + y[1], -y[1])
    z = qmul(x, conj)
    return (z[0]/n, z[1]/n)
def qsign(x):
    """Exact sign of a+b*phi = (a+b/2) + (b/2)*sqrt5."""
    A, B = x[0] + x[1]/2, x[1]/2
    if B == 0: return (A > 0) - (A < 0)
    if A == 0: return (B > 0) - (B < 0)
    if (A > 0) == (B > 0): return 1 if A > 0 else -1
    c = (A*A > 5*B*B) - (A*A < 5*B*B)
    return c if A > 0 else -c
def qfloat(x): return float(x[0] + x[1]*PHI)
Q0, Q1 = (F(0), F(0)), (F(1), F(0))
def qrat(r): return (F(r), F(0))

def vdot(p, q):
    s = Q0
    for a, b in zip(p, q): s = qadd(s, qmul(a, b))
    return s
def vnorm2(p): return vdot(p, p)
def cos2(p, q): return qdiv(qmul(vdot(p, q), vdot(p, q)), qmul(vnorm2(p), vnorm2(q)))
def spectrum(vecs):
    return Counter(cos2(vecs[i], vecs[j])
                   for i in range(len(vecs)) for j in range(i+1, len(vecs)))

# ---------- E8 roots and phi-projection (Crew 6013A conventions) ----------
roots = []
for i, j in it.combinations(range(8), 2):
    for si, sj in it.product((2, -2), repeat=2):
        v = [0]*8; v[i], v[j] = si, sj; roots.append(tuple(v))
spinor_start = len(roots)
roots += [s for s in it.product((1, -1), repeat=8) if sum(x < 0 for x in s) % 2 == 0]
assert len(roots) == len(set(roots)) == 240 and spinor_start == 112
assert all(sum(x*x for x in r) == 8 for r in roots)
is_spinor = [i >= 112 for i in range(240)]

def proj(r):  # exact unnormalized position, coords in Q(phi)
    return tuple((F(r[k], 2), F(r[k+4], 2)) for k in range(3))

pos = defaultdict(list)
for i, r in enumerate(roots): pos[proj(r)].append(i)
assert len(pos) == 137
positions = list(pos)
origin = (Q0, Q0, Q0)
assert origin in pos and len(pos[origin]) == 4
nonzero = [p for p in positions if p != origin]
assert len(nonzero) == 136

# shells by exact squared radius (unnormalized numerator; same grouping as 6013A)
shell_keys = sorted({vnorm2(p) for p in positions}, key=qfloat)
assert len(shell_keys) == 12
shell_of = {k: i for i, k in enumerate(shell_keys)}
def shell(p): return shell_of[vnorm2(p)]
shell_pos = [sorted([p for p in positions if shell(p) == s]) for s in range(12)]
assert [len(x) for x in shell_pos] == [1, 8, 6, 6, 24, 12, 6, 24, 24, 8, 12, 6]

# antipodal direction lines: canonical representative, first nonzero coord > 0
def canon(p):
    for c in p:
        s = qsign(c)
        if s > 0: return p
        if s < 0: return tuple(qneg(x) for x in p)
    return p
lines = sorted({canon(p) for p in nonzero})
assert len(lines) == 68
line_shell = [shell(p) for p in lines]
def unit_float(p):
    v = [qfloat(c) for c in p]; n = math.sqrt(sum(x*x for x in v))
    return tuple(x/n for x in v)
line_unit = [unit_float(p) for p in lines]

results = {}

# ---------- Leg 1: SECTION -- FCC (D3) inside E8 before projection ----------
sec_counts, sec_spectra = [], []
for triple in it.combinations(range(8), 3):
    inside = [r for r in roots if all(r[i] == 0 for i in range(8) if i not in triple)]
    sec_counts.append(len(inside))
    assert all(not is_spinor[roots.index(r)] for r in inside)
    # dot spectrum of the 12 section roots (8D integer dots, |r|^2=8 scaled)
    spec = Counter(F(sum(a*b for a, b in zip(inside[i], inside[j]))**2, 64)
                   for i in range(len(inside)) for j in range(i+1, len(inside)))
    sec_spectra.append(spec)
assert sec_counts == [12]*56
assert len({tuple(sorted(s.items())) for s in sec_spectra}) == 1
# incidence census, second method
inc = Counter()
for i, r in enumerate(roots):
    sup = {k for k in range(8) if r[k] != 0}
    n = sum(1 for t in it.combinations(range(8), 3) if sup <= set(t))
    inc[(is_spinor[i], n)] += 1
assert inc == Counter({(False, 6): 112, (True, 0): 128}), inc
assert 56*12 == 112*6 == 672
results['section'] = dict(triples=56, roots_per_triple=12,
                          cos2_spectrum={str(k): v for k, v in sorted(sec_spectra[0].items())},
                          incidence='112 D8 roots in 6 triples each; 128 spinor in 0; total 672')
print('LEG1 SECTION: 56 coordinate triples, 12 roots each, one dot spectrum',
      dict(sorted(sec_spectra[0].items())), '; incidence 112x6=672, spinor 0')

# ---------- Leg 2: COORDINATE PROJECTION census ----------
def proj_census(triple):
    c = Counter()
    for i, r in enumerate(roots):
        img = tuple(r[k] for k in triple)
        c[(img, is_spinor[i])] += 1
    return c
c0 = proj_census((0, 1, 2))
# closed-form census (second method), scaled x2 image points
formula = Counter()
formula[((0, 0, 0), False)] = 40                       # support in complement 5 coords
for ax in range(3):
    for s in (2, -2):
        p = [0, 0, 0]; p[ax] = s; formula[(tuple(p), False)] = 10
for ax in range(3):
    others = [k for k in range(3) if k != ax]
    for s1, s2 in it.product((2, -2), repeat=2):
        p = [0, 0, 0]; p[others[0]], p[others[1]] = s1, s2
        formula[(tuple(p), False)] = 1
for s in it.product((1, -1), repeat=3):
    formula[(s, True)] = 16
assert c0 == formula, (c0, formula)
# all 56 triples: same census by (sorted |image|, parity, type)
def census_signature(triple):
    sig = Counter()
    for (img, sp), n in proj_census(triple).items():
        sig[(tuple(sorted(abs(x) for x in img)), sum(img) % 2, sp)] += n
    return sig
sigs = {tuple(sorted(census_signature(t).items())) for t in it.combinations(range(8), 3)}
assert len(sigs) == 1
img_points = {img for img, sp in c0}
parity_roots = Counter(); parity_points = Counter()
for (img, sp), n in c0.items():
    parity_roots[('odd' if sum(img) % 2 else 'even', 'spinor' if sp else 'D8')] += n
for img in img_points:
    parity_points['odd' if sum(img) % 2 else 'even'] += 1
assert parity_roots == Counter({('even', 'D8'): 112, ('odd', 'spinor'): 128})
results['coordinate_projection'] = dict(
    image_points=len(img_points), parity_points=dict(parity_points),
    parity_roots={str(k): v for k, v in sorted(parity_roots.items())},
    multiplicities={str(k): v for k, v in sorted(Counter(c0.values()).items())})
print('LEG2 COORD PROJ: image points', len(img_points), 'parity points', dict(parity_points),
      '; roots even/D8=112 odd/spinor=128; all 56 triples identical census')

# ---------- Leg 3: SHELL SPECTRA vs reference direction sets ----------
def iv(*v): return tuple(qrat(x) for x in v)
def perms3(v):
    return sorted({tuple(p) for p in it.permutations(v)})
refs = {}
refs['octahedron6'] = [iv(*v) for v in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]]
refs['cube8'] = [iv(*v) for v in it.product((1, -1), repeat=3)]
refs['cuboctahedron12_FCC_NN'] = [iv(*v) for base in perms3((1, 1, 0))
                                  for v in {tuple(s*x for s, x in zip(sg, base))
                                            for sg in it.product((1, -1), repeat=3)}]
phi_q = (F(0), F(1))
def cyclic(base):  # cyclic permutations only (icosa/dodeca vertex construction)
    return [base, (base[2], base[0], base[1]), (base[1], base[2], base[0])]
refs['icosahedron12'] = sorted({p for base in [(Q0, Q1, phi_q), (Q0, Q1, qneg(phi_q)),
                                                (Q0, qneg(Q1), phi_q), (Q0, qneg(Q1), qneg(phi_q))]
                                for p in cyclic(base)})
inv_phi = (F(-1), F(1))  # phi - 1 = 1/phi
refs['dodecahedron20'] = refs['cube8'] + sorted(
    {p for base in [(Q0, inv_phi, phi_q), (Q0, inv_phi, qneg(phi_q)),
                    (Q0, qneg(inv_phi), phi_q), (Q0, qneg(inv_phi), qneg(phi_q))]
     for p in cyclic(base)})
refs['fcc211_24'] = [iv(*v) for base in perms3((2, 1, 1))
                     for v in {tuple(s*x for s, x in zip(sg, base))
                               for sg in it.product((1, -1), repeat=3)}]
refs['axes_diag14'] = refs['octahedron6'] + refs['cube8']
ref_spec = {name: spectrum(vecs) for name, vecs in refs.items()}
assert {k: len(v) for k, v in refs.items()} == {
    'octahedron6': 6, 'cube8': 8, 'cuboctahedron12_FCC_NN': 12, 'icosahedron12': 12,
    'dodecahedron20': 20, 'fcc211_24': 24, 'axes_diag14': 14}
shell_ident = {}
for s in range(12):
    if s == 0: continue
    spec = spectrum(shell_pos[s])
    match = [name for name, rs in ref_spec.items()
             if len(refs[name]) == len(shell_pos[s]) and rs == spec]
    shell_ident[s] = dict(positions=len(shell_pos[s]),
                          distinct_cos2=len(spec),
                          cos2_values=sorted({round(qfloat(k), 6) for k in spec}),
                          exact_match=match)
    print(f'LEG3 shell {s:2d} pos {len(shell_pos[s]):2d} distinct cos2 {len(spec)} '
          f'values {shell_ident[s]["cos2_values"]} exact_match {match}')
results['shell_spectra'] = {str(k): v for k, v in shell_ident.items()}

# ---------- Leg 4: ALIGNMENT SEARCH over cubic frames on E8 lines ----------
# exact orthogonality graph on 68 lines
orth = [set() for _ in range(68)]
for i in range(68):
    for j in range(i+1, 68):
        if vdot(lines[i], lines[j]) == Q0:
            orth[i].add(j); orth[j].add(i)
frames = [(i, j, k) for i in range(68) for j in orth[i] if j > i
          for k in orth[i] & orth[j] if k > j]
print('LEG4 orthogonal pairs', sum(len(x) for x in orth)//2, 'cubic frames (triangles)', len(frames))

# FCC primitive direction lines, norm^2 <= 6, by type
fcc_types = [(1, 0, 0), (1, 1, 0), (1, 1, 1), (2, 1, 0), (2, 1, 1)]
def canon_int(v):
    for x in v:
        if x > 0: return v
        if x < 0: return tuple(-y for y in v)
    return v
fcc_lines = []  # (type, c triple)
for t in fcc_types:
    seen = set()
    for base in perms3(t):
        for sg in it.product((1, -1), repeat=3):
            c = canon_int(tuple(s*x for s, x in zip(sg, base)))
            if c not in seen:
                seen.add(c); fcc_lines.append((t, c))
assert Counter(t for t, c in fcc_lines) == Counter(
    {(1,0,0): 3, (1,1,0): 6, (1,1,1): 4, (2,1,0): 12, (2,1,1): 12})

def exact_collinear(p, qs, c):
    """Is exact vector p collinear with sum_i c_i * q_i/|q_i| ? (qs orthogonal exact)"""
    alpha = [qdiv(vdot(p, q), vnorm2(q)) for q in qs]
    vals, signs = [], []
    for a, q, ci in zip(alpha, qs, c):
        if ci == 0:
            if a != Q0: return False
        else:
            if a == Q0: return False
            vals.append(qscale(qmul(qmul(a, a), vnorm2(q)), F(1, ci*ci)))
            signs.append(qsign(a) * (1 if ci > 0 else -1))
    return len(set(vals)) == 1 and len(set(signs)) == 1

def frame_score(frame, exact_all=False, line_set=None, unit_set=None):
    line_set = lines if line_set is None else line_set
    unit_set = line_unit if unit_set is None else unit_set
    qs = [line_set[i] for i in frame]
    us = [unit_set[i] for i in frame]
    by_type = Counter(); hits = []; max_noncand = 0.0
    for t, c in fcc_lines:
        d = [sum(c[i]*us[i][k] for i in range(3)) for k in range(3)]
        dn = math.sqrt(sum(x*x for x in d)); d = [x/dn for x in d]
        for li in range(len(line_set)):
            if exact_all:
                if exact_collinear(line_set[li], qs, c):
                    by_type[t] += 1; hits.append((t, c, li))
            else:
                cos = sum(d[k]*unit_set[li][k] for k in range(3))
                if cos*cos > 1 - 1e-9:
                    assert exact_collinear(line_set[li], qs, c), (frame, t, c, li)
                    by_type[t] += 1; hits.append((t, c, li))
                elif cos*cos > max_noncand:
                    max_noncand = cos*cos
    return by_type, hits, max_noncand

score_dist = Counter(); best = -1; best_frames = []; gap = 0.0
type_best = {}
for fr in frames:
    by_type, hits, mnc = frame_score(fr)
    gap = max(gap, mnc)
    total = sum(by_type.values())
    score_dist[total] += 1
    for t in fcc_types:
        type_best[t] = max(type_best.get(t, 0), by_type.get(t, 0))
    if total > best:
        best, best_frames = total, [(fr, dict(by_type), hits)]
    elif total == best:
        best_frames.append((fr, dict(by_type), hits))
# full exact rescore of best frames, no float prefilter
for fr, bt, hits in best_frames[:50]:
    bt2, hits2, _ = frame_score(fr, exact_all=True)
    assert sum(bt2.values()) == best and dict(bt2) == bt, (fr, bt, bt2)
print('LEG4 score distribution (total coincidences of 37 FCC lines):',
      dict(sorted(score_dist.items())))
print('LEG4 best total', best, 'frames achieving', len(best_frames),
      'best by type', {str(k): v for k, v in type_best.items()},
      'max noncandidate cos2', round(gap, 6))
for fr, bt, hits in best_frames[:5]:
    print('  best frame lines', fr, 'shells', [line_shell[i] for i in fr],
          'by_type', {str(k): v for k, v in sorted(bt.items())})
results['alignment'] = dict(
    orthogonal_pairs=sum(len(x) for x in orth)//2, frames=len(frames),
    score_distribution={str(k): v for k, v in sorted(score_dist.items())},
    best_total=best, best_frame_count=len(best_frames),
    best_by_type={str(k): v for k, v in type_best.items()},
    max_noncandidate_cos2=gap,
    best_frames=[dict(lines=list(fr), shells=[line_shell[i] for i in fr],
                      by_type={str(k): v for k, v in sorted(bt.items())})
                 for fr, bt, hits in best_frames[:10]])

# ---------- Leg 5: IDENTITY FRAME rationality ----------
def rational_direction(p):
    # (a_i,b_i) all Q-proportional  <=>  all 2x2 minors zero
    return all(p[i][0]*p[j][1] - p[i][1]*p[j][0] == 0
               for i in range(3) for j in range(3))
rat_pos = [p for p in nonzero if rational_direction(p)]
rat_lines = [p for p in lines if rational_direction(p)]
rat_by_shell = Counter(shell(p) for p in rat_pos)
e_basis = [iv(1, 0, 0), iv(0, 1, 0), iv(0, 0, 1)]
ident_hits = Counter()
for t, c in fcc_lines:
    for p in lines:
        if exact_collinear(p, e_basis, c):
            ident_hits[t] += 1
print('LEG5 identity frame: rational-direction positions', len(rat_pos), '/136, lines',
      len(rat_lines), '/68, by shell', dict(sorted(rat_by_shell.items())),
      '; FCC coincidences by type', {str(k): v for k, v in sorted(ident_hits.items())})
results['identity_frame'] = dict(rational_positions=len(rat_pos), rational_lines=len(rat_lines),
                                 by_shell={str(k): v for k, v in sorted(rat_by_shell.items())},
                                 fcc_coincidences={str(k): v for k, v in sorted(ident_hits.items())})

# ---------- Leg 6: POLYHEDRAL SUBSET SEARCH (exact cos^2 patterns) ----------
def subset_search(cos2mat, n, size, pair_ok):
    """Count subsets of `size` indices, pair_ok(i,j,chosen) exact predicate.
    Returns (count, examples). Candidate-list backtracking, index order."""
    count = 0; examples = []
    def rec(chosen, cands):
        nonlocal count
        if len(chosen) == size:
            count += 1
            if len(examples) < 5: examples.append(tuple(chosen))
            return
        for idx, i in enumerate(cands):
            if len(chosen) + (len(cands) - idx) < size: break
            new_chosen = chosen + [i]
            new_cands = [j for j in cands[idx+1:]
                         if all(pair_ok(j, k, new_chosen) for k in new_chosen)]
            rec(new_chosen, new_cands)
    rec([], list(range(n)))
    return count, examples

def cubocta_ok_factory(cos2mat):
    def ok(j, k, chosen):
        v = cos2mat[j][k]
        if v == qrat(F(1, 4)): return True
        if v == Q0:
            # orthogonal degree within subset at most 1
            return all(cos2mat[k][m] != Q0 for m in chosen if m != k) and \
                   all(cos2mat[j][m] != Q0 for m in chosen if m != k)
        return False
    return ok

# E8 lines cos^2 matrix exact
e8_cos2 = [[cos2(lines[i], lines[j]) if i != j else Q1 for j in range(68)] for i in range(68)]
# FCC primitive direction lines bounded
def fcc_dir_lines(maxnorm2):
    out = []
    R = int(math.isqrt(maxnorm2))
    for v in it.product(range(-R, R+1), repeat=3):
        if v == (0, 0, 0): continue
        if sum(x*x for x in v) > maxnorm2: continue
        if math.gcd(math.gcd(abs(v[0]), abs(v[1])), abs(v[2])) != 1: continue
        if canon_int(v) == v: out.append(v)
    return sorted(out)
def int_cos2mat(vecs):
    n = len(vecs); m = [[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            d = sum(a*b for a, b in zip(vecs[i], vecs[j]))
            m[i][j] = qrat(F(d*d, sum(a*a for a in vecs[i]) * sum(b*b for b in vecs[j])))
    return m

subset_results = {}
for label, cos2mat, n in [('E8_lines68', e8_cos2, 68)] + \
        [(f'FCC_dirs_norm2<={b}', int_cos2mat(fcc_dir_lines(b)), len(fcc_dir_lines(b)))
         for b in (6, 10)]:
    entry = {'n_lines': n}
    c_cub, ex_cub = subset_search(cos2mat, n, 6, cubocta_ok_factory(cos2mat))
    c_ico, ex_ico = subset_search(cos2mat, n, 6,
                                  lambda j, k, ch: cos2mat[j][k] == qrat(F(1, 5)))
    c_cube, ex_cube = subset_search(cos2mat, n, 4,
                                    lambda j, k, ch: cos2mat[j][k] == qrat(F(1, 9)))  # cube diagonals: cos=1/3
    entry.update(cuboctahedron_subsets=c_cub, icosahedron_axes_subsets=c_ico,
                 cube_diagonal_subsets=c_cube,
                 examples=dict(cubocta=[list(e) for e in ex_cub],
                               icosa=[list(e) for e in ex_ico],
                               cube=[list(e) for e in ex_cube]))
    if label == 'E8_lines68':
        entry['example_shells'] = dict(
            cubocta=[[line_shell[i] for i in e] for e in ex_cub],
            icosa=[[line_shell[i] for i in e] for e in ex_ico],
            cube=[[line_shell[i] for i in e] for e in ex_cube])
    subset_results[label] = entry
    print(f'LEG6 {label}: n={n} cubocta subsets {c_cub}, icosa-axes subsets {c_ico}, '
          f'cube-diagonal subsets {c_cube}')
    if label == 'E8_lines68':
        print('  example shells cubocta', entry['example_shells']['cubocta'][:3],
              'icosa', entry['example_shells']['icosa'][:3],
              'cube', entry['example_shells']['cube'][:3])
results['subset_search'] = subset_results

# ---------- Leg 7 (post-run refinement, disclosed): UNIQUE directions ----------
# Duplicate direction lines across shells (same direction, different radius)
# inflate Leg 4/6 counts. Dedupe exactly: direction key = coords divided by
# first nonzero coord, in Q(phi).
def direction_key(p):
    for c in p:
        if c != Q0:
            return tuple(qdiv(x, c) for x in p)
    raise ValueError
dir_groups = defaultdict(list)
for i, p in enumerate(lines): dir_groups[direction_key(p)].append(i)
uniq_idx = sorted(min(v) for v in dir_groups.values())
uniq_lines = [lines[i] for i in uniq_idx]
uniq_unit = [unit_float(p) for p in uniq_lines]
uniq_mult = Counter(len(v) for v in dir_groups.values())
uniq_shells = [sorted(line_shell[i] for i in dir_groups[direction_key(lines[i])])
               for i in uniq_idx]
print('LEG7 unique directions', len(uniq_lines), 'of 68 lines; multiplicity',
      dict(sorted(uniq_mult.items())),
      '; shell compositions', Counter(tuple(s) for s in uniq_shells).most_common())
# frames + alignment on unique directions
nU = len(uniq_lines)
orthU = [set() for _ in range(nU)]
for i in range(nU):
    for j in range(i+1, nU):
        if vdot(uniq_lines[i], uniq_lines[j]) == Q0:
            orthU[i].add(j); orthU[j].add(i)
framesU = [(i, j, k) for i in range(nU) for j in orthU[i] if j > i
           for k in orthU[i] & orthU[j] if k > j]
scoreU = Counter(); bestU = -1; bestU_frames = []; gapU = 0.0; type_bestU = {}
for fr in framesU:
    bt, hits, mnc = frame_score(fr, line_set=uniq_lines, unit_set=uniq_unit)
    gapU = max(gapU, mnc); total = sum(bt.values()); scoreU[total] += 1
    for t in fcc_types: type_bestU[t] = max(type_bestU.get(t, 0), bt.get(t, 0))
    if total > bestU: bestU, bestU_frames = total, [(fr, dict(bt))]
    elif total == bestU: bestU_frames.append((fr, dict(bt)))
for fr, bt in bestU_frames[:50]:
    bt2, _, _ = frame_score(fr, exact_all=True, line_set=uniq_lines, unit_set=uniq_unit)
    assert sum(bt2.values()) == bestU and dict(bt2) == bt
print('LEG7 unique frames', len(framesU), 'score dist', dict(sorted(scoreU.items())),
      'best', bestU, 'frames achieving', len(bestU_frames),
      'best by type', {str(k): v for k, v in type_bestU.items()},
      'max noncandidate cos2', round(gapU, 6))
for fr, bt in bestU_frames[:5]:
    print('  best unique frame', fr, 'shells', [uniq_shells[i] for i in fr],
          'by_type', {str(k): v for k, v in sorted(bt.items())})
# identity frame, unique
identU = Counter()
for t, c in fcc_lines:
    for p in uniq_lines:
        if exact_collinear(p, e_basis, c): identU[t] += 1
print('LEG7 identity unique FCC coincidences', {str(k): v for k, v in sorted(identU.items())},
      'total', sum(identU.values()))
# subsets on unique directions
uniq_cos2 = [[cos2(uniq_lines[i], uniq_lines[j]) if i != j else Q1
              for j in range(nU)] for i in range(nU)]
c_cubU, ex_cubU = subset_search(uniq_cos2, nU, 6, cubocta_ok_factory(uniq_cos2))
c_icoU, ex_icoU = subset_search(uniq_cos2, nU, 6,
                                lambda j, k, ch: uniq_cos2[j][k] == qrat(F(1, 5)))
c_cubeU, ex_cubeU = subset_search(uniq_cos2, nU, 4,
                                  lambda j, k, ch: uniq_cos2[j][k] == qrat(F(1, 9)))
print('LEG7 unique subsets: cubocta', c_cubU, 'icosa-axes', c_icoU, 'cube-diag', c_cubeU)
print('  cubocta example shells', [[uniq_shells[i] for i in e] for e in ex_cubU])
print('  icosa example shells', [[uniq_shells[i] for i in e] for e in ex_icoU])
print('  cube example shells', [[uniq_shells[i] for i in e] for e in ex_cubeU])
# documented findings as asserts (post-run refinement, exact either way)
assert nU == 49 and uniq_mult == Counter({1: 36, 2: 10, 4: 3})
assert Counter(tuple(s) for s in uniq_shells) == Counter(
    {(2, 3, 6, 11): 3, (1, 9): 4, (5, 10): 6, (4,): 12, (7,): 12, (8,): 12})
assert len(framesU) == 10 and scoreU == Counter({5: 9, 13: 1}) and bestU == 13
assert len(bestU_frames) == 1
assert sum(identU.values()) == 13
assert (c_cubU, c_icoU, c_cubeU) == (1, 2, 1)
assert not (set(ex_icoU[0]) & set(ex_icoU[1]))  # two icosa sets partition shell-8 lines
assert all(uniq_shells[i] == [8] for e in ex_icoU for i in e)
results['unique_directions'] = dict(
    n_unique=nU, multiplicity={str(k): v for k, v in sorted(uniq_mult.items())},
    shell_compositions={str(k): v for k, v in Counter(tuple(s) for s in uniq_shells).items()},
    frames=len(framesU), score_distribution={str(k): v for k, v in sorted(scoreU.items())},
    best_total=bestU, best_frame_count=len(bestU_frames),
    best_by_type={str(k): v for k, v in type_bestU.items()},
    max_noncandidate_cos2=gapU,
    identity_coincidences={str(k): v for k, v in sorted(identU.items())},
    subsets=dict(cuboctahedron=c_cubU, icosahedron_axes=c_icoU, cube_diagonals=c_cubeU),
    subset_example_shells=dict(
        cubocta=[[uniq_shells[i] for i in e] for e in ex_cubU],
        icosa=[[uniq_shells[i] for i in e] for e in ex_icoU],
        cube=[[uniq_shells[i] for i in e] for e in ex_cubeU]))

with open(os.path.join(HERE, 'alignment.json'), 'w') as f:
    json.dump(results, f, indent=1, default=str)
print('wrote alignment.json')
print('ALL EXACT CHECKS PASS')
