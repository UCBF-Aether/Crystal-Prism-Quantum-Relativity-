import numpy as np, math, itertools
from collections import Counter
from scipy.spatial import cKDTree
phi=(1+math.sqrt(5))/2
roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (1,-1):
        for sj in (1,-1):
            v=np.zeros(8); v[i]=si; v[j]=sj; roots.append(v)
for signs in itertools.product([0.5,-0.5],repeat=8):
    if sum(1 for s in signs if s<0)%2==0: roots.append(np.array(signs))
R=np.array(roots)
# E7 inside E8: roots orthogonal to one root
r0=np.array([1.,1,0,0,0,0,0,0])
E7=np.array([r for r in R if abs(r@r0)<1e-9])
# E6 inside E7: also orthogonal to second root of A2
r1=np.array([0.,-1,1,0,0,0,0,0])
E6=np.array([r for r in E7 if abs(r@r1)<1e-9])
print("E8",len(R),"E7 subset",len(E7),"E6 subset",len(E6))
def rm(r): return np.eye(8)-2*np.outer(r,r)/np.dot(r,r)
simple=[np.array([0.5,-0.5,-0.5,-0.5,-0.5,-0.5,-0.5,0.5]),
        np.array([1.,1,0,0,0,0,0,0]),np.array([-1.,1,0,0,0,0,0,0]),
        np.array([0.,-1,1,0,0,0,0,0]),np.array([0.,0,-1,1,0,0,0,0]),
        np.array([0.,0,0,-1,1,0,0,0]),np.array([0.,0,0,0,-1,1,0,0]),
        np.array([0.,0,0,0,0,-1,1,0])]
M=np.array([[2*np.dot(simple[i],simple[j])/np.dot(simple[j],simple[j]) for j in range(8)] for i in range(8)])
color=[-1]*8; color[0]=0; stack=[0]
while stack:
    u=stack.pop()
    for w in range(8):
        if u!=w and abs(M[u,w])>0.5 and color[w]<0:
            color[w]=1-color[u]; stack.append(w)
order=[i for i in range(8) if color[i]==0]+[i for i in range(8) if color[i]==1]
C=np.eye(8)
for i in order: C=rm(simple[i])@C
vals,vecs=np.linalg.eig(C)
j=int(np.argmin([abs(v-np.exp(2j*math.pi/30)) for v in vals]))
v=vecs[:,j]; u1=v.real/np.linalg.norm(v.real); u2=v.imag/np.linalg.norm(v.imag)
def fold(points,k):
    proj=np.stack([points@u1,points@u2],axis=1)
    th=2*math.pi/k; Rot=np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]])
    dist,_=cKDTree(proj).query(proj@Rot.T)
    return int((dist<1e-9).sum()), len(points), float(dist.max())
print("On E8 Coxeter plane (30-fold view):")
for name,pts in [("E8 240",R),("E7 126",E7),("E6 72",E6)]:
    for k in (30,18,12):
        print(f"  {name} {k}-fold exact points: {fold(pts,k)}")
# 3D phi projection shells for E7 subset
d=math.sqrt(2+phi)
P=np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],[0,0,1,0,0,0,phi,0]])/d
for name,pts in [("E7 126",E7),("E6 72",E6)]:
    proj=pts@P.T
    shells=Counter(round(float(np.linalg.norm(p)),4) for p in proj)
    pos=Counter(tuple(np.round(p,6)) for p in proj)
    print(name,"in blue 3D view: shells",dict(sorted(shells.items())),"positions",len(pos))
