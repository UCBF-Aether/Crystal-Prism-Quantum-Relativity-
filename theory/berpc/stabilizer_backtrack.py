# Exact shell-stabilizer order via backtrack: Weyl elements = orthogonal maps
# preserving root set; count those preserving shell radius of every root.
# Assign images of a root basis, prune by Gram matrix + shell.
import numpy as np, math, itertools, sys
sys.setrecursionlimit(10000)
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
radius=np.round(np.linalg.norm(R@P.T,axis=1),4)
G=R@R.T
# basis: simple roots
basis=[np.array(v,float) for v in [(0.5,-0.5,-0.5,-0.5,-0.5,-0.5,-0.5,0.5),
 (1,1,0,0,0,0,0,0),(-1,1,0,0,0,0,0,0),(0,-1,1,0,0,0,0,0),
 (0,0,-1,1,0,0,0,0),(0,0,0,-1,1,0,0,0),(0,0,0,0,-1,1,0,0),(0,0,0,0,0,-1,1,0)]]
index={tuple(np.round(v,6)):i for i,v in enumerate(R)}
bidx=[index[tuple(np.round(b,6))] for b in basis]
print('basis shells',[radius[i] for i in bidx])
count=0; solutions=[]
assign=[-1]*8; used=set()
# order basis by rarest shell
order=sorted(range(8),key=lambda k: int((radius==radius[bidx[k]]).sum()))
def dfs(pos):
    global count
    if pos==8:
        # build orthogonal map, verify all roots + shells
        B=R[bidx].T; Bp=R[assign].T
        M=Bp@np.linalg.inv(B)
        img=R@M.T
        ok=True
        for k,v in enumerate(img):
            j=index.get(tuple(np.round(v,6)))
            if j is None or radius[j]!=radius[k]: ok=False; break
        if ok:
            count+=1; solutions.append(tuple(assign))
        return
    k=order[pos]; bi=bidx[k]
    for cand in range(240):
        if cand in used or radius[cand]!=radius[bi]: continue
        good=True
        for pos2 in range(pos):
            k2=order[pos2]
            if abs(G[cand,assign[k2]]-G[bi,bidx[k2]])>1e-9: good=False; break
        if not good: continue
        assign[k]=cand; used.add(cand); dfs(pos+1); used.remove(cand); assign[k]=-1
dfs(0)
print('EXACT shell stabilizer order:',count)
