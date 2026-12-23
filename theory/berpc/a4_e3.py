import numpy as np, math, itertools
from collections import Counter, deque
exec(open('/home/hatch/workspace/theory/staircase-data/d5_exhaustive.py').read().split("# our representative")[0])
# unique D5
uniq=[S for S in seen if positions(np.isin(np.arange(240),list(S)))==19][0]
print('unique D5 roots',len(uniq))
def subsystems(parent_mask,parent_idx,rank,roots_target,diagram_degrees,label):
    rng=np.random.default_rng(2); seed=None; tries=0
    while seed is None and tries<2000000:
        tries+=1
        idx=rng.choice(parent_idx,rank,replace=False); G=R[idx]@R[idx].T
        off=(np.abs(G+1)<1e-9)
        if tuple(sorted(off.sum(axis=1)))!=diagram_degrees: continue
        if np.any(np.abs(G-np.diag(np.diag(G)))>1.01): continue
        S=closure(R[idx])
        if len(S)==roots_target and S.issubset(set(parent_idx)): seed=S
    print(label,'seed found tries',tries)
    perms=[]
    for i in parent_idx:
        r=R[i]; perm=np.empty(240,dtype=int)
        for k,v in enumerate(R): perm[k]=index[tuple(np.round(v-(v@r)*r,6))]
        perms.append(perm)
    seen2={seed}; dq=deque([seed])
    while dq:
        u=dq.popleft()
        for p in perms:
            img=frozenset(int(p[i]) for i in u)
            if img not in seen2: seen2.add(img); dq.append(img)
    dist=Counter(); sigs=Counter()
    for S in seen2:
        mask=np.isin(np.arange(240),list(S))
        dist[positions(mask)]+=1; sigs[signature(mask)]+=1
    print(label,'subsystems:',len(seen2),'positions:',dict(sorted(dist.items())),
          'signatures:',len(sigs),'counts:',sorted(sigs.values()))
    for sig,c in sigs.most_common():
        print('  ',c,sig)
    return seen2,sigs
d5idx=list(uniq)
a4subs,a4sigs=subsystems(None,d5idx,4,20,(1,1,2,2),'A4 in unique D5')
# E3 = A2xA1 in A4: choose A4 with rarest signature, enumerate A2xA1 subsystems
# A2xA1: 8 roots; simple system degrees: A2 chain + isolated: (0,1,1)
rare=min(a4sigs,key=lambda s:a4sigs[s])
a4=[S for S in a4subs if signature(np.isin(np.arange(240),list(S)))==rare][0]
print('rarest A4 signature',rare,'count',a4sigs[rare],'positions',positions(np.isin(np.arange(240),list(a4))))
e3subs,e3sigs=subsystems(None,list(a4),3,8,(0,1,1),'E3(A2xA1) in rarest A4')
