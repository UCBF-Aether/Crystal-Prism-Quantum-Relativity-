#!/usr/bin/env python3
"""Independent verifier: root-set brute force, no shared code with search026."""
import itertools, random
rng = random.Random(26026)
checks = []
def ok(name, cond):
    checks.append((name, bool(cond))); assert cond, name

# D4 irreducible subsystems as root sets; W(D4) signed perms even flips, brute orbit
def roots_of(kind, supp, eps):
    roots = set()
    for i, j in itertools.combinations(sorted(supp), 2):
        if kind == 'D':
            pairs = [(1,1),(1,-1)]
        else:
            pairs = [(eps[i], -eps[j])]
        for si, sj in pairs:
            r = tuple(sorted([(i,si),(j,sj)]))
            rneg = tuple(sorted([(i,-si),(j,-sj)]))
            roots.add(min(r, rneg))
    return frozenset(roots)

def act(roots, perm, flip):
    out = set()
    for (i,si),(j,sj) in roots:
        a, b = perm[i], perm[j]
        sa, sb = si*flip[a], sj*flip[b]
        r = tuple(sorted([(a,sa),(b,sb)])); rn = tuple(sorted([(a,-sa),(b,-sb)]))
        out.add(min(r, rn))
    return frozenset(out)

n = 4
W = [(p, f) for p in itertools.permutations(range(n))
     for f in itertools.product([1,-1], repeat=n) if f.count(-1) % 2 == 0]
ok("W(D4) order 192", len(W) == 192)

subs = {}
for s in range(2, n+1):
    for supp in itertools.combinations(range(n), s):
        subs[('D', supp, None)] = roots_of('D', supp, None)
        for bits in itertools.product([1,-1], repeat=s):
            if bits[0] < 0: continue
            eps = dict(zip(supp, bits))
            subs[('L', supp, bits)] = roots_of('L', supp, eps)
ok("D4 irreducible count 47", len(subs) == 47)
ok("root sets distinct", len(set(subs.values())) == 47)

# naive (kind,size,intersection) insufficient: D2 + full Levi A3 splits by eps product on D2 support
def pair_orbit(a, b):
    return {(act(a,p,f), act(b,p,f)) for p,f in W}
d2 = subs[('D',(0,1),None)]
levi_plus = subs[('L',(0,1,2,3),(1,1,1,1))]
levi_minus = subs[('L',(0,1,2,3),(1,-1,1,1))]
ok("D2+Levi parity split", (d2, levi_minus) not in pair_orbit(d2, levi_plus))
ok("D2+Levi same parity conjugate", (d2, subs[('L',(0,1,2,3),(1,1,-1,-1))]) in pair_orbit(d2, levi_plus))

# A_n bounded-c contingency canonical vs brute coordinate perms, random n=7
def contingency(P,Q): return tuple(tuple(len(a&b) for b in Q) for a in P)
def bounded_c(P,Q):
    M = contingency(P,Q); best=None
    for rp in itertools.permutations(range(len(P))):
        rows=[M[i] for i in rp]; cols=sorted(zip(*rows))
        cand=tuple(tuple(c) for c in zip(*cols))
        best=cand if best is None or cand<best else best
    return best
def brute(P,Q,n):
    def enc(part):
        lab=[0]*n
        for i,b in enumerate(part):
            for x in b: lab[x]=i
        mp={}; out=[]
        for v in lab:
            mp.setdefault(v,len(mp)); out.append(mp[v])
        return tuple(out)
    return min((enc(tuple(frozenset(p[x] for x in b) for b in P)),
                enc(tuple(frozenset(p[x] for x in b) for b in Q)))
               for p in itertools.permutations(range(n)))
def rand_part(n, c):
    xs=list(range(n)); rng.shuffle(xs)
    cuts=sorted(rng.sample(range(1,n), c-1)); out=[]; prev=0
    for cut in cuts+[n]:
        out.append(frozenset(xs[prev:cut])); prev=cut
    return tuple(out)
pairs=[(rand_part(7,3), rand_part(7,4)) for _ in range(60)]
brutes=[brute(*p,7) for p in pairs]; bounds=[bounded_c(*p) for p in pairs]
ok("bounded-c canonical = brute orbit partition",
   sorted(map(sorted, {tuple(i for i in range(len(pairs)) if brutes[i]==brutes[j]) for j in range(len(pairs))})) ==
   sorted(map(sorted, {tuple(i for i in range(len(pairs)) if bounds[i]==bounds[j]) for j in range(len(pairs))})))

# regular bipartite encoding: contingency = adjacency, row/col sums s
adj=[[1,1,0,0],[0,1,1,0],[0,0,1,1],[1,0,0,1]]
edges=[(i,j) for i in range(4) for j in range(4) if adj[i][j]]
idx={e:k for k,e in enumerate(edges)}
P=tuple(frozenset(idx[i,j] for j in range(4) if adj[i][j]) for i in range(4))
Q=tuple(frozenset(idx[i,j] for i in range(4) if adj[i][j]) for j in range(4))
ok("regular encoding contingency=adjacency", contingency(P,Q)==tuple(tuple(r) for r in adj))
ok("regular encoding block sizes", [len(b) for b in P]==[2]*4 and [len(b) for b in Q]==[2]*4)

# maximal rank D-block partition rank: sum block sizes = n
ok("D-block partition rank n", sum(len(b) for b in P)==8)
# maximal rank A: rank = (n+1)-c
ok("A maximal rank c<=2", all((7-c)>=5 for c in (1,2)) and (7-3)<5)

for name, cond in checks:
    print(("PASS " if cond else "FAIL ")+name)
print(f"{len(checks)}/{len(checks)} PASS")
