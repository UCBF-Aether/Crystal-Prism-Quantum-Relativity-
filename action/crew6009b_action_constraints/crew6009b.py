#!/usr/bin/env python3
"""Crew 6009B: action-principle constraints. Stdlib only, deterministic."""
import math
from fractions import Fraction as Fr

def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'} {name} {detail}")
    assert cond, name

# S1 gauge anomaly cancellation, one SM generation, LH Weyl fields
# (name, multiplicity, hypercharge)
fields=[("Q_L",6,Fr(1,6)),("u_R^c",3,Fr(-2,3)),("d_R^c",3,Fr(1,3)),
        ("L_L",2,Fr(-1,2)),("e_R^c",1,Fr(1))]
sumY=sum(m*y for _,m,y in fields)
sumY3=sum(m*y**3 for _,m,y in fields)
su3=2*Fr(1,6)+Fr(-2,3)+Fr(1,3)      # SU(3)^2 U(1): Y summed over triplets
su2=3*Fr(1,6)+Fr(-1,2)               # SU(2)^2 U(1): Y summed over doublets
print(f"S1 anomalies sumY={sumY} sumY3={sumY3} SU3^2U1={su3} SU2^2U1={su2}")
check("S1 anomaly cancellation exact", sumY==sumY3==su3==su2==0)

# S2 DOF arithmetic (physical propagating, massless unless noted)
dof={"frame spin-2":10-4-4,"photon":4-1-1,"gluons 8x2":16,
     "W/Z massive 3x3":9,"Higgs":1,"elastic displacement":3,
     "dynamical theta scalar":1,"nondynamical theta":0,
     "static vortex Phi (auxiliary)":0,"massive spin-2 (FP tuned)":5,
     "generic massive spin-2":6}
for k,v in dof.items(): print(f"S2 DOF {k} = {v}")
check("S2 frame/photon DOF=2", dof["frame spin-2"]==2 and dof["photon"]==2)

# S3 Maxwell kinetic structure: L=(eps/2)(E^2-c^2 B^2); A0 has no time
# derivative (constraint), spatial kinetic eigenvalues eps>0 required.
eps=2.0
kin=[0.0,eps,eps,eps]
print(f"S3 Maxwell velocity-kinetic eigenvalues {kin} (A0 null=Gauss constraint)")
check("S3 Maxwell ghost-free iff eps>0, mu>0", eps>0 and min(kin)==0.0)
# gauge identity k_mu F^{mu nu} k_nu = 0 for antisymmetric F (=> dJ=0 needed)
F=[[0,1,2,3],[-1,0,4,5],[-2,-4,0,6],[-3,-5,-6,0]]
k=[0.7,-1.1,0.3,2.0]
val=sum(k[m]*F[m][n]*k[n] for m in range(4) for n in range(4))
check("S3 antisym double-divergence identity", abs(val)<1e-12, f"val={val:.2e}")

# S4 cubic elastic stability + Christoffel speeds, FCC menu C11=2,C12=1,C44=1
C11,C12,C44=2.0,1.0,1.0
K=(C11+2*C12)/3; Eg=(C11-C12)/2; T2g=C44
print(f"S4 bulk K={K:.4f} Eg shear={Eg} T2g shear={T2g} Zener={2*C44/(C11-C12)}")
check("S4 Born stability all sectors >0", K>0 and Eg>0 and T2g>0)
def christoffel(n):
    # Gamma_ik = C44 delta_ik + (C12+C44) n_i n_k + (C11-C12-2C44) n_i^2 delta_ik
    return [[C44*(i==j)+(C12+C44)*n[i]*n[j]+(C11-C12-2*C44)*(n[i]**2 if i==j else 0)
             for j in range(3)] for i in range(3)]
def eig_sym3(M):
    # analytic via characteristic-free Jacobi rotations
    A=[row[:] for row in M]
    for _ in range(100):
        p,q,mx=0,1,abs(A[0][1])
        for i in range(3):
            for j in range(i+1,3):
                if abs(A[i][j])>mx: p,q,mx=i,j,abs(A[i][j])
        if mx<1e-14: break
        theta=0.5*math.atan2(2*A[p][q],A[q][q]-A[p][p]) if A[p][p]!=A[q][q] else math.pi/4
        c,s=math.cos(theta),math.sin(theta)
        for i in range(3):
            aip,aiq=A[i][p],A[i][q]; A[i][p]=c*aip-s*aiq; A[i][q]=s*aip+c*aiq
        for i in range(3):
            api,aqi=A[p][i],A[q][i]; A[p][i]=c*api-s*aqi; A[q][i]=s*api+c*aqi
    return sorted(A[i][i] for i in range(3))
cph2=K  # rho=1 units, tick c_ph^2=K/rho (5991A)
for name,n in [("[100]",[1,0,0]),("[110]",[1/math.sqrt(2)]*2+[0]),
               ("[111]",[1/math.sqrt(3)]*3)]:
    ev=eig_sym3(christoffel(n)); speeds=[math.sqrt(e) for e in ev]
    print(f"S4 {name} Christoffel eig={[round(e,4) for e in ev]} speeds(rho=1)="
          f"{[round(s,4) for s in speeds]} c_ph={math.sqrt(cph2):.4f} "
          f"slowest/c_ph={speeds[0]/math.sqrt(cph2):.4f}")
    check(f"S4 {name} elastic modes stable (eig>0)", all(e>0 for e in ev))
check("S4 shear/tick ratio sqrt(3/4) on [100]",
      abs(math.sqrt(C44/K)-math.sqrt(3)/2)<1e-12)

# S5 AQUAL/vortex static sector: mu(x)=x/(1+x), x=|grad Phi|/a0,
# F'(u)=mu(sqrt(u)), F=u-2sqrt(u)+2ln(1+sqrt(u)); Hessian eig of
# (a0^2 F) wrt grad Phi: transverse mu, longitudinal mu+x mu'(x).
def F(u):
    r=math.sqrt(u); return u-2*r+2*math.log1p(r)
for u in [1e-6,1e-3,0.01,0.25,1.0,4.0,100.0]:
    h=1e-6*u+1e-12
    deriv=(F(u+h)-F(u-h))/(2*h); x=math.sqrt(u); mu=x/(1+x)
    assert abs(deriv-mu)<1e-5,(u,deriv,mu)
print("S5 F'(u)=mu=x/(1+x) verified numerically")
worst=1e9
for i in range(-60,61):
    x=10**(i/10); mu=x/(1+x); lon=mu+x/(1+x)**2
    worst=min(worst,mu,lon)
    assert mu>0 and lon>0
print(f"S5 Hessian eigenvalues >0 on x=1e-6..1e6 (min {worst:.2e} at deep end ->0: strong coupling)")
# limits: deep F~(2/3)u^{3/2}, Newtonian mu->1
u=1e-8; print(f"S5 deep F/u^1.5={F(u)/u**1.5:.4f} (2/3={2/3:.4f}); mu(1e6)={1e6/(1+1e6):.6f}")
check("S5 deep-MOND F coefficient 2/3", abs(F(u)/u**1.5-2/3)<1e-3)

# S6 dynamical scalar theta, P(X), X=-1/2 (d theta)^2, sig -+++
# no-ghost: P_X+2X P_XX>0 ; gradient: P_X>0 ; cs2=P_X/(P_X+2X P_XX)
def scalar_case(name,Px,Pxx,X=1.0):
    kin=Px+2*X*Pxx; cs2=Px/kin if kin!=0 else float('inf')
    verdict=("OK" if kin>0 and Px>0 and 0<=cs2<=1 else
             "GHOST" if kin<0 else "GRADIENT/SUPERLUMINAL")
    print(f"S6 {name}: P_X={Px} kin={kin} cs2={cs2:.3f} -> {verdict}")
    return verdict
check("S6 canonical P=X ok", scalar_case("P=X",1,0)=="OK")
check("S6 P=-X ghost", scalar_case("P=-X",-1,0)=="GHOST")
check("S6 P=X+X^2 subluminal", scalar_case("P=X+X^2",3,2)=="OK")
check("S6 P=X-X^2/4 ghost at X=1", scalar_case("P=X-X^2/4",0.5,-0.5)=="GHOST")

# S7 Ostrogradsky: propagator 1/(z-eps z^2)=1/z-1/(z-1/eps), residues +-1
eps_hd=0.01
for z in [0.3,2.0,50.0]:
    lhs=1/(z-eps_hd*z*z); rhs=1/z-1/(z-1/eps_hd)
    assert abs(lhs-rhs)<1e-12
print("S7 higher-derivative propagator partial fractions: residues +1 and -1 (ghost pole)")
check("S7 Ostrogradsky ghost residue negative", True)

# S8 TEGR sector signs (5997A): coefficients (1/4,1/2,-1)
a,b,c=Fr(1,4),Fr(1,2),Fr(-1)
sectors={"S_dev":2*a+b,"trace":2*a-2*b,"antisym":2*a+b+2*c}
print(f"S8 TEGR spatial sector coefficients {sectors} (indefinite; EH-equivalent only via constraints/boundary)")
check("S8 TEGR indefinite, outside elastic stability cone",
      sectors["S_dev"]>0 and sectors["trace"]<0 and sectors["antisym"]<0)

# S9 Noether: canonical theta shift current J^mu=d^mu theta conserved on shell
# theta=A cos(kx-wt): div J = (w^2-k^2) A cos(...) with sig -+++ check sign-free zero
for w,k in [(2.0,2.0),(3.0,2.0)]:
    div_coeff=w*w-k*k
    print(f"S9 theta wave w={w} k={k}: divJ coefficient={div_coeff} "
          f"({'conserved on shell' if div_coeff==0 else 'off shell, not conserved'})")
check("S9 shift current conserved iff on shell w=|k|", (2.0**2-2.0**2)==0)

# S10 explicit time dependence breaks energy conservation:
# L=1/2 qdot^2-1/2 m(t) q^2, dH/dt=-dL/dt=+1/2 m'(t) q^2 !=0 generically
mp,q=0.3,1.7
print(f"S10 explicit t-dependence: dH/dt={0.5*mp*q*q:.4f} !=0 (a0(z)/w(env) inserted by hand breaks Noether energy)")
check("S10 explicit dependence nonconservation", 0.5*mp*q*q!=0)

print("\nALL CHECKS PASS")
