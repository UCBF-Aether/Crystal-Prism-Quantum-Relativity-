#!/usr/bin/env python3
"""Mission 023 adversarial tests: degenerate configs, empty/full tuples,
role permutations, complements, D4 triality classes, detector on
tau-invariant configs (must NOT separate W-equivalent pair), splitting
formula on degenerate stabilizers."""
import collections, itertools, random
PASS=[]
def check(name,cond):
    PASS.append((name,bool(cond))); print(('PASS' if cond else 'FAIL'),name)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
roots4=sorted({tuple(si if t==i else sj if t==j else 0 for t in range(4))
  for i in range(4) for j in range(4) if i!=j for si in (1,-1) for sj in (1,-1)})
def signed_perms(n,even):
    return [(p,s) for p in itertools.permutations(range(n))
            for s in itertools.product([1,-1],repeat=n)
            if not even or s.count(-1)%2==0]
apply_sp=lambda t,v:tuple(t[1][i]*v[t[0][i]] for i in range(len(v)))
W4=signed_perms(4,True)
alpha=[(1,-1,0,0),(0,1,-1,0),(0,0,1,-1),(0,0,1,1)]
def frame(config,frames,roots):
    return tuple(sorted(tuple(sorted((tuple(1 if r in part else 0 for part in config),
        tuple(dot(r,b) for b in fr)) for r in roots)) for fr in frames))
Wframes=[[apply_sp(w,a) for a in alpha] for w in W4]
def w_equiv(S,T,W):
    return any(tuple(frozenset(apply_sp(w,r) for r in part) for part in S)==T for w in W)
# degenerate: empty tuple, full set, empty part
E=(); F=(frozenset(roots4),); Z=(frozenset(),)
check('empty tuple frame trivial, self-equiv',frame(E,Wframes,roots4)==frame(E,Wframes,roots4))
check('full vs empty-part frames differ',frame(F,Wframes,roots4)!=frame(Z,Wframes,roots4))
check('full not W-equiv empty-part',not w_equiv(F,Z,W4))
# complement: S vs complement generally not equiv, frame tracks
S=(frozenset(roots4[:5]),); C=(frozenset(roots4[5:]),)
check('complement frame iff equiv',(frame(S,Wframes,roots4)==frame(C,Wframes,roots4))==w_equiv(S,C,W4))
# role permutation: ordered tuple matters
T1=tuple(frozenset([alpha[i]]) for i in [0,2,3])
T2=tuple(frozenset([alpha[i]]) for i in [3,2,0])
check('role perm frame iff W-equiv',(frame(T1,Wframes,roots4)==frame(T2,Wframes,roots4))==w_equiv(T1,T2,W4))
# triality orbit of ordered outer triple: 6 perms, W-classes among them
perms=[tuple(frozenset([alpha[i]]) for i in p) for p in itertools.permutations([0,2,3])]
classes=[]
for T in perms:
    if not any(w_equiv(T,U,W4) for U in classes): classes.append(T)
print('  ordered outer triple perms W-classes:',len(classes))
check('outer triple perms split into >=2 W-classes',len(classes)>=2)
check('frame separates exactly those classes',
      len({frame(T,Wframes,roots4) for T in perms})==len(classes))
# D6 detector: tau-invariant config must not be separated (pair is same config)
n=6
roots6=sorted({tuple(si if t==i else sj if t==j else 0 for t in range(n))
  for i in range(n) for j in range(n) if i!=j for si in (1,-1) for sj in (1,-1)})
def probe(s):
    return frozenset(tuple((s[i] if t==i else -s[j] if t==j else 0) for t in range(n))
                     for i in range(n) for j in range(n) if i!=j)
pa,pb,seen=[],[],set()
for s in itertools.product([1,-1],repeat=n):
    p=probe(s)
    if p in seen: continue
    seen.add(p); (pa if s.count(-1)%2==0 else pb).append(p)
tau=lambda v:tuple(v[i] if i<n-1 else -v[i] for i in range(n))
def det(S,probes):
    out=[]
    for P in probes:
        cnt=collections.Counter(tuple(1 if r in part else 0 for part in S) for r in roots6 if r in P)
        out.append(tuple(sorted(cnt.items())))
    return tuple(sorted(out))
# config = union of a probe and its tau image: tau-invariant
Sinv=(frozenset(pa[0])|frozenset(tau(r) for r in pa[0]),)
check('tau-invariant config detector-equal both families',det(Sinv,pa)==det(Sinv,pb))
# empty/full detector degenerate
check('detector empty tuple equal',det((),pa)==det((),pb))
check('detector full set equal',det((frozenset(roots6),),pa)==det((frozenset(roots6),),pb))
print(f"{sum(v for _,v in PASS)}/{len(PASS)} PASS")
assert all(v for _,v in PASS)
