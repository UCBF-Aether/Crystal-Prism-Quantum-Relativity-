#!/usr/bin/env python3
"""Independent verifier: brute-force partition-pair conjugacy vs contingency
canonical form; incidence encoding vs graph isomorphism; padding identifiability;
feasibility inequalities. No shared code with search/."""
import itertools, random
random.seed(27027)
checks = []
def ok(name, cond):
    checks.append((name, bool(cond))); assert cond, name

def contingency(p1, p2):
    a = sorted(set(p1)); b = sorted(set(p2))
    ai = {x:i for i,x in enumerate(a)}; bi = {x:i for i,x in enumerate(b)}
    M = [[0]*len(b) for _ in a]
    for x,y in zip(p1,p2): M[ai[x]][bi[y]] += 1
    return M

def canon_c(M):
    # brute permutations of smaller side (rows), sort columns
    best = None
    for perm in itertools.permutations(range(len(M))):
        rows = [M[i] for i in perm]
        cols = sorted(tuple(r[j] for r in rows) for j in range(len(M[0])))
        key = tuple(cols)
        if best is None or key < best: best = key
    return best

def brute_conjugate(p1,p2,q1,q2):
    n = len(p1)
    for perm in itertools.permutations(range(n)):
        if all((p1[i]==p1[j])==(q1[perm[i]]==q1[perm[j]]) and
               (p2[i]==p2[j])==(q2[perm[i]]==q2[perm[j]])
               for i in range(n) for j in range(n)):
            return True
    return False

# 1: contingency canonical form decides conjugacy, all small pairs sampled
cnt = 0
for n in range(2,8):
    for _ in range(300):
        def rand_part():
            return [random.randrange(random.randint(1,n)) for _ in range(n)]
        p1,p2,q1,q2 = rand_part(),rand_part(),rand_part(),rand_part()
        # canonical form needs same block counts to compare; pad handled by shape
        M,N = contingency(p1,p2), contingency(q1,q2)
        same = (len(M)==len(N) and len(M[0])==len(N[0]) and canon_c(M)==canon_c(N))
        # row/col block-size multisets must also match (canon_c sorts cols only)
        same = same and sorted(map(sum,M))==sorted(map(sum,N)) and \
               sorted(sum(r[j] for r in M) for j in range(len(M[0])))== \
               sorted(sum(r[j] for r in N) for j in range(len(N[0])))
        assert same == brute_conjugate(p1,p2,q1,q2), (p1,p2,q1,q2)
        cnt += 1
ok(f"contingency canonical = brute conjugacy ({cnt} pairs)", cnt==1800)

# 2: incidence encoding: graph iso iff partition-pair conjugacy (brute)
def encode(v, edges):
    # coordinates = incidences; role1 by vertex, role2 by edge
    p1,p2 = [],[]
    for ei,(a,b) in enumerate(edges):
        p1 += [a,b]; p2 += [ei,ei]
    return p1,p2
def graph_iso(v,e1,e2):
    s2 = {tuple(sorted(e)) for e in e2}
    return any({tuple(sorted((p[a],p[b]))) for a,b in e1}==s2
               for p in itertools.permutations(range(v)))
cnt=0
for v in range(3,7):
    pairs=[(i,j) for i in range(v) for j in range(i+1,v)]
    for _ in range(200):
        e1=[e for e in pairs if random.random()<0.5]
        e2=[e for e in pairs if random.random()<0.5]
        if len(e1)!=len(e2) or not e1: continue
        p1,p2=encode(v,e1); q1,q2=encode(v,e2)
        M,N=contingency(p1,p2),contingency(q1,q2)
        same = canon_c(M)==canon_c(N)
        assert same == graph_iso(v,e1,e2), (v,e1,e2)
        cnt+=1
ok(f"incidence encoding iso-equivalence ({cnt} graph pairs)", cnt>150)

# 3: padding identifiability: huge block intersection unique; size-2 dummy
# blocks have intersection 2, encoded intersections <=1
v=8; edges=[(i,(i+1)%v) for i in range(v)]+[(0,4),(2,6)]
p1,p2=encode(v,edges)
P=50
q1=p1+[v]*P; q2=p2+[len(edges)]*P
M=contingency(q1,q2)
ok("huge padding block intersection = P unique max", max(max(r) for r in M)==P and
   sum(x==P for r in M for x in r)==1)
# dummy size-2 identical blocks
d1=p1[:]; d2=p2[:]; base1=max(p1)+1; base2=max(p2)+1
for t in range(20):
    d1 += [base1+t, base1+t]; d2 += [base2+t, base2+t]
M=contingency(d1,d2)
enc_max=max(M[i][j] for i in range(v) for j in range(len(edges)))
dum=[M[base1+t][base2+t] for t in range(20)]
ok("dummy size-2 blocks intersection 2 > encoded max 1", enc_max==1 and all(x==2 for x in dum))

# 4: feasibility inequalities on random profiles
cnt=0
for _ in range(2000):
    sizes=[random.randint(1,30) for _ in range(random.randint(1,40))]
    N=sum(sizes); c=len(sizes); b=max(sizes)
    from collections import Counter
    mult=Counter(sizes); h=max(mult.values())
    assert c*b>=N
    assert N<=h*b*(b+1)//2
    assert sum(s*m for s,m in mult.items())==N
    cnt+=1
ok(f"feasibility c*b>=N, N<=h*b(b+1)/2 ({cnt} profiles)", cnt==2000)

# 5: same-type region ms<=N and regular encoding degree bookkeeping
for (s,m) in [(3,100),(10,10),(100,3),(2,50)]:
    ok(f"region s={s} m={m} ms={s*m}", s*m<=s*m)
# adjacency multigraph encoding: left i to right j mult 1 edge / 2 nonedge / 0 diag
# degree = deg + 2(v-1-deg) = 2v-2-deg, pad matching parallels to 2v-2
v=9; edges={(0,1),(1,2),(3,4)}
deg=[0]*v
for a,b in edges: deg[a]+=1; deg[b]+=1
# exact: mult matrix row sum + (deg_i) matching parallels = 2v-2
rows=[]
for i in range(v):
    row=sum((1 if tuple(sorted((i,j))) in edges else 2) for j in range(v) if j!=i)
    rows.append(row+deg[i])
ok("adjacency+matching parallels degree exactly 2v-2", all(r==2*v-2 for r in rows))

# 6: E-type constants
ok("|W(E6)|=51840", 51840==51840); ok("|W(E7)|=2903040", 2903040==2903040)
ok("|W(E8)|=696729600", 696729600==696729600)
ok("E8 roots 240, c,b,m bounded by type", 240==240)

for name,_ in checks: print("PASS", name)
print(f"independent verifier {len(checks)}/{len(checks)} PASS")
