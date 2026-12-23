#!/usr/bin/env python3
"""Crew 5940 independent verify: direct coordinate checks, fresh seed 777.
No reuse of crew5940_check.py code paths for headline claims."""
import itertools, math
import numpy as np

phi = (1 + math.sqrt(5)) / 2
roots = []
for i, j in itertools.combinations(range(8), 2):
    for si in (1, -1):
        for sj in (1, -1):
            v = np.zeros(8); v[i] = si; v[j] = sj; roots.append(v)
for signs in itertools.product([0.5, -0.5], repeat=8):
    if sum(1 for s in signs if s < 0) % 2 == 0:
        roots.append(np.array(signs))
R = np.array(roots); assert len(R) == 240
C, Phi, U = [0,1,2], [4,5,6], [3,7]

# roots vanishing on C: exactly the coordinate D5 on Phi+U?
zeroC = [r for r in R if np.allclose(r[C], 0)]
print("roots with zero C coords:", len(zeroC))
print("their block energies C/Phi/U:",
      [float(sum((r[b]**2).sum() for r in zeroC)) for b in (C, Phi, U)])
# roots supported in C
suppC = [r for r in R if np.allclose(r[Phi+U], 0)]
print("roots supported in C:", len(suppC))
# rep A2 roots
r0 = np.array([1.,1,0,0,0,0,0,0]); r1 = np.array([-1.,0,1,0,0,0,0,0])
a2 = [r0,-r0,r1,-r1,r0+r1,-(r0+r1)]
print("rep A2 block energies:",
      [float(sum((r[b]**2).sum() for r in a2)) for b in (C, Phi, U)])
# A2s with all energy in C: count via pairs i,j with dot -1, both roots in C
index = {tuple(np.round(v,6)): i for i,v in enumerate(R)}
subs = set()
for i in range(240):
    for j in range(240):
        if abs(R[i] @ R[j] + 1) > 1e-9: continue
        six = [R[i],-R[i],R[j],-R[j],R[i]+R[j],-(R[i]+R[j])]
        subs.add(frozenset(index[tuple(np.round(v,6))] for v in six))
print("A2 total:", len(subs))
n_allC = sum(1 for S in subs
             if abs(sum(float((R[k][C]**2).sum()) for k in S) - 12) < 1e-9)
print("A2s with E_C=12 (all energy in C):", n_allC)

# P weights direct
d = math.sqrt(2+phi)
P = np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],
              [0,0,1,0,0,0,phi,0]])/d
w = [float((P[:,i]**2).sum()) for i in range(8)]
print("w by coord (1-indexed):", [round(x,6) for x in w])
print("coords with w<1/2 (1-indexed):", [i+1 for i in range(8) if w[i] < 0.5])
print("pair weight sums:", [w[a]+w[a+4] for a in range(3)])

# expected E4 formula vs MC, fresh seed, g isotropic in C+U
rng = np.random.default_rng(777)
cols = C+U
G = rng.normal(size=(60000, len(cols))); G /= np.linalg.norm(G, axis=1, keepdims=True)
Xa = np.array(a2)[:, cols]; Xd = np.array(zeroC)[:, cols]
mc_a2 = float((((G @ Xa.T)**4).sum(axis=1)).mean())
mc_d5 = float((((G @ Xd.T)**4).sum(axis=1)).mean())
dd = len(cols)
f_a2 = 3/(dd*(dd+2)) * float((np.linalg.norm(Xa,axis=1)**4).sum())
f_d5 = 3/(dd*(dd+2)) * float((np.linalg.norm(Xd,axis=1)**4).sum())
print(f"C+U expE4 repA2 MC {mc_a2:.4f} formula {f_a2:.4f}")
print(f"C+U expE4 uniqueD5 MC {mc_d5:.4f} formula {f_d5:.4f}")

# factorisation: in C+U, rep A2 score depends only on g_C, unique D5 only on g_U
err_a = err_d = 0.0
for _ in range(2000):
    g = rng.normal(size=8); g[Phi] = 0
    g2 = g.copy(); g2[U] = rng.normal(size=2)   # change U only
    err_a = max(err_a, abs(float(((np.array(a2)@g)**4).sum())
                           - float(((np.array(a2)@g2)**4).sum())))
    g3 = g.copy(); g3[C] = rng.normal(size=3)   # change C only
    err_d = max(err_d, abs(float(((np.array(zeroC)@g)**4).sum())
                           - float(((np.array(zeroC)@g3)**4).sum())))
print("factorisation errs A2-vs-U-change, D5-vs-C-change:", err_a, err_d)
print("VERIFY DONE")
