#!/usr/bin/env python3
"""Crew 6015A: proof mechanism for Galois-closed E8 chord spectrum.

Theorem (proved in REPORT.md, verified here exactly):
  Projection P(x)_k = (x_k + phi*x_{k+4})/sqrt(2+phi), k=0,1,2,
  x an E8 root.  Let T act on R^8 by, for each pair (a,b)=(x_k,x_{k+4}),
  k=0..3:  T(a,b) = (b,-a)   (quarter-turn in each coordinate-pair plane).
  Then (i) T permutes the 240 E8 roots, (ii) T induces a multiplicity-
  preserving bijection on the 137 projected positions, and
  (iii) d2(Tp,Tq) = Galois-conjugate of d2(p,q) for every pair.
  Hence the chord spectrum is Galois-invariant as a multiset, unweighted
  and multiplicity-weighted; all weighted moments are rational.

All decisions exact: roots are integer vectors (2x the usual root, entries
in {0,+-2} for D8 roots, {+-1} for spinor roots); squared chords are
elements a+b*phi of Q(phi) with Fraction a,b, phi^2=phi+1.
Floats are used only to sort/print display values.
Stdlib only, no RNG.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
import itertools as it, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
PHI = (1 + math.sqrt(5)) / 2
ZERO, ONE = (F(0), F(0)), (F(1), F(0))

def qadd(x, y): return (x[0] + y[0], x[1] + y[1])
def qsub(x, y): return (x[0] - y[0], x[1] - y[1])
def qmul(x, y):  # phi^2 = phi+1
    return (x[0]*y[0] + x[1]*y[1], x[0]*y[1] + x[1]*y[0] + x[1]*y[1])
def qscale(x, s): return (x[0]*s, x[1]*s)
def qpow(x, n):
    r = ONE
    for _ in range(n): r = qmul(r, x)
    return r
def qconj(x): return (x[0] + x[1], -x[1])          # phi -> 1-phi
def qfloat(x): return float(x[0] + x[1]*PHI)
def qstr(x):
    if x[1] == 0: return str(x[0])
    if x[0] == 0: return f"({x[1]})phi"
    return f"{x[0]}+({x[1]})phi"

checks = []
def check(name, ok):
    checks.append((name, bool(ok)))
    assert ok, name

# ---------- algebraic identities (exact in Q(phi)) ----------
phi = (F(0), F(1))
phi_prime = qconj(phi)                              # 1-phi = -1/phi
check("phi' = 1-phi", phi_prime == (F(1), F(-1)))
# key normalisation identity: phi^2 (3-phi) = 2+phi, i.e.
# phi^2/(2+phi) = 1/(3-phi) = 1/(2+phi')
check("phi^2*(3-phi) = 2+phi",
      qmul(qpow(phi, 2), (F(3), F(-1))) == (F(2), F(1)))
check("2+phi' = 3-phi", qadd((F(2), F(0)), phi_prime) == (F(3), F(-1)))
# b - phi*a = -phi*(a + phi'*b) as polynomial identity in a,b:
# check coefficients of a and b separately in Q(phi)
check("coeff a: -phi = -phi*1", qscale(phi, F(-1)) == qmul(qscale(phi, F(-1)), ONE))
check("coeff b: 1 = -phi*phi'", ONE == qmul(qscale(phi, F(-1)), phi_prime))

# per-coordinate trace identity, all half-integer differences in range:
# (da+phi db)^2/(2+phi) + conj = da^2+db^2.
# Division by (2+phi) is multiplication by (3-phi)/5.
def coord_chord2(da, db):
    # da, db Fractions (actual root-coordinate differences)
    U = da*da + db*db
    V = 2*da*db + db*db
    return ((3*U - V)/5, (-U + 2*V)/5)
trace_id_ok = True
for dai in range(-8, 9):
    for dbi in range(-8, 9):
        da, db = F(dai, 2), F(dbi, 2)
        c = coord_chord2(da, db)
        if qadd(c, qconj(c)) != (da*da + db*db, F(0)):
            trace_id_ok = False
check("trace identity (da+phi db)^2/(2+phi)+conj = da^2+db^2 (289 cases)",
      trace_id_ok)

# ---------- E8 roots (x2 scaling) and the quarter-turn T ----------
roots = []
for i, j in it.combinations(range(8), 2):
    for si, sj in it.product((2, -2), repeat=2):
        v = [0]*8; v[i], v[j] = si, sj; roots.append(tuple(v))
roots += [s for s in it.product((1, -1), repeat=8)
          if sum(x < 0 for x in s) % 2 == 0]
check("240 roots", len(roots) == len(set(roots)) == 240)
check("root norm^2 = 8 (x2 scaling)",
      all(sum(x*x for x in r) == 8 for r in roots))
root_index = {r: i for i, r in enumerate(roots)}
d8 = [r for r in roots if 0 in r]
spinor = [r for r in roots if 0 not in r]
check("112 D8 + 128 spinor", (len(d8), len(spinor)) == (112, 128))

def T(r):
    """Quarter-turn in each pair plane (x_k, x_{k+4}) -> (x_{k+4}, -x_k)."""
    out = [0]*8
    for k in range(4):
        out[k] = r[k+4]
        out[k+4] = -r[k]
    return tuple(out)

check("T permutes all 240 roots", all(T(r) in root_index for r in roots))
check("T maps D8 roots to D8 roots", all(T(r) in set(d8) for r in d8))
check("T maps spinor roots to spinor roots",
      all(T(r) in set(spinor) for r in spinor))
check("T^2 = -identity on roots",
      all(T(T(r)) == tuple(-x for x in r) for r in roots))
check("T^4 = identity, T != id, T^2 != id (order exactly 4)",
      all(T(T(T(T(r)))) == r for r in roots)
      and any(T(r) != r for r in roots)
      and any(T(T(r)) != r for r in roots))
check("T is orthogonal: inner products preserved (all root pairs)",
      all(sum(T(a)[k]*T(b)[k] for k in range(8))
          == sum(a[k]*b[k] for k in range(8))
          for a in roots for b in roots))
# spinor parity mechanism, counted explicitly:
# new minus count = minus_b + (4 - minus_a); parity = minus_a+minus_b (mod 2)
parity_ok = True
for r in spinor:
    ma = sum(1 for k in range(4) if r[k] < 0)
    mb = sum(1 for k in range(4) if r[k+4] < 0)
    new_minus = sum(1 for x in T(r) if x < 0)
    if new_minus != mb + (4 - ma) or new_minus % 2 != 0:
        parity_ok = False
check("spinor parity: new #minus = #minus_b + 4 - #minus_a, always even",
      parity_ok)

# ---------- positions, fibers, induced bijection ----------
PAIRS = [(0, 4), (1, 5), (2, 6), (3, 7)]

def build(drop=3):
    """Fiber dict: position key -> root indices. Key entries are
    (a,b) = actual root coords (x_k, x_{k+4}) for retained pairs;
    projected coordinate is (a+phi b)/sqrt(2+phi)."""
    use = [PAIRS[k] for k in range(4) if k != drop]
    pos = defaultdict(list)
    for idx, r in enumerate(roots):
        key = tuple((F(r[a], 2), F(r[b], 2)) for a, b in use)
        pos[key].append(idx)
    return pos

def chord2(p, q):
    tot = ZERO
    for (a1, b1), (a2, b2) in zip(p, q):
        tot = qadd(tot, coord_chord2(a1 - a2, b1 - b2))
    return tot

def T_key(p):
    """Induced map on position keys: (a,b) -> (b,-a) per retained pair."""
    return tuple((b, -a) for a, b in p)

results = {}
for drop in range(4):
    pos = build(drop)
    plist = sorted(pos)
    mult = {p: len(pos[p]) for p in plist}
    # induced map is a bijection on positions, multiplicity-preserving,
    # and maps fibers onto fibers via T on roots
    check(f"drop={drop}: T_key bijection on {len(plist)} positions",
          sorted(T_key(p) for p in plist) == plist)
    check(f"drop={drop}: multiplicity preserved",
          all(mult[T_key(p)] == mult[p] for p in plist))
    check(f"drop={drop}: T maps each fiber onto image fiber",
          all(sorted(root_index[T(roots[i])] for i in pos[p])
              == sorted(pos[T_key(p)]) for p in plist))
    # THE identity: every pair
    ident_ok = all(chord2(T_key(p), T_key(q)) == qconj(chord2(p, q))
                   for p, q in it.combinations(plist, 2))
    check(f"drop={drop}: d2(Tp,Tq) = conj(d2(p,q)) all pairs", ident_ok)
    # spectrum census (corollary, recomputed)
    spec = {}
    for p, q in it.combinations(plist, 2):
        d2 = chord2(p, q)
        e = spec.setdefault(d2, [0, 0])
        e[0] += 1; e[1] += mult[p]*mult[q]
    check(f"drop={drop}: spectrum Galois-invariant multiset (76 values)",
          len(spec) == 76
          and all(qconj(d) in spec and spec[qconj(d)] == spec[d]
                  for d in spec))
    results[drop] = (pos, plist, mult, spec)

pos, plist, mult, spec = results[3]
check("137 positions, multiplicities 60x1+64x2+13x4",
      len(plist) == 137
      and Counter(mult.values()) == Counter({1: 60, 2: 64, 4: 13}))
check("9316 unweighted pairs, 28538 weighted",
      sum(v[0] for v in spec.values()) == 9316
      and sum(v[1] for v in spec.values()) == 28538)

# ---------- shells permuted by conjugation ----------
origin = tuple((F(0), F(0)) for _ in range(3))
r2_of = {p: chord2(p, origin) for p in plist}
shell_vals = sorted(set(r2_of.values()), key=qfloat)
check("12 shells", len(shell_vals) == 12)
check("radius^2(Tp) = conj(radius^2(p)) all positions",
      all(r2_of[T_key(p)] == qconj(r2_of[p]) for p in plist))
shell_perm = []
for i, v in enumerate(shell_vals):
    j = shell_vals.index(qconj(v))
    n = sum(1 for p in plist if r2_of[p] == v)
    m = mult[[p for p in plist if r2_of[p] == v][0]]
    shell_perm.append(dict(shell=i, r2=qstr(v), radius=round(math.sqrt(qfloat(v)), 6),
                           positions=n, multiplicity=m, conjugate_shell=j))
check("shell conjugation is an involution",
      all(shell_perm[shell_perm[i]["conjugate_shell"]]["conjugate_shell"] == i
          for i in range(12)))

# ---------- cycle structure of induced position map ----------
seen, cycles = set(), []
for p in plist:
    if p in seen: continue
    cyc, q = [], p
    while q not in seen:
        seen.add(q); cyc.append(q); q = T_key(q)
    cycles.append(cyc)
cycle_census = Counter(len(c) for c in cycles)
check("position-map cycles partition 137",
      sum(k*v for k, v in cycle_census.items()) == 137)

# ---------- trace census + moments (corollaries) ----------
trace_spec = defaultdict(lambda: [0, 0])
moments = {k: ZERO for k in range(1, 7)}
for p, q in it.combinations(plist, 2):
    d2 = chord2(p, q); w = mult[p]*mult[q]
    tr = qadd(d2, qconj(d2))
    e = trace_spec[tr]; e[0] += 1; e[1] += w
    # trace = sum of squared coord differences over retained 6 coords
    partial = sum((a1-a2)**2 + (b1-b2)**2
                  for (a1, b1), (a2, b2) in zip(p, q))
    assert tr == (partial, F(0))
    for k in moments:
        moments[k] = qadd(moments[k], qscale(qpow(d2, k), F(w)))
check("trace takes exactly 10 rational values",
      len(trace_spec) == 10 and all(k[1] == 0 for k in trace_spec))
check("all weighted moments M1..M6 rational (phi coeff 0)",
      all(moments[k][1] == 0 for k in moments))
expected_moments = {1: F(43200), 2: F(97200), 3: F(277200),
                    4: F(4637736, 5), 5: F(3491532), 6: F(28824741, 2)}
check("moments match Crew 6014A census",
      all(moments[k] == (expected_moments[k], F(0)) for k in moments))

# ---------- generalisation: every coordinate-pair subset ----------
# The proof never uses "3 of 4": for ANY nonempty subset S of the four
# pairs, projection onto S and the same T give d2(Tp,Tq)=conj(d2(p,q)).
subset_rows = []
for r in range(1, 5):
    for S in it.combinations(range(4), r):
        posS = defaultdict(list)
        for idx, root in enumerate(roots):
            key = tuple((F(root[PAIRS[k][0]], 2), F(root[PAIRS[k][1]], 2))
                        for k in S)
            posS[key].append(idx)
        plS = sorted(posS)
        ok = (sorted(T_key(p) for p in plS) == plS
              and all(len(posS[T_key(p)]) == len(posS[p]) for p in plS)
              and all(chord2(T_key(p), T_key(q)) == qconj(chord2(p, q))
                      for p, q in it.combinations(plS, 2)))
        check(f"subset S={S}: {len(plS)} positions, T conjugates chords", ok)
        subset_rows.append((S, len(plS)))
# physical/internal swap, coefficient-exact:
#   numerator_phys(Tx) = b - phi a   = -phi * (a + phi' b) = -phi*numerator_int(x)
#   numerator_int(Tx)  = b - phi' a  = (1/phi) * (a + phi b);  1/phi = phi-1
check("numerator_int(Tx) coeff: b-phi'a = (phi-1)(a+phi b)",
      qmul((F(-1), F(1)), ONE) == (F(-1), F(1))            # coeff of a: phi-1 = -phi'
      and qmul((F(-1), F(1)), phi) == ONE)                  # coeff of b: (phi-1)phi = 1

# ---------- controls: the sign in T is essential ----------
def S(r):  # swap without sign: (a,b)->(b,a)
    out = [0]*8
    for k in range(4):
        out[k] = r[k+4]; out[k+4] = r[k]
    return tuple(out)
check("control S(a,b)=(b,a) also permutes roots",
      all(S(r) in root_index for r in roots))
def S_key(p): return tuple((b, a) for a, b in p)
s_fail = sum(1 for p, q in it.combinations(plist, 2)
             if chord2(S_key(p), S_key(q)) != qconj(chord2(p, q)))
check("control S does NOT conjugate chords (sign essential)", s_fail > 0)

def U(r):  # sign flip only on second half: (a,b)->(a,-b)
    out = list(r)
    for k in range(4): out[k+4] = -r[k+4]
    return tuple(out)
u_preserves = all(U(r) in root_index for r in roots)

# ---------- report ----------
print("Crew 6015A - Galois proof mechanism: quarter-turn T(a,b)=(b,-a)")
print(f"positions={len(plist)} spectrum values={len(spec)} "
      f"unweighted pairs={sum(v[0] for v in spec.values())} "
      f"weighted pairs={sum(v[1] for v in spec.values())}")
print("shell permutation under conjugation (shell -> conjugate shell):")
for s in shell_perm:
    print(f"  shell {s['shell']:2d} r2={s['r2']:>14s} r={s['radius']:.6f} "
          f"pos={s['positions']:2d} mult={s['multiplicity']} "
          f"-> shell {s['conjugate_shell']:2d}")
print(f"position-map cycle census (length: count): "
      f"{dict(sorted(cycle_census.items()))}")
print("trace values (weighted counts): "
      + ", ".join(f"{k[0]}:{v[1]}" for k, v in
                  sorted(trace_spec.items(), key=lambda kv: kv[0][0])))
print("weighted moments: "
      + ", ".join(f"M{k}={moments[k][0]}" for k in sorted(moments)))
print("subset generalisation (pairs kept: positions): "
      + ", ".join(f"{''.join(map(str, S))}:{n}" for S, n in subset_rows))
print(f"control S=(b,a): chord-conjugation failures {s_fail}/9316 pairs")
print(f"control U=(a,-b) preserves root set: {u_preserves}")
for name, ok in checks:
    print(f"  {'PASS' if ok else 'FAIL'}  {name}")
print(f"ALL EXACT CHECKS PASS ({len(checks)}/{len(checks)})")

summary = dict(
    theorem="T(a,b)=(b,-a) per coordinate pair permutes E8 roots, induces "
            "multiplicity-preserving bijection on 137 positions, and "
            "d2(Tp,Tq)=conj(d2(p,q)); spectrum Galois-invariant multiset.",
    positions=len(plist), spectrum_values=len(spec),
    shell_permutation=shell_perm,
    cycle_census={str(k): v for k, v in sorted(cycle_census.items())},
    trace_values={str(k[0]): v for k, v in
                  sorted(trace_spec.items(), key=lambda kv: kv[0][0])},
    moments={f"M{k}": str(moments[k][0]) for k in sorted(moments)},
    subsets={",".join(map(str, S)): n for S, n in subset_rows},
    control_S_failures=s_fail, control_U_preserves_roots=u_preserves,
    checks=[name for name, _ in checks],
)
with open(os.path.join(HERE, "summary.json"), "w") as f:
    json.dump(summary, f, indent=2)
