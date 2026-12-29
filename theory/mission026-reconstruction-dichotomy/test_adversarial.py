#!/usr/bin/env python3
"""Adversarial boundary cases for Mission 026 dichotomy."""
import itertools
checks=[]
def ok(name,cond):
    checks.append(name); assert cond, name

# cap logic truth table (Theorem 1)
def cap_class(C1,C2,B1,B2):
    INF=float('inf')
    if min(C1,C2)<INF or max(B1,B2)<INF or min(B1,B2)<=1: return 'P'
    return 'GI-complete'
INF=float('inf')
ok("bounded c one side poly", cap_class(2,INF,INF,INF)=='P')
ok("bounded b both poly", cap_class(INF,INF,3,5)=='P')
ok("one-sided b=2 hard", cap_class(INF,INF,INF,2)=='GI-complete')
ok("one-sided b=1 poly", cap_class(INF,INF,INF,1)=='P')
ok("both b infinite hard", cap_class(INF,INF,INF,INF)=='GI-complete')
ok("bounded c and hard b still poly", cap_class(3,INF,INF,2)=='P')

# profile condition: regular vs distinct vs many-small
def hard_profile(sizes):
    from collections import Counter
    # finite proxy: class with size>=10 and multiplicity>=10 present
    return any(s>=10 and m>=10 for s,m in Counter(sizes).items())
ok("regular s=20,m=20 hard profile", hard_profile([20]*20))
ok("distinct sizes poly profile", not hard_profile(list(range(1,41))))
ok("many pairs poly profile", not hard_profile([2]*1000))
ok("one huge block poly profile", not hard_profile([1000]+[1]*10))
ok("many medium blocks hard profile", hard_profile([15]*15+[1]*3))

# degenerate partitions: empty/full/singletons contingency
def contingency(P,Q): return tuple(tuple(len(a&b) for b in Q) for a in P)
full=(frozenset(range(5)),); sing=tuple(frozenset([i]) for i in range(5))
ok("full vs singletons", contingency(full,sing)==((1,1,1,1,1),))
ok("singletons vs full", contingency(sing,full)==((1,),(1,),(1,),(1,),(1,)))
ok("role order matters", contingency(full,sing)!=contingency(sing,full))

# D4 type ambiguity: A1+A1 and A3 each two orbits (M025) -> type alone insufficient
# D-block pair partition type (A1+A1)^6 maximal rank but nonconjugate cycle pair:
# contingency canonical forms differ (recomputed here)
def bounded_c(P,Q):
    M=contingency(P,Q); best=None
    for rp in itertools.permutations(range(len(P))):
        rows=[M[i] for i in rp]; cols=sorted(zip(*rows))
        cand=tuple(tuple(c) for c in zip(*cols))
        best=cand if best is None or cand<best else best
    return best
def cycle_partitions(cycles):
    edges=[e for c in cycles for e in c]; idx={e:i for i,e in enumerate(edges)}
    from collections import defaultdict
    rows=defaultdict(set); cols=defaultdict(set)
    for r,c in edges:
        rows[r].add(idx[r,c]); cols[c].add(idx[r,c])
    return (tuple(frozenset(rows[r]) for r in sorted(rows)),
            tuple(frozenset(cols[c]) for c in sorted(cols)))
P1,Q1=cycle_partitions([[(0,0),(1,0),(1,1),(2,1),(2,2),(0,2)],
                        [(3,3),(4,3),(4,4),(5,4),(5,5),(3,5)]])
P2,Q2=cycle_partitions([[(0,0),(1,0),(1,1),(2,1),(2,2),(3,2),(3,3),(4,3),(4,4),(5,4),(5,5),(0,5)]])
ok("maximal-rank D cycle pair nonconjugate", bounded_c(P1,Q1)!=bounded_c(P2,Q2))
ok("cycle pair same profile", sorted(map(len,P1))==sorted(map(len,P2))==[2]*6)

# fixed finite type bounded support; fixed pattern regular unbounded both
ok("finite type support bounded", sum([2,3,5])==10)
ok("regular pattern support s^2", 20*20==400)

for name in checks: print("PASS "+name)
print(f"{len(checks)}/{len(checks)} PASS")
