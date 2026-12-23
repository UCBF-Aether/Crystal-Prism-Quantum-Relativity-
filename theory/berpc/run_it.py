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
radius=np.round(np.linalg.norm(proj,axis=1),4); shells=sorted(set(radius))
def positions(mask): return len(set(tuple(np.round(p,6)) for p in proj[mask]))
def signature(mask): return tuple(int(((radius==s)&mask).sum()) for s in shells)
r0=np.array([1.,1,0,0,0,0,0,0]); r1=np.array([-1.,0,1,0,0,0,0,0])
e7=np.abs(R@r0)<1e-9; e6=e7&(np.abs(R@r1)<1e-9)
# E7 signature rarity among 120
seen=set(); sigs=Counter()
for i in range(240):
    key=frozenset([tuple(R[i]),tuple(-R[i])])
    if key in seen: continue
    seen.add(key); sigs[signature(np.abs(R@R[i])<1e-9)]+=1
print('E7 signatures:',len(sigs),'ours count:',sigs[signature(e7)],'signature:',signature(e7))
for sig,c in sigs.most_common(): print(' ',c,sig)
# D5 subsystems inside E6: generate from 5-root simple systems with D5 Gram
# D5 diagram: chain a-b-c-d with branch e off c (fork at one end): edges ab,bc,cd,ce
target=np.eye(5)*2
for i,j in [(0,1),(1,2),(2,3),(2,4)]: target[i,j]=target[j,i]=-1
e6idx=list(np.where(e6)[0])
subs=set()
# search: choose center root c, neighbors in E6 with dot -1...
# brute force with pruning over ordered tuples is heavy; use reflection closure from candidate simple sets via random + systematic neighbor search
def closure(simple):
    S=set(tuple(np.round(v,6)) for v in simple)
    changed=True
    while changed:
        changed=False
        for v in list(S):
            vv=np.array(v)
            for s in simple:
                w=vv-(vv@s)*s
                k=tuple(np.round(w,6))
                if k not in S: S.add(k); changed=True
    return S
rng=np.random.default_rng(1)
found={}
tries=0
while len(found)<200 and tries<300000:
    tries+=1
    idx=rng.choice(e6idx,5,replace=False)
    G=R[idx]@R[idx].T
    # check Gram is a permutation of D5 Cartan: off-diag -1 count =4 edges, degrees 1,1,2,2,2? D5 degrees: fork node deg3? chain1-2-3(-4,-5): degrees 1,2,3,1,1
    off=(np.abs(G+1)<1e-9)
    if off.sum()!=8: continue
    degs=tuple(sorted(off.sum(axis=1)))
    if degs!=(1,1,1,2,3): continue
    S=closure(R[idx])
    if len(S)!=40: continue
    key=frozenset(S)
    if key not in found:
        mask=np.array([tuple(np.round(v,6)) in S for v in R])
        found[key]=(positions(mask),signature(mask))
print('D5 subsystems in E6 found (random search):',len(found),'tries',tries)
print('position distribution:',dict(sorted(Counter(v[0] for v in found.values()).items())))
print('signature count distinct:',len(set(v[1] for v in found.values())))
