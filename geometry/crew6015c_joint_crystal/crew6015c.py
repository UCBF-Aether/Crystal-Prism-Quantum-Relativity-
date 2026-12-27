#!/usr/bin/env python3
"""Crew 6015C: FCC cuboctahedron / icosahedron joint census, exact.

Canonical orientations, alternate icosahedron orientation, and the E8
phi-projection embedding (Crew 6013A/6014C conventions). All equality and
count decisions exact in Q(phi); floats display-only. Stdlib only.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
import itertools as it, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
PHI = (1 + math.sqrt(5)) / 2

# ---- exact Q(phi): (a,b) = a + b*phi, phi^2 = phi+1 ----
def qadd(x, y): return (x[0]+y[0], x[1]+y[1])
def qneg(x): return (-x[0], -x[1])
def qsub(x, y): return (x[0]-y[0], x[1]-y[1])
def qmul(x, y): return (x[0]*y[0]+x[1]*y[1], x[0]*y[1]+x[1]*y[0]+x[1]*y[1])
def qdiv(x, y):
    n = y[0]*y[0] + y[0]*y[1] - y[1]*y[1]; assert n != 0
    z = qmul(x, (y[0]+y[1], -y[1])); return (z[0]/n, z[1]/n)
def qsign(x):
    A, B = x[0]+x[1]/2, x[1]/2
    if B == 0: return (A > 0) - (A < 0)
    if A == 0: return (B > 0) - (B < 0)
    if (A > 0) == (B > 0): return 1 if A > 0 else -1
    c = (A*A > 5*B*B) - (A*A < 5*B*B)
    return c if A > 0 else -c
def qfloat(x): return float(x[0] + x[1]*PHI)
def qstr(x):
    if x[1] == 0: return str(x[0])
    return f"{x[0]}+{x[1]}phi" if x[1] > 0 else f"{x[0]}-{ -x[1]}phi"
Q0, Q1, QPHI = (F(0), F(0)), (F(1), F(0)), (F(0), F(1))
def qr(r): return (F(r), F(0))

def vneg(v): return tuple(qneg(c) for c in v)
def vdot(p, q):
    s = Q0
    for a, b in zip(p, q): s = qadd(s, qmul(a, b))
    return s
def vnorm2(p): return vdot(p, p)
def vsub(p, q): return tuple(qsub(a, b) for a, b in zip(p, q))
def vcross(p, q):
    return (qsub(qmul(p[1], q[2]), qmul(p[2], q[1])),
            qsub(qmul(p[2], q[0]), qmul(p[0], q[2])),
            qsub(qmul(p[0], q[1]), qmul(p[1], q[0])))
def cos2(p, q): return qdiv(qmul(vdot(p, q), vdot(p, q)), qmul(vnorm2(p), vnorm2(q)))
def lines_of(vecs):
    reps = {}
    for v in vecs: reps[max(v, vneg(v))] = True
    return sorted(reps)
def spec(vecs):
    return Counter(cos2(vecs[i], vecs[j])
                   for i in range(len(vecs)) for j in range(i+1, len(vecs)))
def spec_str(c):
    return {qstr(k): c[k] for k in sorted(c, key=qfloat)}
def shared_lines(A, B):
    return sum(1 for a in A for b in B
               if all(c == Q0 for c in vcross(a, b)))

def census(name, vecs, exp_edges, exp_deg):
    vecs = sorted(set(vecs)); n = len(vecs)
    assert n == 12, (name, n)
    assert all(vneg(v) in vecs for v in vecs)          # antipodal closure
    norms = {vnorm2(v) for v in vecs}; assert len(norms) == 1
    pairs = [(i, j) for i in range(n) for j in range(i+1, n)]
    chord2 = {(i, j): vnorm2(vsub(vecs[i], vecs[j])) for i, j in pairs}
    dmin = min(chord2.values(), key=qfloat)
    edges = [p for p in pairs if chord2[p] == dmin]
    deg = Counter()
    for i, j in edges: deg[i] += 1; deg[j] += 1
    assert len(edges) == exp_edges and set(deg.values()) == {exp_deg}, name
    eset = set(edges)
    tris = [t for t in it.combinations(range(n), 3)
            if all(tuple(sorted(e)) in eset for e in it.combinations(t, 2))]
    out = dict(name=name, V=n, E=len(edges), degree=exp_deg,
               F_euler=2 - n + len(edges), triangle_faces=len(tris),
               norm2=qstr(norms.pop()), min_chord2=qstr(dmin),
               lines=len(lines_of(vecs)),
               vertex_cos2_spectrum=spec_str(spec(vecs)),
               line_cos2_spectrum=spec_str(spec(lines_of(vecs))))
    print(f"{name}: V={n} E={len(edges)} deg={exp_deg} F={out['F_euler']} "
          f"tri_faces={len(tris)} lines={out['lines']} norm2={out['norm2']} "
          f"min_chord2={out['min_chord2']}")
    print(f"  vertex cos2 {out['vertex_cos2_spectrum']}")
    print(f"  line   cos2 {out['line_cos2_spectrum']}")
    return vecs, out

def cross(name, A, B):
    A, B = sorted(set(A)), sorted(set(B))
    vp = Counter((qsign(vdot(a, b)), cos2(a, b)) for a in A for b in B)
    la, lb = lines_of(A), lines_of(B)
    lp = Counter(cos2(a, b) for a in la for b in lb)
    # nearest cross neighbour: norms constant within each set, max dot exact
    near = Counter()
    for a in A:
        best = max((vdot(a, b) for b in B), key=qfloat)
        near[best] += 1
    near_b = Counter()
    for b in B:
        best = max((vdot(a, b) for a in A), key=qfloat)
        near_b[best] += 1
    # closest approach: max cos2 among positively-aligned vertex pairs
    pos = [cos2(a, b) for a in A for b in B if qsign(vdot(a, b)) > 0]
    cmax = max(pos, key=qfloat)
    out = dict(pair=name, vertex_pairs=len(A)*len(B), line_pairs=len(la)*len(lb),
               shared_lines=shared_lines(la, lb),
               vertex_signed_cos2={f"{s}:{qstr(k)}": v for (s, k), v in
                                   sorted(vp.items(), key=lambda kv: (kv[0][0], qfloat(kv[0][1])))},
               line_cos2=spec_str(lp),
               max_cos2=qstr(cmax), min_angle_deg=round(math.degrees(math.acos(math.sqrt(qfloat(cmax)))), 4),
               nearest_dot_from_A={qstr(k): v for k, v in sorted(near.items(), key=lambda kv: qfloat(kv[0]))},
               nearest_dot_from_B={qstr(k): v for k, v in sorted(near_b.items(), key=lambda kv: qfloat(kv[0]))})
    print(f"{name}: vpairs={out['vertex_pairs']} lpairs={out['line_pairs']} "
          f"shared_lines={out['shared_lines']} max_cos2={out['max_cos2']} "
          f"min_angle={out['min_angle_deg']}deg")
    print(f"  line cos2 {out['line_cos2']}")
    print(f"  nearest dot A->B {out['nearest_dot_from_A']}  B->A {out['nearest_dot_from_B']}")
    return out

# ---- signed-permutation symmetry (full octahedral group, 48) ----
def signed_perms():
    for perm in it.permutations(range(3)):
        inv = sum(1 for i in range(3) for j in range(i+1, 3) if perm[i] > perm[j])
        for signs in it.product((1, -1), repeat=3):
            det = (-1)**inv * signs[0]*signs[1]*signs[2]
            yield perm, signs, det
def apply_sp(v, perm, signs):
    return tuple(v[perm[i]] if signs[i] > 0 else qneg(v[perm[i]]) for i in range(3))
def symmetry(name, sets):
    full = rot = 0
    for perm, signs, det in signed_perms():
        if all({apply_sp(v, perm, signs) for v in s} == set(s) for s in sets):
            full += 1; rot += (det > 0)
    print(f"symmetry {name}: signed-perm stabilizer={full} rotations={rot}")
    return dict(pair=name, stabilizer=full, rotations=rot)

# ---- canonical sets ----
cub = set()
for perm in set(it.permutations((1, 1, 0))):
    for s in it.product((1, -1), repeat=3):
        cub.add(tuple(qr(s[i]*perm[i]) for i in range(3)))
def cyclic(base):  # base: tuple of Q(phi), all cyclic perms, all sign choices
    out = set()
    for shift in range(3):
        b = base[shift:] + base[:shift]
        for s in it.product((1, -1), repeat=3):
            out.add(tuple(b[i] if s[i] > 0 else qneg(b[i]) for i in range(3)))
    return out
ico  = cyclic((Q0, Q1, QPHI))    # (0, +-1, +-phi) cyclic
ico2 = cyclic((Q0, QPHI, Q1))    # alternate orientation (0, +-phi, +-1)

summary = {}
cub, summary['cuboctahedron'] = census("FCC cuboctahedron (NN shell)", cub, 24, 4)
ico, summary['icosahedron']   = census("icosahedron (0,1,phi)", ico, 30, 5)
ico2, summary['icosahedron_alt'] = census("icosahedron alt (0,phi,1)", ico2, 30, 5)
assert summary['cuboctahedron']['F_euler'] == 14
assert summary['cuboctahedron']['triangle_faces'] == 8   # +6 square = 14
assert summary['icosahedron']['triangle_faces'] == 20
# cuboctahedron line spectrum must be FCC NN: cos2 in {0,1/4,1}
assert set(summary['cuboctahedron']['line_cos2_spectrum']) <= {"0", "1/4", "1"}
# icosahedron lines: every pair cos2 = 1/5
assert summary['icosahedron']['line_cos2_spectrum'] == {"1/5": 15}

summary['cross_cub_ico']  = cross("cuboct x ico", cub, ico)
summary['cross_cub_ico2'] = cross("cuboct x ico-alt", cub, ico2)
summary['cross_ico_ico2'] = cross("ico x ico-alt", ico, ico2)
summary['sym_cub'] = symmetry("cuboct alone", [cub])
summary['sym_ico'] = symmetry("ico alone (signed-perm part)", [ico])
summary['sym_joint'] = symmetry("cuboct + ico", [cub, ico])
summary['sym_joint_alt'] = symmetry("cuboct + ico-alt", [cub, ico2])
assert summary['sym_cub'] == dict(pair="cuboct alone", stabilizer=48, rotations=24)

# combined canonical direction census
union_lines = lines_of(cub) + lines_of(ico)
summary['canonical_union'] = dict(
    vertices=len(set(cub) | set(ico)), lines=len(union_lines),
    shared_lines=shared_lines(lines_of(cub), lines_of(ico)),
    line_cos2_spectrum=spec_str(spec(union_lines)))
print(f"canonical union: V={summary['canonical_union']['vertices']} "
      f"lines={len(union_lines)} shared={summary['canonical_union']['shared_lines']}")

# ---- E8 phi-projection embedding (6013A/6014C conventions) ----
roots = []
for i, j in it.combinations(range(8), 2):
    for si, sj in it.product((2, -2), repeat=2):
        v = [0]*8; v[i], v[j] = si, sj; roots.append(tuple(v))
roots += [s for s in it.product((1, -1), repeat=8) if sum(x < 0 for x in s) % 2 == 0]
assert len(roots) == 240
pos = defaultdict(list)
for i, r in enumerate(roots):
    pos[tuple((F(r[k], 2), F(r[k+4], 2)) for k in range(3))].append(i)
assert len(pos) == 137
shells = defaultdict(list)
for p in pos: shells[vnorm2(p)].append(p)
ordered = [sorted(shells[k]) for k in sorted(shells, key=qfloat)]
assert len(ordered) == 12
sh5, sh10, sh8 = ordered[5], ordered[10], ordered[8]
assert (len(sh5), len(sh10), len(sh8)) == (12, 12, 24)
# shells 5/10 are cuboctahedra: same line cos2 spectrum as canonical
assert spec(lines_of(sh5)) == spec(lines_of(cub))
assert spec(lines_of(sh10)) == spec(lines_of(cub))
assert lines_of(sh5) and shared_lines(lines_of(sh5), lines_of(sh10)) == 6
# shell 8: all 6-line subsets pairwise cos2=1/5 (icosahedral axes)
l8 = lines_of(sh8); assert len(l8) == 12
def cliques(lines, target, size):
    found = []
    def bt(start, chosen):
        if len(chosen) == size: found.append(tuple(chosen)); return
        for i in range(start, len(lines)):
            if all(cos2(lines[i], lines[j]) == target for j in chosen):
                bt(i+1, chosen+[i])
    bt(0, []); return found
icosa_subs = cliques(l8, qr(F(1, 5)), 6)
assert len(icosa_subs) == 2
assert not set(icosa_subs[0]) & set(icosa_subs[1])
assert set(icosa_subs[0]) | set(icosa_subs[1]) == set(range(12))
print(f"E8 embedding: shell5/10 cuboctahedra (12+12 pos, 6 shared lines), "
      f"shell8 24 pos / 12 lines = 2 disjoint icosa-axes subsets")
summary['e8'] = dict(shell5_positions=12, shell10_positions=12, shell8_positions=24,
                     shell8_lines=12, icosa_subsets=len(icosa_subs),
                     cub_ico_shared_lines=shared_lines(lines_of(sh5), l8))
summary['cross_e8_cub_shell8'] = cross("E8 shell5 cuboct x shell8 (both ico)", sh5, sh8)
for idx, sub in enumerate(icosa_subs):
    verts = [v for i in sub for v in (l8[i], vneg(l8[i]))]
    summary[f'cross_e8_cub_ico{idx}'] = cross(f"E8 shell5 cuboct x ico-subset{idx}", sh5, verts)
# literal set identifications (post-run refinement, disclosed in REPORT.md)
assert set(sh5) == set(cub)                                   # shell 5 IS canonical cuboctahedron
assert set(sh10) == {tuple(qmul(c, QPHI) for c in v) for v in cub}  # shell 10 = phi * cuboct
assert set(sh8) == set(ico) | set(ico2)                       # shell 8 = both icosa orientations
summary['e8_literal'] = dict(shell5_equals_canonical_cuboctahedron=True,
                             shell10_equals_phi_times_cuboctahedron=True,
                             shell8_equals_ico_union_ico_alt=True)
print("E8 literal: shell5 = canonical cuboctahedron, shell10 = phi*cuboctahedron, "
      "shell8 = ico union ico-alt (exact set equality)")
summary['sym_e8_joint'] = symmetry("E8 shell5 + shell8", [sh5, sh8])
summary['sym_e8_shell8'] = symmetry("E8 shell8 alone", [sh8])

with open(os.path.join(HERE, "summary.json"), "w") as f:
    json.dump(summary, f, indent=1, sort_keys=True)
print("ALL EXACT CHECKS PASS")
