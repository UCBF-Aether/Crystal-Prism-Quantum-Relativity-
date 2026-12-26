#!/usr/bin/env python3
"""Crew 5997B: can E8 architecture counts select TEGR coefficients?

Stdlib only, seeded, deterministic. Euclidean index algebra for the
torsion channel decomposition (Lorentzian signs do not change channel
count or the mixed-sign pattern of the TEGR weights up to overall sign).
"""
import itertools, random
from fractions import Fraction as F

print("== 1. Torsion irrep decomposition, exact rational ==")
# T[a][b][c], antisymmetric in b,c. 24 components.
rng = random.Random(5997)
T = [[[F(0)]*4 for _ in range(4)] for _ in range(4)]
for a in range(4):
    for b in range(4):
        for c in range(b+1, 4):
            x = F(rng.randint(-5, 5))
            T[a][b][c] = x; T[a][c][b] = -x

def eps(i, j, k, l):
    p = [i, j, k, l]
    if len(set(p)) < 4: return 0
    inv = sum(1 for x in range(4) for y in range(x+1, 4) if p[x] > p[y])
    return -1 if inv % 2 else 1

v = [sum(T[a][a][b] for a in range(4)) for b in range(4)]          # trace vector
s = [sum(eps(d, a, b, c) * T[a][b][c]
         for a in range(4) for b in range(4) for c in range(4)) for d in range(4)]  # axial
V = [[[(F(1, 3) if a == b else F(0)) * v[c] - (F(1, 3) if a == c else F(0)) * v[b]
       for c in range(4)] for b in range(4)] for a in range(4)]
A = [[[sum(F(-1, 6) * eps(a, b, c, d) * s[d] for d in range(4))
       for c in range(4)] for b in range(4)] for a in range(4)]
t = [[[T[a][b][c] - V[a][b][c] - A[a][b][c] for c in range(4)]
      for b in range(4)] for a in range(4)]

def norm2(X): return sum(X[a][b][c]**2 for a in range(4) for b in range(4) for c in range(4))
def dot(X, Y): return sum(X[a][b][c]*Y[a][b][c] for a in range(4) for b in range(4) for c in range(4))

print("v =", v, " s =", s)
print("t trace zero:", all(sum(t[a][a][b] for a in range(4)) == 0 for b in range(4)))
print("t cyclic sum zero:", all(t[a][b][c] + t[b][c][a] + t[c][a][b] == 0
                                for a in range(4) for b in range(4) for c in range(4)))
print("orthogonality t.V, t.A, V.A:", dot(t, V), dot(t, A), dot(V, A))
v2 = sum(x*x for x in v); s2 = sum(x*x for x in s)
print("norms: |t|^2 =", norm2(t), " |V|^2 =", norm2(V), "= (2/3)|v|^2 =", F(2, 3)*v2,
      " |A|^2 =", norm2(A), "= |s|^2/6 =", s2/6)
print("dims: 24 = 16 (tensor) + 4 (vector) + 4 (axial)")

print("\n== 2. Invariants and TEGR weights ==")
def I1(X): return norm2(X)
def I2(X): return sum(X[a][b][c] * X[c][b][a] for a in range(4) for b in range(4) for c in range(4))
print("I1 =", I1(T), " check |t|^2+2/3|v|^2+|s|^2/6 =", norm2(t) + F(2, 3)*v2 + s2/6)
print("I2 =", I2(T), " check |t|^2/2+|v|^2/3-|s|^2/6 =", norm2(t)/2 + v2/3 - s2/6)
print("I2 per irrep: t:", I2(t), "=|t|^2/2", " V:", I2(V), "=|v|^2/3", " A:", I2(A), "=-|s|^2/6")
# General NGR: alpha*I1 + beta*I2 + gamma*|v|^2
# w_t = alpha + beta/2 ; w_v = 2a/3 + b/3 + g ; w_s = a/6 - b/6
M = [[F(1), F(1, 2), F(0)], [F(2, 3), F(1, 3), F(1)], [F(1, 6), F(-1, 6), F(0)]]
det = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
       - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
       + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
print("coefficient map det =", det, " (nonzero => 3 free coefficients, one per channel)")
al, be, ga = F(1, 4), F(1, 2), F(-1)
w = (al + be/2, 2*al/3 + be/3 + ga, al/6 - be/6)
print("TEGR (alpha,beta,gamma) =", (al, be, ga), " ratios (1, 2, -4)")
print("TEGR irrep weights (w_t,w_v,w_s) =", w, " x24 =", tuple(24*x for x in w))
print("weight ratios w_v/w_t =", w[1]/w[0], " w_s/w_t =", w[2]/w[0])
print("sign pattern: (+,-,-) -- indefinite quadratic form, any overall sign")

print("\n== 3. Positive count/elastic ansatze vs target ==")
target = (F(1, 2), F(-2, 3), F(-1, 24))
dims = (16, 4, 4)
ansatze = {
    "coeff ~ dim": tuple(F(d, 32) for d in dims),
    "coeff ~ 1/dim": tuple(F(8, d) for d in dims),
    "coeff ~ sqrt(dim)": (F(1, 2), F(1, 4), F(1, 4)),
    "equal per channel": (F(1, 2), F(1, 2), F(1, 2)),
}
for name, a in ansatze.items():
    errs = [float((a[i]-target[i])/target[i]*100) for i in range(3)]
    print(f"{name:22s} {tuple(str(x) for x in a)}  pct errs vs target: "
          f"{[round(e,1) for e in errs]}  signs (+,+,+) != (+,-,-)")
print("Any nonnegative function of architecture counts gives (+,+,+): sign obstruction exact.")
print("Stable crystal elastic energy is positive definite on its channels;")
print("TEGR form (12,-16,-1) is indefinite. No elastic energetics on the")
print("same variables equals it, at any overall scale/sign.")

print("\n== 4. FCC elastic menu permutations ==")
for perm in sorted(set(itertools.permutations((2, 1, 1)))):
    r = (F(perm[1], perm[0]), F(perm[2], perm[0]))
    print("menu", perm, "ratios to first:", tuple(str(x) for x in r),
          " vs TEGR (2, -4): sign and magnitude fail" )

print("\n== 5. Census of architecture counts, with random controls ==")
# Sourced counts (record): staircase/E8/E6/E7/D5/A4 dims+roots, shells,
# positions, channels, FCC neighbours/slip/Burgers, torsion irreps,
# generations, spacetime. Deduped.
counts = sorted({1,2,3,4,6,8,11,12,16,20,24,27,30,36,40,45,72,78,
                 120,126,133,136,137,240,248})
print("architecture count list (n=%d):" % len(counts), counts)
targets = [F(2), F(4), F(4, 3), F(1, 12)]   # magnitudes; signs in sec.3
def hits(S):
    ss = set(S)
    return [any(2*x in ss for x in S), any(4*x in ss for x in S),
            any(3*k in ss and 4*k in ss for k in range(1,63)),
            any(12*x in ss for x in S)]
def triple_pattern(S):
    sset = set(S)
    return any(F(4, 3)*x in sset and F(1, 12)*x in sset for x in S)
print("architecture hits [2, 4, 4/3, 1/12]:", hits(counts),
      " (12,-16,-1)-pattern up to scale:", triple_pattern(counts))
rng2 = random.Random(20261226)
N = 20000
all4 = trip = 0
hit_counts = [0]*4
for _ in range(N):
    S = rng2.sample(range(1, 249), len(counts))
    h = hits(S)
    for i in range(4): hit_counts[i] += h[i]
    all4 += all(h); trip += triple_pattern(S)
print(f"random controls: {N} sets of {len(counts)} ints from 1..248")
print("  per-target hit rates:", [round(c/N, 4) for c in hit_counts])
print(f"  all-4 magnitude targets: {all4/N:.4f}   triple pattern: {trip/N:.4f}")
print("Targets are small rationals; ratio hits are generic, not evidence.")
print("\n== 6. Channel-count category ==")
print("Lorentz: 3 torsion channels => coefficient space dim 3 (det != 0).")
print("E8 Weyl on Sym^2(8): 2 channels (5994B); cubic: 3 (p11,p12,p44).")
print("Symmetry fixes the NUMBER of free coefficients, never their values;")
print("each channel coefficient is a free parameter (5994B category).")
print("E8 Weyl acts on internal 8, torsion indices are spacetime 4:")
print("identifying them needs 5995A P-identification J, still a setting.")
