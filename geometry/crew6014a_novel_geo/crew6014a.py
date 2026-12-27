#!/usr/bin/env python3
"""Crew 6014A: exact multiplicity/shell/chord invariant search.

Projection p_k=(x_k+phi*x_{k+4})/sqrt(2+phi), k=0,1,2, x=root/2.
All equality/count/moment decisions exact in Q(phi), represented a+b*phi
with Fraction a,b and phi^2=phi+1. Floats only order/print display values.
Preregistration: PREREG.md (sha256 recorded in REPORT.md).
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
from functools import cmp_to_key
import itertools as it, json, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
PHI = (1 + math.sqrt(5)) / 2
ZERO, ONE = (F(0), F(0)), (F(1), F(0))

def qadd(x, y): return (x[0] + y[0], x[1] + y[1])
def qsub(x, y): return (x[0] - y[0], x[1] - y[1])
def qmul(x, y):  # (a+b phi)(c+d phi), phi^2=phi+1
    return (x[0]*y[0] + x[1]*y[1], x[0]*y[1] + x[1]*y[0] + x[1]*y[1])
def qscale(x, s): return (x[0]*s, x[1]*s)
def qpow(x, n):
    r = ONE
    for _ in range(n): r = qmul(r, x)
    return r
def qconj(x):  # phi -> 1-phi
    return (x[0] + x[1], -x[1])
def qfloat(x): return float(x[0] + x[1]*PHI)
def qstr(x):
    if x[1] == 0: return str(x[0])
    if x[0] == 0: return f"({x[1]})phi"
    return f"{x[0]}+({x[1]})phi"
def qsign(x):
    # sign of a+b*phi = (a+b/2)+(b/2)sqrt5, exact
    A, B = x[0] + x[1]/2, x[1]/2
    if B == 0: return (A > 0) - (A < 0)
    if A == 0: return (B > 0) - (B < 0)
    if (A > 0) == (B > 0): return 1 if A > 0 else -1
    c = (A*A > 5*B*B) - (A*A < 5*B*B)
    return c if A > 0 else -c
def qdiv(x, y):
    # x/y via conjugate; norm(y)=y*conj(y) is rational (b=0)
    n = qmul(y, qconj(y)); assert n[1] == 0 and n[0] != 0
    return qscale(qmul(x, qconj(y)), F(1, 1) / n[0])

# --- E8 roots x2 ---
roots = []
for i, j in it.combinations(range(8), 2):
    for si, sj in it.product((2, -2), repeat=2):
        v = [0]*8; v[i], v[j] = si, sj; roots.append(tuple(v))
roots += [s for s in it.product((1, -1), repeat=8) if sum(x < 0 for x in s) % 2 == 0]
assert len(roots) == len(set(roots)) == 240
assert all(sum(x*x for x in r) == 8 for r in roots)

PAIRS = [(0, 4), (1, 5), (2, 6), (3, 7)]

def build(drop=3):
    """Positions for projection using all coordinate pairs except PAIRS[drop]."""
    use = [PAIRS[k] for k in range(4) if k != drop]
    pos = defaultdict(list)
    for idx, r in enumerate(roots):
        key = tuple((F(r[a], 2), F(r[b], 2)) for a, b in use)
        pos[key].append(idx)
    return pos

def chord2(p, q):
    """Exact |p-q|^2 in Q(phi); p,q are numerator keys (a,b)=a+b*phi."""
    U = V = F(0)
    for (a1, b1), (a2, b2) in zip(p, q):
        da, db = a1 - a2, b1 - b2
        U += da*da + db*db
        V += 2*da*db + db*db
    # divide by (2+phi): multiply by (3-phi)/5
    return ((3*U - V)/5, (-U + 2*V)/5)

def radius2(p): return chord2(p, tuple((F(0), F(0)) for _ in p))

pos = build(3)
plist = sorted(pos, key=lambda p: (qfloat(radius2(p)), p))
shell_keys = sorted({radius2(p) for p in plist},
                    key=cmp_to_key(lambda x, y: qsign(qsub(x, y))))
shell_of_key = {k: i for i, k in enumerate(shell_keys)}
shell = [shell_of_key[radius2(p)] for p in plist]
mult = [len(pos[p]) for p in plist]
assert len(plist) == 137 and len(shell_keys) == 12
assert Counter(mult) == Counter({1: 60, 2: 64, 4: 13})
assert [sum(mult[i] for i in range(137) if shell[i] == s) for s in range(12)] == \
       [4, 16, 6, 24, 48, 12, 24, 48, 24, 16, 12, 6]
assert all(tuple((-a, -b) for a, b in p) in pos for p in plist)

# --- 1/2. chord spectrum + moments ---
spec = {}          # d2 -> [unweighted pairs, weighted W]
shell_pair = Counter()   # (s,t,d2) -> [pairs,W] via dict below
sp = defaultdict(lambda: [0, 0])
pairs = []         # (i,j,d2)
for i in range(137):
    for j in range(i+1, 137):
        d2 = chord2(plist[i], plist[j]); w = mult[i]*mult[j]
        pairs.append((i, j, d2))
        e = spec.setdefault(d2, [0, 0]); e[0] += 1; e[1] += w
        e2 = sp[(shell[i], shell[j], d2)]; e2[0] += 1; e2[1] += w
assert sum(v[0] for v in spec.values()) == 137*136//2 == 9316
assert sum(v[1] for v in spec.values()) == (240*240 - sum(m*m for m in mult))//2

moments, moments_u = {}, {}
for k in range(1, 5):
    moments[k] = ZERO; moments_u[k] = ZERO
    for i, j, d2 in pairs:
        moments[k] = qadd(moments[k], qscale(qpow(d2, k), F(mult[i]*mult[j])))
        moments_u[k] = qadd(moments_u[k], qpow(d2, k))
Wtot = sum(v[1] for v in spec.values())
mean_d2 = qscale(moments[1], F(1, Wtot))
mean_d4 = qscale(moments[2], F(1, Wtot))
ratio42 = qdiv(mean_d4, qmul(mean_d2, mean_d2))

# --- 3. Galois-pair spectrum ---
joint = defaultdict(lambda: [0, 0]); trace_spec = defaultdict(lambda: [0, 0])
norm_spec = defaultdict(lambda: [0, 0])
for i, j, d2 in pairs:
    d2c = qconj(d2); w = mult[i]*mult[j]
    for table, key in ((joint, (d2, d2c)), (trace_spec, qadd(d2, d2c)),
                       (norm_spec, qmul(d2, d2c))):
        e = table[key]; e[0] += 1; e[1] += w
assert all(k[1] == 0 for k in trace_spec) and all(k[1] == 0 for k in norm_spec)

# --- 4. special-chord graphs ---
def graph_stats(target):
    adj = [set() for _ in range(137)]
    for i, j, d2 in pairs:
        if d2 == target:
            adj[i].add(j); adj[j].add(i)
    deg = [len(a) for a in adj]
    seen, comps = set(), []
    for s in range(137):
        if s in seen: continue
        stack, comp = [s], []
        while stack:
            u = stack.pop()
            if u in seen: continue
            seen.add(u); comp.append(u); stack += list(adj[u] - seen)
        comps.append(comp)
    tri = sum(1 for i, j, d2 in pairs if d2 == target
              for k in adj[i] & adj[j] if k > j)
    by_shell = {s: sorted({deg[i] for i in range(137) if shell[i] == s})
                for s in range(12)}
    by_mult = {m: sorted({deg[i] for i in range(137) if mult[i] == m})
               for m in (1, 2, 4)}
    return dict(edges=sum(deg)//2, degree_counter=dict(sorted(Counter(deg).items())),
                components=sorted((len(c) for c in comps), reverse=True),
                triangles=tri, degrees_by_shell=by_shell, degrees_by_mult=by_mult)

sorted_d2 = sorted(spec, key=lambda d: qfloat(d))
special = {}
for d2 in sorted_d2[:5]:
    special[qstr(d2)] = graph_stats(d2)
inv_phi2 = (F(2), F(-1))  # 2-phi = 1/phi^2, distance 1/phi
assert inv_phi2 in spec
special[qstr(inv_phi2) + " (=1/phi^2)"] = graph_stats(inv_phi2)

# --- 5. shell centroid / covariance / cross-shell moment ---
shell_tensor = []
for s in range(12):
    idx = [i for i in range(137) if shell[i] == s]
    cent = [ZERO, ZERO, ZERO]
    cov = [[ZERO]*3 for _ in range(3)]
    for i in idx:
        for a in range(3):
            cent[a] = qadd(cent[a], plist[i][a])
            for b in range(3):
                # p_a p_b = q_a q_b/(2+phi); q_a=(a,b) as Q(phi) element
                prod = qmul(plist[i][a], plist[i][b])
                cov[a][b] = qadd(cov[a][b], qdiv(prod, (F(2), F(1))))
    n = len(idx)
    cov = [[qscale(cov[a][b], F(1, n)) for b in range(3)] for a in range(3)]
    shell_tensor.append(dict(
        shell=s, positions=n, multiplicity=mult[idx[0]],
        centroid=[qstr(c) for c in cent],
        cov_diag=[qstr(cov[a][a]) for a in range(3)],
        cov_offdiag=[qstr(cov[a][b]) for a in range(3) for b in range(a+1, 3)],
        isotropic=(cov[0][0] == cov[1][1] == cov[2][2] and
                   all(cov[a][b] == ZERO for a in range(3) for b in range(3) if a != b)),
        trace_over_r2=(qstr(qdiv(qadd(qadd(cov[0][0], cov[1][1]), cov[2][2]),
                                 shell_keys[s])) if shell_keys[s] != ZERO else None)))

cross = [[ZERO]*12 for _ in range(12)]; cross_w = [[0]*12 for _ in range(12)]
for i, j, d2 in pairs:
    w = mult[i]*mult[j]
    cross[shell[i]][shell[j]] = qadd(cross[shell[i]][shell[j]], qscale(d2, F(w)))
    cross_w[shell[i]][shell[j]] += w
# centroid identity check: E[d2] over shell pair s<t should be r_s^2+r_t^2
# (weighted centroids vanish by antipodal symmetry); within shell 2 r_s^2
# up to same-position exclusion. Record exact deviations.
cross_dev = []
for s in range(12):
    for t in range(s+1, 12):
        if cross_w[s][t]:
            avg = qscale(cross[s][t], F(1, cross_w[s][t]))
            cross_dev.append(qsub(avg, qadd(shell_keys[s], shell_keys[t])))

# --- 6. fiber geometry ---
fiber_ip = defaultdict(Counter); fiber_drop = defaultdict(Counter)
for p, idxs in pos.items():
    m = len(idxs)
    for a, b in it.combinations(idxs, 2):
        ip = F(sum(roots[a][k]*roots[b][k] for k in range(8)), 4)
        fiber_ip[m][str(ip)] += 1
    for a in idxs:
        fiber_drop[m][str((F(roots[a][3], 2), F(roots[a][7], 2)))] += 1

# --- 7. dropped-pair invariance ---
drop_spectra = []
for drop in range(4):
    pp = build(drop); pl = list(pp)
    spc = Counter(); spw = Counter()
    for i in range(len(pl)):
        for j in range(i+1, len(pl)):
            d2 = chord2(pl[i], pl[j])
            spc[d2] += 1; spw[d2] += len(pp[pl[i]])*len(pp[pl[j]])
    drop_spectra.append((len(pl), Counter(len(v) for v in pp.values()),
                         dict(spc), dict(spw)))
drop_invariant = all(d == drop_spectra[0] for d in drop_spectra[1:])

# --- controls ---
rng = random.Random(6014)
shuffled = mult[:]; rng.shuffle(shuffled)
mom_shuf = ZERO
for i, j, d2 in pairs:
    mom_shuf = qadd(mom_shuf, qscale(d2, F(shuffled[i]*shuffled[j])))
# non-phi weight control: weight 1 (rational projection), exact Fractions
pos_w1 = defaultdict(list)
for idx, r in enumerate(roots):
    pos_w1[tuple(F(r[k], 2) + F(r[k+4], 2) for k in range(3))].append(idx)

# --- derived exact regularities inside the preregistered family ---
# (a) Galois closure: conjugate of every squared chord is again a squared
# chord, with identical unweighted and multiplicity-weighted counts.
galois_closed = all(qconj(d) in spec and spec[qconj(d)] == spec[d] for d in spec)
# (b) Shell-uniform chord incidence: for every d2 and source shell s, every
# position in s has the same number of neighbours in each target shell t.
incidence = {}
shell_uniform = True
for d2 in spec:
    cnt = [[None]*12 for _ in range(12)]
    per_pos = [Counter() for _ in range(137)]
    for i, j, dd in pairs:
        if dd == d2:
            per_pos[i][shell[j]] += 1; per_pos[j][shell[i]] += 1
    for s in range(12):
        rows = {tuple(per_pos[i][t] for t in range(12))
                for i in range(137) if shell[i] == s}
        if len(rows) != 1: shell_uniform = False
        cnt[s] = list(next(iter(rows))) if rows else [0]*12
    incidence[qstr(d2)] = cnt
# (c) Octahedral invariance of the position set (signed coordinate perms),
# which explains (b) and shell covariance isotropy.
octahedral = True
for perm in it.permutations(range(3)):
    for signs in it.product((1, -1), repeat=3):
        for p in plist:
            q = tuple((signs[a]*p[perm[a]][0], signs[a]*p[perm[a]][1])
                      for a in range(3))
            if q not in pos: octahedral = False
# (d) Fiber types by multiplicity: sorted within-fiber inner-product multiset.
fiber_types = defaultdict(Counter)
for p, idxs in pos.items():
    ips = tuple(sorted(str(F(sum(roots[a][k]*roots[b][k] for k in range(8)), 4))
                       for a, b in it.combinations(idxs, 2)))
    fiber_types[len(idxs)][ips] += 1
# (e) Weighted moments equal root-pair sums (same-fiber chords are zero);
# extend to k=5,6 to locate where integrality/rationality breaks.
moments_ext = {}
for k in (5, 6):
    tot = ZERO
    for i, j, d2 in pairs:
        tot = qadd(tot, qscale(qpow(d2, k), F(mult[i]*mult[j])))
    moments_ext[k] = tot

summary = dict(
    positions=137, shells=12, distinct_d2=len(spec),
    distinct_joint_galois=len(joint), distinct_trace=len(trace_spec),
    distinct_norm=len(norm_spec),
    weighted_pairs=Wtot, unweighted_pairs=9316,
    moments={k: qstr(v) for k, v in moments.items()},
    moments_unweighted={k: qstr(v) for k, v in moments_u.items()},
    mean_d2_weighted=qstr(mean_d2), mean_d4_over_mean_d2_sq=qstr(ratio42),
    smallest_d2=[(qstr(d), round(math.sqrt(qfloat(d)), 6), spec[d]) for d in sorted_d2[:8]],
    largest_d2=[(qstr(d), round(math.sqrt(qfloat(d)), 6), spec[d]) for d in sorted_d2[-4:]],
    special_graphs=special, shell_tensor=shell_tensor,
    cross_shell_deviations=[qstr(d) for d in cross_dev if d != ZERO],
    fiber_inner_products={str(m): dict(c) for m, c in sorted(fiber_ip.items())},
    dropped_pair_invariant=drop_invariant,
    control_shuffled_moment1=qstr(mom_shuf),
    control_weight1_positions=len(pos_w1),
    control_weight1_mult=dict(sorted(Counter(len(v) for v in pos_w1.values()).items())),
    galois_closed_spectrum=galois_closed,
    shell_uniform_chord_incidence=shell_uniform,
    octahedral_invariance=octahedral,
    fiber_types={str(m): {str(k): v for k, v in c.items()}
                 for m, c in sorted(fiber_types.items())},
    moments_ext={k: qstr(v) for k, v in moments_ext.items()},
    trace_spectrum={qstr(k): v for k, v in sorted(trace_spec.items(), key=lambda kv: qfloat(kv[0]))},
)
with open(os.path.join(HERE, 'shell_chord_incidence.json'), 'w') as f:
    json.dump(dict(note='incidence[d2][source_shell][target_shell] = neighbours '
                        'per position, exact, shell-uniform for all 76 d2',
                   incidence=incidence), f, indent=1)
with open(os.path.join(HERE, 'summary.json'), 'w') as f:
    json.dump(summary, f, indent=1, default=str)
# full exact spectrum table
with open(os.path.join(HERE, 'chord_spectrum.csv'), 'w') as f:
    f.write('d2_exact,distance,pairs,weighted_W,conjugate_d2,trace,norm\n')
    for d in sorted_d2:
        dc = qconj(d)
        f.write(f'"{qstr(d)}",{math.sqrt(qfloat(d)):.10f},{spec[d][0]},{spec[d][1]},'
                f'"{qstr(dc)}","{qstr(qadd(d, dc))}","{qstr(qmul(d, dc))}"\n')

print('137 positions, 12 shells, multiplicities', dict(sorted(Counter(mult).items())))
print('distinct exact d2:', len(spec), '| joint Galois pairs:', len(joint),
      '| traces:', len(trace_spec), '| norms:', len(norm_spec))
print('pairs unweighted 9316, weighted', Wtot)
for k in range(1, 5):
    print(f'M{k} weighted = {qstr(moments[k])}   unweighted = {qstr(moments_u[k])}')
print('mean d2 weighted =', qstr(mean_d2), '=', qfloat(mean_d2))
print('mean d4 / (mean d2)^2 =', qstr(ratio42), '=', qfloat(ratio42))
print('smallest d2 (exact, dist, [pairs,W]):')
for d in sorted_d2[:8]:
    print(' ', qstr(d), round(math.sqrt(qfloat(d)), 6), spec[d], 'conj', qstr(qconj(d)))
print('largest d2:')
for d in sorted_d2[-4:]:
    print(' ', qstr(d), round(math.sqrt(qfloat(d)), 6), spec[d])
for name, g in special.items():
    print('graph d2=', name, 'edges', g['edges'], 'degrees', g['degree_counter'],
          'components', g['components'][:8], 'triangles', g['triangles'])
    print('   degrees by shell:', g['degrees_by_shell'])
    print('   degrees by mult:', g['degrees_by_mult'])
print('shell covariance isotropic:', [t['isotropic'] for t in shell_tensor])
print('shell centroids all zero:', all(all(c == '0' for c in t['centroid'])
                                        for t in shell_tensor))
print('cross-shell centroid-identity deviations:', summary['cross_shell_deviations'])
print('fiber inner products:', summary['fiber_inner_products'])
print('dropped-pair spectrum invariant (all 4 choices):', drop_invariant)
print('control shuffled-mult M1:', qstr(mom_shuf), 'vs true', qstr(moments[1]))
print('control weight=1 positions:', len(pos_w1), summary['control_weight1_mult'])
print('Galois-closed chord spectrum (counts preserved):', galois_closed)
print('shell-uniform chord incidence, all 76 d2:', shell_uniform)
print('octahedral invariance (48 signed perms):', octahedral)
print('fiber types:', summary['fiber_types'])
print('M5 weighted =', qstr(moments_ext[5]), ' M6 weighted =', qstr(moments_ext[6]))
print('trace spectrum:', summary['trace_spectrum'])
print('ALL EXACT CHECKS PASS')
