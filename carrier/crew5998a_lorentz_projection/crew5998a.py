#!/usr/bin/env python3
"""Crew 5998A: local Lorentz SO(3,1) from E8/E9/E10 projection?
Exact rational inertia of Cartan matrices, Gram restriction signatures,
global-vs-local Lorentz distinction for quadratic torsion.
Stdlib only, deterministic."""
from fractions import Fraction as F
import itertools, math, random

def cartan(n_extra):
    # E8 Bourbaki: chain 1-3-4-5-6-7-8, node2 attached to 4.
    # E9 extended node attached to 8 (long arm),
    # E10 second extra attached to first extra.
    edges=[(1,3),(3,4),(4,5),(5,6),(6,7),(7,8),(2,4)]
    nodes=list(range(1,9))
    if n_extra>=1:
        nodes=[0]+nodes; edges=edges+[(0,8)]  # extended node extends long arm; marks give null vector
    if n_extra>=2:
        nodes=[-1]+nodes; edges=edges+[(-1,0)]
    idx={v:i for i,v in enumerate(nodes)}
    n=len(nodes)
    A=[[F(0)]*n for _ in range(n)]
    for i in range(n): A[i][i]=F(2)
    for u,v in edges:
        A[idx[u]][idx[v]]=F(-1); A[idx[v]][idx[u]]=F(-1)
    return A

def inertia(A):
    # exact rational congruent diagonalisation (symmetric Gaussian elim. with pivoting)
    n=len(A); M=[row[:] for row in A]; pos=neg=zero=0; used=[False]*n
    # work on active submatrix via index list
    active=list(range(n))
    while active:
        # find nonzero diagonal pivot, else nonzero off-diagonal -> swap trick
        piv=None
        for i in active:
            if M[i][i]!=0: piv=i; break
        if piv is None:
            pair=None
            for i,j in itertools.combinations(active,2):
                if M[i][j]!=0: pair=(i,j); break
            if pair is None:
                zero+=len(active); break
            i,j=pair
            # congruence: row/col i += row/col j  -> new M[i][i]=2M[i][j]
            for k in range(n):
                M[i][k]+=M[j][k]
            for k in range(n):
                M[k][i]+=M[k][j]
            piv=i
        d=M[piv][piv]
        if d>0: pos+=1
        else: neg+=1
        rest=[i for i in active if i!=piv]
        for i in rest:
            f=M[i][piv]/d
            if f!=0:
                for k in range(n):
                    M[i][k]-=f*M[piv][k]
                for k in range(n):
                    M[k][i]-=f*M[k][piv]
        active=rest
    return pos,neg,zero

def det(A):
    n=len(A); M=[row[:] for row in A]; d=F(1)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]!=0),None)
        if p is None: return F(0)
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]
            for k in range(c,n): M[r][k]-=f*M[c][k]
    return d

print("S1 Cartan signatures (exact rational inertia)")
for name,extra in [("E8",0),("E9",1),("E10",2)]:
    A=cartan(extra)
    print(name,"dim",len(A),"det",det(A),"signature(pos,neg,zero)",inertia(A))

print("\nS2 restriction to 4-planes: Gram signatures")
# E8 ambient form = Cartan/2 (positive definite). Random rational 4-frames.
random.seed(5998)
def gram(A,vecs):
    n=len(A)
    return [[sum(vecs[i][r]*A[r][s]*vecs[j][s] for r in range(n) for s in range(n))
             for j in range(len(vecs))] for i in range(len(vecs))]
for name,extra in [("E8",0),("E9",1)]:
    A=cartan(extra); n=len(A); sigs=set()
    for _ in range(30):
        vecs=[[F(random.randint(-3,3)) for _ in range(n)] for _ in range(4)]
        sigs.add(inertia(gram(A,vecs)))
    print(name,"random 4-frame Gram signatures:",sorted(sigs),
          "-> never a negative direction" )
# E10 ambient Lorentzian: use eta=diag(-1,+1,...,+1) model of signature (9,1)
eta=[[F(-1) if i==j==0 else F(1) if i==j else F(0) for j in range(10)] for i in range(10)]
def basis(i):
    v=[F(0)]*10; v[i]=F(1); return v
planes={
 "timelike 4-plane (0,1,2,3)": [basis(i) for i in (0,1,2,3)],
 "spacelike 4-plane (1,2,3,4)": [basis(i) for i in (1,2,3,4)],
 "null-containing plane (e0+e1,2,3,4)": [[F(1),F(1)]+[F(0)]*8,basis(2),basis(3),basis(4)],
}
for nm,vecs in planes.items():
    print("E10",nm,"Gram signature",inertia(gram(eta,vecs)))

print("\nS3 dimension counts")
print("SO(4) dim",4*3//2," SO(3,1) dim",4*3//2," same dim, compact vs noncompact")
print("Gr(4,8) tilt",4*4,"= B (4,4) under SO(4)xSO(4); J -> h10+rot6")
print("E10 split 4+6: SO(9,1) dim",10*9//2,"= SO(3,1)6 + SO(6)15 + tilt",4*6)
print("tilt (4,6)=24, no symmetric 10 extractable without J + dim mismatch")

print("\nS4 global vs local Lorentz for quadratic torsion")
# eta diag(-,+,+,+); T^rho_{mu nu} antisym in mu,nu
ET=[-1.,1.,1.,1.]
def invariants(T):
    # T[rho][mu][nu], eta=diag(-,+,+,+); conventions as 5997A
    Tu=[[[ET[m]*ET[n]*T[r][m][n] for n in range(4)] for m in range(4)] for r in range(4)]
    Tl=[[[ET[r]*T[r][m][n] for n in range(4)] for m in range(4)] for r in range(4)]
    I1=sum(Tu[r][m][n]*Tl[r][m][n] for r in range(4) for m in range(4) for n in range(4))
    I2=sum(Tu[r][m][n]*Tl[n][m][r] for r in range(4) for m in range(4) for n in range(4))
    v=[sum(T[r][r][m] for r in range(4)) for m in range(4)]
    I3=sum(ET[m]*v[m]*v[m] for m in range(4))
    return I1,I2,I3
random.seed(7)
T=[[[0.]*4 for _ in range(4)] for _ in range(4)]
for r in range(4):
    for m in range(4):
        for n in range(m+1,4):
            x=random.uniform(-1,1); T[r][m][n]=x; T[r][n][m]=-x
# boost in 0-1 plane, beta=0.6
beta=0.6; gam=1/math.sqrt(1-beta*beta)
L=[[0.]*4 for _ in range(4)]
for i in range(4): L[i][i]=1.
L[0][0]=gam; L[0][1]=-gam*beta; L[1][0]=-gam*beta; L[1][1]=gam
Li=[row[:] for row in L]; Li[0][1]=gam*beta; Li[1][0]=gam*beta
T2=[[[sum(L[r][a]*Li[b][m]*Li[c][n]*T[a][b][c]
           for a in range(4) for b in range(4) for c in range(4))
      for n in range(4)] for m in range(4)] for r in range(4)]
for coeffs in [(0.25,0.5,-1.0),(0.5,0.0,0.0),(1.0,2.0,3.0)]:
    a,b,c=coeffs
    q1=a*invariants(T)[0]+b*invariants(T)[1]+c*invariants(T)[2]
    q2=a*invariants(T2)[0]+b*invariants(T2)[1]+c*invariants(T2)[2]
    print("coeffs",coeffs,"global-boost change |dQ|=%.2e"%abs(q2-q1))
# local Lorentz gauge mode: h_{rho nu}=omega_{rho nu}(x), omega antisym, plane wave k
# linearised T^rho_{mu nu}=k_mu h^rho_nu - k_nu h^rho_mu (i factor dropped, Q quadratic)
k=[1.0,2.0,0.5,-1.0]
om=[[0.]*4 for _ in range(4)]
vals={(0,1):1.0,(0,2):0.3,(1,3):-0.7,(2,3):0.9}
for (i,j),x in vals.items(): om[i][j]=x; om[j][i]=-x
h=[[ET[r]*om[r][n] for n in range(4)] for r in range(4)]  # h^rho_nu
Tg=[[[k[m]*h[r][n]-k[n]*h[r][m] for n in range(4)] for m in range(4)] for r in range(4)]
for coeffs in [(0.25,0.5,-1.0),(0.5,0.0,0.0),(1.0,2.0,3.0)]:
    a,b,c=coeffs; I=invariants(Tg)
    print("coeffs",coeffs,"local-gauge-mode Q=%.6f"%(a*I[0]+b*I[1]+c*I[2]))
print("=> global Lorentz holds for ALL coeffs; local gauge only TEGR ray (5997A S5)")

print("\nS5 verdict inputs")
print("E8 (8,0): every 4-plane (4,0) -> local SO(4), compact, no boosts")
print("E9 (8,0,1): planes PSD/degenerate -> Galilean/Carroll type, no (3,1)")
print("E10 (9,1): (3,1) possible ONLY if timelike plane chosen; spacelike/null also allowed")
print("signature alone = global isometry; local gauge = extra postulate (S4)")
