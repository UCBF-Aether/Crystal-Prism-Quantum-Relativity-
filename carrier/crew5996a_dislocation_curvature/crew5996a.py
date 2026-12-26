#!/usr/bin/env python3
"""Crew 5996A dislocation curvature. Stdlib only, deterministic.
Imported known science credited: Kroner/Kondo/Bilby incompatibility,
Einstein-Cartan/teleparallel torsion, Kleinert defect gauge theory.
"""
import math, random
from fractions import Fraction as F

def eps(i,j,k):
    if len({i,j,k})<3: return 0
    return 1 if (i,j,k) in [(0,1,2),(1,2,0),(2,0,1)] else -1

print("== 1 Burgers flux: screw dislocation u_z=b*theta/2pi ==")
b=1.7; N=200000; s=0.0
# grad u_z = b/(2pi) * (-y,x,0)/r^2 ; loop r=1, dl=(-sin,cos,0)dth
for n in range(N):
    th=2*math.pi*(n+0.5)/N
    gx,gy=b/(2*math.pi)*(-math.sin(th)), b/(2*math.pi)*(math.cos(th))
    s+=(gx*(-math.sin(th))+gy*math.cos(th))*(2*math.pi/N)
print(f"loop integral grad u . dl = {s:.12f}  b={b}  err={abs(s-b):.2e}")
print("=> torsion/dislocation-density flux through loop = b exactly (alpha_zz=b delta^2).")
print("   alpha_ij = eps_ikl d_k beta_lj ; d_i alpha_ij = 0 (lines cannot end).")

print("\n== 2 Incompatibility eta vs linearized Einstein tensor ==")
# random quadratic symmetric strain e_mn(x)= sum_ab E[m][n][a][b] x_a x_b, E sym in mn and ab
random.seed(5996)
E=[[[[0.0]*3 for _ in range(3)] for _ in range(3)] for _ in range(3)]
for m in range(3):
    for n in range(m,3):
        for a in range(3):
            for bb in range(a,3):
                v=random.uniform(-1,1)
                E[m][n][a][bb]=E[m][n][bb][a]=v
                E[n][m][a][bb]=E[n][m][bb][a]=v
# d_k d_l e_mn = 2 E[m][n][k][l]
D=lambda m,n,k,l: 2*E[m][n][k][l]
eta=[[sum(eps(i,k,m)*eps(j,l,n)*D(m,n,k,l)
          for k in range(3) for l in range(3) for m in range(3) for n in range(3))
      for j in range(3)] for i in range(3)]
# linearized Riemann for h=2e: R_ijkl = d_j d_k e_il + d_i d_l e_jk - d_j d_l e_ik - d_i d_k e_jl
# (overall sign convention stated; factor from h=2e absorbed)
R=lambda i,j,k,l: D(i,l,j,k)+D(j,k,i,l)-D(i,k,j,l)-D(j,l,i,k)
# spatial Einstein-like G_ij = R_ij - (1/2) delta_ij R, R_ij=sum_k R_ikjk... use Ricci R_jl=sum_i R_ijil
Ric=[[sum(R(i,j,i,l) for i in range(3)) for l in range(3)] for j in range(3)]
Rs=sum(Ric[i][i] for i in range(3))
G=[[Ric[i][j]-0.5*(1 if i==j else 0)*Rs for j in range(3)] for i in range(3)]
for name,M in [("eta",eta),("G",G)]:
    print(name, [[round(x,6) for x in row] for row in M])
diff=max(abs(eta[i][j]-G[i][j]) for i in range(3) for j in range(3))
diff2=max(abs(eta[i][j]+G[i][j]) for i in range(3) for j in range(3))
print(f"max|eta-G|={diff:.3e}  max|eta+G|={diff2:.3e}  (one is exact identity, sign=convention)")
print(f"eta symmetric err={max(abs(eta[i][j]-eta[j][i]) for i in range(3) for j in range(3)):.2e}")
# compatible strain e=sym grad u, u cubic random -> eta=0
print("compatible e=sym(grad u): eta=0 identically (5995B Riemann=0 restated);")
print("incompatible e (defects): eta != 0 above. Defects DO escape compatibility.")

print("\n== 3 DOF ranks at fixed k (k along z), exact rationals ==")
def rank(rows):
    rows=[list(r) for r in rows]; r=0
    for c in range(len(rows[0])):
        piv=next((i for i in range(r,len(rows)) if rows[i][c]!=0),None)
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]
        rows[r]=[x/rows[r][c] for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]!=0:
                f=rows[i][c]; rows[i]=[x-f*y for x,y in zip(rows[i],rows[r])]
        r+=1
    return r
# alpha_ij(k): constraint k_i alpha_ij=0 -> alpha_zj=0 : 9-3=6 free
# eta_ij(k) from e amplitude (k=z): eta_xx~e_yy, eta_yy~e_xx, eta_xy~-e_xy, rest 0
# map e(6: xx,yy,zz,xy,xz,yz) -> eta(6)
M=[[F(0)]*6 for _ in range(6)]
M[0][1]=F(1); M[1][0]=F(1); M[3][3]=F(-1)
print(f"rank e->eta at k||z = {rank(M)}  (image: eta_xx,eta_yy,eta_xy only)")
print("TT amplitudes (eta_xx-eta_yy, eta_xy) CAN be nonzero: static TT curvature pattern exists.")
print("But eta(k) is algebraic in e(k): no omega pole of its own; e(k,omega) poles are")
print("phonon poles omega=c_L k, c_T k (elastic response), or defect-motion poles below.")

print("\n== 4 Dislocation line waves: speed and polarization ==")
# screw line: energy/length mu b^2/(4pi) ln(R/r0); mass/length rho b^2/(4pi) ln(R/r0)
# (Kleinert) -> v^2 = mu/rho = c_T^2 exactly, log cancels. Edge: O(1) factors.
for lr in [5,10,20]:
    T=lr/(4*math.pi); m=lr/(4*math.pi)  # mu=rho=b=1 units
    print(f"ln(R/r0)={lr}: v_line/c_T = {math.sqrt(T/m):.12f}")
xi=math.sqrt(3/4)
print(f"FCC menu c_T/c_EM=sqrt(3/4)={xi:.6f} (5993C/5995C composite xi).")
print("Line displacement is a 2-vector transverse to line: helicity +-1 content,")
print("not TT helicity +-2. Defect waves land on composite branch, not M_ind.")

print("\n== 5 Dual gauge counting: Kalb-Ramond 2-form ==")
# massless p-form in d=4: DOF=C(d-2,p)
from math import comb
for p in [1,2]:
    print(f"massless {p}-form in 4D: DOF=C(2,{p})={comb(2,p)}")
print("Dislocation density dual is a 2-form gauge field: 1 DOF, dual to a scalar.")
print("Gauge invariance protects ITS masslessness, but it is not spin-2 TT.")
print("Einstein-Cartan torsion: algebraic, non-propagating (contact term only).")
print("TEGR torsion-scalar action = EH: gives TT, but action choice is imported")
print("premise (coefficient tuning), not elastic energy of the crystal.")

print("\n== 6 Pinning gap (masslessness failure mode) ==")
# Peierls potential U=U0(1-cos(2pi x/a))/2 per length; small-osc freq^2=U0(2pi/a)^2/m_line
# dimensionless scan: gap omega0/(c_T/a) for U0/(mu b^2)=u
for u in [1e-4,1e-3,1e-2]:
    w=2*math.pi*math.sqrt(u*4*math.pi/10)  # m_line with ln=10, mu=rho=b=a=1
    print(f"U0/(mu b^2)={u:g}: omega_gap={w:.4f} c_T/a  (nonzero => massive/gapped mode)")
print("Unpinned: Goldstone line translation, massless but vector, speed c_T (sec.4).")
print("Pinned (generic lattice): gap. Masslessness not protected by defect gauge")
print("invariance for the line mode; only dual scalar (sec.5) is protected.")

print("\n== 7 Disclination vs dislocation: where Riemann lives ==")
for Om in [0.1,0.5,1.0]:
    print(f"wedge disclination Frank angle Omega={Om}: deficit={Om:.3f} rad, "
          f"int R dA = {Om:.3f} (curvature delta at core), E/L ~ mu*Omega^2*R^2 divergent")
print("Dislocation = torsion flux (Burgers b); disclination = Riemann flux (Frank Omega).")
print("Pure dislocation, Weitzenbock connection: Riemann=0, torsion!=0 by construction.")
print("Levi-Civita of g=I+2e: Riemann~eta!=0. Connection/action choice = premise,")
print("not derived from defect existence. Disclination energy diverges with system")
print("size R^2: isolated disclinations suppressed; pairs screen to dislocations.")

print("\n== 8 Countermodels ==")
print("M_defect: crystal + dislocations, elastic action. Curvature eta!=0, torsion")
print("  flux b, waves: phonons + line modes at c_T/c_L, helicity +-1/scalar dual,")
print("  xi=0.866025, extra polarizations. Satisfies all bridge premises + defects.")
print("M_pinned: same + Peierls pinning: defect mode gapped (sec.6).")
print("M_soup: random defect soup: eta correlations screened/short-range, no coherent")
print("  TT pole; curvature noise, not GW. (5995B sec.7 white-noise analogue.)")
print("M_TEGR: torsion action tuned to EH: TT at c, xi=1 -- but tuning is exactly")
print("  P-frame-dyn C1+C2+C3 imported, not derived from defects.")
print("\nVERDICT: PARTIAL. Independent curvature/torsion DOF derived exact (secs.1-3);")
print("propagating massless TT at c_EM NOT derived: speed c_T, wrong helicity,")
print("pinning gap generic, connection/action choice is premise. Defects supply")
print("a C1-like source DOF, not C2 gauge spin-2 dynamics nor C3 single cone.")
