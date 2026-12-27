#!/usr/bin/env python3
"""Crew 6015B: exact shell-incidence / octahedral-mechanism proof.

Claim under test (from Crew 6014A): for the phi-projection
p_k=(x_k+phi*x_{k+4})/sqrt(2+phi), k=0,1,2, x=root/2, of the 240 E8 roots
to 137 positions in 12 shells, neighbour counts by (chord distance,
target shell) are constant within each source shell, for all 76 exact
squared-chord values.

Mechanism proved here, exactly:
 1. The 48 signed coordinate permutations (full octahedral group O_h)
    act on the position set. The action lifts to the 8D roots: permute
    the coordinate pairs (0,4),(1,5),(2,6) as whole pairs and flip both
    signs in a pair together; the dropped pair (3,7) is fixed. The lift
    preserves the E8 root set (sign flips come in pairs, so the spinor
    parity is preserved) and intertwines with the projection, hence
    preserves fibers/multiplicities.
 2. The 12 shells are exactly the 12 octahedral orbits (transitivity on
    each shell, orbit-stabilizer 48 = |orbit| x |stabilizer|).
 3. Therefore incidence uniformity is forced: given two positions in one
    shell, a signed permutation carrying one to the other is an isometry
    preserving every shell (radius) and every chord distance, so their
    neighbour counts into each target shell at each distance coincide.
    Centroid zero and isotropic covariance per shell follow the same way.
 4. Boundary: this is weaker than an association scheme. A deterministic
    exact counterexample to constant intersection numbers is exhibited.

All decisions exact in Q(phi), a+b*phi with Fraction a,b, phi^2=phi+1.
Floats only for display ordering/printing. Stdlib only, no RNG.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
from functools import cmp_to_key
import itertools as it, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
PHI = (1 + math.sqrt(5)) / 2
ZERO = (F(0), F(0))

def qadd(x, y): return (x[0] + y[0], x[1] + y[1])
def qsub(x, y): return (x[0] - y[0], x[1] - y[1])
def qmul(x, y):
    return (x[0]*y[0] + x[1]*y[1], x[0]*y[1] + x[1]*y[0] + x[1]*y[1])
def qscale(x, s): return (x[0]*s, x[1]*s)
def qdiv(x, y):
    # via conjugate phi -> 1-phi; norm is rational
    yc = (y[0] + y[1], -y[1])
    n = qmul(y, yc); assert n[1] == 0 and n[0] != 0
    return qscale(qmul(x, yc), F(1, 1) / n[0])
def qfloat(x): return float(x[0] + x[1]*PHI)
def qstr(x):
    if x[1] == 0: return str(x[0])
    if x[0] == 0: return f"({x[1]})phi"
    return f"{x[0]}+({x[1]})phi"
def qsign(x):
    A, B = x[0] + x[1]/2, x[1]/2
    if B == 0: return (A > 0) - (A < 0)
    if A == 0: return (B > 0) - (B < 0)
    if (A > 0) == (B > 0): return 1 if A > 0 else -1
    c = (A*A > 5*B*B) - (A*A < 5*B*B)
    return c if A > 0 else -c
def qcmp(x, y): return qsign(qsub(x, y))

# --- E8 roots x2, projection positions (exact numerator keys a+b*phi) ---
roots = []
for i, j in it.combinations(range(8), 2):
    for si, sj in it.product((2, -2), repeat=2):
        v = [0]*8; v[i], v[j] = si, sj; roots.append(tuple(v))
roots += [s for s in it.product((1, -1), repeat=8)
          if sum(x < 0 for x in s) % 2 == 0]
assert len(roots) == len(set(roots)) == 240
rootset = set(roots)

def proj(r):
    return tuple((F(r[k], 2), F(r[k+4], 2)) for k in range(3))

pos = defaultdict(list)
for idx, r in enumerate(roots):
    pos[proj(r)].append(idx)
assert len(pos) == 137
assert Counter(len(v) for v in pos.values()) == Counter({1: 60, 2: 64, 4: 13})

def chord2(p, q):
    """Exact |p-q|^2 in Q(phi); keys are numerators over sqrt(2+phi)."""
    U = V = F(0)
    for (a1, b1), (a2, b2) in zip(p, q):
        da, db = a1 - a2, b1 - b2
        U += da*da + db*db
        V += 2*da*db + db*db
    return ((3*U - V)/5, (-U + 2*V)/5)   # divide by (2+phi)

ORIGIN = (ZERO, ZERO, ZERO)
def radius2(p): return chord2(p, ORIGIN)

shell_keys = sorted({radius2(p) for p in pos}, key=cmp_to_key(qcmp))
assert len(shell_keys) == 12
shell_of = {p: shell_keys.index(radius2(p)) for p in pos}
plist = sorted(pos, key=lambda p: (shell_of[p], p))
members = [[p for p in plist if shell_of[p] == s] for s in range(12)]
assert [len(m) for m in members] == [1, 8, 6, 6, 24, 12, 6, 24, 24, 8, 12, 6]
shell_mult = []
for s in range(12):
    ms = {len(pos[p]) for p in members[s]}
    assert len(ms) == 1
    shell_mult.append(ms.pop())
assert shell_mult == [4, 2, 1, 4, 2, 1, 4, 2, 1, 2, 1, 1]

# --- 1. Octahedral action and its 8D lift ---
G = [(perm, signs) for perm in it.permutations(range(3))
     for signs in it.product((1, -1), repeat=3)]
assert len(G) == 48

def act(g, p):
    perm, signs = g
    return tuple((signs[a]*p[perm[a]][0], signs[a]*p[perm[a]][1])
                 for a in range(3))

def lift(g, r):
    perm, signs = g
    nr = [0]*8
    for a in range(3):
        nr[a] = signs[a]*r[perm[a]]
        nr[a+4] = signs[a]*r[perm[a]+4]
    nr[3], nr[7] = r[3], r[7]          # dropped pair fixed
    return tuple(nr)

for g in G:
    for r in roots:
        lr = lift(g, r)
        assert lr in rootset                       # lift preserves roots
        assert proj(lr) == act(g, proj(r))         # intertwining
    for p in plist:
        q = act(g, p)
        assert q in pos                            # action on positions
        assert len(pos[q]) == len(pos[p])          # multiplicity preserved
        assert radius2(q) == radius2(p)            # shell preserved

# --- 2. Shells are exactly the octahedral orbits ---
seen, orbits = set(), []
for p in plist:
    if p in seen:
        continue
    orb = {act(g, p) for g in G}
    orbits.append(orb); seen |= orb
assert len(orbits) == 12
assert {frozenset(o) for o in orbits} == {frozenset(m) for m in members}

def pattern(p):
    """Orbit pattern type from exact squared coordinates."""
    sq = [qdiv(qmul(c, c), (F(2), F(1))) for c in p]
    zeros = sum(c == ZERO for c in p)
    nz = [v for v, c in zip(sq, p) if c != ZERO]
    if zeros == 3: return "origin"
    if zeros == 2: return "axis (t,0,0)"
    if zeros == 1:
        return "face-diagonal (t,t,0)" if nz[0] == nz[1] else "face-plane (t,u,0), t!=u"
    if len(set(nz)) == 1: return "body-diagonal (t,t,t)"
    assert len(set(nz)) == 2
    return "(t,t,u), t!=u"

shell_table = []
for s in range(12):
    rep = members[s][0]
    stab = [g for g in G if act(g, rep) == rep]
    assert len(members[s]) * len(stab) == 48       # orbit-stabilizer
    # constructive transitivity: exactly |stabilizer| transporters rep->q
    for q in members[s]:
        assert sum(1 for g in G if act(g, rep) == q) == len(stab)
    shell_table.append(dict(
        shell=s, radius=round(math.sqrt(qfloat(shell_keys[s])), 6),
        radius2_exact=qstr(shell_keys[s]), positions=len(members[s]),
        multiplicity=shell_mult[s], stabilizer=len(stab),
        pattern=pattern(rep),
        representative_display=[round(qfloat(c)/math.sqrt(2+PHI), 6) for c in rep]))
assert [t["pattern"] for t in shell_table] == [
    "origin", "body-diagonal (t,t,t)", "axis (t,0,0)", "axis (t,0,0)",
    "(t,t,u), t!=u", "face-diagonal (t,t,0)", "axis (t,0,0)",
    "(t,t,u), t!=u", "face-plane (t,u,0), t!=u", "body-diagonal (t,t,t)",
    "face-diagonal (t,t,0)", "axis (t,0,0)"]
assert [t["stabilizer"] for t in shell_table] == [48, 6, 8, 8, 2, 4, 8, 2, 2, 6, 4, 8]

# --- 3. Incidence tensor: uniformity + reciprocity + reconstruction ---
pairs = [(i, j, chord2(plist[i], plist[j]))
         for i in range(137) for j in range(i+1, 137)]
spec = Counter(d for _, _, d in pairs)
assert len(spec) == 76 and sum(spec.values()) == 9316

incidence = {}
for d2 in sorted(spec, key=cmp_to_key(qcmp)):
    per_pos = [Counter() for _ in range(137)]
    for i, j, dd in pairs:
        if dd == d2:
            per_pos[i][shell_of[plist[j]]] += 1
            per_pos[j][shell_of[plist[i]]] += 1
    A = []
    for s in range(12):
        rows = {tuple(per_pos[plist.index(p)][t] for t in range(12))
                for p in members[s]}
        assert len(rows) == 1, (d2, s)             # shell-uniform
        A.append(list(next(iter(rows))))
    # reciprocity: N_s A[s][t] = N_t A[t][s] (edge count s-t both ways)
    for s in range(12):
        for t in range(12):
            assert len(members[s])*A[s][t] == len(members[t])*A[t][s]
    # reconstruction of unweighted and multiplicity-weighted pair counts
    total = sum(len(members[s])*sum(A[s]) for s in range(12)) // 2
    assert total == spec[d2]
    weighted = sum(len(members[s])*shell_mult[s]*
                   sum(A[s][t]*shell_mult[t] for t in range(12))
                   for s in range(12)) // 2
    incidence[qstr(d2)] = dict(A=A, pairs=spec[d2], weighted_pairs=weighted)
assert sum(v["weighted_pairs"] for v in incidence.values()) == 28538

# degree sequence per shell summed over all 76 relations = 136 everywhere
for s in range(12):
    assert sum(sum(v["A"][s]) for v in incidence.values()) == 136

# --- 4. Centroid / covariance consequences, exact per shell ---
for s in range(12):
    cent = [ZERO, ZERO, ZERO]
    cov = [[ZERO]*3 for _ in range(3)]
    for p in members[s]:
        for a in range(3):
            cent[a] = qadd(cent[a], p[a])
            for b in range(3):
                cov[a][b] = qadd(cov[a][b],
                                 qdiv(qmul(p[a], p[b]), (F(2), F(1))))
    n = len(members[s])
    cov = [[qscale(cov[a][b], F(1, n)) for b in range(3)] for a in range(3)]
    assert cent == [ZERO, ZERO, ZERO]
    assert cov[0][0] == cov[1][1] == cov[2][2]
    assert all(cov[a][b] == ZERO for a in range(3) for b in range(3) if a != b)
    if s:
        trace = qadd(qadd(cov[0][0], cov[1][1]), cov[2][2])
        assert trace == shell_keys[s]              # isotropic: cov = r^2/3 I
        assert cov[0][0] == qscale(shell_keys[s], F(1, 3))

# --- 5. Boundary: not an association scheme (exact counterexample) ---
ds = sorted(spec, key=cmp_to_key(qcmp))
adj = {d: [set() for _ in range(137)] for d in ds}
rel_pairs = defaultdict(list)
for i, j, dd in pairs:
    adj[dd][i].add(j); adj[dd][j].add(i)
    rel_pairs[dd].append((i, j))
counterexample = None
for a in ds[:12]:
    for b in ds[:12]:
        for c in ds[:20]:
            vals = {}
            for (x, y) in sorted(rel_pairs[c]):
                vals.setdefault(len(adj[a][x] & adj[b][y]), (x, y))
                if len(vals) > 1:
                    break
            if len(vals) > 1:
                counterexample = dict(
                    a_d2=qstr(a), b_d2=qstr(b), c_d2=qstr(c),
                    intersection_counts=sorted(vals),
                    witness_pairs=[list(vals[v]) for v in sorted(vals)],
                    witness_shells=[[shell_of[plist[x]], shell_of[plist[y]]]
                                    for x, y in (vals[v] for v in sorted(vals))])
                break
        if counterexample: break
    if counterexample: break
assert counterexample is not None
assert counterexample["intersection_counts"] == [0, 1]

summary = dict(
    positions=137, shells=12, relations=76, group_order=48,
    shells_are_octahedral_orbits=True,
    lift_preserves_roots_and_intertwines=True,
    shell_uniform_incidence_all_76=True,
    reciprocity_and_reconstruction=True,
    centroid_zero_covariance_r2_over_3_I=True,
    association_scheme=False, counterexample=counterexample,
    shell_table=shell_table)
with open(os.path.join(HERE, "summary.json"), "w") as f:
    json.dump(summary, f, indent=1)
with open(os.path.join(HERE, "incidence_tensor.json"), "w") as f:
    json.dump(dict(
        note="A[d2][source_shell][target_shell] = neighbours per position; "
             "exact, shell-uniform for all 76 d2 (Crew 6015B)",
        incidence=incidence), f, indent=1)

print("137 positions, 12 shells, 76 exact chord relations, |O_h| = 48")
print("lift: pair-permutations + paired sign flips preserve E8 roots,")
print("      intertwine with projection, preserve multiplicity: YES")
print("shells = octahedral orbits (12 orbits, transitivity constructive): YES")
print(f"{'sh':>2} {'radius':>9} {'n':>3} {'mult':>4} {'stab':>4}  pattern")
for t in shell_table:
    print(f"{t['shell']:>2} {t['radius']:>9} {t['positions']:>3} "
          f"{t['multiplicity']:>4} {t['stabilizer']:>4}  {t['pattern']}")
print("shell-uniform incidence, all 76 d2: YES")
print("reciprocity N_s A[s][t] = N_t A[t][s], pair reconstruction: YES")
print("weighted pairs reconstructed:", 
      sum(v["weighted_pairs"] for v in incidence.values()))
print("centroid 0, covariance = (r^2/3) I exact, every shell: YES")
print("association scheme: NO -- counterexample intersection counts",
      counterexample["intersection_counts"],
      "for a,b,c d2 =", counterexample["a_d2"], ",",
      counterexample["b_d2"], ",", counterexample["c_d2"])
print("ALL EXACT CHECKS PASS")
