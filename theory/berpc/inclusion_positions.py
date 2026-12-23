# How many distinct projected positions do embedded E7/E6 roots occupy
# inside the E8 icosahedral projection? (BERPC inclusion compatibility)
import numpy as np, math, itertools, json
from collections import Counter
phi=(1+math.sqrt(5))/2
roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (1,-1):
        for sj in (1,-1):
            v=np.zeros(8); v[i]=si; v[j]=sj; roots.append(v)
for signs in itertools.product([0.5,-0.5],repeat=8):
    if sum(1 for s in signs if s<0)%2==0: roots.append(np.array(signs))
R=np.array(roots); assert len(R)==240
d=math.sqrt(2+phi)
P=np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],[0,0,1,0,0,0,phi,0]])/d
proj=R@P.T
# embeddings: E7 = roots orthogonal to r0=(1,1,0,...); E6 also orthogonal to r1=(0,-1,1,0,...)
r0=np.array([1.,1,0,0,0,0,0,0]); r1=np.array([0.,-1,1,0,0,0,0,0])
e7=np.abs(R@r0)<1e-9; e6=e7&(np.abs(R@r1)<1e-9)
print('E7 embedded roots',e7.sum(),'E6 embedded roots',e6.sum())
def positions(mask,label):
    pts=proj[mask]
    pos=Counter(tuple(np.round(p,6)) for p in pts)
    radii=Counter(round(float(np.linalg.norm(p)),4) for p in pts)
    mult=Counter(pos.values())
    print(label,'distinct positions',len(pos),'multiplicity dist',dict(sorted(mult.items())))
    print(label,'by shell radius (roots)',dict(sorted(radii.items())))
    return {'roots':int(mask.sum()),'distinct_positions':len(pos),
            'multiplicity_distribution':{str(k):v for k,v in sorted(mult.items())},
            'roots_by_shell_radius':{str(k):v for k,v in sorted(radii.items())},
            'positions':[[round(float(x),10) for x in p] for p in pos.keys()]}
out={'E8_all':positions(np.ones(240,bool),'E8'),
     'E7_embedded':positions(e7,'E7 in E8'),
     'E6_embedded':positions(e6,'E6 in E8')}
json.dump(out,open('/home/hatch/workspace/theory/staircase-data/inclusion_positions.json','w'),indent=1)
print('written inclusion_positions.json')
