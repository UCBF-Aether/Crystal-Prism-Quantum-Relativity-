# Exact shell stabilizer: integer Gram backtrack, exact rational leaf.
from fractions import Fraction as F
from exact_common import roots, index, GRAM, root_shell
basis = [(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0),(-2,2,0,0,0,0,0,0)]
for k in range(1, 6):
    v = [0]*8; v[k], v[k+1] = -2, 2; basis.append(tuple(v))
bidx = [index[b] for b in basis]
G = [[F(GRAM[bidx[i]][bidx[j]],4) for j in range(8)] for i in range(8)]
M = [row[:] + [F(i == j) for j in range(8)] for i, row in enumerate(G)]
for c in range(8):  # exact inverse
    p = next(r for r in range(c,8) if M[r][c]); M[c], M[p] = M[p], M[c]
    M[c] = [x/M[c][c] for x in M[c]]
    for r in range(8):
        if r != c and M[r][c]:
            M[r] = [x-M[r][c]*y for x, y in zip(M[r], M[c])]
Ginv = [row[8:] for row in M]; coords = []
for v in range(240):
    d = [F(GRAM[v][bidx[j]],4) for j in range(8)]
    c = [sum(Ginv[i][j]*d[j] for j in range(8)) for i in range(8)]
    assert all(x.denominator == 1 for x in c)
    coords.append([int(x) for x in c])
order = sorted(range(8), key=lambda k: root_shell.count(root_shell[bidx[k]]))
assign, used, count = [-1]*8, set(), 0
def leaf_ok():
    for v in range(240):
        img = tuple(sum(coords[v][i]*roots[assign[i]][t]
                        for i in range(8)) for t in range(8))
        j = index.get(img)
        if j is None or root_shell[j] != root_shell[v]: return False
    return True
def dfs(pos):
    global count
    if pos == 8: count += leaf_ok(); return
    k = order[pos]
    for cand in range(240):
        if cand in used or root_shell[cand] != root_shell[bidx[k]]: continue
        if any(GRAM[cand][assign[order[q]]] !=
               GRAM[bidx[k]][bidx[order[q]]] for q in range(pos)): continue
        assign[k] = cand; used.add(cand); dfs(pos+1)
        used.remove(cand); assign[k] = -1
dfs(0)
print("basis shells", [root_shell[i] for i in bidx],
      "EXACT stabilizer order", count)
