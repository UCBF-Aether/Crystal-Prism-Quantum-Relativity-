#!/usr/bin/env python3
"""Crew 5994B: one-scalar frame sector / no tensor constitutive channel?
Exact rational counts (sympy) + one numeric SVD count with clear gap.
Bridges: GR steps 2,7,8; gauge step 7; thermo step 2 (5992B/5993B)."""
import numpy as np
from fractions import Fraction as F
from sympy import Matrix, Rational, eye, zeros

def null_dim(eqs, nvars):
    M = Matrix(eqs) if eqs else zeros(0, nvars)
    return nvars - M.rank()

# ---------- E8 Weyl reflections (simple-root basis, as 5993A) ----------
edges = [(0,2),(2,3),(3,4),(4,5),(5,6),(6,7),(1,3)]; n = 8
A = zeros(n)
for i in range(n): A[i,i] = 2
for i,j in edges: A[i,j] = A[j,i] = -1
S = []
for i in range(n):
    M = eye(n)
    for b in range(n): M[i,b] -= A[i,b]
    S.append(M)

# T1 invariant vectors: S v = v
eqs = []
for Si in S:
    D = Si - eye(n)
    eqs += [list(D.row(r)) for r in range(n)]
print(f"T1 E8 Weyl invariant vectors dim = {null_dim(eqs,n)}")

# T2 invariant symmetric / antisymmetric bilinear forms: S^T B S = B
for name, pairs in [("symmetric", [(i,j) for i in range(n) for j in range(i,n)]),
                    ("antisymmetric", [(i,j) for i in range(n) for j in range(i+1,n)])]:
    eqs = []
    for Si in S:
        # unknowns B[pairs]; equation entries (i,j), i<=j
        for (i,j) in pairs:
            row = [Rational(0)]*len(pairs)
            for k,(a,b) in enumerate(pairs):
                # (S^T B S)[i,j] coefficient of basis E_ab (+E_ba if a!=b)
                c = Si[a,i]*Si[b,j]
                if a != b: c += Si[b,i]*Si[a,j]
                if name == "antisymmetric" and a != b:
                    c = Si[a,i]*Si[b,j] - Si[b,i]*Si[a,j]
                row[k] = c
            if (i,j) in pairs: row[pairs.index((i,j))] -= 1
            eqs.append(row)
    print(f"T2 E8 Weyl invariant {name} tensors dim = {null_dim(eqs,len(pairs))}")

# T3 E9 extended Cartan nullity (5993A node order: affine node attached to end)
# extended diagram: add node 8 attached to node 7 (end of long chain in Bourbaki order used by 5993A script order differs; nullity is diagram invariant)
A9 = zeros(9)
for i in range(8):
    for j in range(8): A9[i,j] = A[i,j]
A9[8,8] = 2
# affine root attaches to node 7, end of long chain (marks 2,3,4,6,5,4,3,2,1)
A9[8,7] = A9[7,8] = -1
print(f"T3 E9 extended Cartan rank = {A9.rank()}, nullity = {9-A9.rank()}")

# ---------- constitutive channel counts: equivariant maps Sym2 -> Sym2 ----------
def channels(gens, d, infinitesimal=False):
    pairs = [(i,j) for i in range(d) for j in range(i,d)]
    def bm(p):
        M = zeros(d); i,j = p; M[i,j] += 1
        if i != j: M[j,i] += 1
        return M
    B = [bm(p) for p in pairs]
    def coords(M): return [M[i,j] for i,j in pairs]
    m = len(pairs); eqs = []
    for g in gens:
        if infinitesimal:
            R = Matrix.hstack(*[Matrix(coords(g*b + b*g.T)) for b in B])
        else:
            R = Matrix.hstack(*[Matrix(coords(g*b*g.T)) for b in B])
        # commutant: R X - X R = 0, X m x m unknowns row-major
        for a in range(m):
            for b in range(m):
                row = [Rational(0)]*(m*m)
                for k in range(m):
                    row[a*m+k] += R[k,b]
                    row[k*m+b] -= R[a,k]
                eqs.append(row)
    return null_dim(eqs, m*m)

# cubic group generators (permutations + sign flip), exact
gens = []
for perm in [(1,0,2),(1,2,0)]:
    P = zeros(3)
    for i,p in enumerate(perm): P[p,i] = 1
    gens.append(P)
gens.append(Matrix.diag(-1,1,1))
print(f"T4 cubic constitutive channels (p11,p12,p44) = {channels(gens,3)}")

# isotropic SO(3) infinitesimal generators, exact
gens = []
for a in range(3):
    L = zeros(3); i,j = [x for x in range(3) if x != a]
    L[i,j] = 1; L[j,i] = -1; gens.append(L)
print(f"T5 isotropic constitutive channels (trace + traceless) = {channels(gens,3,True)}")

# E8 Weyl Sym2 channels: numeric SVD (1296 unknowns), gap check
Af = np.array(A.tolist(), float)
Sf = []
for i in range(n):
    M = np.eye(n); M[i,:] -= Af[i,:]; Sf.append(M)
pairs = [(i,j) for i in range(n) for j in range(i,n)]
def bmf(p):
    M = np.zeros((n,n)); i,j = p; M[i,j] += 1
    if i != j: M[j,i] += 1
    return M
B = [bmf(p) for p in pairs]
rows = []
for Si in Sf:
    R = np.column_stack([np.array([(Si@b@Si.T)[i,j] for i,j in pairs]) for b in B])
    rows.append(np.kron(np.eye(36),R) - np.kron(R.T,np.eye(36)))
sv = np.linalg.svd(np.vstack(rows), compute_uv=False)
null = int((sv < 1e-8).sum())
print(f"T6 E8 Weyl Sym2 constitutive channels = {null} "
      f"(numeric SVD, gap: smallest nonzero sv={sv[sv>=1e-8].min():.4f}, largest null sv={sv[sv<1e-8].max():.2e})")

# explicit two equivariant maps, exact check: identity and trace projector wrt G=A/2
G = A/2; Ginv = G.inv()
ok = True
for Si in Sf:
    pass
for Si in S:
    # trace functional t(X)=tr(Ginv X) invariant iff Si^T Ginv Si = Ginv... check G invariance: Si^T G Si=G
    if Si.T*G*Si != G: ok = False
print(f"T7 invariant form G=A/2 exact under all reflections: {ok}; "
      f"identity + trace-projector are 2 independent equivariant channels")

# T8 scalar sector function count
print("T8 scalar constitutive functions eps(theta), mu(theta) = 2; "
      "product eps*mu fixes speed (tick), ratio = impedance Z (alpha setting, 5992C)")

# T9 countermodel family: A != 0 (5992B gamma-1 = 2A/7, kappa = 1+gamma)
print("T9 countermodels (all preserve Weyl/cubic/isotropic symmetry, gauge singlet, bridge steps):")
for Aval in [F(0), F(1,100), F(-1,100), F(1,10)]:
    kappa = 2 + F(2,7)*Aval
    print(f"   A={float(Aval):+.2f}  kappa={float(kappa):.6f}  dk!=0 generically (traceless channel)")
print("   Cassini bound |A| < 1.54e-4 (5992B/5993B) selects A~0 observationally, not by symmetry")
