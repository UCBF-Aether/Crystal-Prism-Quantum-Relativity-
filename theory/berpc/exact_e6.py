# Exact E6 extremality: all A2 subsystems, centralizer signatures.
from collections import Counter
from exact_common import roots, index, GRAM, signature, shell_keys
neg = lambda i: index[tuple(-x for x in roots[i])]
add = lambda i, j: index[tuple(a+b for a, b in zip(roots[i], roots[j]))]
seen, sigs = set(), Counter()
for i in range(240):
    for j in range(240):
        if GRAM[i][j] != -4: continue
        six = frozenset((i, neg(i), j, neg(j), add(i,j), neg(add(i,j))))
        if six in seen: continue
        seen.add(six)
        e6 = [k for k in range(240) if GRAM[k][i] == GRAM[k][j] == 0]
        assert len(e6) == 72; sigs[signature(e6)] += 1
posdist = Counter()
for (occ, pos), c in sigs.items(): posdist[pos] += c
ours = (4,4,0,0,12,0,24,12,0,4,12,0)
print("shells", len(shell_keys), "A2", len(seen), "signatures", len(sigs))
print("position distribution", dict(sorted(posdist.items())))
print("minimum", min(posdist), "at minimum", posdist[min(posdist)],
      "representative", ours, "pos35 count", sigs[(ours,35)])
