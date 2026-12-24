# Independent verify Crew 5981: abstract E6 Dynkin route, no staircase imports.
import itertools as it
from collections import Counter, deque
from fractions import Fraction as F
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
Ci = inv(C)
def refl(w, i): return tuple(w[k] - w[i]*C[k][i] for k in range(6))
start = tuple(F(i == 0) for i in range(6))
seen, dq = {start}, deque([start])
while dq:
    w = dq.popleft()
    for i in range(6):
        u = refl(w, i)
        if u not in seen: seen.add(u); dq.append(u)
W = sorted(seen); assert len(W) == 27
def coeffs(w): return tuple(sum(Ci[i][j]*w[j] for j in range(6)) for i in range(6))
def ip(u, v):
    au = coeffs(u); return sum(au[i]*v[i] for i in range(6))
print("weights", len(W), "|w|^2", Counter(ip(w, w) for w in W))
print("pair ips", dict(sorted(Counter(ip(u, v) for u, v in it.combinations(W, 2)).items())))
triples = [t for t in it.combinations(range(27), 3)
           if all(W[t[0]][k]+W[t[1]][k]+W[t[2]][k] == 0 for k in range(6))]
print("cubic triples", len(triples), "per index", Counter(Counter(x for t in triples for x in t).values()))
pairs = [(i, j) for i in range(27) for j in range(i, 27)]
pidx = {p: n for n, p in enumerate(pairs)}
M = [[F(0)]*378 for _ in range(27)]
for t in triples:
    for k in t:
        i, j = sorted(x for x in t if x != k); M[k][pidx[(i, j)]] += 1
G = [[sum(M[r][c]*M[q][c] for c in range(378)) for q in range(27)] for r in range(27)]
print("MM^T=5I", G == [[F(5) if i == j else F(0) for j in range(27)] for i in range(27)],
      "trace P", sum(sum(M[k][c]**2 for k in range(27)) for c in range(378))/5)
# Weyl dimension formula: positive roots via orbit; dim = prod (lam+rho,alpha)/(rho,alpha)
roots = set()
for i in range(6):
    r0 = tuple(C[k][i] for k in range(6)); s, dq = {r0}, deque([r0])
    while dq:
        r = dq.popleft()
        for j in range(6):
            u = refl(r, j)
            if u not in s: s.add(u); dq.append(u)
    roots |= s
# root in omega-coeffs: alpha_i = sum_j C[j][i] omega_j? dynkin coords of alpha_i = column i.
# (x, alpha) for x=sum a_i omega_i, alpha dynkin d: sum_i a_i d_i... use ip on dynkin coords:
# ip(u,v) defined for dynkin coords u,v works for any vectors in weight space.
pos = [r for r in roots if sum(coeffs(r)) > 0]  # height>0 in omega coeffs? check count
print("roots", len(roots), "positive by coeff-sum", len(pos))
rho = tuple(F(1) for _ in range(6))  # dynkin coords of rho are all 1
def dim(dyn):
    lam = tuple(F(x) for x in dyn)
    num = F(1); den = F(1)
    for r in pos:
        # (lam+rho, alpha^v) pairing: sum_i a_i * r_i where a=coeffs(lam+rho)
        lr = tuple(lam[k]+rho[k] for k in range(6))
        num *= sum(coeffs(lr)[i]*r[i] for i in range(6))
        den *= sum(coeffs(rho)[i]*r[i] for i in range(6))
    return num/den
for name, dyn in [("omega1",[1,0,0,0,0,0]),("omega6",[0,0,0,0,0,1]),
                  ("2omega1",[2,0,0,0,0,0]),("omega2 adjoint",[0,1,0,0,0,0])]:
    print("dim", name, dim(dyn))
def casimir(dyn):
    a = [sum(Ci[i][j]*F(dyn[j]) for j in range(6)) for i in range(6)]
    return sum(a[i]*(F(dyn[i])+2) for i in range(6))
print("Casimir omega6", casimir([0,0,0,0,0,1]), "2omega1", casimir([2,0,0,0,0,0]),
      "adjoint", casimir([0,1,0,0,0,0]))
print("VERIFY DONE")
