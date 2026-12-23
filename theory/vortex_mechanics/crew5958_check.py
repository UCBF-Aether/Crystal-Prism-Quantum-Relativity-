#!/usr/bin/env python3
"""Crew 5958: 1-bit as initial/boundary condition. Geometry head reused
verbatim from crew5940_check.py (5918/5920/5935/5938 constructions,
credited); body below is new. Writes crew5958_summary.json."""
import itertools, json, math, os
from collections import Counter, deque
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
index = {tuple(np.round(v, 6)): i for i, v in enumerate(R)}
d = math.sqrt(2 + phi)
P = np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],
              [0,0,1,0,0,0,phi,0]]) / d
proj = R @ P.T
radius = np.round(np.linalg.norm(proj, axis=1), 4)
shells = sorted(set(radius.tolist()))
r0 = np.array([1.,1,0,0,0,0,0,0]); r1 = np.array([-1.,0,1,0,0,0,0,0])
e6mask = (np.abs(R@r0) < 1e-9) & (np.abs(R@r1) < 1e-9)
e6idx = list(np.where(e6mask)[0]); assert len(e6idx) == 72

def closure(simple):
    S = set(tuple(np.round(v, 6)) for v in simple); changed = True
    while changed:
        changed = False
        for v in list(S):
            vv = np.array(v)
            for s in simple:
                w = vv - (vv@s)*s; k = tuple(np.round(w, 6))
                if k not in S: S.add(k); changed = True
    return frozenset(index[k] for k in S)
rng0 = np.random.default_rng(1); seed = None
while seed is None:
    idx = rng0.choice(e6idx, 5, replace=False); Gg = R[idx] @ R[idx].T
    off = (np.abs(Gg + 1) < 1e-9)
    if off.sum() != 8 or tuple(sorted(off.sum(axis=1))) != (1,1,1,2,3): continue
    S = closure(R[idx])
    if len(S) == 40: seed = S
perms_e6 = [np.array([index[tuple(np.round(v-(v@R[i])*R[i], 6))] for v in R])
            for i in e6idx]
seen = {seed}; dq = deque([seed])
while dq:
    u = dq.popleft()
    for p in perms_e6:
        img = frozenset(int(p[i]) for i in u)
        if img not in seen: seen.add(img); dq.append(img)
D5s = sorted(seen, key=lambda s: sorted(s)); assert len(D5s) == 27
def sig(S):
    m = np.isin(np.arange(240), list(S))
    return tuple(int(((radius == s) & m).sum()) for s in shells)
sigs = Counter(sig(S) for S in D5s)
u_idx = [i for i, S in enumerate(D5s) if sigs[sig(S)] == 1]
assert len(u_idx) == 1; u_idx = u_idx[0]

subs = set()
for i in range(240):
    for j in range(240):
        if abs(R[i] @ R[j] + 1) > 1e-9: continue
        six = [R[i], -R[i], R[j], -R[j], R[i]+R[j], -(R[i]+R[j])]
        subs.add(frozenset(index[tuple(np.round(v, 6))] for v in six))
subs = sorted(subs, key=lambda s: sorted(s)); assert len(subs) == 1120
ours = frozenset(index[tuple(np.round(v, 6))]
                 for v in [r0, -r0, r1, -r1, r0+r1, -(r0+r1)])
mats = []
for sigma in itertools.permutations(range(3)):
    for swap in (0, 1):
        for eps in itertools.product([1, -1], repeat=4):
            M = np.zeros((8, 8), dtype=int)
            for a in range(3):
                M[sigma[a], a] = eps[a+1]; M[sigma[a]+4, a+4] = eps[a+1]
            if swap: M[7, 3] = eps[0]; M[3, 7] = eps[0]
            else: M[3, 3] = eps[0]; M[7, 7] = eps[0]
            mats.append(M)
assert len(mats) == 192
gperms = [np.array([index[tuple(np.round(v, 6))] for v in R @ M.T]) for M in mats]
sub_index = {s: i for i, s in enumerate(subs)}
rep_orbit = {frozenset(int(p[i]) for i in ours) for p in gperms}
assert len(rep_orbit) == 4
rep_idx = sorted(sub_index[s] for s in rep_orbit)

# blocks, 0-indexed: C={0,1,2} Phi={4,5,6} U={3,7}
BLOCKS = {"C": [0,1,2], "Phi": [4,5,6], "U": [3,7]}
UNIONS = {}
for r in (1, 2):
    for combo in itertools.combinations(BLOCKS, r):
        UNIONS["+".join(combo)] = sorted(sum((BLOCKS[c] for c in combo), []))
assert len(UNIONS) == 6

# ---- Crew 5958 body (new) ----
# T1 input accounting (exact)
from math import comb, log2
accounting = {
    "conditional_transversal_class_size": 2,          # 5940: C+U, Phi+U
    "conditional_bits": log2(2),
    "unconditional_5subsets_of_8": comb(8, 5),
    "unconditional_bits": log2(comb(8, 5)),
    "all_coordinate_subsets_nonempty_proper": 2**8 - 2,
    "all_subsets_bits": log2(2**8 - 2),
    "exact_direction_dof_in_S": 4,                    # S^4 inside C+U
    "exact_scale_dof": 1,
    "P_BC_constraints_maintained": 3,                 # g_Phi=0, codim 3
    "P_INIT_extra_continuous_inputs": ["mixing rate/timescale (when m grows)",
                                       "direction law (isotropy in S assumed)"],
}
print("T1 accounting:", json.dumps(accounting, indent=1))

# Scoring setup: D5 E4 via incidence; A2 E4 = 9*||Pi_plane g||^4 (5938 identity)
D5_inc = np.zeros((len(D5s), 240))
for a, S in enumerate(D5s):
    D5_inc[a, list(S)] = 1.0
A2_basis = []
for S in subs:
    X = R[list(S)]
    # two non-parallel roots
    i0 = 0
    i1 = next(k for k in range(1, 6) if abs(abs(X[0] @ X[k]) - 2) > 1e-9)
    Q, _ = np.linalg.qr(np.array([X[i0], X[i1]]).T)   # 8x2
    A2_basis.append(Q.T)                                # 2x8
A2_basis = np.array(A2_basis)                           # 1120x2x8
rep_mask = np.zeros(len(subs), bool); rep_mask[rep_idx] = True
base_joint = (1/27) * (4/1120)

def score_cell(S_cols, m, N, rng):
    cov_diag = np.full(8, m / 8.0)
    cov_diag[S_cols] += (1 - m) / 5.0
    g = rng.normal(size=(N, 8)) * np.sqrt(cov_diag)
    g /= np.linalg.norm(g, axis=1, keepdims=True)
    proj = g @ R.T                                       # Nx240
    d5 = (proj**4) @ D5_inc.T                            # Nx27
    d5_win = (d5[:, u_idx] > np.delete(d5, u_idx, axis=1).max(axis=1) + 1e-12)
    # chunked A2 plane projections
    a2 = np.empty((N, len(subs)))
    for s in range(0, N, 1000):
        gc = g[s:s+1000]
        p = np.einsum('aij,nj->nai', A2_basis, gc)       # n x 1120 x 2
        a2[s:s+1000] = 9.0 * (p**2).sum(axis=2)**2
    rep_best = a2[:, rep_mask].max(axis=1)
    other_best = a2[:, ~rep_mask].max(axis=1)
    a2_win = rep_best > other_best + 1e-12
    joint = d5_win & a2_win
    return {
        "m": m, "N": N,
        "D5_prob": float(d5_win.mean()), "D5_enrich": float(d5_win.mean() * 27),
        "A2_prob": float(a2_win.mean()), "A2_enrich": float(a2_win.mean() / (4/1120)),
        "joint_prob": float(joint.mean()), "joint_count": int(joint.sum()),
        "joint_enrich": float(joint.mean() / base_joint),
        "repA2_score_max": float(rep_best.max()),
        "block_energy_frac_mean": {b: float((g[:, c]**2).sum(axis=1).mean())
                                   for b, c in BLOCKS.items()},
    }

rng = np.random.default_rng(5958)
cells = {}
GRIDS = {"minority_CplusU": [0, 0.01, 0.02, 0.03, 0.05, 0.075, 0.1, 0.15, 0.2, 0.35, 0.5, 1.0],
         "majority_PhiplusU": [0, 0.05, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0]}
for name, cols in [("minority_CplusU", UNIONS["C+U"]), ("majority_PhiplusU", UNIONS["Phi+U"])]:
    cells[name] = []
    for m in GRIDS[name]:
        c = score_cell(cols, m, 16000, rng)
        cells[name].append(c)
        print(name, "m=%.2f D5 %.2fx A2 %.2fx joint %d %.2fx blocks %s" % (
            m, c["D5_enrich"], c["A2_enrich"], c["joint_count"], c["joint_enrich"],
            {k: round(v, 3) for k, v in c["block_energy_frac_mean"].items()}))

# T3 observable audit (textual, scope stated in prereg)
import glob, re
audit = {}
_d = os.path.dirname(os.path.abspath(__file__))
builds = [os.path.join(_d, "crew%d_build.md" % n) for n in range(5935, 5957)]
builds = [f for f in builds if os.path.exists(f)]
hits = {"no_mass_alpha_statements": 0, "observable_depends_on_bit": []}
for f in builds:
    t = open(f).read()
    hits["no_mass_alpha_statements"] += len(re.findall(
        r"[Nn]o (mass|hypercharge|alpha)[^.]*derived|derives no observable|"
        r"[Nn]one numeric", t))
    for line in t.splitlines():
        if re.search(r"(mass|alpha(?!=\d)|hypercharge|galax)", line, re.I) and \
           re.search(r"(C\+U|minority|support bit)", line) and \
           re.search(r"(=|predict|gives|yields|determines)", line, re.I) and \
           not re.search(r"\bno\b|\bnot\b|none|never", line, re.I):
            hits["observable_depends_on_bit"].append(
                os.path.basename(f) + ": " + line.strip()[:160])
audit["builds_scanned"] = [os.path.basename(f) for f in builds]
audit.update(hits)
for f in ["../CPQR-SOLVED.md", "STATUS.md"]:
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), f)
    t = open(p, errors="ignore").read()
    audit[f + " C+U hits"] = t.count("C+U")
    audit[f + " word5958 hits"] = len(re.findall(r"\b5958\b", t))
print("T3 audit:", json.dumps(audit, indent=1))

summary = {"crew": 5958, "date": "2026-12-23", "accounting": accounting,
           "cells": cells, "audit": audit,
           "ledger": "84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED "
                     "2 CONSTRUCTED), unchanged, not edited"}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "crew5958_summary.json")
json.dump(summary, open(out, "w"), indent=1)
print("wrote", out)
