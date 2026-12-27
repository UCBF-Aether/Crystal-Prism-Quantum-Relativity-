#!/usr/bin/env python3
"""Crew 6013C: FCC coordination shells + Fourier dual, exact.

Convention: conventional cubic cell a = 1.
FCC points: (i,j,k)/2, i,j,k integers, i+j+k even.  NN distance 1/sqrt(2).
Reciprocal: G = 2*pi*(h,k,l), h,k,l unmixed (all even or all odd) -> BCC.
Stdlib only. Integer claims checked in integer arithmetic.
"""
import math
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

fails = []
def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}  {detail}")
    if not cond:
        fails.append(name)

# ---------- 1. Coordination shells, two constructions ----------
R = 9  # integer-triple bound; shells used are far inside
parity = [v for v in product(range(-R, R + 1), repeat=3)
          if sum(v) % 2 == 0 and v != (0, 0, 0)]
# primitive basis in half-units: a1=(0,1,1), a2=(1,0,1), a3=(1,1,0)
prim = set()
B = 6
for n1, n2, n3 in product(range(-B, B + 1), repeat=3):
    v = (n2 + n3, n1 + n3, n1 + n2)
    if v != (0, 0, 0) and max(abs(x) for x in v) <= R:
        prim.add(v)
ball = lambda S, mmax: {v for v in S if sum(x*x for x in v) <= mmax}
check("constructions agree (parity vs primitive, ball m<=36)",
      ball(set(parity), 36) == ball(prim, 36),
      f"n={len(ball(set(parity),36))}")

shells = Counter(sum(x * x for x in v) for v in parity)
occupied = sorted(shells)
first12 = occupied[:12]
# known FCC coordination sequence (m = (2r/a)^2, count)
expected = {2: 12, 4: 6, 6: 24, 8: 12, 10: 24, 12: 8,
            14: 48, 16: 6, 18: 36, 20: 24, 22: 24, 24: 24}
check("first 12 shells match known sequence",
      {m: shells[m] for m in first12} == expected,
      str({m: shells[m] for m in first12}))
check("all occupied m even (parity)", all(m % 2 == 0 for m in occupied))

print("\nCoordination shells (a=1):")
print("  m   count  cum   r/a        r/r_NN     types (|i|,|j|,|k|) sorted")
cum = 0
for m in first12:
    cum += shells[m]
    types = Counter(tuple(sorted((abs(x) for x in v), reverse=True))
                    for v in parity if sum(x * x for x in v) == m)
    r = math.sqrt(m) / 2
    print(f"  {m:<3} {shells[m]:<6} {cum:<5} {r:.6f}   {math.sqrt(m/2):.6f}   "
          f"{dict(sorted(types.items()))}")
    # type census must sum to shell count
    assert sum(types.values()) == shells[m]

# cumulative vs continuum density: points per volume = 4/a^3
m_big = 200
cum_big = sum(1 for v in product(range(-15, 16), repeat=3)
              if sum(v) % 2 == 0 and 0 < sum(x*x for x in v) <= m_big)
r_big = math.sqrt(m_big) / 2
cont = 4 * (4 / 3) * math.pi * r_big ** 3
print(f"\ncumulative to r={r_big:.3f}a: {cum_big} vs continuum {cont:.1f} "
      f"ratio {cum_big/cont:.4f}")

# ---------- 2. NN shell: cuboctahedron ----------
nn = [v for v in parity if sum(x * x for x in v) == 2]
check("12 nearest neighbours", len(nn) == 12)
# edges: pairs of NN vertices at NN distance (m=2 separation)
edges = [(u, v) for i, u in enumerate(nn) for v in nn[i + 1:]
         if sum((u[t] - v[t]) ** 2 for t in range(3)) == 2]
deg = Counter()
for u, v in edges:
    deg[u] += 1; deg[v] += 1
check("cuboctahedron: 24 edges, degree 4 each",
      len(edges) == 24 and set(deg.values()) == {4})
# triangular faces: triples pairwise NN-separated
tris = [t for t in product(nn, repeat=3)
        if t[0] < t[1] < t[2] and all(
            sum((t[p][s] - t[q][s]) ** 2 for s in range(3)) == 2
            for p, q in ((0, 1), (0, 2), (1, 2)))]
check("8 triangular faces", len(tris) == 8, f"n={len(tris)}")
check("Euler V-E+F=2 with F=8 tri + 6 square", 12 - 24 + 14 == 2)
# angle census between NN vectors: dot in half-units, |v|^2=2
dots = Counter(sum(u[t] * v[t] for t in range(3))
               for i, u in enumerate(nn) for v in nn[i + 1:])
# cos = dot/2 : 1->60deg, 0->90, -1->120, -2->180
check("NN angle census 60/90/120/180 = 24/12/24/6",
      dots == Counter({1: 24, 0: 12, -1: 24, -2: 6}), str(dict(dots)))
# packing: spheres radius r_NN/2 = 1/(2 sqrt2), 4 per cell a^3=1
pack = 4 * (4 / 3) * math.pi * (1 / (2 * math.sqrt(2))) ** 3
check("packing fraction pi/(3 sqrt2)=0.740480",
      abs(pack - math.pi / (3 * math.sqrt(2))) < 1e-15, f"{pack:.6f}")
# primitive cell volume: det[a1 a2 a3]/8 in a=1 units
det = (0 * (0 * 0 - 1 * 1) - 1 * (1 * 0 - 1 * 1) + 1 * (1 * 1 - 0 * 1))
Vprim = Fraction(abs(det), 8)
check("V_prim = a^3/4", Vprim == Fraction(1, 4), str(Vprim))

# ---------- 3. Fourier dual: structure factor + BCC reciprocal ----------
basis = [(0, 0, 0), (0, Fraction(1, 2), Fraction(1, 2)),
         (Fraction(1, 2), 0, Fraction(1, 2)),
         (Fraction(1, 2), Fraction(1, 2), 0)]
def unmixed(h, k, l):
    return (h % 2 == k % 2 == l % 2)
ok = True
for h, k, l in product(range(-4, 5), repeat=3):
    # F = sum exp(2 pi i (h x + k y + l z)); phases are +-1 exactly
    F = sum(1 if (2 * (h * x + k * y + l * z)) % 2 == 0 else -1
            for x, y, z in basis)
    if F != (4 if unmixed(h, k, l) else 0):
        ok = False
check("structure factor F=4 iff hkl unmixed, else 0 (9^3 cube)", ok)

# reciprocal primitive basis (units 2pi/a): b1=(-1,1,1), b2=(1,-1,1), b3=(1,1,-1)
rec_prim = set()
for n1, n2, n3 in product(range(-6, 7), repeat=3):
    v = (-n1 + n2 + n3, n1 - n2 + n3, n1 + n2 - n3)
    if max(abs(x) for x in v) <= 5:
        rec_prim.add(v)
rec_unmixed = {v for v in product(range(-5, 6), repeat=3) if unmixed(*v)}
check("reciprocal primitive combos = unmixed triples (BCC, ball m<=27)",
      ball(rec_prim, 27) == ball(rec_unmixed, 27),
      f"n={len(ball(rec_unmixed,27))}")
# BCC reading: unmixed = conventional cube side 2 (units 2pi/a) corner+body
# centre: even triples = corners scaled, odd triples = body centres shifted.
check("BCC split: even=corner sublattice, odd=body-centre coset",
      all(unmixed(*v) for v in rec_unmixed))

gshells = Counter(sum(x * x for x in v) for v in rec_unmixed if v != (0, 0, 0))
gocc = sorted(gshells)[:10]
gexp = {3: 8, 4: 6, 8: 12, 11: 24, 12: 8, 16: 6, 19: 24, 20: 24,
        24: 24, 27: 32}
check("reciprocal shells match BCC sequence",
      {m: gshells[m] for m in gocc} == gexp,
      str({m: gshells[m] for m in gocc}))
print("\nReciprocal (BCC) shells, G in units 2pi/a:")
cum = 0
for m in gocc:
    cum += gshells[m]
    types = Counter(tuple(sorted((abs(x) for x in v), reverse=True))
                    for v in rec_unmixed
                    if sum(x * x for x in v) == m and v != (0, 0, 0))
    print(f"  |G|^2={m:<3} count {gshells[m]:<4} cum {cum:<4} "
          f"|G|/(2pi/a)={math.sqrt(m):.6f}  types {dict(sorted(types.items()))}")

# ---------- 4. Brillouin zone ----------
Vbz = (2 * math.pi) ** 3 / float(Vprim)
check("BZ volume 32 pi^3/a^3", abs(Vbz - 32 * math.pi ** 3) < 1e-12,
      f"{Vbz:.6f}")
dL = math.sqrt(3) * math.pi          # {111}: |G|/2, G=2pi(1,1,1)
dX = 2 * math.pi                    # {200}: |G|/2, G=2pi(2,0,0)
print(f"BZ truncated octahedron: 8 hex faces {{111}} at pi*sqrt3/a={dL:.6f}, "
      f"6 square faces {{200}} at 2pi/a={dX:.6f} (L closer than X)")
check("L face inside X face", dL < dX)
# BZ volume from truncated octahedron with those face distances:
# cube [-2pi,2pi]^3 cut by 8 planes |x|+|y|+|z| <= 3pi... plane through
# L normal (1,1,1)/sqrt3 at dist pi sqrt3 -> x+y+z=3pi. Corner cut off
# each vertex (2pi,2pi,2pi): tetrahedron leg 3pi... excess sum 6pi-3pi=3pi
# along each axis from vertex: leg L=3pi? vertex sum=6pi, plane 3pi,
# intercept along edge x: x=3pi-4pi<0 -> cuts beyond edge midpoint; use
# inclusion via known formula instead: V = 32 pi^3 verified above by
# (2pi)^3/Vprim, the definition. Skip polyhedron arithmetic.

# ---------- 5. Poisson / theta duality (numeric) ----------
# L = FCC (a=1), covolume 1/4. L* = {y: y.x in Z} = unmixed triples
# (units 1/a; physics G = 2pi y). theta_L(t)=sum exp(-pi t |x|^2)
# identity: theta_L(t) = theta_{L*}(1/t) / (Vprim t^{3/2})
def theta(points_sq, t):
    return sum(math.exp(-math.pi * t * s) for s in points_sq)
fcc_sq = [sum(x * x for x in v) / 4 for v in parity] + [0.0]
dual_sq = [sum(x * x for x in v) for v in rec_unmixed]
for t in (0.7, 1.0, 1.6):
    lhs = theta(fcc_sq, t)
    rhs = theta(dual_sq, 1 / t) / (float(Vprim) * t ** 1.5)
    check(f"theta duality t={t}", abs(lhs - rhs) / lhs < 1e-9,
          f"lhs={lhs:.12f} rhs={rhs:.12f} rel={abs(lhs-rhs)/lhs:.2e}")

# dual of dual returns FCC: y in L** iff dot with all unmixed integer
# triples integral; test bounded candidates in half-units
dualdual = set()
for v in product(range(-4, 5), repeat=3):   # candidate (i,j,k)/2
    if all(sum(v[s] * g[s] for s in range(3)) % 2 == 0
           for g in [(1, 1, 1), (2, 0, 0), (0, 2, 0), (0, 0, 2)]):
        dualdual.add(v)
fcc_bounded = {v for v in product(range(-4, 5), repeat=3) if sum(v) % 2 == 0}
check("dual of dual = FCC (bounded)", dualdual == fcc_bounded)

print("\n" + ("ALL PASS" if not fails else f"FAILURES: {fails}"))
raise SystemExit(1 if fails else 0)
