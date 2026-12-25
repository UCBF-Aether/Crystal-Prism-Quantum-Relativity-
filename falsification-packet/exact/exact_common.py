# Exact BERPC: integer E8 x2, Q(phi) keys.
from fractions import Fraction as F
import itertools as it
from functools import cmp_to_key
roots = []
for i, j in it.combinations(range(8), 2):
    for si, sj in it.product((2,-2), repeat=2):
        v = [0]*8; v[i], v[j] = si, sj; roots.append(tuple(v))
roots += [s for s in it.product((1,-1), repeat=8)
          if sum(x < 0 for x in s) % 2 == 0]
assert len(roots) == len(set(roots)) == 240
index = {r: i for i, r in enumerate(roots)}
GRAM = [[sum(x*y for x, y in zip(a, b)) for b in roots] for a in roots]
assert all(GRAM[i][i] == 8 for i in range(240))  # scaled dot = 4*actual
# Proj: (x_k+phi*x_{k+4})/sqrt(2+phi). Equality = a+b*phi equality, a,b in Q.
def proj_key(r): return tuple((F(r[k],2), F(r[k+4],2)) for k in range(3))
def r2_key(r):  # exact r^2: phi^2=phi+1, 1/(2+phi)=(3-phi)/5
    u = v = F(0)
    for k in range(3):
        x, y = F(r[k],2), F(r[k+4],2); u += x*x+y*y; v += 2*x*y+y*y
    return ((3*u-v)/5, (-u+2*v)/5)
def _sgn(A, B):  # exact sign A+B*sqrt5
    if B == 0: return (A > 0)-(A < 0)
    if A == 0: return (B > 0)-(B < 0)
    if (A > 0) == (B > 0): return 1 if A > 0 else -1
    c = (A*A > 5*B*B)-(A*A < 5*B*B); return c if A > 0 else -c
shell_keys = sorted({r2_key(r) for r in roots}, key=cmp_to_key(
    lambda p, q: _sgn(p[0]-q[0]+(p[1]-q[1])/2, (p[1]-q[1])/2)))
shell_of = {k: i for i, k in enumerate(shell_keys)}
root_shell = [shell_of[r2_key(r)] for r in roots]
def signature(idxs):
    return (tuple(sum(root_shell[i] == s for i in idxs)
                  for s in range(len(shell_keys))),
            len({proj_key(roots[i]) for i in idxs}))
def reflect(vi, ri):
    V, R, d = roots[vi], roots[ri], GRAM[vi][ri]
    assert all((d*t) % 4 == 0 for t in R)
    return index[tuple(V[t]-d*R[t]//4 for t in range(8))]
