#!/usr/bin/env python3
"""Crew 5944 SIGN/BIT. Geometry head reused from crew5941_check.py (5918/5920/5935).
M1 leakage Gamma_i=2w_i-1 history; M2 per-coordinate saturation minima
g_i^2=(1-2w_i)_+/(2s); M3 A>0 fixed BC sign forcing + relaxed winner vs
kappa; M4 consequence ratios. Prereg crew5944_prereg.md."""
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

rng = np.random.default_rng(5944); N = 20000
res = {"N": N, "seed": 5944, "unique_D5": int(u_idx), "rep_A2": rep_idx}
w = np.sum(P**2, axis=0)  # ||P e_i||^2
res["w"] = w.tolist(); res["Gamma_2w_minus_1"] = (2*w-1).tolist()
print("w", np.round(w,6), "Gamma", np.round(2*w-1,6))
CU = [0,1,2,3,7]

# M1 linear leakage history from isotropic R8 initial direction
G0 = rng.normal(size=(N,8)); G0 /= np.linalg.norm(G0,axis=1,keepdims=True)
m1 = {}
for t in [0,0.25,0.5,1,1.5,2,3,5,10]:
    G = G0*np.exp(-(2*w-1)*t); G /= np.linalg.norm(G,axis=1,keepdims=True)
    sc = scores(G); r = report(sc["D5"][1], sc["A2"][1])
    r["mean_energy_frac"] = (G**2).mean(axis=0).tolist()
    m1[f"t={t}"] = r; print("M1 t",t,"D5x",round(r["D5_enrich"],3),
          "A2x",round(r["A2_enrich"],3),"jointx",round(r["joint_enrich_vs_indep_uniform"],2),
          "Efrac C/Phi/U", [round(float((G**2)[:,idx].sum(axis=1).mean()),3)
                            for idx in ([0,1,2],[4,5,6],[3,7])])
res["M1_leakage_history"] = m1

# M2 per-coordinate saturation minima: amplitudes^2 prop (1-2w)_+
amp2 = np.maximum(0.0, 1-2*w); amp = np.sqrt(amp2)
res["M2_amp2_profile"] = amp2.tolist()
print("M2 amp2", np.round(amp2,6), "support", [i for i in range(8) if amp2[i]>0])
# discrete sign minima (32), exact scores
signs = np.array(list(itertools.product([1.,-1.], repeat=5)))
Gmin = np.zeros((32,8)); Gmin[:,CU] = signs*amp[CU]
Gmin /= np.linalg.norm(Gmin,axis=1,keepdims=True)
sc = scores(Gmin); r = report(sc["D5"][1], sc["A2"][1])
Fd, Fa = sc["D5"][1], sc["A2"][1]
r["unique_D5_F_range"] = [float(Fd[:,u_idx].min()), float(Fd[:,u_idx].max())]
r["D5_winner_counts"] = Counter(np.argmax(Fd,axis=1).tolist()).most_common(5)
r["rep_A2_F_range"] = [float(Fa[:,rep_idx].max(axis=1).min()),
                        float(Fa[:,rep_idx].max(axis=1).max())]
r["A2_winner_counts_top"] = Counter(np.argmax(Fa,axis=1).tolist()).most_common(5)
res["M2_discrete_minima"] = r; print("M2 discrete", json.dumps(r,default=str))
# anisotropic Gaussian, variances prop amp2 (fluctuating direction)
G = rng.normal(size=(N,8))*amp; G /= np.linalg.norm(G,axis=1,keepdims=True)
sc = scores(G); r = report(sc["D5"][1], sc["A2"][1])
res["M2_gaussian_amp2"] = r; print("M2 gauss", r)
# variants: variances prop amp2^2 (sharper), prop sqrt(amp2) (softer) - robustness
for lab, prof in [("amp2_squared", amp2**2), ("sqrt_amp2", np.sqrt(amp2))]:
    G = rng.normal(size=(N,8))*np.sqrt(prof); G /= np.linalg.norm(G,axis=1,keepdims=True)
    sc = scores(G); r = report(sc["D5"][1], sc["A2"][1])
    res[f"M2_gaussian_{lab}"] = r; print("M2", lab, r)
# isotropic-quartic control: minima = ker(P); verify eig of (2P^TP-I)
ev = np.linalg.eigvalsh(2*P.T@P - np.eye(8))
res["M2_isotropic_control_eigs_2PtP_minus_I"] = ev.tolist()
print("M2 iso control eigs", np.round(ev,6))

# M3 A>0 fixed: sign table for nontrivial minimum existence (analytic scan)
# E(x)=A Q x + B F x^2 + C H x^3, x>=0, Q,F,H>0 (use Q=F=H=1 wlog signs)
tab = {}
for A in (1,-1):
  for B in (1,-1):
    for C in (1,0,-1):
        xs = np.linspace(0,50,200001); E = A*xs + B*xs**2 + C*xs**3
        bounded = not (C<0 or (C==0 and B<0))
        nontrivial = bool(bounded and E.min() < -1e-9 and xs[E.argmin()]>1e-6)
        tab[f"A{'+' if A>0 else '-'}B{'+' if B>0 else '-'}C{C:+d}"] = \
            {"bounded_below": bool(bounded), "nontrivial_global_min": nontrivial}
res["M3_sign_table_QFH1"] = tab; print("M3 table", json.dumps(tab))
# relaxed winner at A>0,B=-b,C=c: E*=min_x x(AQ-bFx+cHx^2); scan alpha=A/(b^2/c)
# set b=c=1, A=alpha. Winner = argmin E* (most negative; 0 if none)
def relaxed_report(G, alphas):
    sc = scores(G); (Qd,Fd,Hd),(Qa,Fa,Ha) = sc["D5"], sc["A2"]
    out = {}
    for alpha in alphas:
        def estar(Q,F,H):
            # stationary: alpha*Q -2F x +3H x^2=0
            disc = 4*F**2 - 12*alpha*Q*H
            x = np.where(disc>0, (2*F+np.sqrt(np.maximum(disc,0)))/(6*np.maximum(H,1e-300)), 0.0)
            E = x*(alpha*Q - F*x + H*x**2)
            return np.minimum(E, 0.0)
        Ed, Ea = estar(Qd,Fd,Hd), estar(Qa,Fa,Ha)
        # winner = strict argmin with E*<0
        r = report(-Ed, -Ea); out[f"alpha={alpha}"] = r
        print("M3 alpha",alpha,"D5x",round(r["D5_enrich"],3),"A2x",
              round(r["A2_enrich"],3),"jointx",round(r["joint_enrich_vs_indep_uniform"],2))
    return out
V = rng.normal(size=(N,5)); V/=np.linalg.norm(V,axis=1,keepdims=True)
Gcu = np.zeros((N,8)); Gcu[:,CU]=V
Hh = rng.normal(size=(N,3)); Hh/=np.linalg.norm(Hh,axis=1,keepdims=True)
Grow = Hh@P
alphas = [0.0,0.01,0.03,0.1,0.2,0.3,0.5,1.0]
print("M3 C+U:"); res["M3_relaxed_CplusU"] = relaxed_report(Gcu, alphas)
print("M3 rowP:"); res["M3_relaxed_rowP"] = relaxed_report(Grow, alphas)
# M3 on M2-derived Gaussian direction (bit+sign both granted via mechanisms)
G = rng.normal(size=(N,8))*amp; G/=np.linalg.norm(G,axis=1,keepdims=True)
print("M3 M2-direction:"); res["M3_relaxed_M2dir"] = relaxed_report(G, alphas)

# M4 consequence ratios at discrete minima (no mapping claimed)
Fd_u = Fd[:,u_idx]; Fa_rep = Fa[:,rep_idx].max(axis=1)
res["M4_ratios_at_minima"] = {
  "F_D5_over_F_A2rep_range": [float((Fd_u/Fa_rep).min()), float((Fd_u/Fa_rep).max())],
  "amp_U_over_amp_C": float(amp[3]/amp[0]),
  "amp2_U_over_amp2_C": float(amp2[3]/amp2[0])}
print("M4", res["M4_ratios_at_minima"])
json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
          "crew5944_summary.json"),"w"), indent=1, default=str)
print("DONE")
