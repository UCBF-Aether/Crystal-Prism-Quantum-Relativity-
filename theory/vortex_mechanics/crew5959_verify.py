import math
import numpy as np
# Bessel by power series (no scipy)
def J(n,a):
    s=0.0
    for k in range(60):
        s+=(-1)**k*(a/2)**(2*k+n)/(math.factorial(k)*math.factorial(k+n))
    return s
for a in [0.1,0.3,0.5,1.0]:
    w=[J(n,a)**2 for n in range(9)]
    print(f"a={a} sum={w[0]+2*sum(w[1:]):.12f} tail_|n|>1={1-w[0]-2*w[1]:.6g} w2={w[2]:.6g}")
MU,TAU=206.768,3477.44
print("additive tau pred",2*MU-1,"rel", (2*MU-1)/TAU-1)
print("geometric tau pred",MU*MU,"rel",MU*MU/TAU-1)
print("bessel small-a tau/mu^2",(J(0,1e-3)/J(2,1e-3))/(J(1,1e-3)/J(2,1e-3))**2)
# Floquet harmonic matrix for H(t)=eps0+delta cos(Omega t): diag eps0+n*Omega, offdiag delta/2
# Eigenvalues must come in replicas spaced Omega (truncation approx, centre exact-ish); eigenvector tail beyond |n|<=1 nonzero.
eps0,delta,Omega,N=0.13,0.6,2.0,15
idx=list(range(-N,N+1)); m=len(idx)
H=np.diag([eps0+n*Omega for n in idx]).astype(float)
for i in range(m-1): H[i,i+1]=H[i+1,i]=delta/2
ev,vec=np.linalg.eigh(H)
# eigenvalue nearest eps0
j=int(np.argmin(abs(ev-eps0))); v=vec[:,j]
tail=sum(v[i]**2 for i,n in enumerate(idx) if abs(n)>1)
print(f"Floquet centre eig={ev[j]:.10f} neighbours diff={ev[j+1]-ev[j]:.6f},{ev[j]-ev[j-1]:.6f} (Omega={Omega})")
print(f"eigenvector weight |n|<=1={1-tail:.8f} tail={tail:.3g} max|comp| n=+-2: {abs(v[idx.index(2)]):.3g},{abs(v[idx.index(-2)]):.3g}")
print("counts signed",[2*n+1 for n in range(4)],"paired",[n+1 for n in range(4)],"bit x signed N=1",6,"bit x paired",4)
print("alpha best candidate depth s=0.5",0.5**4/8,"rel vs 1/137.036",(0.5**4/8)*137.036-1)
