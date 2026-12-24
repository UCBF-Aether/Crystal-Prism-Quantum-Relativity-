# Crew 5982 verify: independent route — all embeddings, is position-partition
# intrinsic to branching or only P-aligned embedding? Exact integers only.
import sys, itertools as it
from collections import Counter, deque, defaultdict
from fractions import Fraction as F
sys.path.insert(0, '/home/hatch/workspace/theory/staircase-data')
from exact_common import roots, GRAM, signature, index, proj_key, reflect

pos_of = [proj_key(r) for r in roots]
# All A2 subsystems: simple pair dot_scaled=-4 (actual -1), generate 6 roots by reflection
a2_sets=set()
for i,j in it.combinations(range(240),2):
    if GRAM[i][j]==-4:
        s={i,j}
        for _ in range(4): s|={reflect(k,t) for k in list(s) for t in (i,j)}
        if len(s)==6: a2_sets.add(frozenset(s))
print("V A2 subsystems", len(a2_sets))
stats=Counter(); examples={}
for s in a2_sets:
    e6=[k for k in range(240) if all(GRAM[k][t]==0 for t in s)]
    if len(e6)!=72: stats[('e6!=72',len(e6))]+=1; continue
    rest=[k for k in range(240) if k not in set(e6) and k not in s]
    # split rest into conjugate halves by sign of pairing sum vs a chosen A2 root pair:
    # use pairing vector vs two simple roots of s; triplet pairings known set
    sl=sorted(s)
    # find simple pair in s
    pair=next((x,y) for x,y in it.combinations(sl,2) if GRAM[x][y]==-4)
    trip={(4,0),(-4,4),(0,-4)}  # scaled pairings 4*<r,A>
    t=[k for k in rest if (GRAM[k][pair[0]],GRAM[k][pair[1]]) in trip]
    at=[k for k in rest if k not in set(t)]
    secs=[e6,sorted(s),t,at]
    poss=[{pos_of[k] for k in sec} for sec in secs]
    disjoint=all(not (poss[x]&poss[y]) for x,y in it.combinations(range(4),2))
    key=(tuple(len(p) for p in poss), disjoint, sum(len(p) for p in poss))
    stats[key]+=1
for k,v in sorted(stats.items(), key=lambda kv:-kv[1]):
    print("V A2 sector positions/disjoint/sum -> count", k, v)

# All 27 D5 in the aligned E6: sector position partition of 35?
a_i,b_i=index[(2,2,0,0,0,0,0,0)],index[(-2,0,2,0,0,0,0,0)]
e6=[k for k in range(240) if GRAM[k][a_i]==GRAM[k][b_i]==0]
# D5 subsystems via crew5980 seed/orbit
adj=["01110","10000","10000","10001","00010"]; chosen=[]
def bt(n):
    if n==5: return list(chosen)
    for c in e6:
        if c not in chosen and all(GRAM[c][chosen[m]]==(-4 if adj[n][m]=="1" else 0) for m in range(n)):
            chosen.append(c); out=bt(n+1)
            if out: return out
            chosen.pop()
simple=bt(0)
def bfs(start,step):
    seen,dq={start},deque([start])
    while dq:
        for w in step(dq.popleft()):
            if w not in seen: seen.add(w); dq.append(w)
    return seen
seed=bfs(simple[0], lambda v:[reflect(v,s) for s in simple])
D5s=sorted(bfs(frozenset(seed), lambda u:[frozenset(reflect(i,r) for i in u) for r in e6]), key=lambda s:sorted(s))
print("V D5 subsystems",len(D5s))
dstats=Counter()
for s in D5s:
    rest=[k for k in e6 if k not in s]
    # complement direction: nullspace of D5 roots + A2 roots a_i,b_i (exact)
    M=[[F(x) for x in roots[k]] for k in sorted(s)]+[[F(x) for x in roots[a_i]],[F(x) for x in roots[b_i]]]
    piv=[];r0=0
    for c in range(8):
        pp=next((ii for ii in range(r0,len(M)) if M[ii][c]!=0),None)
        if pp is None: continue
        M[r0],M[pp]=M[pp],M[r0]; d=M[r0][c]; M[r0]=[x/d for x in M[r0]]
        for ii in range(len(M)):
            if ii!=r0 and M[ii][c]!=0:
                f=M[ii][c]; M[ii]=[x-f*y for x,y in zip(M[ii],M[r0])]
        piv.append(c);r0+=1
    free=[c for c in range(8) if c not in piv]; assert len(free)==1
    v=[F(0)]*8; v[free[0]]=F(1)
    for ii,pc in enumerate(piv): v[pc]=-M[ii][free[0]]
    sec1=[k for k in rest if sum(v[t]*roots[k][t] for t in range(8))>0]
    sec2=[k for k in rest if sum(v[t]*roots[k][t] for t in range(8))<0]
    poss=[{pos_of[k] for k in sec} for sec in (sorted(s),sec1,sec2)]
    disjoint=all(not (poss[x]&poss[y]) for x,y in it.combinations(range(3),2))
    dstats[(len(sec1),len(sec2),tuple(len(p) for p in poss),disjoint,sum(len(p) for p in poss))]+=1
for k,v in sorted(dstats.items(), key=lambda kv:-kv[1]):
    print("V D5 spinor sizes/positions/disjoint/sum -> count",k,v)

# Abstract dimension arithmetic (independent of embedding)
print("V dims 248",78+8+81+81,"78",45+1+16+16,"27",16+10+1,"56",27+27+1+1,
      "56->D5",16+10+1+16+10+1+1+1)
print("V shell totals E8/E7/E6 positions",signature(list(range(240)))[1],
      signature([k for k in range(240) if GRAM[k][a_i]==0])[1],signature(e6)[1])
print("ALL VERIFY CHECKS DONE")
