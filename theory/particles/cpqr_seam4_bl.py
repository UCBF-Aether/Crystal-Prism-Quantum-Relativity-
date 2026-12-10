#!/usr/bin/env python3
"""
cpqr_seam4_bl.py

Hypercharge solve via B-L + T3_R (left-right formula):
  Y = 2*T3_R + (B-L),   Q = T3_L + T3_R + (B-L)/2.
Step 1: find the B-L generator z. z is a Cartan vector in the E6
Cartan (orthogonal to colour a,b) and orthogonal to the D4 simple
roots (commutant, rank 2). Solve for z in that 2D space so that
  <f, z> = +1/3 for quarks (colour 3), -1/3 for antiquarks (3b),
          -1 for leptons, +1 for antileptons.
Step 2: for each of the 12 A1 roots r in the D4 (candidate T3_R),
form Y = r + z and compute Y(f) for all fermions. Report, per r,
whether the Y values match the SM pattern per generation:
  Q_L 1/3, u_R 4/3, d_R -2/3, L_L -1, e_R -2, nu_R 0
(and the conjugate negatives), with the right colour/weak structure.
"""
import itertools
import numpy as np
from collections import Counter, defaultdict

exec(open('cpqr_seam4_our_strategy.py').read().split('\ndef main():')[0])
exec(open('cpqr_seam4_d4.py').read().split('\ndef main():')[0])


def orthonormal_basis(vectors):
    """Orthonormal basis for the span of `vectors` (rows), via SVD."""
    M = np.array(vectors, dtype=float)
    _, _, Vt = np.linalg.svd(M)
    rank = np.linalg.matrix_rank(M)
    return Vt[:rank]


def complement_basis(constraints, dim=8):
    """Orthonormal basis for {v in R^dim : <v,c>=0 for all c}."""
    M = np.array(constraints, dtype=float)
    _, _, Vt = np.linalg.svd(M)
    rank = np.linalg.matrix_rank(M)
    return Vt[rank:]


def main():
    roots = standard_e8_roots()
    sh, radii, r = shell_index(roots)
    members = [0, 3, 5, 6, 28, 31]
    a = b = None
    for i, j in itertools.combinations(members, 2):
        if abs(float(roots[i] @ roots[j]) + 1) < 1e-9:
            a, b = roots[i], roots[j]
            break
    cls = classify(roots, a, b)
    sing_idx = np.where(cls == '1')[0]
    sing = roots[sing_idx]
    G = sing @ sing.T
    n = len(sing)
    neg = [set(np.where(np.abs(G[i] + 1) < 1e-9)[0].tolist()) for i in range(n)]
    best = None
    for c in range(n):
        for trio in itertools.combinations(sorted(neg[c]), 3):
            if any(abs(G[x, y]) > 1e-9 for x, y in itertools.combinations(trio, 2)):
                continue
            d4 = d4_from_simples(sing, (c,) + trio)
            if len(d4) != 24:
                continue
            if sorted(Counter(int(sh[sing_idx[i]]) for i in d4).items()) == [(6, 12), (10, 12)]:
                best = ((c,) + trio, d4)
                break
        if best:
            break
    simples_idx, d4set = best
    simples = sing[list(simples_idx)]
    # E6 Cartan: orthogonal to colour a, b (6D)
    e6cart = complement_basis([a, b])
    print(f"E6 Cartan dim: {len(e6cart)}")
    # commutant of D4 in E6: E6 Cartan vectors orthogonal to D4 simples
    # (2D). Build by projecting: take e6cart, remove components along
    # the D4 simple roots.
    # D4 simple roots are in the E6 Cartan already (they are singlets).
    # Find basis of {v in span(e6cart) : <v, s>=0 for s in simples}.
    # Do it via SVD on the constraint matrix restricted to e6cart coords.
    S = simples  # 4x8
    # coordinates of D4 simples in e6cart basis
    Sco = S @ e6cart.T  # 4x6
    _, _, Vt = np.linalg.svd(Sco)
    rank = np.linalg.matrix_rank(Sco)
    comm_coords = Vt[rank:]  # (6-rank) x 6
    print(f"commutant dim (E6 Cartan orth to D4): {len(comm_coords)}")
    comm = comm_coords @ e6cart  # rows are the commutant basis vectors (8D)
    # fermion indices + their B-L targets. Lepton vs antilepton: the 48
    # singlets split by D4 Dynkin labels -- a root and its negative are
    # conjugates. Use generation label from the label table if present,
    # else split by sign of first nonzero D4 label.
    d4set_idx = set(int(sing_idx[i]) for i in d4set)
    fermions = []
    for idx, root in enumerate(roots):
        if cls[idx] == 'adj':
            continue
        if cls[idx] == '1' and idx in d4set_idx:
            continue
        fermions.append(idx)
    # reference: one quark (colour 3) -> B-L +1/3; one lepton -> -1.
    # lepton/antilepton: pick the singlet whose D4 labels are the
    # negative of another's -- here just take any singlet as "lepton"
    # and its negative as "antilepton"; B-L is odd under conjugation.
    qref = next(i for i in fermions if cls[i] == '3')
    lref = next(i for i in fermions if cls[i] == '1')
    # solve z = comm^T @ t  (t in R^2) with <roots[qref], z>=1/3,
    # <roots[lref], z>=-1
    A = np.array([[float(roots[qref] @ comm[j]) for j in range(len(comm))],
                  [float(roots[lref] @ comm[j]) for j in range(len(comm))]])
    rhs = np.array([1.0 / 3.0, -1.0])
    try:
        t, *_ = np.linalg.lstsq(A, rhs, rcond=None)
    except Exception as e:
        print("lstsq failed", e)
        return
    z = t @ comm
    print(f"B-L generator coeffs: {np.round(t, 6)}, |z|={np.linalg.norm(z):.6f}")
    # verify B-L on all fermions
    bl = {}
    for idx in fermions:
        bl[idx] = float(roots[idx] @ z)
    vals = Counter(round(v, 4) for v in bl.values())
    print("B-L values over fermions:", dict(sorted(vals.items())))
    # check per colour class
    for cname in ('3', '3b', '1'):
        vs = Counter(round(bl[i], 4) for i in fermions if cls[i] == cname)
        print(f"  colour {cname}: {dict(sorted(vs.items()))}")
    # Step 2: T3_R candidates = 12 A1 roots in the D4
    d4roots = sing[sorted(d4set)]
    reps = []
    seen = set()
    for v in d4roots:
        nz = next(i for i, cc in enumerate(v) if abs(cc) > 1e-9)
        cv = v if v[nz] > 0 else -v
        key = tuple(np.round(cv, 9))
        if key in seen:
            continue
        seen.add(key)
        reps.append(cv)
    print(f"\nT3_R candidates (A1 roots in D4): {len(reps)}")
    # SM Y multiset per generation (SM fermions only, incl. antiparticles)
    # per generation: Q_L 1/3 x6, u_R 4/3 x3, d_R -2/3 x3, L_L -1 x2,
    # e_R -2 x1, nu_R 0 x1, + conjugates. We test per (colour,generation)
    # group whether the Y values contain the SM values with >= the SM
    # multiplicity, and no SM fermion is assigned a wrong Y. Simpler
    # robust test: for each generation, the multiset of Y values on the
    # SM-identified fermions. Identification of SM fermions within a
    # generation: use the label table generation (8a/8b/8c) + colour +
    # weak label. Here we just report, per r, the distinct Y values and
    # their counts per colour class, and flag r's where the SM values
    # appear with the right structure.
    for ri, rvec in enumerate(reps):
        Y = rvec + z
        yv = {idx: float(roots[idx] @ Y) for idx in fermions}
        # per colour: distinct Y values
        summ = {}
        for cname in ('3', '3b', '1'):
            vs = Counter(round(yv[i], 4) for i in fermions if cls[i] == cname)
            summ[cname] = dict(sorted(vs.items()))
        # check: does colour-3 contain 1/3 (Q_L) with mult >= 18 (3 gen x 6)?
        # and 4/3, -2/3 with mult >= 9 each? colour-1: -1 mult>=6, -2 mult>=3,
        # 0 mult>=3 (nu_R) ?
        q = summ['3']
        l = summ['1']
        ok = (q.get(round(1 / 3, 4), 0) >= 18 and q.get(round(4 / 3, 4), 0) >= 9
              and q.get(round(-2 / 3, 4), 0) >= 9
              and l.get(round(-1.0, 4), 0) >= 6 and l.get(round(-2.0, 4), 0) >= 3
              and l.get(round(0.0, 4), 0) >= 3)
        print(f"\n  r{ri} {np.round(rvec, 1)}: SM-pattern {'PASS' if ok else 'no'}")
        print(f"    colour-3 Y: {q}")
        print(f"    colour-1 Y: {l}")


if __name__ == '__main__':
    main()
