#!/usr/bin/env python3
"""Crew 5952 B<0 + E2 cancellation together: Josephson stability-boundary
operating point. Geometry head (next ~90 lines) reused verbatim from
crew5941_check.py (5918/5920/5935 geometry); body below prereg
crew5952_prereg.md. E_S=sum_r f(g.r), minimise, |g|=t.
f=-E1 cos x -E2 cos2x: A=(E1+4E2)/2, B=-(E1+16E2)/24, C=(E1+64E2)/720.
"""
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
# representative E6 projected positions (35-position check, 5919)
e6pos = len({tuple(np.round(p, 6)) for p in proj[e6idx]})
assert e6pos == 35, e6pos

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
rep_self = sub_index[ours]

D5_idx = np.array([sorted(S) for S in D5s])
A2_idx = np.array([sorted(S) for S in subs])

# ---- Crew 5952 body (prereg crew5952_prereg.md) ----
from fractions import Fraction as Fr
res = {"crew": 5952, "N": 20000, "seed": 5952,
       "unique_D5": int(u_idx), "rep_A2": [int(i) for i in rep_idx]}

def coeffs(E1, E2):
    return ((E1 + 4*E2)/2, -(E1 + 16*E2)/24, (E1 + 64*E2)/720)

# T1 exact fractions + stability classification
t1 = {}
for lab, (E1, E2) in {"stable_critical_E1=+1_E2=-1/4": (Fr(1), Fr(-1,4)),
                      "signflipped_E1=-1_E2=+1/4": (Fr(-1), Fr(1,4)),
                      "plain_Josephson_E1=1_E2=0": (Fr(1), Fr(0))}.items():
    A, B, C = coeffs(E1, E2)
    t1[lab] = {"A": str(A), "B": str(B), "C": str(C),
               "f0": str(-E1-E2)}
# grid: A=0 line E1=-4E2, B sign vs f''(0)=2A stability / local min test
grid = []
for E2 in np.linspace(-2, 2, 81):
    if abs(E2) < 1e-9: continue
    E1 = -4*E2; A, B, C = coeffs(E1, E2)
    th = np.linspace(-0.3, 0.3, 601)
    f = -E1*np.cos(th) - E2*np.cos(2*th)
    grid.append({"E2": float(E2), "A": float(A), "B": float(B),
                 "theta0_local_min": bool(f[300] <= f.min() + 1e-12),
                 "theta0_local_max": bool(f[300] >= f.max() - 1e-12)})
t1["A0_line_grid"] = {
    "n": len(grid),
    "B_negative_and_local_min": sum(1 for g in grid if g["B"] < 0 and g["theta0_local_min"]),
    "B_negative_and_local_max": sum(1 for g in grid if g["B"] < 0 and g["theta0_local_max"]),
    "B_positive_and_local_min": sum(1 for g in grid if g["B"] > 0 and g["theta0_local_min"]),
    "max_abs_A": max(abs(g["A"]) for g in grid)}
# f* extrema: f=cos-(1/4)cos2, f' = sin th (cos th -1)
th = np.linspace(0, 2*np.pi, 2000001)
fstar = np.cos(th) - 0.25*np.cos(2*th)
fstable = -np.cos(th) + 0.25*np.cos(2*th)
t1["fstar"] = {"f_at_0": 0.75, "f_at_pi": -1.25,
               "grid_min": float(fstar.min()), "grid_max": float(fstar.max()),
               "argmin_deg": float(np.degrees(th[np.argmin(fstar)])),
               "barrier_pi_to_0": 2.0,
               "barrier_pi_to_0": 2.0}
# series check properly on small theta
ts = np.linspace(-0.5, 0.5, 2001)
t1["fstar"]["series_err_A0_B-1/8_C1/48_max_abs_t<=0.5"] = float(np.max(np.abs(
    (np.cos(ts)-0.25*np.cos(2*ts)) - (0.75 - ts**4/8 + ts**6/48))))
t1["fstar"]["series_err_with_x8_term"] = float(np.max(np.abs(
    (np.cos(ts)-0.25*np.cos(2*ts))
    - (0.75 - ts**4/8 + ts**6/48 - ts**8/640))))
# x^8 coeff check: -(E1+256E2)/40320 with E1=-1,E2=1/4 -> -(63)/40320=-1/640
t1["fstar"]["x8_coeff_exact"] = str(-(Fr(-1)+256*Fr(1,4))/40320)
t1["fstable"] = {"f_at_0": -0.75, "grid_min": float(fstable.min()),
                 "grid_max": float(fstable.max())}
res["T1"] = t1; print("T1", json.dumps(t1, indent=1))

# MC setup
rng = np.random.default_rng(5952); N = 20000
Hh = rng.normal(size=(N, 3)); Hh /= np.linalg.norm(Hh, axis=1, keepdims=True)
G_row = Hh @ P
CU = [0, 1, 2, 3, 7]
V = rng.normal(size=(N, 5)); V /= np.linalg.norm(V, axis=1, keepdims=True)
G_cu = np.zeros((N, 8)); G_cu[:, CU] = V

def cand_scores(G, func):
    """func(X) elementwise on X=g.r (N x 240); return D5,A2 sums."""
    X = G @ R.T; Y = func(X)
    return Y[:, D5_idx].sum(axis=2), Y[:, A2_idx].sum(axis=2)

def report_min(sd, sa):
    # strict minimise
    def strict_min(S, targets):
        t = S[:, targets].min(axis=1)
        mask = np.ones(S.shape[1], bool); mask[targets] = False
        return t < S[:, mask].min(axis=1) - 1e-9
    d = strict_min(sd, [u_idx]); a = strict_min(sa, rep_idx); j = d & a
    return {"D5_prob": float(d.mean()), "D5_enrich": float(d.mean()*27),
            "D5_count": int(d.sum()),
            "A2_prob": float(a.mean()), "A2_enrich": float(a.mean()*1120/4),
            "A2_count": int(a.sum()),
            "joint_prob": float(j.mean()), "joint_count": int(j.sum()),
            "joint_enrich_vs_indep_uniform":
                float(j.mean()/((1/27)*(4/1120)))}

def report_max(sd, sa):
    return report_min(-sd, -sa)

# T2 together form + controls
t2 = {}
for dname, G in [("rowP", G_row), ("CplusU", G_cu)]:
    cell = {}
    for t in [0.5, 1.0, 1.5, 2.0]:
        sd, sa = cand_scores(t*G, lambda x: np.cos(x) - 0.25*np.cos(2*x))
        cell[f"fstar_min_t{t}"] = report_min(sd, sa)
    sd, sa = cand_scores(G, lambda x: -np.cos(x) + 0.25*np.cos(2*x))
    cell["stable_critical_min_t1"] = report_min(sd, sa)
    sd, sa = cand_scores(G, lambda x: 1 - np.cos(x))
    cell["plain_Josephson_min_t1"] = report_min(sd, sa)
    cell["plain_Josephson_max_t1"] = report_max(sd, sa)
    sd, sa = cand_scores(G, lambda x: x**4)
    cell["pure_E4_max_t1"] = report_max(sd, sa)
    t2[dname] = cell; print("T2", dname, json.dumps(cell, indent=1))
res["T2"] = t2

# T3 detuning rowP t=1
t3 = {}
for delta in [-0.5, -0.1, -0.02, 0.0, 0.02, 0.1, 0.5, 1.0]:
    E1, E2 = -1 + delta, 0.25
    A, B, C = coeffs(E1, E2)
    sd, sa = cand_scores(G_row, lambda x, E1=E1: -E1*np.cos(x) - 0.25*np.cos(2*x))
    r = report_min(sd, sa); r.update({"A": A, "B": B, "C": C,
        "absB_over_A": (abs(B/A) if A != 0 else None)})
    t3[str(delta)] = r; print("T3 delta", delta, json.dumps(r))
res["T3_detuning_rowP"] = t3

# T4 spinodal washboard
# G(th)=-cos th - j th, j=1, th*=pi/2: G(th*+u)+pi/2 = sin u - u
u = np.linspace(-0.5, 0.5, 2001)
t4 = {"spinodal_series_err_cubic": float(np.max(np.abs(
        (np.sin(u)-u) - (-u**3/6 + u**5/120)))),
      "curvature_at_spinodal": float(np.cos(np.pi/2)),
      "pair_cancellation_max_abs": float(np.max(np.abs(
        (np.sin(u)-u) + (np.sin(-u)+u))))}
for dname, G in [("rowP", G_row), ("CplusU", G_cu)]:
    sd, sa = cand_scores(G, lambda x: np.abs(x)**3)
    t4[dname + "_absx3_max"] = report_max(sd, sa)
    sd, sa = cand_scores(G, lambda x: np.abs(x)**3)
    t4[dname + "_absx3_min"] = report_min(sd, sa)
res["T4_spinodal"] = t4; print("T4", json.dumps(t4, indent=1))

# T5 barrier / ground-state reading: expand f* around pi
# f*(pi+u) = -cos u - (1/4)cos2u ; A_pi = 1/2+1/2 = 1, B_pi=-( -1? ) compute:
# -cos u = -1+u2/2-u4/24; -(1/4)cos2u=-1/4+u2/2-u4/6... sum B=-5/24? check series
ts = np.linspace(-0.5, 0.5, 2001)
fpi = -np.cos(ts) - 0.25*np.cos(2*ts)
t5 = {"A_at_pi": 1.0, "B_at_pi_series_fit": None,
      "series_err_A1_B-5/24_C?": float(np.max(np.abs(
          fpi - (-1.25 + ts**2 - 5*ts**4/24 + 17*ts**6/720))))}
sd, sa = cand_scores(G_row, lambda x: np.cos(x+np.pi) - 0.25*np.cos(2*(x+np.pi)))
t5["rowP_min_fstar_shifted_pi"] = report_min(sd, sa)
res["T5_barrier"] = t5; print("T5", json.dumps(t5, indent=1))

res["grade_inputs"] = {
  "fstar_rowP_t1_D5_enrich": t2["rowP"]["fstar_min_t1.0"]["D5_enrich"],
  "fstar_rowP_t1_A2_enrich": t2["rowP"]["fstar_min_t1.0"]["A2_enrich"],
  "fstar_rowP_t1_joint_enrich": t2["rowP"]["fstar_min_t1.0"]["joint_enrich_vs_indep_uniform"],
  "stable_critical_rowP_D5_enrich": t2["rowP"]["stable_critical_min_t1"]["D5_enrich"],
  "absx3_rowP_D5_enrich": t4["rowP_absx3_max"]["D5_enrich"]}
print("GRADE_INPUTS", json.dumps(res["grade_inputs"], indent=1))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "crew5952_summary.json")
with open(out, "w") as fh:
    json.dump(res, fh, indent=1)
print("wrote", out)
