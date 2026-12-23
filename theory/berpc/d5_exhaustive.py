# Exhaustive D5 subsystems of E6 via Weyl orbit; extremality + signatures.
import numpy as np, math, itertools
from collections import Counter, deque
phi=(1+math.sqrt(5))/2
roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (1,-1):
        for sj in (1,-1):
            v=np.zeros(8); v[i]=si; v[j]=sj; roots.append(v)
for signs in itertools.product([0.5,-0.5],repeat=8):
    if sum(1 for s in signs if s<0)%2==0: roots.append(np.array(signs))
R=np.array(roots)
index={tuple(np.round(v,6)):i for i,v in enumerate(R)}
d=math.sqrt(2+phi)
P=np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],[0,0,1,0,0,0,phi,0]])/d
proj=R@P.T
radius=np.round(np.linalg.norm(proj,axis=1),4); shells=sorted(set(radius))
def positions(mask): return len(set(tuple(np.round(p,6)) for p in proj[mask]))
def signature(mask): return tuple(int(((radius==s)&mask).sum()) for s in shells)
r0=np.array([1.,1,0,0,0,0,0,0]); r1=np.array([-1.,0,1,0,0,0,0,0])
e6=(np.abs(R@r0)<1e-9)&(np.abs(R@r1)<1e-9)
e6idx=list(np.where(e6)[0])
# find one D5 simple system in E6 (seeded random, as before)
def closure(simple):
    S=set(tuple(np.round(v,6)) for v in simple); changed=True
    while changed:
        changed=False
        for v in list(S):
            vv=np.array(v)
            for s in simple:
                w=vv-(vv@s)*s; k=tuple(np.round(w,6))
                if k not in S: S.add(k); changed=True
    return frozenset(index[k] for k in S)
rng=np.random.default_rng(1); seed=None
while seed is None:
    idx=rng.choice(e6idx,5,replace=False); G=R[idx]@R[idx].T
    off=(np.abs(G+1)<1e-9)
    if off.sum()!=8 or tuple(sorted(off.sum(axis=1)))!=(1,1,1,2,3): continue
    S=closure(R[idx])
    if len(S)==40: seed=S
print('seed D5 found, positions',positions(np.isin(np.arange(240),list(seed))))
# Weyl orbit under E6 root reflections
perms=[]
for i in e6idx:
    r=R[i]; perm=np.empty(240,dtype=int)
    for k,v in enumerate(R): perm[k]=index[tuple(np.round(v-(v@r)*r,6))]
    perms.append(perm)
seen={seed}; dq=deque([seed])
while dq:
    u=dq.popleft()
    for p in perms:
        img=frozenset(int(p[i]) for i in u)
        if img not in seen: seen.add(img); dq.append(img)
print('D5 subsystems in E6 (Weyl orbit):',len(seen))
dist=Counter(); sigs=Counter()
for S in seen:
    mask=np.isin(np.arange(240),list(S))
    dist[positions(mask)]+=1; sigs[signature(mask)]+=1
print('position distribution:',dict(sorted(dist.items())))
print('distinct signatures:',len(sigs),'rarest counts:',sorted(sigs.values())[:8])
# our representative: D5 containing hypercharge frame? Use D5 subsystem of E6
# that contains the most roots on fully-occupied E6 shells (0.8507,1.203) as candidate
best=max(seen,key=lambda S: sum(1 for i in S if radius[i] in (0.8507,1.203)))
mask=np.isin(np.arange(240),list(best))
print('max crown-shell D5: positions',positions(mask),'signature',signature(mask),'sig count',sigs[signature(mask)])
