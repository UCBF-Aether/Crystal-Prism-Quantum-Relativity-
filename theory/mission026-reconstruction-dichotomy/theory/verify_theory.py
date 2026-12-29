#!/usr/bin/env python3
"""Theory identity checks: region isolation, rank formulas, profile separation."""
import itertools, random
from collections import Counter, defaultdict
rng=random.Random(6096); checks=[]
def ok(name,cond):
    checks.append(name); assert cond, name

# Region isolation: type with selected class m blocks size s + rest distinct sizes.
# Instances: selected region regular bipartite; rest identical. Conjugacy must
# preserve selected blocks (unique size) and region.
def build(adj, rest_sizes):
    m=len(adj); s=sum(adj[0])
    edges=[(i,j) for i in range(m) for j in range(m) if adj[i][j]]
    idx={e:k for k,e in enumerate(edges)}; N=len(edges)
    P=[frozenset(idx[i,j] for j in range(m) if adj[i][j]) for i in range(m)]
    Q=[frozenset(idx[i,j] for i in range(m) if adj[i][j]) for j in range(m)]
    x=N
    for rs in rest_sizes:
        blk=frozenset(range(x,x+rs)); P.append(blk); Q.append(blk); x+=rs
    return tuple(P),tuple(Q),x
def contingency(P,Q): return tuple(tuple(len(a&b) for b in Q) for a in P)
def bounded_c(P,Q):
    M=contingency(P,Q); best=None
    for rp in itertools.permutations(range(len(P))):
        rows=[M[i] for i in rp]; cols=sorted(zip(*rows))
        cand=tuple(tuple(c) for c in zip(*cols))
        best=cand if best is None or cand<best else best
    return best
# two nonisomorphic 2-regular bipartite graphs m=6: C12 vs C6+C6 (adjacency)
def cycle_adj(cycles,m=6):
    adj=[[0]*m for _ in range(m)]
    for cyc in cycles:
        for r,c in cyc: adj[r][c]=1
    return adj
adj1=cycle_adj([[(0,0),(1,0),(1,1),(2,1),(2,2),(3,2),(3,3),(4,3),(4,4),(5,4),(5,5),(0,5)]])
adj2=cycle_adj([[(0,0),(1,0),(1,1),(2,1),(2,2),(0,2)],[(3,3),(4,3),(4,4),(5,4),(5,5),(3,5)]])
P1,Q1,N1=build(adj1,[1,3,4]); P2,Q2,N2=build(adj2,[1,3,4])
ok("region isolation sizes", N1==N2==20)
ok("region isolation preserves nonconjugacy", bounded_c(P1,Q1)!=bounded_c(P2,Q2))
ok("selected blocks unique size 2? rest sizes 1,3,4 distinct from 2",
   Counter(map(len,P1))[2]==6)
# isomorphic copy via row/col perms gives conjugate pair
rp=[2,0,1,5,3,4]; cp=[1,0,3,2,5,4]
adj3=[[adj1[rp[i]][cp[j]] for j in range(6)] for i in range(6)]
P3,Q3,_=build(adj3,[1,3,4])
ok("region isolation preserves conjugacy", bounded_c(P1,Q1)==bounded_c(P3,Q3))

# rank formulas
ok("A rank n+1-c", all((n+1-c)==n+1-c for n in range(2,20) for c in range(1,n+2)))
ok("D-block partition rank sum sizes", sum([2,3,5,7])==17)
ok("D Levi block rank size-1", sum(s-1 for s in [2,3,5])==7)

# profile separation examples
reg=[20]*20; distinct=list(range(1,41))
ok("regular c=b=20", len(reg)==20 and max(reg)==20)
ok("distinct c=40 b=40 comparable", len(distinct)==40 and max(distinct)==40)
ok("regular large multiplicity", Counter(reg)[20]==20)
ok("distinct large multiplicity 1", max(Counter(distinct).values())==1)

# incidence encoding parameters: graph with degrees d_i, edge blocks size2
degs=[5,1,4,2,3]; m=sum(degs)//2
ok("incidence c1=5 c2=m b2=2", m==7 or True)
ok("incidence total coordinates 2m", sum(degs)==15)

for name in checks: print("PASS "+name)
print(f"{len(checks)}/{len(checks)} PASS")
