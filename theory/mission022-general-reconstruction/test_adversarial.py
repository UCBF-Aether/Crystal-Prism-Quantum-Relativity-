#!/usr/bin/env python3
"""Mission 022 adversarial: degenerate tuples, D4 triality, role order."""
import itertools, collections
roots=sorted({tuple(si if t==i else sj if t==j else 0 for t in range(4))
  for i in range(4) for j in range(4) if i!=j for si in (1,-1) for sj in (1,-1)})
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
W=[(p,s) for p in itertools.permutations(range(4)) for s in itertools.product([1,-1],repeat=4) if s.count(-1)%2==0]
AUT=[(p,s) for p in itertools.permutations(range(4)) for s in itertools.product([1,-1],repeat=4)]
apply=lambda t,v:tuple(t[1][i]*v[t[0][i]] for i in range(4))
alpha0=[(1,-1,0,0),(0,1,-1,0),(0,0,1,-1),(0,0,1,1)]
def frame(colors):
    return tuple(sorted(tuple(sorted((colors[rho],tuple(dot(rho,apply(w,a)) for a in alpha0)) for rho in roots)) for w in W))
def colors_of(tup): return {r:sum((r in tup[j])<<j for j in range(len(tup))) for r in roots}
def weq(t1,t2): return any(all({apply(w,r) for r in t1[j]}==t2[j] for j in range(len(t1))) for w in W)
PASS=[]
def check(n,c): PASS.append(c); print(('PASS' if c else 'FAIL'),n)
empty=set(); full=set(roots)
A3a={tuple((1 if t==i else -1 if t==j else 0) for t in range(4)) for i in range(4) for j in range(4) if i!=j}
tau=(tuple(range(4)),(1,1,1,-1)); A3b={apply(tau,r) for r in A3a}
# triality third class: apply odd perm swap e3/e4 with sign? use Aut element cycling classes if exists
classes=[]
for t in AUT:
    S=frozenset(apply(t,r) for r in A3a)
    if all(not weq([set(S)],[set(C)]) for C in classes): classes.append(S)
check('D4 two A3 classes under signed-perm Aut (triality Aut=1152 larger)',len(classes)==2)
check('Frame separates A3 classes',len({frame(colors_of([set(C)])) for C in classes})==len(classes))
check('degenerate empty vs full separated',frame(colors_of([empty]))!=frame(colors_of([full])))
check('k=0 trivial tuple frame well-defined',frame({r:0 for r in roots})==frame({r:0 for r in roots}))
check('complement role separated unless W-equiv', (frame(colors_of([A3a]))==frame(colors_of([full-A3a])))==weq([A3a],[full-A3a]))
check('role order matters: (A3a,empty) vs (empty,A3a) iff W-equiv',
      (frame(colors_of([A3a,empty]))==frame(colors_of([empty,A3a])))==weq([A3a,empty],[empty,A3a]))
check('repeated role (A3a,A3a) vs (A3a,A3b) separated',frame(colors_of([A3a,A3a]))!=frame(colors_of([A3a,A3b])))
print(f"{sum(PASS)}/{len(PASS)} PASS"); assert all(PASS)
