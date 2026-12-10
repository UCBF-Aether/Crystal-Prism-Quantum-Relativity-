#!/usr/bin/env python3
"""
CPQR — SEAM 4: solve for the Killing-form metric from the quantum numbers.
=========================================================================
Cory: "continue." The named next step was the metric. Here is the clean
computational route — no gamma matrices needed:

  The 240 quantum-number 8-tuples Q (from cpqr_seam4_lisi_quantum.py)
  are the E8 roots in the Cartan basis. In that basis the Killing form
  is a symmetric 8x8 matrix G (36 unknowns), and every root has
  length^2 = q^T G q = 2. That is a LINEAR system in the components
  of G (240 equations, 36 unknowns). Solve it by least squares; if the
  residual is ~0, G is the metric. Then VALIDATE: with this G, every
  pairwise inner product q^T G q' must lie in {-2,-1,0,1} (the E8
  values). If both hold, G is the metric and the alignment can proceed
  (Cholesky G = L^T L, transform q' = L q into an orthonormal E8
  presentation, then register against OUR standard roots).

Run: python3 cpqr_seam4_lisi_metric.py — prints to console only.
"""

import itertools
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "cpqr_seam4_lisi_quantum.json")))
Q = np.array([d["quantum"] for d in data], dtype=float)
n = len(Q)
print("=" * 78)
print("SEAM 4 — solve for the Killing-form metric G".center(78))
print("=" * 78)
print()
print(f"  quantum-number vectors: {n}")

# --- build the linear system q^T G q = 2 --------------------------------
# unknowns: G_ii (8) and G_ij, i<j (28) -> 36 unknowns.
# q^T G q = sum_i G_ii q_i^2 + 2 sum_{i<j} G_ij q_i q_j.
pairs = [(i, i) for i in range(8)] + [
    (i, j) for i in range(8) for j in range(i + 1, 8)]
A = np.zeros((n, len(pairs)))
for r, q in enumerate(Q):
    for k, (i, j) in enumerate(pairs):
        A[r, k] = q[i] ** 2 if i == j else 2.0 * q[i] * q[j]
b = np.full(n, 2.0)

sol, residuals, rank, sv = np.linalg.lstsq(A, b, rcond=None)
pred = A @ sol
resid = np.abs(pred - b)
print(f"  unknowns: {len(pairs)}; equations: {n}; rank: {rank}")
print(f"  max |q^T G q - 2| = {resid.max():.3e}")
print(f"  mean |q^T G q - 2| = {resid.mean():.3e}")

G = np.zeros((8, 8))
for k, (i, j) in enumerate(pairs):
    G[i, j] = sol[k]
    G[j, i] = sol[k]
print()
print("  G (Killing form in the Cartan basis) =")
for row in G:
    print("   ", " ".join(f"{v:+.4f}" for v in row))

# --- validate: pairwise inner products in {-2,-1,0,1} --------------------
M = Q @ G @ Q.T
iu = np.triu_indices(n, k=1)
vals = M[iu]
rounded = np.round(vals)
bad = np.abs(vals - rounded).max()
in_set = set(np.unique(rounded).astype(int).tolist())
print()
print(f"  pairwise q^T G q': max |value - nearest int| = {bad:.3e}")
print(f"  distinct rounded values: {sorted(in_set)}")
print(f"  lengths q^T G q: min {np.diag(M).min():.6f} "
      f"max {np.diag(M).max():.6f}")

ok_len = resid.max() < 1e-8
ok_pair = bad < 1e-8 and in_set <= {-2, -1, 0, 1, 2}
print()
if ok_len and ok_pair:
    print("  RESULT — G IS THE METRIC. Every root has length^2 = 2 and")
    print("  every pairwise inner product is in {-2,-1,0,1,2} under G.")
    print("  The alignment can now proceed: Cholesky G = L^T L, set")
    print("  q' = L q (an orthonormal E8 presentation), register q'")
    print("  against OUR standard roots, and test shell grouping.")
    np.save(os.path.join(HERE, "cpqr_seam4_lisi_metric.npy"), G)
    print("  saved: cpqr_seam4_lisi_metric.npy")
else:
    print("  RESULT — G does NOT validate (see numbers above). Either the")
    print("  quantum numbers/maps are wrong (but (g^3,g^8) validated) or")
    print("  no single metric makes Q an E8 presentation — report and")
    print("  do not force the alignment.")
print("=" * 78)
