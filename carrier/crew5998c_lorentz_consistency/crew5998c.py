#!/usr/bin/env python3
"""
Crew 5998C -- Local Lorentz invariance from consistency / no extra modes?
Stdlib only, deterministic, exact rational arithmetic where stated.

Question: do unitarity + stability + gauge closure + no-extra-modes,
added to the architecture/bridge premises in record (5997A/B/C, 5994A),
derive local Lorentz invariance (LI), i.e. select the TEGR ray
(a,b,c) ~ (1,2,-4) / P-frame-dyn C2+C3?  Or is LI still a setting,
and if so what is the minimal extra premise?

Conventions as 5997A: eta=diag(-,+,+,+),
T^rho_{mu nu}=d_mu e^rho_nu-d_nu e^rho_mu,
L ~ a I1 + b I2 + c I3, TEGR (1/4,1/2,-1).
"""
from fractions import Fraction as F
import itertools, math, random

print("Crew 5998C: LI from consistency / no extra modes?")
print("=" * 64)

# ---------------------------------------------------------------- S1
# Stability is an OPEN cone (inequalities), TEGR ray is outside it.
# Sector coefficients from 5997A S1: (2a+b, 2a-2b, 2a+b+2c).
print("\nS1  Stability: open cone of inequalities, not a ray")
def sector_coeffs(a, b, c):
    return (2*a+b, 2*a-2*b, 2*a+b+2*c)
stable = (F(1,2), F(0), F(0))
print("  stable point (1/2,0,0): sectors", sector_coeffs(*stable))
print("  TEGR (1/4,1/2,-1):      sectors",
      sector_coeffs(F(1,4), F(1,2), F(-1)), " indefinite (5997A)")
# Every sufficiently small perturbation of a stable point stays stable:
# stability cannot select a point or a ray (both measure-zero / codim>=2).
eps = F(1,10)
n_ok = 0
for da, db, dc in itertools.product([-eps, F(0), eps], repeat=3):
    p = (stable[0]+da, stable[1]+db, stable[2]+dc)
    if all(s > 0 for s in sector_coeffs(*p)):
        n_ok += 1
print(f"  perturbations of stable point by <=1/10 per coord staying stable:"
      f" {n_ok}/27 (all of them)")
assert n_ok == 27
print("  -> Stability = 3 strict inequalities = open 3D cone in (a,b,c).")
print("     A ray is 1D (codimension 2). Inequalities alone cannot cut")
print("     an open cone down to a ray; equality conditions are needed.")

# ---------------------------------------------------------------- S2
# Explicit unitary + stable + gauge-closed LI-breaking countermodel.
# GR/photon cone c=1 plus a healthy scalar (crystal acoustic branch /
# disformal scalar) with cs^2=3/4, diffeo-covariant action
#   S = int sqrt(-g) [ -1/2 (g^{mn} + (1/cs^2-1) u^m u^n) d_m phi d_n phi
#                      - 1/2 m^2 phi^2 ]  + Maxwell,
# u = preferred foliation (5991A P-clock). Diffeo gauge algebra closes,
# U(1) gauge closes, Hamiltonian positive, canonical quantisation unitary.
print("\nS2  Countermodel: unitary, stable, gauge-closed, LI broken")
cs2 = F(3,4); m2 = F(1,100)
for k2 in [F(0), F(1), F(100), F(10000)]:
    omega2 = cs2*k2 + m2
    # mode Hamiltonian quadratic form diag(m2+cs2 k2, 1) in (phi, pi):
    assert omega2 > 0
    print(f"  k^2={str(k2):>6}  omega^2=cs^2 k^2+m^2={float(omega2):.6f}"
          f"  omega real, H-form eigenvalues ({float(omega2):.4f}, 1) > 0")
xi = math.sqrt(3)/2
print(f"  scalar cone xi = cs = sqrt(3)/2 = {xi:.6f}, xi-1 = {xi-1:.6f}")
print("  Same 0.866025 shear cone as crystal branch (5996A/C): stable,")
print("  unitary, diffeo+U(1) gauge-closed, local LI broken by u^mu.")
print("  Imported gravitational analogue, credited, not script-derived:")
print("  Einstein-aether / khronometric / k-essence scalar-tensor EFTs")
print("  have nonempty stable, ghost-free, LI-breaking parameter regions.")
# Even adding the GW170817 bound does not derive exact LI: it is an
# inequality. cs^2 = 1-2e-16 is stable/unitary and passes |xi-1|<1e-15.
cs2_eps = 1 - 2e-16
xi_eps = math.sqrt(cs2_eps)
print(f"  epsilon model cs^2=1-2e-16: xi-1 = {xi_eps-1:.3e} "
      f"(passes GW170817 bound, LI still broken, H > 0)")
assert abs(xi_eps - 1) < 1e-15 and xi_eps != 1
print("  -> Observation + consistency give |xi-1| < bound, never xi=1 exact.")

# ---------------------------------------------------------------- S3
# Gauge closure != gauge invariance of the action.
# (i) Lorentz algebra closes as an algebra regardless of coefficients.
# (ii) Diffeo invariance holds for ALL (a,b,c); Lorentz invariance of
#      the action holds only on the ray (5997A S5, re-verified here).
print("\nS3  Gauge closure vs action invariance")
def matmul(A, B):
    return [[sum(A[i][t]*B[t][j] for t in range(4)) for j in range(4)]
            for i in range(4)]
def matsub(A, B):
    return [[A[i][j]-B[i][j] for j in range(4)] for i in range(4)]
eta = [F(-1), F(1), F(1), F(1)]
gens = {}
for a, b in itertools.combinations(range(4), 2):
    J = [[F(0)]*4 for _ in range(4)]
    J[a][b] = eta[b]; J[b][a] = -eta[a]     # (J_ab)^mu_nu generator
    gens[(a, b)] = J
# commutator of any two generators lies in span of generators: check by
# verifying antisymmetry w.r.t. eta (so(1,3) condition eta J + J^T eta = 0)
def is_so13(J):
    return all(eta[i]*J[i][j] + eta[j]*J[j][i] == 0
               for i in range(4) for j in range(4))
n_close = 0
for (p, J), (q, K) in itertools.combinations(gens.items(), 2):
    comm = matsub(matmul(J, K), matmul(K, J))
    assert is_so13(comm)
    n_close += 1
print(f"  Lorentz algebra: all {n_close} generator commutators in so(1,3)"
      " -- algebra closes")
print("  for every (a,b,c), including LI-breaking ones. Closure of the")
print("  algebra is not invariance of the action.")

# Quadratic-form matrices M_I(k), exact, as 5997A S5.
def quad_matrices(k):
    L = [[F(0)]*16 for _ in range(64)]
    for rho, mu, nu in itertools.product(range(4), repeat=3):
        row = (rho*4+mu)*4+nu
        L[row][rho*4+nu] += F(k[mu])
        L[row][rho*4+mu] -= F(k[nu])
    Gs = []
    for kind in range(3):
        G = [[F(0)]*64 for _ in range(64)]
        if kind == 0:
            for rho, mu, nu in itertools.product(range(4), repeat=3):
                r = (rho*4+mu)*4+nu
                G[r][r] += eta[rho]*eta[mu]*eta[nu]
        elif kind == 1:
            for rho, mu, nu in itertools.product(range(4), repeat=3):
                r = (rho*4+mu)*4+nu; r2 = (nu*4+mu)*4+rho
                G[r][r2] += eta[mu]
        else:
            for mu in range(4):
                idx = [(rho*4+rho)*4+mu for rho in range(4)]
                for i in idx:
                    for j in idx:
                        G[i][j] += eta[mu]
        M = [[sum(L[t][i]*G[t][s]*L[s][j]
                  for t in range(64) for s in range(64)
                  if L[t][i] and G[t][s] and L[s][j])
              for j in range(16)] for i in range(16)]
        M = [[(M[i][j]+M[j][i])/F(2) for j in range(16)] for i in range(16)]
        Gs.append(M)
    return Gs

def gauge_vectors(k, kind):
    vecs = []
    if kind == "diffeo":
        for a in range(4):
            g = [F(0)]*16
            for rho, nu in itertools.product(range(4), repeat=2):
                if rho == a:
                    g[rho*4+nu] = F(k[nu])
            vecs.append(g)
    else:  # lorentz
        for a, b in itertools.combinations(range(4), 2):
            g = [F(0)]*16
            g[a*4+b] = eta[a]; g[b*4+a] = -eta[b]
            vecs.append(g)
    return vecs

def rank(rows):
    A = [r[:] for r in rows if any(r)]
    if not A:
        return 0
    r = 0
    for c in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        A[r] = [x/A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                A[i] = [x - A[i][c]*y for x, y in zip(A[i], A[r])]
        r += 1
        if r == len(A):
            break
    return r

k = (2, 1, 0, 1)
Ms = quad_matrices(k)
def Mcomb(abc):
    return [[sum(abc[t]*Ms[t][i][j] for t in range(3))
             for j in range(16)] for i in range(16)]
def annihilates(abc, kind):
    M = Mcomb(abc)
    return all(sum(M[i][j]*g[j] for j in range(16)) == 0
               for g in gauge_vectors(k, kind) for i in range(16))

rng = random.Random(5998)
samples = [(F(1,2), F(0), F(0)), (F(1), F(0), F(0)),
           (F(5,6), F(1,3), F(-1,2)), (F(1,4), F(1,2), F(-9,10))]
samples += [tuple(F(rng.randint(-3, 3), rng.randint(1, 3))
                  for _ in range(3)) for _ in range(6)]
for abc in samples:
    assert annihilates(abc, "diffeo"), abc
print(f"  diffeo invariance: M g = 0 for all {len(samples)} sampled (a,b,c)"
      " incl. stable/generic")
print("  -> diffeo gauge closure/invariance imposes 0 equations on (a,b,c).")
assert annihilates((F(1,4), F(1,2), F(-1)), "lorentz")
assert annihilates((F(1), F(2), F(-4)), "lorentz")
for abc in samples:
    assert not annihilates(abc, "lorentz"), abc
print("  Lorentz action-invariance: holds on ray (1,2,-4) scalings only,")
print("  fails at every sampled off-ray point incl. stable (1/2,0,0).")

# Codimension: equations M(a,b,c) g_Lorentz = 0 as linear equations in
# (a,b,c) have rank exactly 2 -> ray is codimension 2 in coefficient space.
rows = []
for g in gauge_vectors(k, "lorentz"):
    for i in range(16):
        rows.append([sum(Ms[t][i][j]*g[j] for j in range(16))
                     for t in range(3)])
r_lor = rank(rows)
print(f"  Lorentz-invariance conditions on (a,b,c): rank = {r_lor}"
      " independent equations")
assert r_lor == 2
print("  -> Selecting LI needs 2 independent EQUALITY conditions.")
print("     Stability/unitarity supply inequalities; diffeo closure")
print("     supplies 0 equations. Neither can supply these 2.")

# ---------------------------------------------------------------- S4
# No-extra-modes: what it would take, and why architecture does not give it.
print("\nS4  No extra modes")
for name, abc in [("TEGR ray (1/4,1/2,-1)", (F(1,4), F(1,2), F(-1))),
                  ("stable (1/2,0,0)     ", (F(1,2), F(0), F(0))),
                  ("generic (1,0,0)      ", (F(1), F(0), F(0))),
                  ("subclass (1/4,1/2,-9/10)", (F(1,4), F(1,2), F(-9,10)))]:
    M = Mcomb(abc)
    rk = rank(M)
    print(f"  {name}: rank M(k)={rk}, nullity={16-rk}"
          f"  (diffeo gauge alone = 4 null; diffeo+Lorentz = 10)")
# nullity: TEGR 10 = 4 diffeo + 6 Lorentz; generic/stable 4 = diffeo only;
# subclass point intermediate (special NGR subclasses evade some modes,
# 5997C caveat -- 'generic extra sector' is not 'every deviation').
assert 16 - rank(Mcomb((F(1,4), F(1,2), F(-1)))) == 10
assert 16 - rank(Mcomb((F(1,2), F(0), F(0)))) == 4
print("  Antisymmetric tetrad sector is pure gauge iff on the ray")
print("  (S3: M annihilates Lorentz subspace <=> (a,b,c) ~ (1,2,-4),")
print("  5997A S5). So 'no extra frame modes from the antisym sector'")
print("  is EQUIVALENT to T2/C2 within the quadratic-torsion family --")
print("  same strength, not a derivation of it.")
print("  Global no-extra-modes is false in CPQR architecture itself:")
print("  3 acoustic branches, gauge sector, defects, thermo modes")
print("  (5994A/5996/5990C) are all extra modes beyond the graviton.")
print("  Sector-restricted no-extra-modes is therefore a new premise,")
print("  and by the equivalence above it is C2 in other words.")

# ---------------------------------------------------------------- S5
print("\nS5  Minimal premise (clause level)")
print("  Consistency package (unitarity + stability + diffeo/U(1) gauge")
print("  closure) is satisfied by LI-breaking countermodels (S2, xi=0.866")
print("  and xi=1-1e-16) and by LI models: it entails neither LI nor")
print("  its negation. LI is a SETTING relative to architecture +")
print("  consistency premises. Minimal extra premise, any one form:")
print("   (i)   P-LI: independent tetrad action invariant under local")
print("         Lorentz rotations (= P-frame-dyn C2 / P-TEGR T2);")
print("   (ii)  antisymmetric tetrad sector pure gauge / exactly 2 frame")
print("         DOF in quadratic-torsion family (equivalent to (i), S4);")
print("   (iii) 5994A P1+P3: interacting massless spin-2 + emergent LI")
print("         EFT, then Weinberg/Deser force single cone (imported).")
print("  Each supplies the 2 equality conditions of S3; dropping it")
print("  reopens S2 countermodels. No weaker consistency condition")
print("  found: inequalities and algebra closure cannot fix a")
print("  codimension-2 ray (S1, S3).")
print("  Caveat, honest: full nonlinear ghost classification of every")
print("  NGR subclass is imported literature (Hayashi-Shirafuji and")
print("  successors), not re-derived here; special subclasses evade")
print("  particular extra modes (S4 subclass nullity 7). A claim that")
print("  NGR-internal ghost-freedom ALONE selects the ray would be a")
print("  new theorem to prove, not an architecture premise in record;")
print("  and it would still grant T1 (independent tetrad) + the")
print("  quadratic-torsion family as premises.")
print("\nVERDICT: LI NOT derived from unitarity/stability/gauge closure/")
print("no-extra-modes + architecture. Consistency gives inequalities and")
print("0 coefficient equations; LI needs 2 equalities. Minimal premise")
print("P-LI = C2/T2 (or equivalent forms ii/iii). PARTIAL. Ledger untouched.")
