# Crew 5981 exact: cubic triples -> Sym2(27) projectors. Fractions/integers only.
import sys, itertools as it
from collections import Counter, deque
from fractions import Fraction as F
sys.path.insert(0, '/home/hatch/workspace/theory/staircase-data')
from exact_common import roots, GRAM, reflect, index

a, b = index[(2,2,0,0,0,0,0,0)], index[(-2,0,2,0,0,0,0,0)]
e6 = [k for k in range(240) if GRAM[k][a] == GRAM[k][b] == 0]
assert len(e6) == 72
adj = ["01110","10000","10000","10001","00010"]; chosen = []
def bt(n):
    if n == 5: return list(chosen)
    for c in e6:
        if c not in chosen and all(GRAM[c][chosen[m]] ==
                (-4 if adj[n][m] == "1" else 0) for m in range(n)):
            chosen.append(c); out = bt(n+1)
            if out: return out
            chosen.pop()
simple = bt(0)
def bfs(start, step):
    seen, dq = {start}, deque([start])
    while dq:
        for w in step(dq.popleft()):
            if w not in seen: seen.add(w); dq.append(w)
    return seen
seed = bfs(simple[0], lambda v: [reflect(v,s) for s in simple])
D5s = sorted(bfs(frozenset(seed), lambda u: [frozenset(reflect(i,r) for i in u) for r in e6]),
             key=lambda s: sorted(s))
assert len(D5s) == 27 and all(len(s) == 40 for s in D5s)

def nullspace(rows):
    M = [[F(x) for x in r] for r in rows]; piv = []; r0 = 0
    for c in range(8):
        p = next((i for i in range(r0, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r0], M[p] = M[p], M[r0]
        d = M[r0][c]; M[r0] = [x/d for x in M[r0]]
        for i in range(len(M)):
            if i != r0 and M[i][c] != 0:
                f = M[i][c]; M[i] = [x - f*y for x, y in zip(M[i], M[r0])]
        piv.append(c); r0 += 1
    free = [c for c in range(8) if c not in piv]; out = []
    for fc in free:
        v = [F(0)]*8; v[fc] = F(1)
        for i, pc in enumerate(piv): v[pc] = -M[i][fc]
        out.append(tuple(v))
    return out
def dot(u, v): return sum(x*y for x, y in zip(u, v))
ws = []
for S in D5s:
    ns = nullspace([roots[i] for i in sorted(S)] + [roots[a], roots[b]])
    assert len(ns) == 1
    v = ns[0]
    mx = max(abs(dot(v, tuple(F(x,2) for x in roots[k]))) for k in e6)
    ws.append(tuple(x/mx for x in v))
# orient signs consistently: signed ips must be {+1/3,-2/3} (27, not mixed lines)
# BFS: neighbour relation ip=-2/3 in true orientation; canonical ip +-2/3 or +-1/3.
sign = [None]*27; sign[0] = 1; dq = deque([0])
while dq:
    i = dq.popleft()
    for j in range(27):
        if i == j: continue
        ip = dot(ws[i], ws[j])
        # true ip = sign_i*sign_j*ip must be +1/3 if |ip|=1/3, -2/3 if |ip|=2/3
        want = F(1,3) if abs(ip) == F(1,3) else F(-2,3)
        sj = sign[i] * (1 if ip == want else -1)
        if sign[j] is None: sign[j] = sj; dq.append(j)
        else: assert sign[j] == sj, (i, j)
W = [tuple(sign[i]*x for x in ws[i]) for i in range(27)]
ips = Counter(dot(W[i], W[j]) for i, j in it.combinations(range(27), 2))
print("oriented signed ips", dict(sorted(ips.items())))

# P1 triples: zero-sum iff triple intersection 24
triples = [t for t in it.combinations(range(27), 3)
           if all(W[t[0]][k]+W[t[1]][k]+W[t[2]][k] == 0 for k in range(8))]
inter24 = [t for t in it.combinations(range(27), 3)
           if len(D5s[t[0]] & D5s[t[1]] & D5s[t[2]]) == 24]
print("P1 zero-sum triples", len(triples), "triple-intersection24", len(inter24),
      "equal sets", set(triples) == set(inter24))
print("P1 triples per index", Counter(Counter(x for t in triples for x in t).values()))
paircount = Counter(p for t in triples for p in it.combinations(t, 2))
print("P1 pairs in triples", len(paircount), "counts", Counter(paircount.values()),
      "all ip -2/3", all(dot(W[i], W[j]) == F(-2,3) for i, j in paircount))

# P2 contraction M: Sym2 basis pairs i<=j (378) -> 27, M[k,(i,j)]=d_ijk all-+
pairs = [(i, j) for i in range(27) for j in range(i, 27)]
pidx = {p: n for n, p in enumerate(pairs)}
assert len(pairs) == 378
def build_M(signs):
    M = [[F(0)]*378 for _ in range(27)]
    for t, s in zip(triples, signs):
        for k in t:
            i, j = sorted(x for x in t if x != k)
            M[k][pidx[(i, j)]] += s
    return M
def mmt(M):
    return [[sum(M[r][c]*M[q][c] for c in range(378)) for q in range(27)] for r in range(27)]
M = build_M([1]*45); G = mmt(M)
print("P2 MM^T diagonal", Counter(G[i][i] for i in range(27)),
      "offdiag", Counter(G[i][j] for i in range(27) for j in range(27) if i != j))
# P = M^T G^{-1} M = (1/5) M^T M ; idempotent iff G=5I (checked); rank = trace
traceP = sum(sum(M[k][c]**2 for k in range(27)) for c in range(378)) / 5
print("P2 trace(P)=", traceP, "rank 27, complement rank", 378-27,
      "idempotent exact via MM^T=5I:", G == [[F(5) if i == j else F(0) for j in range(27)] for i in range(27)])

# P3 reflection perms of D5s; note perm may flip orientation sign of weight:
# signed action on W: reflect root coords? Use D5 perm + sign correction from W geometry:
# reflection in E6 root r acts on complement line; determine sign by ip pattern is
# NOT needed: triple support is permuted as sets. Check M equivariance up to
# diagonal signs: for each perm p, exists eps_k=+-1 with M[p(k), sym(p)] = eps_k M[k,:]
def perm_of(r):
    m = {s: i for i, s in enumerate(D5s)}
    return tuple(m[frozenset(reflect(i, r) for i in s)] for s in D5s)
perms = sorted(set(perm_of(r) for r in e6))
print("P3 distinct reflection perms", len(perms))
trip_set = set(triples)
print("P3 all perms preserve triple support",
      all(tuple(sorted(p[x] for x in t)) in trip_set for p in perms for t in triples))
# triple orbit under perms (BFS)
orb = {triples[0]}; dq = deque([triples[0]])
while dq:
    t = dq.popleft()
    for p in perms:
        u = tuple(sorted(p[x] for x in t))
        if u not in orb: orb.add(u); dq.append(u)
print("P3 triple orbit size under reflections", len(orb), "of 45 transitive:", len(orb) == 45)
# P commutes with Sym2 perm action exactly (support invariant + all-+ signs):
def sym_perm(p):
    return [pidx[tuple(sorted((p[i], p[j])))] for i, j in pairs]
commute = 0
for p in perms:
    sp = sym_perm(p)
    # (P S)_{c,d} vs (S P): compare via M: need row space invariant:
    # M S^{-1} rows are permuted M rows (support check) => P commutes.
    ok = all(sorted(M[p[k]][sp[c]] for c in range(378)) == sorted(M[k][c] for c in range(378))
             and all(M[p[k]][sp[c]] == M[k][c] for c in range(378)) for k in range(27))
    commute += ok
print("P3 M equivariant (hence P commutes) for", commute, "of", len(perms), "reflection perms")

# P4 sign ambiguity
import random
random.seed(5981)
for trial in range(3):
    sgn = [random.choice([1, -1]) for _ in range(45)]
    Gt = mmt(build_M(sgn))
    print("P4 random signs trial", trial, "MM^T=5I:", Gt == G)
sgn = [1]*45; sgn[0] = -1; Mf = build_M(sgn)
fails = 0
for p in perms:
    sp = sym_perm(p)
    if not all(Mf[p[k]][sp[c]] == Mf[k][c] for k in range(27) for c in range(378)):
        fails += 1
print("P4 single sign flip: MM^T=5I", mmt(Mf) == G,
      "reflection equivariance fails for", fails, "of", len(perms), "perms")
# gauge flips phi_i phi_j phi_k: projector conjugate by diagonal sign on Sym2
phi = [random.choice([1, -1]) for _ in range(27)]
sgn_g = [phi[t[0]]*phi[t[1]]*phi[t[2]] for t in triples]
print("P4 gauge signs MM^T=5I:", mmt(build_M(sgn_g)) == G,
      "(basis phase freedom, conjugate projector)")

# P5 Casimir exact via E6 inverse Cartan, <lam,lam+2rho>, roots |a|^2=2
edges = [(0,2),(2,3),(3,4),(4,5),(1,3)]
C = [[F(2) if i == j else F(-1) if (i,j) in edges or (j,i) in edges else F(0)
      for j in range(6)] for i in range(6)]
def inv(Mx):
    n = len(Mx); A = [row[:] + [F(i == j) for j in range(n)] for i, row in enumerate(Mx)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c]); A[c], A[p] = A[p], A[c]
        d = A[c][c]; A[c] = [x/d for x in A[c]]
        for i in range(n):
            if i != c and A[i][c]:
                f = A[i][c]; A[i] = [x - f*y for x, y in zip(A[i], A[c])]
    return [row[n:] for row in A]
Ci = inv(C)  # (omega_i,omega_j)
def casimir(dynkin):  # lam=sum a_i omega_i, a=Ci*dynkin; rho=sum omega_i
    a = [sum(Ci[i][j]*dynkin[j] for j in range(6)) for i in range(6)]
    # (lam,lam+2rho) = sum_i a_i*(dynkin_i + 2*(rho,alpha_i^v)) ; (rho,alpha_i^v)=1
    return sum(a[i]*(dynkin[i]+2) for i in range(6))
for name, dyn in [("27 omega1", [1,0,0,0,0,0]), ("27bar omega6", [0,0,0,0,0,1]),
                  ("351 2omega1", [2,0,0,0,0,0]), ("adjoint omega2", [0,1,0,0,0,0])]:
    print("P5 Casimir", name, casimir([F(x) for x in dyn]))
print("P5 ratio 351/27bar", casimir([F(2),0,0,0,0,0]) / casimir([0,0,0,0,0,F(1)]))
print("ALL EXACT CHECKS DONE")
