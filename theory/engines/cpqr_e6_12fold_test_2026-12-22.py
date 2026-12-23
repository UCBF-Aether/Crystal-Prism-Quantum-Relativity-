import numpy as np, math
from collections import Counter

# E6 Cartan matrix (Bourbaki ordering: chain 1-3-4-5-6, node 2 attached to 4)
A = np.array([
 [ 2, 0,-1, 0, 0, 0],
 [ 0, 2, 0,-1, 0, 0],
 [-1, 0, 2,-1, 0, 0],
 [ 0,-1,-1, 2,-1, 0],
 [ 0, 0, 0,-1, 2,-1],
 [ 0, 0, 0, 0,-1, 2]], dtype=float)
# simple roots: Gram = A (roots length^2 = 2), via Cholesky
L = np.linalg.cholesky(A)          # A = L L^T, rows of L are simple roots
simple = [L[i] for i in range(6)]
def reflect(v, r): return v - (2*np.dot(v,r)/np.dot(r,r))*r
roots = {}
def key(v): return tuple(np.round(v,8))
for r in simple: roots[key(r)] = r
changed = True
while changed:
    changed = False
    for r in list(roots.values()):
        for s in simple:
            w = reflect(r, s)
            if key(w) not in roots:
                roots[key(w)] = w; changed = True
R = np.array(list(roots.values()))
print('E6 roots found:', len(R), '(expect 72)')
print('root lengths^2 unique:', np.unique(np.round(np.sum(R*R,axis=1),6)))

# Coxeter element: product of simple reflections (bipartite order)
def refl_matrix(r):
    return np.eye(6) - 2*np.outer(r,r)/np.dot(r,r)
C = np.eye(6)
for i in [0,2,4,1,3,5]:   # bipartite: {1,4,6} then {2,3,5} in 0-indexed nodes
    C = refl_matrix(simple[i]) @ C
vals, vecs = np.linalg.eig(C)
angles = sorted(round(math.degrees(math.atan2(v.imag, v.real))) % 360 for v in vals)
print('Coxeter element eigen-angles (deg):', angles, '(expect +-30,+-120,+-150 from exponents 1,4,5,7,8,11)')

# 12-fold plane: eigenvector with eigenvalue exp(+i*30deg)
target = np.exp(1j*math.radians(30))
j = int(np.argmin([abs(v-target) for v in vals]))
v = vecs[:,j]
u1 = v.real/np.linalg.norm(v.real); u2 = v.imag/np.linalg.norm(v.imag)
print('plane orthonormal check: |u1|',round(np.linalg.norm(u1),6),'|u2|',round(np.linalg.norm(u2),6),'dot',round(float(u1@u2),8))
P = np.stack([u1,u2])              # 2x6 projection
proj = R @ P.T                     # 72 x 2
rad = np.linalg.norm(proj,axis=1)
ang = np.degrees(np.arctan2(proj[:,1],proj[:,0])) % 360
shells = Counter(np.round(rad,6))
print('\nprojected shells (radius: count):')
for r,c in sorted(shells.items()):
    print(f'  r={r:.6f}  count={c}')
# 12-fold symmetry check: rotate all points by 30deg, match set
th = math.radians(30)
Rot = np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]])
rot = proj @ Rot.T
def pset(X): return set((round(x,6),round(y,6)) for x,y in X)
print('\n12-fold symmetry (rotate 30deg, set invariant):', pset(rot)==pset(proj))
# radii ratios vs 2+sqrt3 family
sr = sorted(shells)
print('\nshell radius ratios:')
for a in sr:
    for b in sr:
        if b>a: print(f'  {b:.4f}/{a:.4f} = {b/a:.6f}')
print('2+sqrt3 =',2+math.sqrt(3),' sqrt(2+sqrt3) =',math.sqrt(2+math.sqrt(3)))
# angle spacings within largest shell
big = max(sr)
ba = sorted(round(a,3) for a,r in zip(ang,rad) if abs(r-big)<1e-6)
print('\nangles on outer shell:',ba)
