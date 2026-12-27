#!/usr/bin/env python3
"""Crew 6029 generator: Galois chord-spectrum certificate.

Exact arithmetic only (Q(phi), phi^2=phi+1). Stdlib only, no RNG.
Roots stored x2 as integers; position keys are retained coordinate
pairs x2. d2 stored as [a,b] rational strings meaning a+b*phi.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
import itertools as it, json, os, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ZERO, ONE = (F(0), F(0)), (F(1), F(0))

def qadd(x, y): return (x[0]+y[0], x[1]+y[1])
def qmul(x, y): return (x[0]*y[0]+x[1]*y[1], x[0]*y[1]+x[1]*y[0]+x[1]*y[1])
def qpow(x, n):
    r = ONE
    for _ in range(n): r = qmul(r, x)
    return r
def qconj(x): return (x[0]+x[1], -x[1])          # phi -> 1-phi
def qser(x): return [str(x[0]), str(x[1])]

def coord_chord2(da, db):
    # (da+phi db)^2/(2+phi); 1/(2+phi)=(3-phi)/5
    U = da*da + db*db
    V = 2*da*db + db*db
    return ((3*U - V)/5, (-U + 2*V)/5)

# --- roots (x2 integers): D8 then spinor, deterministic order ---
roots = []
for i, j in it.combinations(range(8), 2):
    for si, sj in it.product((2, -2), repeat=2):
        v = [0]*8; v[i], v[j] = si, sj; roots.append(tuple(v))
roots += [s for s in it.product((1, -1), repeat=8)
          if sum(x < 0 for x in s) % 2 == 0]
assert len(roots) == len(set(roots)) == 240
assert all(sum(x*x for x in r) == 8 for r in roots)
ridx = {r: i for i, r in enumerate(roots)}

def T(r):
    out = [0]*8
    for k in range(4):
        out[k] = r[k+4]; out[k+4] = -r[k]
    return tuple(out)

t_root_perm = [ridx[T(r)] for r in roots]

# --- positions: retained pairs k=0,1,2; key entries x2 integers ---
PAIRS = [(0, 4), (1, 5), (2, 6)]
fibers = defaultdict(list)
for idx, r in enumerate(roots):
    key = tuple((r[a], r[b]) for a, b in PAIRS)
    fibers[key].append(idx)
positions = sorted(fibers)
pidx = {p: i for i, p in enumerate(positions)}
mult = [len(fibers[p]) for p in positions]

def T_key(p): return tuple((b, -a) for a, b in p)
t_pos_perm = [pidx[T_key(p)] for p in positions]

def chord2(p, q):
    tot = ZERO
    for (a1, b1), (a2, b2) in zip(p, q):
        tot = qadd(tot, coord_chord2(F(a1-a2, 2), F(b1-b2, 2)))
    return tot

origin_key = ((0, 0), (0, 0), (0, 0))
# radius^2 = chord2 to origin position key (origin is a position)
r2 = [chord2(p, origin_key) for p in positions]
# shells sorted by float value (display/order only; equality exact)
PHI_F = (1 + 5**0.5) / 2
def qfloat(x): return float(x[0] + x[1]*PHI_F)
shell_vals = sorted(set(r2), key=qfloat)
shell_of_val = {v: i for i, v in enumerate(shell_vals)}
shell_id = [shell_of_val[v] for v in r2]
shells = []
for si, v in enumerate(shell_vals):
    members = [i for i in range(len(positions)) if shell_id[i] == si]
    shells.append({
        "shell": si, "r2": qser(v),
        "n_positions": len(members),
        "multiplicities": sorted(mult[i] for i in members),
        "conjugate_shell": shell_of_val[qconj(v)],
    })

# --- spectrum over all unordered pairs ---
spec = {}   # d2 -> [count, W]
trace_counts = Counter()
for i, j in it.combinations(range(len(positions)), 2):
    d = chord2(positions[i], positions[j])
    # B3 checked here for every pair, exact
    assert chord2(positions[t_pos_perm[i]], positions[t_pos_perm[j]]) == qconj(d)
    e = spec.setdefault(d, [0, 0])
    e[0] += 1; e[1] += mult[i]*mult[j]
    tr = qadd(d, qconj(d))
    assert tr[1] == 0
    trace_counts[tr[0]] += mult[i]*mult[j]

spectrum = []
for d in sorted(spec, key=qfloat):
    c, w = spec[d]
    cc, cw = spec[qconj(d)]
    spectrum.append({"d2": qser(d), "count": c, "W": w,
                     "conjugate_d2": qser(qconj(d)),
                     "conjugate_count": cc, "conjugate_W": cw})

moments = []
for k in range(1, 7):
    m = ZERO
    for d, (c, w) in spec.items():
        p = qpow(d, k)
        m = qadd(m, (p[0]*w, p[1]*w))
    moments.append({"k": k, "M": qser(m)})

# cycle structure of t_pos_perm
seen, cycles = set(), []
for i in range(len(positions)):
    if i in seen: continue
    cyc, j = [], i
    while j not in seen:
        seen.add(j); cyc.append(j); j = t_pos_perm[j]
    cycles.append(len(cyc))

cert = {
    "theorem": "Galois chord-spectrum theorem (Crew 6029)",
    "conventions": {
        "roots_x2": "integer vectors, norm^2=8 (standard roots norm^2=2)",
        "projection": "P(x)_k=(x_k+phi*x_{k+4})/sqrt(2+phi), k=0,1,2",
        "position_key_x2": "retained pairs (x_k,x_{k+4}) x2, k=0,1,2",
        "d2": "[a,b] rational strings meaning a+b*phi",
        "T": "(a,b)->(b,-a) on each coordinate pair",
    },
    "roots_x2": [list(r) for r in roots],
    "t_root_perm": t_root_perm,
    "positions_x2": [[list(pair) for pair in p] for p in positions],
    "fibers": [fibers[p] for p in positions],
    "multiplicities": mult,
    "t_pos_perm": t_pos_perm,
    "shell_id": shell_id,
    "shells": shells,
    "spectrum": spectrum,
    "moments": moments,
    "trace_weighted_counts": {str(k): trace_counts[k]
                              for k in sorted(trace_counts)},
    "cycle_lengths": sorted(Counter(cycles).items()),
    "totals": {"roots": 240, "positions": len(positions),
               "pairs": sum(c for c, w in spec.values()),
               "weighted_pairs": sum(w for c, w in spec.values()),
               "distinct_d2": len(spec)},
}
out = os.path.join(HERE, "certificate.json")
with open(out, "w") as f:
    json.dump(cert, f, sort_keys=True, separators=(",", ":"))
    f.write("\n")
h = hashlib.sha256(open(out, "rb").read()).hexdigest()
with open(os.path.join(HERE, "manifest.sha256"), "w") as f:
    f.write(f"{h}  certificate.json\n")
print(f"positions={len(positions)} shells={len(shell_vals)} "
      f"distinct_d2={len(spec)} pairs={cert['totals']['pairs']} "
      f"W={cert['totals']['weighted_pairs']}")
print("fiber census", dict(sorted(Counter(mult).items())))
print("moments", [(m["k"], m["M"]) for m in moments])
print("trace values", sorted(str(k) for k in trace_counts))
print("cycles", cert["cycle_lengths"])
print("certificate sha256", h)
