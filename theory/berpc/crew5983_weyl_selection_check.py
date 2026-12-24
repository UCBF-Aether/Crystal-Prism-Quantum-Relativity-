# Crew 5983 exact: Weyl orbit selection. Fractions/integers only.
import sys, itertools as it
from collections import Counter, deque, defaultdict
from fractions import Fraction as F
sys.path.insert(0,'/home/hatch/workspace/theory/staircase-data')
from exact_common import roots, GRAM, signature, reflect, index, proj_key, root_shell

a,b=index[(2,2,0,0,0,0,0,0)],index[(-2,0,2,0,0,0,0,0)]
e6=[k for k in range(240) if GRAM[k][a]==GRAM[k][b]==0]
assert len(e6)==72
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
seed=bfs(simple[0],lambda v:[reflect(v,s) for s in simple]); assert len(seed)==40
D5s=sorted(bfs(frozenset(seed),lambda u:[frozenset(reflect(i,r) for i in u) for r in e6]),key=lambda s:sorted(s))
assert len(D5s)==27
pos=[signature(sorted(s))[1] for s in D5s]; u=pos.index(19)
print("positions",dict(sorted(Counter(pos).items())),"unique idx",u)
m={s:i for i,s in enumerate(D5s)}
def perm_of(r): return tuple(m[frozenset(reflect(i,r) for i in s)] for s in D5s)
refl=[perm_of(r) for r in e6]
print("C3 reflections distinct",len(set(refl)),"fixed per refl",Counter(sum(p[i]==i for i in range(27)) for p in refl))
print("C3 refl fixing each D5 dist",Counter(sum(p[i]==i for p in set(refl)) for i in range(27)),"unique",sum(p[u]==u for p in set(refl)))

# E6 simple system via Dynkin backtracking (Bourbaki: 1-3-4-5-6 chain, 2-4)
E6adj=[[0]*6 for _ in range(6)]
for i,j in [(0,2),(2,3),(3,4),(4,5),(1,3)]: E6adj[i][j]=E6adj[j][i]=1
ch=[]
def bt6(n):
    if n==6: return list(ch)
    for c in e6:
        if c not in ch and all(GRAM[c][ch[k]]==(-4 if E6adj[n][k] else 0) for k in range(n)):
            ch.append(c); out=bt6(n+1)
            if out: return out
            ch.pop()
e6simple=bt6(0); assert e6simple
gens=[perm_of(r) for r in e6simple]
print("E6 simple roots",[roots[r] for r in e6simple])
def compose(p,q): return tuple(p[q[i]] for i in range(27))  # apply q then p
ident=tuple(range(27)); group={ident}; dq=deque([ident])
while dq:
    g=dq.popleft()
    for gen in gens:
        h=compose(gen,g)
        if h not in group: group.add(h); dq.append(h)
print("C1 W(E6) perm group order",len(group))
orbit={g[u] for g in group}; print("C1 orbit of unique size",len(orbit))
stab=[g for g in group if g[u]==u]; print("C1 point stabilizer order",len(stab),"51840/27=",51840//27)
print("C1 stabilizers all same order",Counter(sum(g[i]==i for g in group) for i in range(27)))

# C2 intrinsic invariants
# complement weights via nullspace (reuse method)
def nullspace(rows):
    M=[[F(x) for x in r] for r in rows]; piv=[]; r0=0
    for c in range(8):
        p=next((i for i in range(r0,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r0],M[p]=M[p],M[r0]; d=M[r0][c]; M[r0]=[x/d for x in M[r0]]
        for i in range(len(M)):
            if i!=r0 and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r0])]
        piv.append(c); r0+=1
    free=[c for c in range(8) if c not in piv]; out=[]
    for fc in free:
        v=[F(0)]*8; v[fc]=F(1)
        for i,pc in enumerate(piv): v[pc]=-M[i][fc]
        out.append(tuple(v))
    return out
def dot(x,y): return sum(p*q for p,q in zip(x,y))
ws=[]
for S in D5s:
    v=nullspace([roots[i] for i in sorted(S)]+[roots[a],roots[b]])[0]
    mx=max(abs(dot(v,tuple(F(x,2) for x in roots[k]))) for k in e6)
    ws.append(tuple(x/mx for x in v))
cubic=[t for t in it.combinations(range(27),3) if len(D5s[t[0]]&D5s[t[1]]&D5s[t[2]])==24]
print("cubic triples(intersection24)",len(cubic))
inv=[]
for i in range(27):
    inter=tuple(sorted(Counter(len(D5s[i]&D5s[j]) for j in range(27) if j!=i).items()))
    trip=tuple(sorted(Counter(len(D5s[i]&D5s[j]&D5s[k]) for j,k in it.combinations([x for x in range(27) if x!=i],2)).items()))
    cub=sum(i in t for t in cubic)
    deg=tuple(sorted(Counter(dot(ws[i],ws[j])**2 for j in range(27) if j!=i).items()))
    pair=tuple(sorted(Counter(dot(ws[i],tuple(F(x,2) for x in roots[k])) for k in e6).items()))
    inv.append((inter,trip,cub,deg,dot(ws[i],ws[i]),pair))
print("C2 distinct intrinsic invariant tuples",len(set(inv)),"of 27")
print("C2 invariant tuple",inv[0])
print("C2 unique equals all",all(x==inv[u] for x in inv))

# C4 frame conjugation: group elements send unique to each target count
print("C4 group elts sending unique->each target dist",Counter(g[u] for g in group).most_common(3),
      "distinct targets",len(set(g[u] for g in group)),
      "count per target set",set(Counter(g[u] for g in group).values()))

# C5 coordinate shell symmetries candidate: permute 3 proj pairs, pair sign flips,
# perp coords 3,7 swap/signs preserving root set; test shell preservation + E6 preservation
def coord_maps():
    pairs=[(0,4),(1,5),(2,6)]
    for pp in it.permutations(range(3)):
        for signs in it.product((1,-1),repeat=3):
            for perp_perm in [(3,7),(7,3)]:
                for psigns in it.product((1,-1),repeat=2):
                    src=[None]*8; sgn=[1]*8
                    for newk,oldk in enumerate(pp):
                        for t in range(2):
                            src[pairs[newk][t]]=pairs[oldk][t]; sgn[pairs[newk][t]]=signs[newk]
                    src[3],src[7]=perp_perm; sgn[3],sgn[7]=psigns
                    yield tuple(src),tuple(sgn)
maps=[]
for src,sgn in coord_maps():
    imgs=[]; ok=True
    for r in roots:
        img=tuple(sgn[i]*r[src[i]] for i in range(8))
        j=index.get(img)
        if j is None: ok=False; break
        imgs.append(j)
    if ok: maps.append(tuple(imgs))
print("C5 coordinate maps preserving E8 root set",len(maps))
shellpres=[mp for mp in maps if all(root_shell[mp[i]]==root_shell[i] for i in range(240))]
print("C5 of those preserving every shell",len(shellpres))
e6set=set(e6)
e6pres=[mp for mp in shellpres if {mp[i] for i in e6}==e6set]
print("C5 shell+E6 preserving",len(e6pres))
if e6pres:
    perms=[]
    for mp in e6pres:
        perms.append(tuple(m[frozenset(mp[i] for i in s)] for s in D5s))
    print("C5 action perms distinct",len(set(perms)),"orbit unique",len({p[u] for p in perms}),
          "fix unique count",sum(p[u]==u for p in perms))
    # orbits on 27
    seen=set(); orbs=[]
    for i in range(27):
        if i not in seen:
            o={p[i] for p in perms}; orbs.append(sorted(o)); seen|=o
    print("C5 orbits on 27 sizes",sorted(len(o) for o in orbs),"unique orbit",[o for o in orbs if u in o])
print("ALL EXACT CHECKS DONE")
print("C5 orbit/positions crosstab", [(sorted(Counter(pos[i] for i in o).items()),len(o)) for o in orbs])
print("C5 distinct coord maps",len(set(maps)),"distinct shellpres",len(set(shellpres)))
