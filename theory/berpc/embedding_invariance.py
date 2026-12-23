# Is the E6 shell-selection signature invariant across ALL E6xA2 embeddings
# under the FIXED E8 icosahedral projection? Test every A2 subsystem.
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
radii=np.round(np.linalg.norm(proj,axis=1),4)
shells=sorted(set(radii))
# all A2 subsystems: pairs (r,s) roots with r.s=-1, subsystem = {+-r,+-s,+-(r+s)}
seen=set(); signatures=Counter(); examples={}
for i in range(240):
    for j in range(240):
        if abs(R[i]@R[j]+1)>1e-9: continue
        # canonical A2 subsystem key: frozenset of its 6 roots rounded
        six=[R[i],-R[i],R[j],-R[j],R[i]+R[j],-(R[i]+R[j])]
        key=frozenset(tuple(np.round(v,6)) for v in six)
        if key in seen: continue
        seen.add(key)
        e6=(np.abs(R@R[i])<1e-9)&(np.abs(R@R[j])<1e-9)
        assert e6.sum()==72, e6.sum()
        occ=tuple(int(((radii==s)&e6).sum()) for s in shells)
        pos=len(set(tuple(np.round(p,6)) for p in proj[e6]))
        signatures[(occ,pos)]+=1
        examples.setdefault((occ,pos),len(seen))
print('A2 subsystems tested:',len(seen))
print('distinct (shell occupancy, distinct positions) signatures:',len(signatures))
for (occ,pos),count in signatures.most_common():
    print('count',count,'positions',pos,'occupancy',occ)

from collections import Counter as C2
posdist=C2()
for (occ,pos),count in signatures.items(): posdist[pos]+=count
print('distinct-position distribution over 1120 embeddings:',dict(sorted(posdist.items())))
ours=(4,4,0,0,12,0,24,12,0,4,12,0)
print('our representative occupancy',ours,'count',signatures.get((ours,35)))
