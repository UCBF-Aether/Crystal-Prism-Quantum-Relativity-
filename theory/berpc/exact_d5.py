# Exact D5 uniqueness.
from collections import Counter, deque
from exact_common import GRAM, signature, reflect, index
a, b = index[(2,2,0,0,0,0,0,0)], index[(-2,0,2,0,0,0,0,0)]
e6 = [k for k in range(240) if GRAM[k][a] == GRAM[k][b] == 0]
assert len(e6) == 72
adj = ["01110","10000","10000","10001","00010"]; chosen = []
def bt(n):  # D5 simple system, scaled Gram -4 on edges else 0, no RNG
    if n == 5: return list(chosen)
    for c in e6:
        if c not in chosen and all(GRAM[c][chosen[m]] ==
                (-4 if adj[n][m] == "1" else 0) for m in range(n)):
            chosen.append(c); out = bt(n+1)
            if out: return out
            chosen.pop()
simple = bt(0); assert simple
def bfs(start, step):
    seen, dq = {start}, deque([start])
    while dq:
        for w in step(dq.popleft()):
            if w not in seen: seen.add(w); dq.append(w)
    return seen
seed = bfs(simple[0], lambda v: [reflect(v,s) for s in simple])
assert len(seed) == 40 and seed <= set(e6)
seen = bfs(frozenset(seed), lambda u: [frozenset(reflect(i,r) for i in u)
                                       for r in e6])
dist, sigs = Counter(), Counter()
for S in seen:
    occ, pos = signature(sorted(S)); dist[pos] += 1; sigs[occ] += 1
uniq = [S for S in seen if signature(sorted(S))[1] == 19]
uocc = signature(sorted(uniq[0]))[0]
print("D5 in E6", len(seen), "positions", dict(sorted(dist.items())))
print("signatures", len(sigs), "counts", sorted(sigs.values()))
print("unique 19-pos D5", len(uniq), uocc, "sig count", sigs[uocc])
