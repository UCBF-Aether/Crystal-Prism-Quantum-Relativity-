# Full shell-radii stabilizer in W(E8) via Schreier generators from
# orbit of shell partition under simple reflections.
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
shell_id=np.array([shells.index(r) for r in radius])
# simple roots E8 (Bourbaki-ish): use standard set
simple=[np.array(v,float) for v in [
 (0.5,-0.5,-0.5,-0.5,-0.5,-0.5,-0.5,0.5),
 (1,1,0,0,0,0,0,0),(-1,1,0,0,0,0,0,0),(0,-1,1,0,0,0,0,0),
 (0,0,-1,1,0,0,0,0),(0,0,0,-1,1,0,0,0),(0,0,0,0,-1,1,0,0),
 (0,0,0,0,0,-1,1,0)]]
# verify in root set
assert all(tuple(np.round(s,6)) in index for s in simple)
gens=[]
for s in simple:
    perm=np.empty(240,dtype=int)
    for k,v in enumerate(R): perm[k]=index[tuple(np.round(v-(v@s)*s,6))]
    gens.append(perm)
def compose(a,b): return a[b]  # apply b then a? perm as image array: (a after b)[i]=a[b[i]]
# partition as tuple of shell labels per root index; group acts: new_label[i]=shell_id[perm[i]]? 
# Orbit of labeling L under w: L_w[i] = L[w^{-1}(i)] equivalent set; use L[perm] variants, orbit size same.
start=tuple(shell_id.tolist())
# BFS with transversal representatives (perms)
trans={start:np.arange(240)}
dq=deque([start]); schreier=[]
while dq:
    lab=dq.popleft(); rep=trans[lab]
    for g in gens:
        newlab=tuple(np.array(lab)[g].tolist())
        newrep=compose(g,rep) if False else rep[g]  # consistent action on labels: lab -> lab[g], rep tracks
        if newlab not in trans:
            trans[newlab]=newrep; dq.append(newlab)
        else:
            # schreier generator: rep_new * inv(trans[newlab]) in label-action terms
            schreier.append((newrep,trans[newlab]))
print('orbit of shell partition:',len(trans))
print('|W(E8)|=696729600, stabilizer order =',696729600//len(trans))
# Build stabilizer generators as perms on roots: element h = a^{-1} b where a,b reps with same label image
# Label action: lab_w = shell_id[w] (array indexed by i: shell of w(i)). w stabilizes iff shell_id[w[i]]=shell_id[i] all i.
# Transversal reps above: rep satisfies shell_id[rep]=lab? verify start rep identity yes; newrep=rep[g]: shell_id[rep[g]] = (shell_id[rep])[g]=lab[g]=newlab. good.
stab_gens=[]
for a,b in schreier:
    # h = b^{-1} a : shell_id[h[i]]? need perm h with shell_id[h]=shell_id
    binv=np.empty(240,dtype=int); binv[b]=np.arange(240)
    h=a[binv] if False else binv[a]
    # check
    if np.all(shell_id[h]==shell_id):
        stab_gens.append(h)
print('schreier stabilizer generators verified:',len(stab_gens),'of',len(schreier))
# orbits of A2 embeddings under full shell stabilizer
subs=set()
for i in range(240):
    for j in range(240):
        if abs(R[i]@R[j]+1)>1e-9: continue
        six=[R[i],-R[i],R[j],-R[j],R[i]+R[j],-(R[i]+R[j])]
        subs.add(frozenset(index[tuple(np.round(v,6))] for v in six))
subs=list(subs); sub_index={s:k for k,s in enumerate(subs)}
seen=[False]*len(subs); sizes=[]
for s in range(len(subs)):
    if seen[s]: continue
    comp=0; dq=deque([s]); seen[s]=True
    while dq:
        u=dq.popleft(); comp+=1
        for p in stab_gens:
            v=sub_index[frozenset(int(p[i]) for i in subs[u])]
            if not seen[v]: seen[v]=True; dq.append(v)
    sizes.append(comp)
print('full shell stabilizer orbits on 1120 A2:',len(sizes),dict(sorted(Counter(sizes).items())))
r0=np.array([1.,1,0,0,0,0,0,0]); r1=np.array([-1.,0,1,0,0,0,0,0])
six=[r0,-r0,r1,-r1,r0+r1,-(r0+r1)]
ours=frozenset(index[tuple(np.round(v,6))] for v in six)
start_i=sub_index[ours]; seen2={start_i}; dq=deque([start_i])
while dq:
    u=dq.popleft()
    for p in stab_gens:
        v=sub_index[frozenset(int(p[i]) for i in subs[u])]
        if v not in seen2: seen2.add(v); dq.append(v)
print('our embedding orbit under FULL shell stabilizer:',len(seen2))
