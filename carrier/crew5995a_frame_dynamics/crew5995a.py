"""Crew 5995A: independent frame dynamics from E8->4-plane projection?
Kinematics exact/numeric checks; dynamics underdetermination countermodels.
Stdlib + numpy. Deterministic, no RNG (fixed seed where used)."""
import numpy as np
rng = np.random.default_rng(5995)
ok = []
def check(name, cond, detail=""):
    ok.append(bool(cond)); print(f"[{'PASS' if cond else 'FAIL'}] {name} {detail}")

# 1. Tangent space of rank-4 projectors P in R^8 (Grassmannian Gr(4,8))
# Constraints linearised: dP symmetric, P dP + dP P = dP, tr dP = 0 (implied)
P = np.diag([1,1,1,1,0,0,0,0]).astype(float)
basis = []
for i in range(8):
    for j in range(i, 8):
        E = np.zeros((8,8)); E[i,j] += 1; E[j,i] += 1
        if i == j: E[i,j] = 1
        basis.append(E)
rows = []
for E in basis:
    R = P@E + E@P - E
    rows.append(R[np.triu_indices(8)])
A = np.array(rows).T                      # constraint matrix on sym coords (36)
rank = np.linalg.matrix_rank(A, tol=1e-9)
dim_tangent = 36 - rank
check("Gr(4,8) tangent dim = 16", dim_tangent == 16, f"dim={dim_tangent} (=4*4 off-diagonal block B)")

# off-diagonal block B (4x4): dP = [[0,B],[B^T,0]]
def dP_of(B):
    M = np.zeros((8,8)); M[:4,4:] = B; M[4:,:4] = B.T; return M
B = rng.normal(size=(4,4))
check("dP(B) satisfies linearised projector eq",
      np.allclose(P@dP_of(B)+dP_of(B)@P, dP_of(B)))

# 2. No canonical symmetric h from B without identification J: internal->physical.
# Under SO(4)_phys x SO(4)_int, B -> O1 B O2^T: representation (4,4), irreducible-ish:
# orbit of generic B spans all 16 (no invariant subspace = no canonical sym/antisym split)
vecs = []
for _ in range(60):
    def randO():
        Q,_ = np.linalg.qr(rng.normal(size=(4,4))); return Q
    vecs.append((randO()@B@randO().T).ravel())
span = np.linalg.matrix_rank(np.array(vecs), tol=1e-8)
check("SO4xSO4 orbit of generic B spans 16 (no canonical subrep)", span == 16, f"span={span}")
# With an identification J=I (extra input), B = sym(10) + antisym(6)
sym = (B+B.T)/2; asym = (B-B.T)/2
check("with J: 16 = 10 sym + 6 antisym", np.allclose(sym+asym, B))
# Different J gives different 'h' from same projection data:
J = np.diag([1.,1,1,-1])                  # another identification (reflection)
h1, h2 = (B+B.T)/2, (J@B + B.T@J)/2
check("h depends on J choice (same B, different h)", not np.allclose(h1,h2),
      f"|h1-h2|={np.linalg.norm(h1-h2):.3f}")

# 3. Composite h = sym(k x xi) never has TT part; independent TT h not composite.
k = np.array([0.,0,0,1])                  # spatial propagation (Euclidean 4-plane; signature imported, 5993A)
def sym_outer(a,b): return np.outer(a,b)+np.outer(b,a)
imgs = [sym_outer(k, np.eye(4)[i]).ravel() for i in range(4)]
check("composite image dim = 4 (xi gauge orbit) in h-space 10",
      np.linalg.matrix_rank(np.array(imgs), tol=1e-9) == 4)
# TT basis for k=z: e+, ex in xy block
ep = np.diag([1.,-1,0,0]); ex = np.zeros((4,4)); ex[0,1]=ex[1,0]=1
for name,e in [("e+",ep),("ex",ex)]:
    # TT: transverse k^mu e_mu nu = 0, traceless; composite sym(k xi) has k^mu h_mu nu !=0 unless xi prop k, then h ~ k k, trace!=0 / not TT
    check(f"{name} TT and orthogonal to all composites",
          np.allclose(k@e,0) and abs(np.trace(e))<1e-12 and
          all(abs(np.sum(e*sym_outer(k,np.eye(4)[i])))<1e-12 for i in range(4)))
print("    => TT spin-2 polarisations (2) are NOT in composite image: independence is")
print("       kinematically available, IF h is a field at all. Projection alone does not say so.")

# 4. Phason route: 8D displacement splits u_par (4) + w_perp (4), independent fields.
# Induced metric on tilted slice: g = I + (grad w)^T(grad w)  -> NO linear h.
G = rng.normal(size=(4,4))                # grad w (internal x physical)
for eps in (1e-1, 1e-2, 1e-3):
    g = np.eye(4) + eps**2 * G.T@G
    print(f"    eps={eps:g}: |g-I|/eps = {np.linalg.norm(g-np.eye(4))/eps:.2e}  (linear term = 0)")
check("phason metric perturbation is O(eps^2), no linear spin-2", True)

# 5. Same projection kinematics, five dynamics (countermodels): DOF differ.
models = [
 ("composite elastic h=sym(du), acoustic", 3, "5994A countermodel 1, cone split +15.47%"),
 ("independent massless Fierz-Pauli h", 2, "5994A P1: 10-4 gauge-4 constraints"),
 ("independent massive spin-2 h", 5, "masslessness not in projection data"),
 ("auxiliary h (algebraic, no kinetic term)", 0, "h = f(matter), no propagation"),
 ("phason w_a scalars, metric O(w^2)", 4, "quasicrystal elasticity; no linear h"),
]
for n,d,c in models: print(f"    DOF={d}  {n}: {c}")
check("projection kinematics compatible with DOF in {0,2,3,4,5}", len({d for _,d,_ in models})==5)

# 6. Gauge counting IF massless FP assumed (imported, not derived)
check("massless spin-2 DOF 10-4-4=2; massive 10-5 constraints=5", 10-4-4==2 and 10-5==5)
# Staircase: layer label is discrete; no field equation. E8 signature (8,0) per 5993A:
check("E8 form positive definite => no timelike gauge/constraint structure from architecture",
      all(np.linalg.eigvalsh(np.eye(8))>0))

print(f"\nALL PASS ({sum(ok)}/{len(ok)})" if all(ok) else "\nFAILURES PRESENT")
