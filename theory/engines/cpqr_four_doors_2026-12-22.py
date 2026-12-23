import numpy as np, math, itertools
from collections import Counter
phi=(1+math.sqrt(5))/2
print("=== DOOR 1: two inflation factors ===")
a,b=phi,2+math.sqrt(3)
print(f"phi={a:.10f}  2+sqrt3={b:.10f}  sqrt(2+sqrt3)={math.sqrt(b):.10f}")
print(f"ratio (2+sqrt3)/phi = {b/a:.10f}")
print(f"ratio sqrt(2+sqrt3)/phi = {math.sqrt(b)/a:.10f}")
print(f"product phi*(2+sqrt3) = {a*b:.10f}")
print(f"phi^2={a*a:.6f} phi^3={a**3:.6f} phi^4={a**4:.6f}")
# any small powers near-equal? phi^m vs (2+sqrt3)^n
best=[]
for m in range(1,13):
    for n in range(1,7):
        r=a**m/b**n
        best.append((abs(math.log(r)),m,n,r))
best.sort()
for _,m,n,r in best[:4]: print(f"phi^{m} / (2+sqrt3)^{n} = {r:.8f}  (off {abs(r-1)*100:.3f}%)")
# sqrt versions
best=[]
for m in range(1,13):
    for n in range(1,13):
        r=a**m/math.sqrt(b)**n
        best.append((abs(math.log(r)),m,n,r))
best.sort()
for _,m,n,r in best[:4]: print(f"phi^{m} / sqrt(2+sqrt3)^{n} = {r:.8f}  (off {abs(r-1)*100:.3f}%)")
print("log ratio ln(2+sqrt3)/ln(phi) =",math.log(b)/math.log(a))

print("\n=== DOOR 2: where the 72 land in the blue view ===")
roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (1,-1):
        for sj in (1,-1):
            v=np.zeros(8); v[i]=si; v[j]=sj; roots.append(v)
for signs in itertools.product([0.5,-0.5],repeat=8):
    if sum(1 for s in signs if s<0)%2==0: roots.append(np.array(signs))
R=np.array(roots)
r1=np.array([1.,1,0,0,0,0,0,0]); r2=np.array([0.,-1,1,0,0,0,0,0])
e6=np.array([r for r in R if abs(r@r1)<1e-9 and abs(r@r2)<1e-9])
print("E6 roots inside E8:",len(e6))
d=math.sqrt(2+phi)
P=np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],[0,0,1,0,0,0,phi,0]])/d
proj_all=R@P.T; proj6=e6@P.T
shells=Counter()
for p in proj6: shells[round(float(np.linalg.norm(p)),4)]+=1
print("72 by 3D shell radius:",dict(sorted(shells.items())))
pos=Counter(tuple(np.round(p,6)) for p in proj6)
print("distinct positions:",len(pos),"multiplicity histogram:",Counter(pos.values()))
allshells=Counter(round(float(np.linalg.norm(p)),4) for p in proj_all)
print("240 by shell:",dict(sorted(allshells.items())))

print("\n=== DOOR 3: gearbox ratios ===")
for name,h,exp,roots_n in [("E8",30,[1,7,11,13,17,19,23,29],240),("E7",18,[1,5,7,9,11,13,15,17],126),("E6",12,[1,4,5,7,8,11],72),("D5",8,[1,3,4,5,7],40),("A4",5,[1,2,3,4],20)]:
    print(name,"h=",h,"exponents",exp,"roots",roots_n,"roots/h=",roots_n/h)
print("30 = 18 + 12 :",30==18+12," 18 = 12 + 6, 12 = 8 + 4(?), 8 = 5 + 3")
print("E6 exponents subset of E7?",set([1,4,5,7,8,11])<=set([1,5,7,9,11,13,15,17]))
print("shared exponents E8&E7:",sorted(set([1,7,11,13,17,19,23,29])&set([1,5,7,9,11,13,15,17])))
print("shared exponents E7&E6:",sorted(set([1,5,7,9,11,13,15,17])&set([1,4,5,7,8,11])))

print("\n=== DOOR 4: a plane seeing two engines ===")
# E8 Coxeter plane in 8D: use Cartan construction, embed? Instead: Coxeter element of E8 in root coords via simple roots (Bourbaki-ish standard basis)
# Use standard E8 simple roots
simple=[np.array([0.5,-0.5,-0.5,-0.5,-0.5,-0.5,-0.5,0.5]),
        np.array([1.,1,0,0,0,0,0,0]),
        np.array([-1.,1,0,0,0,0,0,0]),
        np.array([0.,-1,1,0,0,0,0,0]),
        np.array([0.,0,-1,1,0,0,0,0]),
        np.array([0.,0,0,-1,1,0,0,0]),
        np.array([0.,0,0,0,-1,1,0,0]),
        np.array([0.,0,0,0,0,-1,1,0])]
def rm(r): return np.eye(8)-2*np.outer(r,r)/np.dot(r,r)
# bipartite coloring from Cartan matrix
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
print("E8 Coxeter eigen-angles deg:",sorted(round(math.degrees(math.atan2(v.imag,v.real)))%360 for v in vals))
j=int(np.argmin([abs(v-np.exp(2j*math.pi/30)) for v in vals]))
v=vecs[:,j]; u1=v.real/np.linalg.norm(v.real); u2=v.imag/np.linalg.norm(v.imag)
def fold_score(points,u1,u2,k):
    proj=np.stack([points@u1,points@u2],axis=1)
    th=2*math.pi/k; Rot=np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]])
    rot=proj@Rot.T
    # distance from each rotated point to nearest original
    from scipy.spatial import cKDTree
    tree=cKDTree(proj); dist,_=tree.query(rot)
    return float(dist.max()), float(np.median(dist))
for k in (30,12,18,6,5):
    print(f"E8 Coxeter plane: 240 roots, {k}-fold max deviation:",fold_score(R,u1,u2,k))
for k in (12,6,3,30):
    print(f"E8 Coxeter plane: 72 E6 roots, {k}-fold max deviation:",fold_score(e6,u1,u2,k))

print("\n=== DOOR 4b: how many of the 72 sit exactly on the 30-fold ===")
from scipy.spatial import cKDTree
proj72=np.stack([e6@u1,e6@u2],axis=1)
th=2*math.pi/30; Rot=np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]])
dist,_=cKDTree(proj72).query(proj72@Rot.T)
print("exact (<1e-9):",int((dist<1e-9).sum()),"of 72; radii of exact ones:",
      sorted(set(np.round(np.linalg.norm(proj72[dist<1e-9],axis=1),6))))
print("radii of non-exact:",sorted(set(np.round(np.linalg.norm(proj72[dist>=1e-9],axis=1),6))))
# E6 Coxeter plane inside 8D: E6 simple roots from the 72 (find a simple system via greedy)
# Use known embedding: E6 roots = e6 set; Coxeter element from reflections in a simple basis of that subsystem.
# Find 6 roots in e6 forming E6 Dynkin via search on Gram matrix
target=np.array([[2,0,-1,0,0,0],[0,2,0,-1,0,0],[-1,0,2,-1,0,0],[0,-1,-1,2,-1,0],[0,0,0,-1,2,-1],[0,0,0,0,-1,2]],dtype=float)
# chain 1-3-4-5-6, node2 on 4 (Bourbaki)
found=None
import random
random.seed(1)
idx=list(range(72))
for trial in range(200000):
    pick=random.sample(idx,6)
    G=np.array([[e6[pick[i]]@e6[pick[j]] for j in range(6)] for i in range(6)])
    if np.allclose(G,target):
        found=[e6[p] for p in pick]; break
print("E6 simple system found in 8D:",found is not None,"trials",trial+1)
if found:
    simple6=found
    M6=np.array([[2*np.dot(simple6[i],simple6[j])/np.dot(simple6[j],simple6[j]) for j in range(6)] for i in range(6)])
    color=[-1]*6; color[0]=0; stack=[0]
    while stack:
        u=stack.pop()
        for w in range(6):
            if u!=w and abs(M6[u,w])>0.5 and color[w]<0:
                color[w]=1-color[u]; stack.append(w)
    order6=[i for i in range(6) if color[i]==0]+[i for i in range(6) if color[i]==1]
    C6=np.eye(8)
    for i in order6: C6=rm(simple6[i])@C6
    vals6,vecs6=np.linalg.eig(C6)
    print("E6-in-8D Coxeter eigen-angles:",sorted(round(math.degrees(math.atan2(v.imag,v.real)))%360 for v in vals6))
    j6=int(np.argmin([abs(v-np.exp(2j*math.pi/12)) for v in vals6]))
    v6=vecs6[:,j6]; w1=v6.real/np.linalg.norm(v6.real); w2=v6.imag/np.linalg.norm(v6.imag)
    for k in (12,6,30,5):
        print(f"E6 Coxeter plane: 72 roots, {k}-fold:",fold_score(e6,w1,w2,k))
    for k in (12,6,5,30,3):
        print(f"E6 Coxeter plane: 240 roots, {k}-fold:",fold_score(R,w1,w2,k))
