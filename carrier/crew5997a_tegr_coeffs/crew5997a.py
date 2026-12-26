#!/usr/bin/env python3
"""
Crew 5997A -- TEGR torsion coefficients (1/4, 1/2, -1) from FCC energetics?
Stdlib only, deterministic, exact rational arithmetic where stated.

Conventions (stated once, used throughout):
  eta = diag(-,+,+,+)
  T^rho_{mu nu} = d_mu e^rho_nu - d_nu e^rho_mu   (linearised: k_mu h^rho_nu - k_nu h^rho_mu)
  I1 = T^{rho mu nu} T_{rho mu nu}
  I2 = T^{rho mu nu} T_{nu mu rho}
  I3 = v^mu v_mu,   v_mu = T^rho_{rho mu}
  L_torsion ~ a*I1 + b*I2 + c*I3 ;  TEGR point (a,b,c) = (1/4, 1/2, -1).

Most favourable crystal mapping (granted for the test):
  distortion beta (3x3) <-> spatial tetrad perturbation,
  dislocation density alpha = curl beta <-> spatial torsion dual,
  T_{ijk} = eps_{jkm} alpha_{im}.
"""
from fractions import Fraction as F
import itertools, random

print("Crew 5997A: TEGR coefficients from FCC energetics?")
print("=" * 64)

# ---------------------------------------------------------------- S1
# Spatial torsion quadratic form in alpha sectors (exact).
print("\nS1  Spatial Q_{a,b,c}(alpha), alpha = S_dev + (tr/3)I + A")
eps = {}
for p in itertools.permutations(range(3)):
    eps[p] = 1 if p in [(0,1,2),(1,2,0),(2,0,1)] else -1

def spatial_invariants(alpha):
    # alpha: 3x3 Fractions. T[i][j][k] = sum_m eps[j,k,m] alpha[i][m]
    T = [[[sum(eps.get((j,k,m),0)*alpha[i][m] for m in range(3))
           for k in range(3)] for j in range(3)] for i in range(3)]
    I1 = sum(T[i][j][k]*T[i][j][k] for i,j,k in itertools.product(range(3),repeat=3))
    I2 = sum(T[i][j][k]*T[k][j][i] for i,j,k in itertools.product(range(3),repeat=3))
    v = [sum(T[i][i][j] for i in range(3)) for j in range(3)]
    I3 = sum(x*x for x in v)
    return I1, I2, I3

def mat(rows): return [[F(x) for x in r] for r in rows]
sectors = {
    "S_dev diag(1,-1,0)": mat([[1,0,0],[0,-1,0],[0,0,0]]),
    "S_dev offdiag      ": mat([[0,1,0],[1,0,0],[0,0,0]]),
    "trace I            ": mat([[1,0,0],[0,1,0],[0,0,1]]),
    "antisym A          ": mat([[0,1,0],[-1,0,0],[0,0,0]]),
}
for name, al in sectors.items():
    I1,I2,I3 = spatial_invariants(al)
    norm2 = sum(x*x for r in al for x in r)
    q_tegr = F(1,4)*I1 + F(1,2)*I2 - I3
    print(f"  {name} |alpha|^2={norm2}  I1={I1} I2={I2} I3={I3}"
          f"  Q_TEGR={q_tegr}  Q/|alpha|^2={q_tegr/norm2}")

# Sector coefficient formulas (per unit |sector|^2), read off S1:
#   S_dev: 2a + b ;  trace: 2a - 2b ;  antisym: 2a + b + 2c
def sector_coeffs(a,b,c):
    return (2*a+b, 2*a-2*b, 2*a+b+2*c)
print("  sector coeffs (S_dev, trace, antisym) general:",
      "(2a+b, 2a-2b, 2a+b+2c)")
print("  TEGR (1/4,1/2,-1):", sector_coeffs(F(1,4),F(1,2),F(-1)))
print("  sign-flipped TEGR:", sector_coeffs(F(-1,4),F(-1,2),F(1)))
assert sector_coeffs(F(1,4),F(1,2),F(-1)) == (F(1), F(-1,2), F(-1))

# Verify closed form Q_TEGR(alpha)=|S_dev|^2-|A|^2-(tr alpha)^2/6, random ints
rng = random.Random(5997)
for _ in range(200):
    al = [[F(rng.randint(-3,3)) for _ in range(3)] for _ in range(3)]
    I1,I2,I3 = spatial_invariants(al)
    q = F(1,4)*I1 + F(1,2)*I2 - I3
    tr = sum(al[i][i] for i in range(3))
    sdev2 = sum(((al[i][j]+al[j][i])/2 - (tr/3 if i==j else 0))**2
                for i,j in itertools.product(range(3),repeat=2))
    a2 = sum(((al[i][j]-al[j][i])/2)**2
             for i,j in itertools.product(range(3),repeat=2))
    assert q == sdev2 - a2 - tr*tr/6
print("  closed form Q_TEGR=|S_dev|^2-|A|^2-(tr)^2/6 verified, 200 random alpha")
print("  -> INDEFINITE in either overall sign: (+1,-1/2,-1) or (-1,+1/2,+1).")
print("  Elastic / strain-gradient energy must be >=0 sector by sector")
print("  (stability). Positive cone: 2a+b>0, a>b, 2a+b+2c>0.")
print("  TEGR violates a>b (1/4<1/2) and 2a+b+2c=-1<0. Outside the cone.")

# ---------------------------------------------------------------- S2
print("\nS2  Countermodels: same FCC C11,C12,C44, positive gradient energy,")
print("    different (a,b,c). Map (p_S,p_tr,p_A)->(a,b,c) is invertible:")
# pS=2a+b, pTr=2a-2b, pA=2a+b+2c  =>  b=(pS-pTr)/3, a=(pS-b)/2, c=(pA-pS)/2
def coeffs_from_sectors(pS,pTr,pA):
    b = (pS-pTr)/3; a = (pS-b)/2; c = (pA-pS)/2
    return a,b,c
for p in [(F(1),F(1),F(1)), (F(2),F(1),F(1)), (F(1),F(3),F(2))]:
    abc = coeffs_from_sectors(*p)
    assert sector_coeffs(*abc) == p
    print(f"  sectors {p} -> (a,b,c)={abc}   stable, not TEGR")
print("  Gradient (alpha) coefficients are independent material parameters")
print("  (Mindlin strain-gradient / Cosserat), not functions of C11,C12,C44.")
print("  FCC energetics therefore does not determine (a,b,c): >=2 free ratios.")

# ---------------------------------------------------------------- S3
print("\nS3  FCC menu anisotropy vs TEGR isotropy")
C11,C12,C44 = F(2),F(1),F(1)   # menu ratio 2:1:1 (5996 record)
Eg  = (C11-C12)/2               # diagonal-deviatoric shear modulus
T2g = C44                       # off-diagonal shear modulus
K   = (C11+2*C12)/3
Zener = 2*C44/(C11-C12)
print(f"  C11:C12:C44=2:1:1  K={K}  E_g={Eg}  T_2g={T2g}  Zener ratio={Zener}")
print("  Isotropy would need E_g=T_2g (Zener=1); FCC menu gives ratio 2.")
print("  Cubic gradient energy may split p_Eg != p_T2g (4 sector coeffs:")
print("  A1g trace, Eg, T2g, T1g antisym); TEGR needs p_Eg=p_T2g exactly.")
print("  That equality is emergent-isotropy tuning, not FCC energetics.")

# ---------------------------------------------------------------- S4
print("\nS4  Derivative-order mismatch (granted beta<->tetrad mapping)")
print("  Elastic U ~ C|beta|^2 (0 derivatives); torsion Q ~ |curl beta|^2")
print("  (1 derivative squared). Fourier ratio Q/U ~ (k*ell)^2:")
for k in [F(1,10), F(1), F(10)]:
    print(f"    k*ell={k}: ratio={k*k}")
print("  Equality at most at one chosen k*ell=1: ell is a new length setting")
print("  beside lattice a (seam 2) and defect density rho (5996B).")
print("  Alternative mapping u<->tetrad: smooth torsion d(du)=0 (5996A),")
print("  no coefficients to select at all.")

# ---------------------------------------------------------------- S5
# What DOES select (1,2,-4): local Lorentz gauge invariance.
# Quadratic form matrices M_I(k) for h[rho][nu], exact rational, integer k.
print("\nS5  Gauge selection: M(a,b,c) annihilates gauge subspace?")
eta = [F(-1),F(1),F(1),F(1)]
def quad_matrices(k):
    # L: hvec(16) -> Tvec(64), T^rho_{mu nu}=k_mu h^rho_nu - k_nu h^rho_mu
    L = [[F(0)]*16 for _ in range(64)]
    for rho,mu,nu in itertools.product(range(4),repeat=3):
        row = (rho*4+mu)*4+nu
        L[row][rho*4+nu] += F(k[mu])
        L[row][rho*4+mu] -= F(k[nu])
    Gs = []
    for kind in range(3):
        G = [[F(0)]*64 for _ in range(64)]
        if kind == 0:      # I1 = T^{rho mu nu} T_{rho mu nu}
            for rho,mu,nu in itertools.product(range(4),repeat=3):
                r = (rho*4+mu)*4+nu
                G[r][r] += eta[rho]*eta[mu]*eta[nu]
        elif kind == 1:    # I2 = T^{rho mu nu} T_{nu mu rho}
            for rho,mu,nu in itertools.product(range(4),repeat=3):
                r  = (rho*4+mu)*4+nu
                r2 = (nu*4+mu)*4+rho
                G[r][r2] += eta[mu]     # eta_mu*eta_nu*eta_nu = eta_mu
        else:              # I3 = v^mu v_mu, v_mu = sum_rho T^rho_{rho mu}
            for mu in range(4):
                idx = [(rho*4+rho)*4+mu for rho in range(4)]
                for i in idx:
                    for j in idx:
                        G[i][j] += eta[mu]
        # M = L^T G L, symmetrised
        M = [[sum(L[t][i]*G[t][s]*L[s][j] for t in range(64) for s in range(64)
                  if L[t][i] and G[t][s] and L[s][j])
              for j in range(16)] for i in range(16)]
        M = [[(M[i][j]+M[j][i])/F(2) for j in range(16)] for i in range(16)]
        Gs.append(M)
    return Gs

def gauge_vectors(k, kind):
    vecs = []
    if kind in ("diffeo","both"):
        for a in range(4):                    # dh^rho_nu = k_nu xi^rho
            g = [F(0)]*16
            for rho,nu in itertools.product(range(4),repeat=2):
                if rho == a: g[rho*4+nu] = F(k[nu])
            vecs.append(g)
    if kind in ("lorentz","both"):
        for a,b in itertools.combinations(range(4),2):  # dh_{rho nu}=omega_{rho nu}
            g = [F(0)]*16
            g[a*4+b] = eta[a]; g[b*4+a] = -eta[b]
            vecs.append(g)
    return vecs

def nullspace_dim_and_vec(rows):
    # rows: list of [F,F,F] equations in (a,b,c); exact RREF
    A = [r[:] for r in rows if any(r)]
    piv_cols, r = [], 0
    for c in range(3):
        piv = next((i for i in range(r,len(A)) if A[i][c] != 0), None)
        if piv is None: continue
        A[r],A[piv] = A[piv],A[r]
        A[r] = [x/A[r][c] for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                A[i] = [x - A[i][c]*y for x,y in zip(A[i],A[r])]
        piv_cols.append(c); r += 1
        if r == len(A): break
    free = [c for c in range(3) if c not in piv_cols]
    vec = None
    if len(free) == 1:
        vec = [F(0)]*3; vec[free[0]] = F(1)
        for i,c in enumerate(piv_cols):
            vec[c] = -A[i][free[0]]
    return 3-len(piv_cols), vec

for k in [(2,1,0,1),(3,0,1,-1),(1,2,-1,1)]:
    Ms = quad_matrices(k)
    for kind in ("diffeo","lorentz","both"):
        rows = []
        for g in gauge_vectors(k,kind):
            for i in range(16):
                rows.append([sum(Ms[t][i][j]*g[j] for j in range(16))
                             for t in range(3)])
        dim, vec = nullspace_dim_and_vec(rows)
        if vec is not None and vec[0] != 0:
            vec = [x/vec[0] for x in vec]          # normalise a=1
        print(f"  k={k} {kind:8s} null dim={dim} vec(a=1)={vec}")
        if kind == "diffeo":  assert dim == 3      # I1,I2,I3 each diffeo-invariant
        if kind == "lorentz": assert dim == 1 and vec == [F(1),F(2),F(-4)]
        if kind == "both":    assert dim == 1 and vec == [F(1),F(2),F(-4)]
print("  Diffeo invariance: no constraint (torsion d e is diffeo-covariant).")
print("  Local Lorentz invariance: unique ray (a,b,c) ~ (1,2,-4)")
print("  = (1/4,1/2,-1) up to overall scale (scale = 1/(16 pi G), G setting).")
print("  That is P-frame-dyn C2 (5995C) doing the selecting, not energetics.")

# ---------------------------------------------------------------- S6
print("\nS6  Time sector: crystal energetics is static/spatial only.")
print("  Same spatial Q, different kinetic completion => different xi")
print("  (0.866025 shear cone 5996A/C vs 1 frame cone). Spatial coefficients")
print("  alone fix neither speed, TT-only content, nor masslessness.")
print("  Generic (a,b,c) != TEGR: extra modes (NGR spectrum, imported")
print("  Hayashi-Shirafuji; here script-checked only as gauge failure S5).")

print("\nVERDICT: (1/4,1/2,-1) NOT derived from FCC energetics; proven a")
print("setting relative to crystal premises. Elastic stability cone excludes")
print("the TEGR ray in either sign; gradient coefficients are free material")
print("parameters at fixed C11,C12,C44; FCC menu is anisotropic (Zener=2)")
print("where TEGR is isotropic; derivative order differs by (k ell)^2.")
print("Unique selector found: local Lorentz gauge invariance = C2 premise.")
print("PARTIAL. Ledger untouched.")
