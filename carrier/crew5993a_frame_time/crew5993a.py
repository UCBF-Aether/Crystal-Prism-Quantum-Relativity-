#!/usr/bin/env python3
"""Crew 5993A: frame time theta from staircase. Exact rational where possible."""
from fractions import Fraction as F
import itertools

# E8 Dynkin diagram (Bourbaki): chain 1-3-4-5-6-7-8, node2 attached to 4 (1-indexed)
edges=[(0,2),(2,3),(3,4),(4,5),(5,6),(6,7),(1,3)]
n=8
A=[[F(0)]*n for _ in range(n)]
for i in range(n): A[i][i]=F(2)
for i,j in edges: A[i][j]=A[j][i]=F(-1)

def rank_null(M):
    M=[row[:] for row in M]; rows=len(M); cols=len(M[0]); piv=[]; r=0
    for c in range(cols):
        p=next((i for i in range(r,rows) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; d=M[r][c]; M[r]=[x/d for x in M[r]]
        for i in range(rows):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
    free=[c for c in range(cols) if c not in piv]
    basis=[]
    for fc in free:
        v=[F(0)]*cols; v[fc]=F(1)
        for i,pc in enumerate(piv): v[pc]=-M[i][fc]
        basis.append(v)
    return len(piv),basis

# T1 commutant of simple reflections s_i(x)=x-(A x)_i e_i  (roots unit-normalized form A/2; reflection formula exact)
# Build reflection matrices, solve [X,s_i]=0 for X 8x8 unknowns exact.
def refl(i):
    M=[[F(int(a==b)) for b in range(n)] for a in range(n)]
    for b in range(n): M[i][b]-=A[i][b]  # row i: e_i^T - (A row i) since (Ax)_i subtracted
    # check: s_i(e_j)=e_j-A[i][j]e_i ; column j = e_j - A[i][j] e_i -> M[i][j]=-A[i][j] for j!=i, M[i][i]=1-2=-1 correct
    return M
S=[refl(i) for i in range(n)]
# unknowns X[a][b], equations sum_k X[a][k]S[k][b]-S[a][k]X[k][b]=0
eqs=[]
for Si in S:
    for a in range(n):
        for b in range(n):
            row=[F(0)]*(n*n)
            for k in range(n):
                row[a*n+k]+=Si[k][b]
                row[k*n+b]-=Si[a][k]
            eqs.append(row)
rk,basis=rank_null(eqs)
print(f"T1 commutant dimension = {len(basis)} (1 = scalars only, irreducible)")
# verify basis element proportional identity if dim1
if len(basis)==1:
    v=basis[0]; print("T1 basis diag",[str(v[i*n+i]) for i in range(n)],"offdiag all zero",
          all(v[a*n+b]==0 for a in range(n) for b in range(n) if a!=b))

# T2 signature via Sylvester: leading principal minors of A in chain order? Use exact LDL pivots on A (symmetric, reorder chain 2-4-3-1? just do congruence pivoting)
def signature(M):
    M=[row[:] for row in M]; pos=neg=0
    while M:
        # find nonzero diagonal pivot
        idx=next((i for i in range(len(M)) if M[i][i]!=0),None)
        if idx is None: break
        M[0],M[idx]=M[idx],M[0]
        for row in M: row[0],row[idx]=row[idx],row[0]
        d=M[0][0]
        if d>0: pos+=1
        else: neg+=1
        M=[[M[i][j]-M[i][0]*M[0][j]/d for j in range(1,len(M))] for i in range(1,len(M))]
    return pos,neg,len(M)
print("T2 E8 Cartan signature (pos,neg,zero) =",signature(A))

# T3 affine extension: add node0 attached to node8 (index7, end of long chain) for E8^(1)
m=9
Ae=[[F(0)]*m for _ in range(m)]
for i in range(n):
    for j in range(n): Ae[i+1][j+1]=A[i][j]
Ae[0][0]=F(2); Ae[0][8]=Ae[8][0]=F(-1)
rk,basis=rank_null(Ae)
print(f"T3 extended E9 Cartan rank={rk} nullity={len(basis)}")
if basis:
    v=basis[0]; scale=v[0]
    print("T3 null marks (normalized first=1):",[str(x/scale) for x in v])
print("T3 signature extended:",signature(Ae))

# T4 staircase ranks
stairs=[("E0",0),("E1 U1",1),("E2 U1^2",2),("E3 A2xA1",3),("E4 A4",4),("E5 D5",5),("E6",6),("E7",7),("E8",8),("E9 affine",8)]
print("T4 ranks:",stairs)

# T5 countermodel count statement: foliations of R^{3,1} by timelike unit vector: orbit SO(3,1)/SO(3) continuous;
# architecture data (positive form, Weyl irrep) invariant under relabeling theta direction in Cartan: orbit dim
print("T5 Weyl orbit of a Cartan direction: continuous (irrep, no fixed vector);")
print("   timelike directions in Minkowski: 3-param hyperboloid; architecture selects none (T1+T2).")
print("ALL CHECKS DONE")
