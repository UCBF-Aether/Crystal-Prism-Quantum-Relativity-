#!/usr/bin/env python3
"""Crew 6029 independent verifier. No shared code with generator.

Independent choices:
- Roots re-derived from the E8 lattice definition: x2-integer vectors
  with all coordinates of equal parity and squared norm 8 (x2 scale),
  found by bounded enumeration -- not the D8+spinor construction.
- Arithmetic in Q(sqrt5): value u+v*sqrt5. phi=(1+sqrt5)/2, so
  a+b*phi = (a+b/2)+(b/2)*sqrt5; Galois conjugation is sqrt5 -> -sqrt5.
- Spectrum, shells, moments, trace all recomputed from the
  certificate's positions/fibers and compared for exact equality,
  and against the preregistered expected values.
Usage: verify_independent.py [cert_path]  (default certificate.json;
manifest checked only for the default path)
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
import itertools as it, json, os, sys, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
cert_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "certificate.json")
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

if len(sys.argv) == 1:
    man = open(os.path.join(HERE, "manifest.sha256")).read().split()
    h = hashlib.sha256(open(cert_path, "rb").read()).hexdigest()
    check("manifest sha256 matches certificate", man[0] == h)

cert = json.load(open(cert_path))

# --- Q(sqrt5) arithmetic: (u, v) = u + v*sqrt5 ---
def sadd(x, y): return (x[0]+y[0], x[1]+y[1])
def smul(x, y): return (x[0]*y[0]+5*x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def sconj(x): return (x[0], -x[1])
def spow(x, n):
    r = (F(1), F(0))
    for _ in range(n): r = smul(r, x)
    return r
def from_cert(pair):  # a+b*phi -> Q(sqrt5)
    a, b = F(pair[0]), F(pair[1])
    return (a + b/2, b/2)

def coord_d2(da2, db2):
    # da, db actual = x2/2. Numerator da+phi*db in Q(sqrt5):
    da, db = F(da2, 2), F(db2, 2)
    N = (da + db/2, db/2)
    num = smul(N, N)
    # divide by 2+phi = 5/2 + sqrt5/2; norm of denominator = 5
    return smul(num, (F(1, 2), F(-1, 10)))  # (5/2 - sqrt5/2)/5

def chord2(p, q):
    tot = (F(0), F(0))
    for (a1, b1), (a2, b2) in zip(p, q):
        tot = sadd(tot, coord_d2(a1-a2, b1-b2))
    return tot

# --- roots from lattice definition ---
lat = set()
for v in it.product(range(-2, 3), repeat=8):
    if sum(x*x for x in v) != 8: continue
    if len({x % 2 for x in v}) != 1: continue   # all equal parity
    if sum(v) % 4 != 0: continue                # even coordinate sum
    lat.add(v)
check("lattice enumeration gives 240 roots", len(lat) == 240)
cert_roots = [tuple(r) for r in cert["roots_x2"]]
check("certificate roots = lattice root set exactly",
      len(cert_roots) == 240 and set(cert_roots) == lat)

def T(r):
    out = [0]*8
    for k in range(4):
        out[k] = r[k+4]; out[k+4] = -r[k]
    return tuple(out)
ridx = {r: i for i, r in enumerate(cert_roots)}
check("T permutes roots, cert t_root_perm correct",
      cert["t_root_perm"] == [ridx[T(r)] for r in cert_roots])
check("T^2=-I, order exactly 4",
      all(T(T(r)) == tuple(-x for x in r) for r in cert_roots)
      and any(T(r) != r for r in cert_roots))

# --- positions / fibers recomputed from cert roots ---
fib = defaultdict(list)
for idx, r in enumerate(cert_roots):
    key = tuple((r[k], r[k+4]) for k in range(3))
    fib[key].append(idx)
positions = [tuple(tuple(pair) for pair in p) for p in cert["positions_x2"]]
check("137 positions, set equals recomputed fibers",
      len(positions) == 137 and set(positions) == set(fib))
check("fibers and multiplicities correct",
      all(sorted(cert["fibers"][i]) == sorted(fib[p])
          for i, p in enumerate(positions))
      and cert["multiplicities"] == [len(fib[p]) for p in positions])
check("fiber census 60x1+64x2+13x4",
      Counter(cert["multiplicities"]) == Counter({1: 60, 2: 64, 4: 13}))
mult = cert["multiplicities"]

def T_key(p): return tuple((b, -a) for a, b in p)
pidx = {p: i for i, p in enumerate(positions)}
check("t_pos_perm correct, multiplicity-preserving bijection",
      cert["t_pos_perm"] == [pidx[T_key(p)] for p in positions]
      and all(mult[cert["t_pos_perm"][i]] == mult[i] for i in range(137)))
check("fibers map onto fibers under T",
      all({cert["t_root_perm"][j] for j in cert["fibers"][i]}
          == set(cert["fibers"][cert["t_pos_perm"][i]]) for i in range(137)))
seen, cyc = set(), Counter()
for i in range(137):
    if i in seen: continue
    n, j = 0, i
    while j not in seen:
        seen.add(j); n += 1; j = cert["t_pos_perm"][j]
    cyc[n] += 1
check("cycle structure 1 fixed + 34 4-cycles",
      cyc == Counter({1: 1, 4: 34})
      and [list(x) for x in sorted(cyc.items())] == cert["cycle_lengths"])

# --- shells ---
origin = ((0, 0), (0, 0), (0, 0))
r2 = [chord2(p, origin) for p in positions]
shell_vals = sorted(set(r2), key=lambda x: float(x[0]) + float(x[1])*5**0.5)
check("12 shells", len(shell_vals) == 12 and len(cert["shells"]) == 12)
sidx = {v: i for i, v in enumerate(shell_vals)}
check("shell_id correct for every position",
      cert["shell_id"] == [sidx[v] for v in r2])
shell_ok = True
for si, v in enumerate(shell_vals):
    sh = cert["shells"][si]
    members = [i for i in range(137) if sidx[r2[i]] == si]
    if not (from_cert(sh["r2"]) == v and sh["shell"] == si
            and sh["n_positions"] == len(members)
            and sh["multiplicities"] == sorted(mult[i] for i in members)
            and sh["conjugate_shell"] == sidx[sconj(v)]):
        shell_ok = False
check("shell table exact incl. conjugate pairing", shell_ok)
fixed = [si for si, v in enumerate(shell_vals) if sconj(v) == v]
check("exactly 2 self-conjugate shells (origin, r2=1), 5 pairs",
      len(fixed) == 2
      and sorted(shell_vals[si] for si in fixed) == [(F(0), F(0)), (F(1), F(0))])

# --- spectrum + B3 over all pairs ---
spec, trace_counts, b3 = {}, Counter(), True
for i, j in it.combinations(range(137), 2):
    d = chord2(positions[i], positions[j])
    if chord2(positions[cert["t_pos_perm"][i]],
              positions[cert["t_pos_perm"][j]]) != sconj(d):
        b3 = False
    e = spec.setdefault(d, [0, 0]); e[0] += 1; e[1] += mult[i]*mult[j]
    tr = sadd(d, sconj(d))
    assert tr[1] == 0
    trace_counts[tr[0]] += mult[i]*mult[j]
check("B3: d2(Tp,Tq)=conj(d2(p,q)) all 9316 pairs", b3)
check("76 distinct d2, totals 9316 / W 28538",
      len(spec) == 76
      and sum(c for c, w in spec.values()) == 9316
      and sum(w for c, w in spec.values()) == 28538
      and cert["totals"] == {"roots": 240, "positions": 137, "pairs": 9316,
                             "weighted_pairs": 28538, "distinct_d2": 76})
check("Galois-invariant multiset: counts and W preserved",
      all(spec[sconj(d)] == cw for d, cw in spec.items()))
cert_spec = {from_cert(e["d2"]): e for e in cert["spectrum"]}
check("certificate spectrum table exact",
      len(cert_spec) == 76 and all(
          d in cert_spec and cert_spec[d]["count"] == c
          and cert_spec[d]["W"] == w
          and from_cert(cert_spec[d]["conjugate_d2"]) == sconj(d)
          and cert_spec[d]["conjugate_count"] == spec[sconj(d)][0]
          and cert_spec[d]["conjugate_W"] == spec[sconj(d)][1]
          for d, (c, w) in spec.items()))

# --- moments + trace ---
expected_M = {1: F(43200), 2: F(97200), 3: F(277200),
              4: F(4637736, 5), 5: F(3491532), 6: F(28824741, 2)}
mom_ok = True
for entry in cert["moments"]:
    k = entry["k"]
    m = (F(0), F(0))
    for d, (c, w) in spec.items():
        p = spow(d, k); m = sadd(m, (p[0]*w, p[1]*w))
    if not (m == (expected_M[k], F(0)) and from_cert(entry["M"]) == m):
        mom_ok = False
check("weighted moments k=1..6 rational, preregistered values", mom_ok)
check("trace exactly 10 values, weighted counts exact",
      set(trace_counts) == {F(1), F(3, 2), F(2), F(3), F(7, 2), F(4),
                            F(5), F(11, 2), F(6), F(8)}
      and cert["trace_weighted_counts"]
          == {str(k): trace_counts[k] for k in sorted(trace_counts)})

print("ALL CHECKS PASS" if not fails else f"FAILURES: {fails}")
sys.exit(1 if fails else 0)
