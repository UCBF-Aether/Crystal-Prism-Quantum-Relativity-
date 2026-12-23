# Inclusion extremality for every layer: among all embeddings of each
# subsystem type in E8, where does the staircase representative sit?
import numpy as np, math, itertools
from collections import Counter
phi=(1+math.sqrt(5))/2
roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (1,-1):
        for sj in (1,-1):
            v=np.zeros(8); v[i]=si; v[j]=sj; roots.append(v)
for signs in itertools.product([0.5,-0.5],repeat=8):
    if sum(1 for s in signs if s<0)%2==0: roots.append(np.array(signs))
R=np.array(roots)
d=math.sqrt(2+phi)
P=np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],[0,0,1,0,0,0,phi,0]])/d
proj=R@P.T
def positions(mask): return len(set(tuple(np.round(p,6)) for p in proj[mask]))
# E7: orthogonal to one root; 120 subsystems (root pairs +-r)
seen=set(); dist=Counter()
for i in range(240):
    key=frozenset([tuple(R[i]),tuple(-R[i])])
    if key in seen: continue
    seen.add(key)
    dist[positions(np.abs(R@R[i])<1e-9)]+=1
r0=np.array([1.,1,0,0,0,0,0,0])
print('E7 embeddings',sum(dist.values()),'position distribution',dict(sorted(dist.items())),
      'ours',positions(np.abs(R@r0)<1e-9))
# D5 inside E6 inside E8 chain representative: E6 roots orthogonal to another root in E6?
r1=np.array([-1.,0,1,0,0,0,0,0])
e6=(np.abs(R@r0)<1e-9)&(np.abs(R@r1)<1e-9)
# D5 = E6 roots orthogonal to one E6 root (E6 -> D5 x A1): test all choices
dist5=Counter()
for i in np.where(e6)[0]:
    dist5[positions(e6&(np.abs(R@R[i])<1e-9))]+=1
print('D5-in-E6 choices 72, position distribution',dict(sorted(dist5.items())))
# A4 in D5, A2xA1 in A4: representative chain counts only
print('E6 ours positions',positions(e6))

# Full chain extremality: choose at each step the root giving minimum positions
def best_child(mask,label):
    best=None; dist=Counter()
    for i in np.where(mask)[0]:
        child=mask&(np.abs(R@R[i])<1e-9)
        p=positions(child); dist[p]+=1
        if best is None or p<best[0]: best=(p,child,i)
    print(label,'roots',int(mask.sum()),'positions',positions(mask),
          '| child position distribution',dict(sorted(dist.items())),'| best child',best[0],'roots',int(best[1].sum()))
    return best[1]
e7=np.abs(R@r0)<1e-9
print('chain: E8',positions(np.ones(240,bool)),'E7',positions(e7),'E6',positions(e6))
d5=best_child(e6,'E6->D5')
a4=best_child(d5,'D5->A4? (orthogonal root in D5 gives A4? roots count check)')
e3=best_child(a4,'A4->child')
