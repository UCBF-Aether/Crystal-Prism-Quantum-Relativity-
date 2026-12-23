#!/usr/bin/env python3
"""Crew 5942 amplitude pinning. Geometry head reused verbatim 5941 (5918/5920/5935)."""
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
print("unique D5", u_idx, "rep A2 orbit", rep_idx)

def scores(G):
    """G: N x 8 unit. Return dict of (D5,A2) Q,F,H arrays."""
    pr2 = (G @ R.T) ** 2
    out = {}
    for name, idx in [("D5", D5_idx), ("A2", A2_idx)]:
        Q = np.empty((len(G), len(idx))); F = np.empty_like(Q); H = np.empty_like(Q)
        for s in range(0, len(G), 2000):
            v = pr2[s:s+2000]
            Q[s:s+2000] = v[:, idx].sum(axis=2)
            F[s:s+2000] = (v**2)[:, idx].sum(axis=2)
            H[s:s+2000] = (v**3)[:, idx].sum(axis=2)
        out[name] = (Q, F, H)
    return out

def strict(scores_arr, target):
    tmax = scores_arr[:, target].max(axis=1)
    mask = np.ones(scores_arr.shape[1], bool); mask[target] = False
    omax = scores_arr[:, mask].max(axis=1)
    return tmax > omax + 1e-9

def report(sc_d5, sc_a2):
    d = strict(sc_d5, [u_idx]); a = strict(sc_a2, rep_idx); j = d & a
    return {"D5_prob": float(d.mean()), "D5_enrich": float(d.mean()*27),
            "A2_prob": float(a.mean()), "A2_enrich": float(a.mean()*1120/4),
            "joint_prob": float(j.mean()), "joint_count": int(j.sum()),
            "joint_enrich_vs_indep_uniform": float(j.mean()/((1/27)*(4/1120)))}

# ---- Crew 5942 tests (prereg crew5942_prereg.md) ----
res = {"crew": 5942, "date": "2026-12-23", "unique_D5": int(u_idx), "rep_A2": rep_idx,
 "novelty_grep": {"CPQR-SOLVED.md": {"amplitude pin":0,"supersolid":0,"vortex core":13,"fixed density":1,"Crew 5942":0},
                  "STATUS.md": {"amplitude pin":0,"supersolid":8,"vortex core":10,"fixed density":0,"Crew 5942":0}}}
rng = np.random.default_rng(5942); N = 20000
Hh = rng.normal(size=(N,3)); Hh /= np.linalg.norm(Hh,axis=1,keepdims=True)
G_row = Hh @ P
CU = [0,1,2,3,7]
V = rng.normal(size=(N,5)); V /= np.linalg.norm(V,axis=1,keepdims=True)
G_cu = np.zeros((N,8)); G_cu[:,CU] = V
dists = {"rowP": scores(G_row), "CplusU": scores(G_cu)}
def ratio(num, den):
    return np.divide(num, den, out=np.zeros_like(num), where=den > 1e-14)

# T4 constants first (Pi needed in T1 grid)
c = 299792458.0; a0 = 1.043442e-10; t_age = 13.8e9*365.25*86400
Pi = a0*t_age/c
res["T4_cosmology"] = {"a0": a0, "t_age_s": t_age, "Pi_a0_tage_over_c": Pi,
  "c_over_2pi_tage": c/(2*math.pi*t_age),
  "drift_lambda_prop_t_cross_frac": {str(l): l/Pi for l in (0.134,0.286)},
  "drift_lambda_prop_inv_t_cross_frac": {str(l): Pi/l for l in (0.134,0.286)},
  "note": "lambda=Pi illustrative identity only; lambda=F(Pi) unspecified = free function"}

for dname, sc in dists.items():
    (Qd,Fd,Hd),(Qa,Fa,Ha) = sc["D5"], sc["A2"]
    out = {}
    # T1 common-x pin
    out["T1_common_x"] = {f"lambda={l}": report(Qd+l*Fd, Qa+l*Fa)
                          for l in (0.134, 0.286, 1.0, Pi)}
    out["T1_common_x"][f"lambda=Pi({Pi:.6f})"] = out["T1_common_x"].pop(f"lambda={Pi}")
    # T2b candidate-normalised density Qx=rho: B<0 max F/Q^2 ; B>0 min -> max -F/Q^2
    out["T2b_density_Qx_rho_Bneg_max_F_over_Q2"] = report(ratio(Fd,Qd**2), ratio(Fa,Qa**2))
    out["T2b_density_Qx_rho_Bpos_min_F_over_Q2"] = report(-ratio(Fd,Qd**2), -ratio(Fa,Qa**2))
    # extra normalised variants for class robustness: Fx^2=rho (quartic density), Hx^3=rho
    out["T2b_quartic_density_Fx2_rho"] = report(ratio(Qd,np.sqrt(np.maximum(Fd,1e-300))),
                                                ratio(Qa,np.sqrt(np.maximum(Fa,1e-300))))
    out["T2b_sextic_density_Hx3_rho_Bneg"] = report(ratio(Fd,Hd**(2/3)), ratio(Fa,Ha**(2/3)))
    # A2 constancy check: F/Q^2 for A2 (Q=6m2,F=9m4 -> 1/4)
    m2 = Qa/6.0; sel = m2 > 1e-9
    out["A2_F_over_Q2_mean_std"] = [float(ratio(Fa,Qa**2)[sel].mean()),
                                    float(ratio(Fa,Qa**2)[sel].std())]
    res[dname] = out
    print(dname, json.dumps(out, indent=1))

# T3 vortex core profile kappa(R), f=tanh(r/sqrt2), xi=1 units
kap = {}
r = np.linspace(0, 50, 2000001); f = np.tanh(r/math.sqrt(2))
for Rr in (1,2,3,5,10,50):
    m = r <= Rr
    i2 = np.trapz((f[m]**2)*r[m], r[m]); i4 = np.trapz((f[m]**4)*r[m], r[m])
    kap[str(Rr)] = {"kappa": float(i4/i2), "lambda_inf_required_2x": float(0.286/(i4/i2)),
                    "lambda_inf_required_1x": float(0.134/(i4/i2))}
res["T3_vortex_core"] = {"profile": "f=tanh(r/(sqrt2 xi))", "kappa_by_R_over_xi": kap,
  "core_centre_f": 0.0, "psi_inf_sq": "mu/g_int (mu = reservoir input, not in CPQR canon)"}
print("T3", json.dumps(kap, indent=1)); print("T4 Pi", Pi)


# T2d robustness (disclosed post-prereg, bars unchanged): background density
# constraint x(Q_S+Qb)=rho, A=B=-1,rho=1: score=Q/(Q+Qb)+F/(Q+Qb)^2
for dname, sc in dists.items():
    (Qd,Fd,Hd),(Qa,Fa,Ha) = sc["D5"], sc["A2"]
    res[dname]["T2d_background_density_Qb_scan"] = {
        str(qb): report(Qd/(Qd+qb)+Fd/(Qd+qb)**2, Qa/(Qa+qb)+Fa/(Qa+qb)**2)
        for qb in (0,1,3,10,30,100)}
    qu = Qd[:,u_idx]; ru = ratio(Fd,Qd**2)[:,u_idx]
    mask=np.ones(27,bool); mask[u_idx]=False
    ro = ratio(Fd,Qd**2)[:,mask].max(axis=1)
    res[dname]["T2b_unique_anatomy"] = {
      "Q_unique_mean_std_min_max":[float(qu.mean()),float(qu.std()),float(qu.min()),float(qu.max())],
      "F_over_Q2_unique_mean":[float(ru.mean())],
      "F_over_Q2_best_other_mean":[float(ro.mean())],
      "margin_ratio_median":float(np.median(ru/ro))}
    print(dname,"T2d",{k:round(v["D5_enrich"],2) for k,v in res[dname]["T2d_background_density_Qb_scan"].items()},
          res[dname]["T2b_unique_anatomy"])

# T2c/T5 audits (analytic, stated)
res["T2a_supersolid_common_density"] = "identical to T1 by construction; rho value = lambda input"
res["T2c_density_vs_gradient"] = ("stiffness pins rho, not |grad phi|=t; critical velocity "
  "bounds t<=t_c only, so lambda<=(B/A)t_c^2: an upper bound with free ratio, not a value; "
  "selecting window lambda>=0.286 is not implied by any bound")
res["T5_consequence"] = {"free_dimensionless_before": "lambda=(B/A)x (1 ratio) + sign(B) + support",
  "after_common_pin": "lambda value itself (pin must supply it in units of A/B)",
  "after_density_normalised": "0 free (rho cancels) but criterion F/Q^2",
  "after_vortex": "lambda_inf free, kappa<1 worsens requirement",
  "after_cosmology": "Pi supplied, lambda=F(Pi) free function",
  "mass_alpha_scale_number": None}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "crew5942_summary.json"), "w") as fh:
    json.dump(res, fh, indent=1)
print("DONE")
