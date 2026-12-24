# Independent verify: abstract E6 Dynkin route, no staircase code imported.
import itertools as it
from collections import Counter, deque
from fractions import Fraction as F
# E6 Cartan, Bourbaki ordering: chain 1-3-4-5-6, node2 attached to 4 (0-indexed below)
edges = [(0,2),(2,3),(3,4),(4,5),(1,3)]
C = [[F(2) if i == j else F(-1) if (i,j) in edges or (j,i) in edges else F(0)
      for j in range(6)] for i in range(6)]
def inv(M):
    n = len(M); A = [row[:] + [F(i == j) for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c]); A[c], A[p] = A[p], A[c]
        d = A[c][c]; A[c] = [x/d for x in A[c]]
        for i in range(n):
            if i != c and A[i][c]:
                f = A[i][c]; A[i] = [x - f*y for x, y in zip(A[i], A[c])]
    return [row[n:] for row in A]
Ci = inv(C)  # (omega_i, omega_j)
print("inverse Cartan diag", [Ci[i][i] for i in range(6)])
# weights in Dynkin coords (pairings with simple coroots); reflect s_i: w -> w - w_i * alpha_i,
# alpha_i in Dynkin coords = column i of Cartan
def refl(w, i): return tuple(w[k] - w[i]*C[k][i] for k in range(6))
start = tuple(F(i == 0) for i in range(6))  # omega_1, minuscule 27
seen, dq = {start}, deque([start])
while dq:
    w = dq.popleft()
    for i in range(6):
        u = refl(w, i)
        if u not in seen: seen.add(u); dq.append(u)
W = sorted(seen); print("27 orbit size", len(W))
# inner product: w = sum a_i omega_i with a = Ci * dynkin? dynkin_i=(w,alpha_i^v); solve a: C a = dynkin
def coeffs(w): return tuple(sum(Ci[i][j]*w[j] for j in range(6)) for i in range(6))
def ip(u, v):
    au = coeffs(u); return sum(au[i]*v[i] for i in range(6))  # (sum a_i om_i, v)=sum a_i (om_i, alpha_j^v) coeff... check diag
print("|omega1|^2", ip(start, start), "expected 4/3")
ips = Counter(ip(u, v) for u, v in it.combinations(W, 2))
print("pair inner products in 27 (signed, true weights)", dict(sorted(ips.items())))
print("abs pair ips", dict(sorted(Counter(abs(ip(u, v)) for u, v in it.combinations(W, 2)).items())))
# cubic triples in 27: u+v+w=0 impossible? cubic pairs 27x27x27: weights sum zero
# in weight coords sum zero means dynkin coords sum zero
cub = [t for t in it.combinations(W, 3) if all(sum(x) == 0 for x in zip(*t))]
print("cubic triples u+v+w=0 in 27:", len(cub), "per weight", Counter(Counter(x for t in cub for x in t).values()))
# roots orthogonal to each weight: roots = orbit of simple roots under reflections (dynkin coords)
roots = set()
for i in range(6):
    r0 = tuple(C[k][i] for k in range(6)); s, dq = {r0}, deque([r0])
    while dq:
        r = dq.popleft()
        for j in range(6):
            u = refl(r, j)
            if u not in s: s.add(u); dq.append(u)
    roots |= s
print("E6 roots", len(roots))
orth = [sum(1 for r in roots if sum(coeffs(w)[i]*r[i] for i in range(6)) == 0) for w in W]
print("roots orthogonal per weight (D5 size)", Counter(orth))
# Schlaefli-type adjacency eigenvalues exact charpoly via sympy if available
try:
    import sympy as sp
    A = sp.Matrix([[1 if i != j and abs(ip(W[i], W[j])) == F(1,3) else 0
                    for j in range(27)] for i in range(27)])
    x = sp.symbols('x'); print("deg16 graph charpoly factor:", sp.factor(A.charpoly(x).as_expr()))
    B = sp.Matrix([[1 if i != j and abs(ip(W[i], W[j])) == F(2,3) else 0
                    for j in range(27)] for i in range(27)])
    print("deg10 graph charpoly factor:", sp.factor(B.charpoly(x).as_expr()))
except Exception as e:
    print("sympy unavailable", e)
print("VERIFY DONE")
