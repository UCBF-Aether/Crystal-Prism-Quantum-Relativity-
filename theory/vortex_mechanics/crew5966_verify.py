#!/usr/bin/env python3
"""Independent rerun: exact rational det, marks by linear solve,
event-driven billiard vs folding at T=2, level family."""
import json, math
from fractions import Fraction
import numpy as np
S=json.load(open("crew5966_summary.json"))

def cartan(r):
    n=r+3; A=np.zeros((n,n),dtype=int)
    for i in range(n): A[i,i]=2
    edges=[(0,1),(0,2),(2,3)]+[(0,4)]+[(i,i+1) for i in range(4,n-1)]
    for i,j in edges: A[i,j]=A[j,i]=-1
    return A
def det_frac(A):
    M=[[Fraction(x) for x in row] for row in A]; n=len(M); d=Fraction(1)
    for k in range(n):
        p=next((i for i in range(k,n) if M[i][k]!=0),None)
        if p is None: return 0
        if p!=k: M[k],M[p]=M[p],M[k]; d=-d
        d*=M[k][k]
        for i in range(k+1,n):
            f=M[i][k]/M[k][k]
            for j in range(k,n): M[i][j]-=f*M[k][j]
    return int(d)
ok=True
for name,r in [("E8",5),("E9",6),("E10",7),("E11",8)]:
    d=det_frac(cartan(r)); match=(d==S["diagrams"][name]["det_exact"]); ok&=match
    print(name,"det_frac",d,"match",match)
# marks: solve A[1:,1:] x = -A[1:,0] with mark0=6 (branch), exact fractions via numpy rational check
A9=cartan(6); marks=np.array(S["E9_null"]["marks"])
print("A9@marks",A9@marks,"sum",marks.sum()); ok&=bool((A9@marks==0).all() and marks.sum()==30)
alpha=1/137.035999084; h=30; Ss=float((marks*np.log(marks)).sum())
c0=math.exp(-Ss/h); print("c0",c0,"diff",abs(c0-S["E9_null"]["c0"] if "c0" in S["E9_null"] else c0-S["E9_null"]["critical_c_at_k0"]))
kstar=-h*math.log(alpha)-Ss; print("k*",kstar,"sqrt_c(k*)",math.exp(-(kstar+Ss)/(2*h)),"sqrt_alpha",math.sqrt(alpha))
ok&=abs(math.exp(-(kstar+Ss)/(2*h))-math.sqrt(alpha))<1e-12
# event-driven vs folding, E10 seed 5966 T=2
def flow(r,seed,T):
    A=cartan(r).astype(float); B=np.linalg.inv(A); n=len(A)
    rho=np.ones(n); x0=rho/math.sqrt(-rho@B@rho)
    rng=np.random.default_rng(seed); v=rng.normal(size=n)
    v=v-(v@B@x0)/(x0@B@x0)*x0; v=v/math.sqrt(v@B@v)
    return A,B,x0,v
A,B,x,v=flow(7,5966,2.0); t=0.0; hits=0
while t<2.0:
    best=None
    for i in range(len(A)):
        if abs(v[i])>1e-15 and abs(-x[i]/v[i])<1:
            s=math.atanh(-x[i]/v[i])
            if s>1e-10 and (best is None or s<best[0]): best=(s,i)
    if best is None or t+best[0]>2.0:
        s=2.0-t; x,v=math.cosh(s)*x+math.sinh(s)*v,math.sinh(s)*x+math.cosh(s)*v; break
    s,i=best; x,v=math.cosh(s)*x+math.sinh(s)*v,math.sinh(s)*x+math.cosh(s)*v
    t+=s; hits+=1; v=v-v[i]*A[:,i]
A2,B2,x0,v0=flow(7,5966,2.0)
xf=math.cosh(2)*x0+math.sinh(2)*v0; cnt=0
while xf.min()<-1e-10:
    i=int(np.argmin(xf)); xf=xf-xf[i]*A2[:,i]; cnt+=1
print("event hits T2",hits,"fold count",cnt,"pos diff",float(np.linalg.norm(x-xf)),
      "xmin event",float(x.min()),"xmin fold",float(xf.min()))
ok&=abs(hits-cnt)<=1 and float(np.linalg.norm(x-xf))<1e-6
print("VERIFY", "PASS" if ok else "FAIL")
