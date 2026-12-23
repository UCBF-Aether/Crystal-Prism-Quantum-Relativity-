#!/usr/bin/env python3
"""Crew 5939: quartic from dynamics. Geometry reused 5918/5920/5936."""
import itertools, json, math, os
from collections import Counter
import numpy as np

out = {}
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
out["P_orthonormal_err"] = float(np.abs(P @ P.T - np.eye(3)).max())
radius = np.round(np.linalg.norm(R @ P.T, axis=1), 4)
shells = sorted(set(radius.tolist()))
r0 = np.array([1.,1,0,0,0,0,0,0]); r1 = np.array([-1.,0,1,0,0,0,0,0])
e6idx = list(np.where((np.abs(R@r0) < 1e-9) & (np.abs(R@r1) < 1e-9))[0])
assert len(e6idx) == 72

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
seen = {seed}; dq = [seed]
while dq:
    u = dq.pop()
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
out["unique_D5_index"] = int(u_idx)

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
gperms = [np.array([index[tuple(np.round(v, 6))] for v in R @ M.T]) for M in mats]
rep_orbit = {frozenset(int(p[i]) for i in ours) for p in gperms}
assert len(rep_orbit) == 4
sub_index = {s: i for i, s in enumerate(subs)}
rep_idx = sorted(sub_index[s] for s in rep_orbit)
out["rep_A2_indices"] = rep_idx

axis = np.array([1.,0,0]); face = np.array([1.,1,0])/math.sqrt(2)
diag = np.ones(3)/math.sqrt(3)
cands = {"axis": axis, "face": face, "diag": diag}
out["sum_h4"] = {k: float((v**4).sum()) for k, v in cands.items()}

# Q1/Q2 cubic Landau F4=(u+v*sum n^4)/4 on unit sphere, u=1
q2 = {}
for v in (-0.5, 0.0, 0.5):
    vals = {k: (1 + v*float((n**4).sum()))/4 for k, n in cands.items()}
    q2[str(v)] = {"vals": vals, "min": min(vals, key=vals.get)}
out["Q2_cubic_landau_u1"] = q2

# Q3 saturation: F4 axis-diag at fixed sum x=1, beta=1, gamma grid
q3 = {}
for gamma in (0.0, 0.5, 1.0, 1.5, 2.0):
    def F4(h):
        x = h**2
        return 0.5*(x**2).sum() + gamma*(x[0]*x[1]+x[0]*x[2]+x[1]*x[2])
    q3[str(gamma)] = {"F_axis": float(F4(axis)), "F_diag": float(F4(diag)),
                      "axis_minus_diag": float(F4(axis)-F4(diag)),
                      "formula_(beta-gamma)/3": (1-gamma)/3,
                      "coeff_sum_h4_(beta-gamma)/2": (1-gamma)/2}
out["Q3_saturation_beta1"] = q3

# Q4 Josephson: series + exact constrained values + concavity + basin
out["Q4_series_coeffs"] = {"h2": 0.5, "sum_h4": -1/24, "sum_h6": 1/720,
                           "quartic_over_quadratic": (-1/24)/0.5}
def FJ(h): return float((1-np.cos(h)).sum())
q4 = {}
for rho in (0.1, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, math.pi):
    vals = {k: FJ(rho*n) for k, n in cands.items()}
    q4[f"{rho:.4f}"] = {"vals": vals, "min": min(vals, key=vals.get),
                         "diag_minus_axis": vals["diag"]-vals["axis"]}
out["Q4_exact_fixed_norm"] = q4
# f'(x)=sin(sqrt x)/(2 sqrt x) decreasing on (0,pi^2]?
xs = np.linspace(1e-6, math.pi**2, 200001)
fp = np.sin(np.sqrt(xs))/(2*np.sqrt(xs))
out["Q4_fprime_max_increase"] = float(np.diff(fp).max())
out["Q4_fprime_at_0_limit"] = 0.5
out["Q4_fprime_at_pi2"] = float(fp[-1])
# sphere sampling rho=1: sampled min vs axis value
rng = np.random.default_rng(5939)
H = rng.normal(size=(200000, 3)); H /= np.linalg.norm(H, axis=1, keepdims=True)
vals = (1-np.cos(H)).sum(axis=1)
out["Q4_sphere_sample_min"] = float(vals.min())
out["Q4_axis_value_rho1"] = FJ(axis)
out["Q4_sample_frac_below_axis"] = float((vals < FJ(axis)-1e-12).mean())
# projected gradient descent on sphere rho=1, 1000 ICs
H = rng.normal(size=(1000, 3)); H /= np.linalg.norm(H, axis=1, keepdims=True)
for _ in range(3000):
    grad = np.sin(H)
    grad -= (grad*H).sum(axis=1, keepdims=True)*H
    H -= 0.05*grad
    H /= np.linalg.norm(H, axis=1, keepdims=True)
axdist = 1 - np.abs(H).max(axis=1)   # 0 iff on an axis
out["Q4_descent_axis_frac_tol1e-6"] = float((axdist < 1e-6).mean())
out["Q4_descent_max_axisdist"] = float(axdist.max())
out["Q4_unconstrained_min_at_zero"] = FJ(np.zeros(3))

# Q6 continuum depletion series: F/rho0 = v^2/2 - v^4/(4 vc^2), vc=1
out["Q6_series"] = {"v2": 0.5, "v4_isotropic": -0.25, "anisotropy_coeff": 0.0}

# Q5 root-channel Josephson coupling
D5_ind = np.zeros((27, 240)); A2_ind = np.zeros((1120, 240))
for i, S in enumerate(D5s): D5_ind[i, list(S)] = 1
for i, S in enumerate(subs): A2_ind[i, list(S)] = 1
out["Q5_series"] = {"E2_coeff_in_F": 0.5, "E4_coeff_in_F": -1/24,
                    "E6_coeff_in_F": 1/720}
q5_axes = {}
for a in range(3):
    g = P[a]  # unit, h = e_a
    c = 1 - np.cos(R @ g)
    sD = D5_ind @ c; sA = A2_ind @ c
    for label, s, tgt in (("D5", sD, [u_idx]), ("A2", sA, rep_idx)):
        for sign in ("min", "max"):
            best = s.min() if sign == "min" else s.max()
            winners = np.where(np.abs(s-best) < 1e-9)[0].tolist()
            q5_axes[f"axis{a}_{label}_{sign}"] = {
                "winners": winners, "target_wins": bool(set(tgt) <= set(winners)),
                "target_best_val": float(s[tgt].min() if sign=="min" else s[tgt].max()),
                "best_val": float(best), "n_winners": len(winners)}
out["Q5_at_axes"] = q5_axes
# row(P) MC, both signs, tie-aware strict wins
N = 20000
H = rng.normal(size=(N, 3)); H /= np.linalg.norm(H, axis=1, keepdims=True)
G = H @ P                       # N x 8, unit g in row(P)
C = 1 - np.cos(G @ R.T)         # N x 240
sD = C @ D5_ind.T; sA = C @ A2_ind.T
def strict_win(s, targets, sign):
    t = s[:, targets].min(axis=1) if sign == "min" else s[:, targets].max(axis=1)
    mask = np.ones(s.shape[1], bool); mask[targets] = False
    other = s[:, mask].min(axis=1) if sign == "min" else s[:, mask].max(axis=1)
    # strict: target set beats all non-targets; for orbit also need all
    # target members tied at the winning value
    tt = s[:, targets]
    tied = (np.abs(tt - t[:, None]) < 1e-9).all(axis=1)
    beats = (t < other - 1e-9) if sign == "min" else (t > other + 1e-9)
    return float((tied & beats).mean()), int((tied & beats).sum())
q5mc = {}
for sign in ("min", "max"):
    pD, nD = strict_win(sD, [u_idx], sign)
    pA, nA = strict_win(sA, rep_idx, sign)
    q5mc[sign] = {"uniqueD5_prob": pD, "uniqueD5_n": nD,
                  "uniqueD5_enrichment_vs_1/27": pD*27,
                  "repA2_prob": pA, "repA2_n": nA,
                  "repA2_enrichment_vs_4/1120": pA/(4/1120)}
out["Q5_rowP_MC_N20000_seed5939"] = q5mc
# control: E4 score at axes (5936, credited) unique D5 winner?
ctrl = {}
for a in range(3):
    s = D5_ind @ (R @ P[a])**4
    ctrl[f"axis{a}"] = {"winner": int(s.argmax()),
                        "unique_val": float(s[u_idx]),
                        "best_other": float(np.delete(s, u_idx).max())}
out["control_E4_at_axes"] = ctrl

print(json.dumps(out, indent=1))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "crew5939_summary.json"), "w") as f:
    json.dump(out, f, indent=1)
print("exit 0")
