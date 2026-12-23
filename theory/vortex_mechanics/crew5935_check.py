#!/usr/bin/env python3
"""Crew 5935: time-field gradient (direction/history) selection test.
Geometry reused from Crew 5918/5920 constructions (credited in prereg).
Writes crew5935_summary.json beside itself."""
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

# --- identity / invariance checks ---
rng = np.random.default_rng(5935)
gtest = rng.normal(size=(64, 8)); gtest /= np.linalg.norm(gtest, axis=1, keepdims=True)
lin_max = 0.0
for S in D5s[:5] + subs[:5]:
    lin_max = max(lin_max, float(np.abs(gtest @ R[list(S)].sum(axis=0)).max()))
direct = np.array([np.sum((gtest @ R[list(S)].T)**2, axis=1) for S in D5s]).T
ident_err = float(np.abs(direct - scores_E2(gtest, D5_basis, 16.0)).max())
direct_a2 = np.array([np.sum((gtest @ R[list(S)].T)**2, axis=1) for S in subs[:50]]).T
ident_err_a2 = float(np.abs(direct_a2 - scores_E2(gtest, A2_basis[:50], 6.0)).max())
g1 = gtest[:1]
win = lambda sc: int(np.argmax(sc[0]))
scale_inv = (win(scores_E2(g1, D5_basis, 16.)) == win(scores_E2(-3.7*g1, D5_basis, 16.))
             and win(scores_E4(g1, D5_idx)) == win(scores_E4(-3.7*g1, D5_idx)))

# --- canonical directions ---
def unit(v):
    v = np.array(v, float); return v / np.linalg.norm(v)
e = np.eye(8)
canon = {
    "e1_colour": e[0], "e5_phi": e[4], "e4_unpaired": e[3],
    "(e4+e8)/sqrt2": unit(e[3]+e[7]), "(e4-e8)/sqrt2": unit(e[3]-e[7]),
    "P_row1": unit(P[0]),
    "w_staircase_weights": unit([1,1,1,0,phi,phi,phi,0]),
    "u_colour_phi": unit([1,1,1,0,1,1,1,0]),
}
def winner_set(sc_row, tol=1e-9):
    m = sc_row.max()
    return [int(i) for i in np.where(sc_row > m - tol)[0]], float(m)
canon_res = {}
for name, g in canon.items():
    G = g[None, :]
    entry = {}
    for label, sc, target in [
            ("D5_E2", scores_E2(G, D5_basis, 16.)[0], [u_idx]),
            ("D5_E4", scores_E4(G, D5_idx)[0], [u_idx]),
            ("A2_E2", scores_E2(G, A2_basis, 6.)[0], rep_idx),
            ("A2_E4", scores_E4(G, A2_idx)[0], rep_idx)]:
        ws, m = winner_set(sc)
        srt = np.sort(sc)[::-1]
        # margin vs best non-winner
        non = [x for i, x in enumerate(sc) if i not in ws]
        margin = float((m - max(non)) / m) if non and m > 0 else None
        entry[label] = {"winner_set_size": len(ws),
                        "winners": ws[:12],
                        "target_selected": ws == target,
                        "target_in_winners": any(t in ws for t in target),
                        "rel_margin_vs_best_nonwinner": margin}
    # T4 pair components
    entry["T4_colour_components"] = [round(float(x), 6) for x in g[:3]]
    entry["T4_pair_norms"] = [round(float(math.hypot(g[a], g[a+4])), 6) for a in range(3)]
    canon_res[name] = entry
canon_any_target = any(v[k]["target_selected"] for v in canon_res.values()
                       for k in ("D5_E2", "D5_E4", "A2_E2", "A2_E4"))

# --- Monte Carlo winner distributions ---
_, _, VtP = np.linalg.svd(P)
ker_basis = VtP[3:]                       # 5 x 8
def sample(dist, n, rng):
    if dist == "R8":
        G = rng.normal(size=(n, 8))
    elif dist == "rowP":
        G = rng.normal(size=(n, 3)) @ P
    else:
        G = rng.normal(size=(n, 5)) @ ker_basis
    return G / np.linalg.norm(G, axis=1, keepdims=True)
def wilson(k, n, z=1.959964):
    if n == 0: return [None, None]
    p = k / n; den = 1 + z*z/n
    c = (p + z*z/(2*n)) / den
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return [c - h, c + h]
def mc_stats(sc, target_set, uniform):
    # tie-aware: exact ties are common for g in row(P); argmax alone would
    # bias toward low indices (unique D5 is index 0). Report strict win,
    # in-tie-set, and fractional credit (random tie-break) separately.
    n = len(sc)
    top = sc.max(axis=1)
    tie = sc > (top - 1e-9)[:, None]
    tie_size = tie.sum(axis=1)
    srt = np.partition(sc, -2, axis=1)
    margin = (srt[:, -1] - srt[:, -2]) / np.maximum(srt[:, -1], 1e-300)
    tgt_tie = tie[:, target_set].sum(axis=1)          # target members in tie set
    strict_k = int(np.sum((tie_size == 1) & (tgt_tie == 1)))
    in_tie_k = int(np.sum(tgt_tie > 0))
    frac_credit = float(np.sum(tgt_tie / tie_size) / n)
    return {"n": n,
            "distinct_in_tie_sets": int(np.sum(tie.any(axis=0))),
            "frac_exact_tie_at_top": float(np.mean(tie_size > 1)),
            "median_tie_size": float(np.median(tie_size)),
            "target_strict_wins": strict_k,
            "target_strict_prob": strict_k / n,
            "target_strict_wilson95": wilson(strict_k, n),
            "target_in_tie_set_prob": in_tie_k / n,
            "target_frac_credit_prob": frac_credit,
            "uniform": uniform,
            "enrichment_frac_credit_vs_uniform": frac_credit / uniform,
            "enrichment_strict_vs_uniform": (strict_k / n) / uniform,
            "median_rel_margin": float(np.median(margin)),
            "frac_margin_lt_1e-9": float(np.mean(margin < 1e-9))}
mc = {}
for dist in ("R8", "rowP", "kerP"):
    G = sample(dist, 60000, rng)
    mc[dist] = {
        "D5_E2": mc_stats(scores_E2(G, D5_basis, 16.), [u_idx], 1/27),
        "A2_E2": mc_stats(scores_E2(G, A2_basis, 6.), rep_idx, 4/1120),
    }
    G4 = sample(dist, 20000, rng)
    mc[dist]["D5_E4"] = mc_stats(scores_E4(G4, D5_idx), [u_idx], 1/27)
    mc[dist]["A2_E4"] = mc_stats(scores_E4(G4, A2_idx), rep_idx, 4/1120)
enriched = [f"{dist}/{k}" for dist in mc for k, v in mc[dist].items()
            if v["enrichment_frac_credit_vs_uniform"] >= 2.0
            and v["target_strict_wilson95"][0] > v["uniform"]]

# --- T3 hysteresis ---
delta = 0.05; steps = 720; planes = 200
diff_final = 0; switches_cw = []; switches_ccw = []
for _ in range(planes):
    A = rng.normal(size=(2, 8))
    q, _ = np.linalg.qr(A.T); a, b = q[:, 0], q[:, 1]
    pa = np.einsum('skd,d->sk', D5_basis, a)   # 27x5
    pb = np.einsum('skd,d->sk', D5_basis, b)
    def score_at(theta):
        X = math.cos(theta)*pa + math.sin(theta)*pb
        return 16.0 * np.einsum('sk,sk->s', X, X)
    finals = []
    for sign, sw in ((+1, switches_cw), (-1, switches_ccw)):
        inc = int(np.argmax(score_at(0.0))); nsw = 0
        for t in range(1, steps + 1):
            sc = score_at(sign * 2*math.pi*t/steps)
            chal = int(np.argmax(sc))
            if chal != inc and sc[chal] > sc[inc] * (1 + delta):
                inc = chal; nsw += 1
        finals.append(inc); sw.append(nsw)
    diff_final += int(finals[0] != finals[1])
hyst = {"planes": planes, "delta": delta, "steps_per_turn": steps,
        "frac_final_differs_cw_vs_ccw": diff_final / planes,
        "mean_switches_cw": float(np.mean(switches_cw)),
        "mean_switches_ccw": float(np.mean(switches_ccw))}

# --- T4 generations: dof accounting ---
lepton = np.array([1.0, 206.77, 3477.23])
gfit = np.sqrt(lepton); gfit /= np.linalg.norm(gfit)
fit_ratios = (gfit**2) / (gfit[0]**2)
t4 = {"model": "m_a propto (g_a)^2, a=1..3",
      "direction_dof_on_S2": 2, "ratios_to_fit": 2,
      "predicted_ratios": 0,
      "lepton_fit_direction": [float(x) for x in gfit],
      "lepton_fit_max_rel_residual": float(np.abs(fit_ratios/lepton - 1).max()),
      "note": "any positive ratios fitted exactly by direction choice; "
              "canonical directions give degenerate/zero components (see canon)"}

# --- grade per prereg bars ---
canon_both = any(
    (canon_res[n]["D5_E2"]["target_selected"] or canon_res[n]["D5_E4"]["target_selected"])
    and (canon_res[n]["A2_E2"]["target_selected"] or canon_res[n]["A2_E4"]["target_selected"])
    for n in canon_res)
# SOLVED also needs T4 within 1% with <=1 fitted param: T4 needs 2 dof -> impossible here
solved = bool(canon_both and False)
partial = bool((not solved) and (canon_any_target or enriched))
grade = "SOLVED" if solved else ("PARTIAL" if partial else "NOT SOLVED")

summary = {
    "crew": 5935, "angle": "time field/VEV selection: gradient direction + history",
    "novelty_grep": {
        "CPQR-SOLVED.md": {"vev_word": 33, "selection_word": 3574,
                           "time_field_phrase": 0, "gradient_word": 131,
                           "staircase_word": 2},
        "STATUS.md": {"vev_word": 26, "selection_word": 3237,
                      "time_field_phrase": 0, "gradient_word": 116,
                      "staircase_word": 0},
        "note": "raw 'time field' substring hits are 'runtime fields'; "
                "staircase hits are devil's-staircase mode-locking"},
    "targets": {"unique_D5_index": u_idx, "unique_D5_signature": list(sig(D5s[u_idx])),
                "rep_A2_index": rep_self, "rep_A2_orbit_indices": rep_idx,
                "n_D5": 27, "n_A2": 1120},
    "checks": {"linear_coupling_max_abs": lin_max,
               "E2_projector_identity_err_D5": ident_err,
               "E2_projector_identity_err_A2": ident_err_a2,
               "scale_sign_invariance_winner": bool(scale_inv)},
    "canonical_directions": canon_res,
    "canonical_any_target_selected": bool(canon_any_target),
    "canonical_both_targets_same_direction": bool(canon_both),
    "monte_carlo": mc,
    "enriched_ge_2x_wilson_excl_uniform": enriched,
    "hysteresis_T3": hyst,
    "generations_T4": t4,
    "grade": grade,
    "ledger": "84 counted wins (42 SOLVED, 18 DERIVED, 22 VERIFIED, "
              "2 CONSTRUCTED) unchanged; reported, not edited",
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "crew5935_summary.json")
with open(out, "w") as f:
    json.dump(summary, f, indent=2)
print(json.dumps({k: summary[k] for k in
                  ("targets", "checks", "canonical_any_target_selected",
                   "enriched_ge_2x_wilson_excl_uniform", "hysteresis_T3",
                   "generations_T4", "grade")}, indent=2))
for dist in mc:
    for k, v in mc[dist].items():
        print(dist, k, "distinct_in_ties", v["distinct_in_tie_sets"], "/",
              27 if k.startswith("D5") else 1120,
              "tie_frac %.3f" % v["frac_exact_tie_at_top"],
              "strict %.5f" % v["target_strict_prob"],
              "in_tie %.5f" % v["target_in_tie_set_prob"],
              "frac_credit %.5f" % v["target_frac_credit_prob"],
              "uniform %.5f" % v["uniform"],
              "enrich_frac %.3f" % v["enrichment_frac_credit_vs_uniform"],
              "med_margin %.4f" % v["median_rel_margin"])
for name, v in canon_res.items():
    print(name, {k: (v[k]["winner_set_size"], v[k]["target_selected"],
                     v[k]["target_in_winners"]) for k in
                 ("D5_E2", "D5_E4", "A2_E2", "A2_E4")},
          "pair_norms", v["T4_pair_norms"])
