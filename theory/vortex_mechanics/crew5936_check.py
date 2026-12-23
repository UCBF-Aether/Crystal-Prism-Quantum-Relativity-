#!/usr/bin/env python3
"""Crew 5936: direction selection by dynamics/history/arrow.
Geometry reused from Crew 5918/5920 constructions (credited in prereg).
Writes crew5936_summary.json beside itself."""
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

# --- 27 D5s (Crew 5920 method) ---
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
perms_e6 = []
for i in e6idx:
    r = R[i]
    perms_e6.append(np.array([index[tuple(np.round(v-(v@r)*r, 6))] for v in R]))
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

# --- 1120 A2s + representative orbit under G (Crew 5918) ---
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
rep_orbit = {frozenset(int(p[i]) for i in ours) for p in gperms}
assert len(rep_orbit) == 4
sub_index = {s: i for i, s in enumerate(subs)}
rep_idx = sorted(sub_index[s] for s in rep_orbit)
rep_self = sub_index[ours]

# --- bases / index arrays ---
def span_basis(S, k):
    _, _, Vt = np.linalg.svd(R[list(S)])
    return Vt[:k]                      # k x 8 orthonormal rows
D5_basis = np.array([span_basis(S, 5) for S in D5s])      # 27x5x8
A2_basis = np.array([span_basis(S, 2) for S in subs])     # 1120x2x8
D5_idx = np.array([sorted(S) for S in D5s])                # 27x40
A2_idx = np.array([sorted(S) for S in subs])               # 1120x6

def scores_E2(G, basis, c):
    # G: n x 8 unit rows -> n x nsets, c*||Pi_S g||^2  (maximise; E2=-score)
    X = np.einsum('nd,skd->nsk', G, basis)
    return c * np.einsum('nsk,nsk->ns', X, X)
def scores_E4(G, idxarr):
    # sum_{r in S} (g.r)^4  (maximise; E4=-score), chunked
    out = []
    for s in range(0, len(G), 500):
        pr = G[s:s+500] @ R.T                       # n x 240
        out.append(np.einsum('nsm,nsm->ns', pr[:, idxarr]**2, pr[:, idxarr]**2))
    return np.vstack(out)

# Crew 5936 body (geometry header above reused from Crew 5935/5918/5920).
import time
t0 = time.time()
rng = np.random.default_rng(5936)
rho = np.linalg.norm(proj, axis=1)          # shell radius per root
M5 = np.zeros((240, 27))
for j in range(27): M5[D5_idx[j], j] = 1
MA = np.zeros((240, 1120))
for j in range(1120): MA[A2_idx[j], j] = 1
assert M5.sum() == 27*40 and MA.sum() == 1120*6

def wilson(k, n, z=1.959964):
    if n == 0: return [None, None]
    p = k/n; den = 1+z*z/n; c = (p+z*z/(2*n))/den
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return [c-h, c+h]

def e4_scores(G, M): return (G @ R.T)**4 @ M
def winners_of(g):
    out = {}
    for label, sc, tgt in [("D5_E4", e4_scores(g[None], M5)[0], [u_idx]),
                           ("D5_E2", scores_E2(g[None], D5_basis, 16.)[0], [u_idx]),
                           ("A2_E4", e4_scores(g[None], MA)[0], rep_idx),
                           ("A2_E2", scores_E2(g[None], A2_basis, 6.)[0], rep_idx)]:
        ws = [int(i) for i in np.where(sc > sc.max()-1e-9)[0]]
        out[label] = {"winner_set_size": len(ws), "winners_head": ws[:8],
                      "target_selected": ws == tgt,
                      "target_in_winners": any(t in ws for t in tgt)}
    return out

# G fixes unique D5? (symmetry-orbit selection would then fix target)
g_fixes_unique = all(frozenset(int(p[i]) for i in D5s[u_idx]) == D5s[u_idx]
                     for p in gperms)

# ---------- D1/D2 potentials ----------
def root_pot(k, w=None):
    def f(G):
        pr = G @ R.T
        return (pr**(2*k)) @ (np.ones(240) if w is None else w)
    def gr(G):
        pr = G @ R.T
        coef = pr**(2*k-1) * (1 if w is None else w)
        return 2*k * coef @ R
    return f, gr
def proj_pot(p):
    def f(G): return np.sum(np.abs(G @ P.T)**p, axis=1)
    def gr(G):
        x = G @ P.T
        return p * (np.sign(x)*np.abs(x)**(p-1)) @ P
    return f, gr
pots = {"V2_rootsum": root_pot(1), "V4_rootsum": root_pot(2),
        "V6_rootsum": root_pot(3), "V8_rootsum": root_pot(4),
        "shell_rho2_quartic": root_pot(2, rho**2),
        "shell_rho4_quartic": root_pot(2, rho**4),
        "proj_quartic": proj_pot(4), "proj_quadratic": proj_pot(2)}

def optimise(f, gr, G0, sign, steps=250):
    G = G0.copy()
    for t in range(steps):
        grad = sign * gr(G)
        grad -= np.sum(grad*G, axis=1, keepdims=True) * G
        nrm = np.linalg.norm(grad, axis=1, keepdims=True)
        step = 0.08 * (0.5 ** (t/150))          # decaying angular step
        # guard: normalising ~1e-14 noise gradients (isotropic potentials)
        # random-walks endpoints and biases them; no gradient = no motion
        move = (nrm > 1e-9).astype(float)
        G = G + step * move * grad/np.maximum(nrm, 1e-300)
        G /= np.linalg.norm(G, axis=1, keepdims=True)
    return G

def cluster(G, tol=0.9995):
    reps, assign = [], np.full(len(G), -1)
    for i, g in enumerate(G):
        if reps:
            sims = np.abs(np.array(reps) @ g)
            j = int(np.argmax(sims))
            if sims[j] > tol: assign[i] = j; continue
        reps.append(g); assign[i] = len(reps)-1
    return reps, assign

Gsample = rng.normal(size=(20000, 8)); Gsample /= np.linalg.norm(Gsample, axis=1, keepdims=True)
d12 = {}
for name, (f, gr) in pots.items():
    vals = f(Gsample)
    entry = {"sample_mean": float(vals.mean()),
             "anisotropy_maxmin_over_mean": float((vals.max()-vals.min())/abs(vals.mean())),
             "rel_std": float(vals.std()/abs(vals.mean()))}
    for sname, sign in (("max", +1), ("min", -1)):
        G0 = rng.normal(size=(1000, 8)); G0 /= np.linalg.norm(G0, axis=1, keepdims=True)
        Gend = optimise(f, gr, G0, sign)
        vend = f(Gend)
        reps, assign = cluster(Gend)
        sizes = np.bincount(assign, minlength=len(reps))
        order = np.argsort(-sizes)
        # basin-weighted target selection at endpoints
        d5e4 = e4_scores(Gend, M5); d5e2 = scores_E2(Gend, D5_basis, 16.)
        a2e4 = e4_scores(Gend, MA)
        def strict_target(sc, tgt):
            top = sc.max(axis=1); tie = sc > (top-1e-9)[:, None]
            return float(np.mean((tie.sum(axis=1) == len(tgt)) &
                                 (tie[:, tgt].sum(axis=1) == len(tgt))))
        clusters = []
        for j in order[:6]:
            clusters.append({"basin_frac": float(sizes[j]/len(Gend)),
                             "value": float(f(reps[j][None])[0]),
                             "rep_g": [round(float(x), 4) for x in reps[j]],
                             "winners": winners_of(reps[j])})
        entry[sname] = {
            "endpoint_value_best": float(vend.max() if sign > 0 else vend.min()),
            "endpoint_value_median": float(np.median(vend)),
            "n_clusters": len(reps),
            "largest_basin_frac": float(sizes.max()/len(Gend)),
            "basin_frac_D5E4_unique_strict": strict_target(d5e4, [u_idx]),
            "basin_frac_D5E2_unique_strict": strict_target(d5e2, [u_idx]),
            "basin_frac_A2E4_orbit_exact": strict_target(a2e4, rep_idx),
            "top_clusters": clusters}
    d12[name] = entry
    print(name, "aniso", round(entry["anisotropy_maxmin_over_mean"], 6),
          "max basin D5E4", round(entry["max"]["basin_frac_D5E4_unique_strict"], 4),
          "min basin D5E4", round(entry["min"]["basin_frac_D5E4_unique_strict"], 4),
          "clusters", entry["max"]["n_clusters"], entry["min"]["n_clusters"], flush=True)

# ---------- D3 co-evolution ----------
_, _, VtP = np.linalg.svd(P); ker_basis = VtP[3:]
def sample_g(dist, n, rng):
    if dist == "R8": G = rng.normal(size=(n, 8))
    elif dist == "rowP": G = rng.normal(size=(n, 3)) @ P
    else: G = rng.normal(size=(n, 5)) @ ker_basis
    return G/np.linalg.norm(G, axis=1, keepdims=True)

def coevolve(form, dist, delta, n, iters, M, basis, c, target):
    G = sample_g(dist, n, rng)
    def all_scores(G):
        return e4_scores(G, M) if form == "E4" else scores_E2(G, basis, c)
    inc = np.argmax(all_scores(G), axis=1); switches = np.zeros(n, int)
    last_switch = np.full(n, -1)
    for t in range(iters):
        sc = all_scores(G); chal = np.argmax(sc, axis=1)
        rows = np.arange(n)
        move = (chal != inc) & (sc[rows, chal] > sc[rows, inc]*(1+delta+1e-12))
        inc = np.where(move, chal, inc); switches += move
        last_switch = np.where(move, t, last_switch)
        pr = G @ R.T
        coef = (4*pr**3 if form == "E4" else 2*pr) * M[:, inc].T
        grad = coef @ R
        grad -= np.sum(grad*G, axis=1, keepdims=True)*G
        nrm = np.linalg.norm(grad, axis=1, keepdims=True)
        step = 0.05*(0.5**(t/200))
        G = G + step*grad/np.maximum(nrm, 1e-300)
        G /= np.linalg.norm(G, axis=1, keepdims=True)
    k = int(np.sum(np.isin(inc, target)))
    return {"n": n, "target_final_frac": k/n, "wilson95": wilson(k, n),
            "distinct_final": int(len(set(inc.tolist()))),
            "mean_switches": float(switches.mean()),
            "frac_no_switch_last100": float(np.mean(last_switch < iters-100)),
            "top_final_share": float(np.bincount(inc).max()/n)}

d3 = {}
for form in ("E2", "E4"):
    for dist in ("R8", "rowP"):
        for delta in (0.0, 0.05):
            key = f"D5/{form}/{dist}/delta{delta}"
            d3[key] = coevolve(form, dist, delta, 2000, 500, M5, D5_basis, 16., [u_idx])
            print(key, round(d3[key]["target_final_frac"], 4),
                  "distinct", d3[key]["distinct_final"], flush=True)
for form in ("E2", "E4"):
    for dist in ("R8", "rowP"):
        key = f"A2/{form}/{dist}/delta0.05"
        d3[key] = coevolve(form, dist, 0.05, 1000, 300, MA, A2_basis, 6., rep_idx)
        print(key, round(d3[key]["target_final_frac"], 4),
              "distinct", d3[key]["distinct_final"], flush=True)

# ---------- D4 arrow-as-sweep ----------
d4 = {}
for dist in ("R8", "rowP", "kerP"):
    G = sample_g(dist, 20000, rng)
    s2 = scores_E2(G, D5_basis, 16.); s4 = e4_scores(G, M5)
    s2n = s2/s2.max(axis=1, keepdims=True); s4n = s4/s4.max(axis=1, keepdims=True)
    def static_frac(sc):
        top = sc.max(axis=1); tie = sc > (top-1e-9)[:, None]
        return float(np.mean((tie.sum(axis=1) == 1) & tie[:, u_idx]))
    res = {"static_E2_target": static_frac(s2), "static_E4_target": static_frac(s4)}
    lams = 10**np.linspace(-3, 3, 121)
    for name, seq in (("sweep_up_E2toE4", lams), ("sweep_down_E4toE2", lams[::-1])):
        inc = np.argmax(s2n + seq[0]*s4n, axis=1); rows = np.arange(len(G))
        for lam in seq[1:]:
            sc = s2n + lam*s4n; chal = np.argmax(sc, axis=1)
            move = (chal != inc) & (sc[rows, chal] > sc[rows, inc]*1.05)
            inc = np.where(move, chal, inc)
        k = int(np.sum(inc == u_idx))
        res[name] = {"target_final_frac": k/len(G), "wilson95": wilson(k, len(G))}
    d4[dist] = res
    print("D4", dist, {k: (round(v, 4) if isinstance(v, float) else
          round(v["target_final_frac"], 4)) for k, v in res.items()}, flush=True)

# ---------- D5 rotation sign (arrow fixes CW only) ----------
def rotation(form, dist, nplanes=500, steps=180, delta=0.05):
    if dist == "R8":
        A = rng.normal(size=(nplanes, 2, 8))
        q, _ = np.linalg.qr(np.transpose(A, (0, 2, 1)))
        a, b = q[:, :, 0], q[:, :, 1]
    else:
        A = rng.normal(size=(nplanes, 2, 3))
        q, _ = np.linalg.qr(np.transpose(A, (0, 2, 1)))
        a, b = q[:, :, 0] @ P, q[:, :, 1] @ P
    pa_r, pb_r = a @ R.T, b @ R.T
    def scores_at(theta):
        pr = math.cos(theta)*pa_r + math.sin(theta)*pb_r
        if form == "E4": return pr**4 @ M5
        G = math.cos(theta)*a + math.sin(theta)*b
        return scores_E2(G, D5_basis, 16.)
    finals = {}
    for name, sign in (("CW", +1), ("CCW", -1)):
        inc = np.argmax(scores_at(0.0), axis=1); rows = np.arange(nplanes)
        for t in range(1, steps+1):
            sc = scores_at(sign*2*math.pi*t/steps); chal = np.argmax(sc, axis=1)
            move = (chal != inc) & (sc[rows, chal] > sc[rows, inc]*(1+delta))
            inc = np.where(move, chal, inc)
        finals[name] = inc
    return {"n_planes": nplanes,
            "CW_target_frac": float(np.mean(finals["CW"] == u_idx)),
            "CCW_target_frac": float(np.mean(finals["CCW"] == u_idx)),
            "frac_final_differs": float(np.mean(finals["CW"] != finals["CCW"]))}
d5 = {}
for form in ("E2", "E4"):
    for dist in ("R8", "rowP"):
        d5[f"{form}/{dist}"] = rotation(form, dist)
        print("D5", form, dist, d5[f"{form}/{dist}"], flush=True)

summary = {
  "crew": 5936, "angle": "direction selection by dynamics/history/arrow",
  "novelty_grep_lines": {"CPQR-SOLVED.md": {"hysteresis": 3, "cosmological_arrow": 0,
      "arrow_of_time": 0, "direction_selection": 0, "dynamics": 95, "attractor": 12, "basin": 16},
    "STATUS.md": {"hysteresis": 2, "cosmological_arrow": 0, "arrow_of_time": 0,
      "direction_selection": 0, "dynamics": 47, "attractor": 8, "basin": 2}},
  "targets": {"unique_D5_index": int(u_idx), "rep_A2_orbit": rep_idx,
              "G_fixes_unique_D5": bool(g_fixes_unique)},
  "D1_D2_potentials": d12, "D3_coevolution": d3,
  "D4_arrow_sweep": d4, "D5_rotation_sign": d5,
  "runtime_s": round(time.time()-t0, 1)}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "crew5936_summary.json"), "w") as fh:
    json.dump(summary, fh, indent=1)
print("DONE", summary["runtime_s"], "s  G_fixes_unique_D5", g_fixes_unique)
