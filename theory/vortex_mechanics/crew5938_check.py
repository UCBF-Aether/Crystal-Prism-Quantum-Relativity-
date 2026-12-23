#!/usr/bin/env python3
"""Crew 5938: extremal A2 under gradient, other orbits/forms, both targets.
Geometry reused from Crew 5918/5920/5935 constructions (credited in prereg).
Writes crew5938_summary.json beside itself."""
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

# --- orbits: A2 under G (45), roots under G (13), D5 under E6-preserving subgroup ---
def orbits_of(items, perms, item_index):
    assign = [-1]*len(items); orbits = []
    for i, s in enumerate(items):
        if assign[i] >= 0: continue
        imgs = {frozenset(int(p[k]) for k in s) for p in perms}
        members = sorted(item_index[t] for t in imgs)
        for m in members: assign[m] = len(orbits)
        orbits.append(members)
    return orbits, assign
a2_orbits, a2_orb = orbits_of(subs, gperms, sub_index)
assert len(a2_orbits) == 45
rep_orb_id = a2_orb[rep_self]
assert sorted(a2_orbits[rep_orb_id]) == rep_idx
root_orbits = []
seen_r = set()
for i in range(240):
    if i in seen_r: continue
    orb = sorted({int(p[i]) for p in gperms}); root_orbits.append(orb)
    seen_r.update(orb)
assert len(root_orbits) == 13
e6set = set(e6idx)
sub_perms = [p for p in gperms if {int(p[i]) for i in e6idx} == e6set]
assert len(sub_perms) == 48, len(sub_perms)
d5_index = {s: i for i, s in enumerate(D5s)}
d5_orbits, d5_orb = orbits_of(D5s, sub_perms, d5_index)
assert sorted(len(o) for o in d5_orbits) == [1,2,2,3,3,4,6,6]

D5_idx = np.array([sorted(S) for S in D5s])     # 27x40
A2_idx = np.array([sorted(S) for S in subs])    # 1120x6
# complement E6 root indicator per A2
comp = np.zeros((1120, 240))
for a, S in enumerate(subs):
    comp[a] = (np.abs(R @ R[list(S)].T) < 1e-9).all(axis=1)
assert (comp.sum(axis=1) == 72).all()
# compatibility: D5 contained in A2-perp
compat = np.zeros((27, 1120), dtype=bool)
for di, S in enumerate(D5s):
    compat[di] = comp[:, list(S)].all(axis=1)
target_compat = [bool(compat[u_idx, a]) for a in rep_idx]

FORMS = ["E2", "E4", "E6", "E1abs", "Emin"]   # E2/E4 controls, rest new
def all_scores(G):
    """Return dict form -> (D5 scores n x27, A2 scores n x1120), maximise."""
    out = {f: ([], []) for f in FORMS}
    compE4 = []
    for s in range(0, len(G), 2000):
        pr = G[s:s+2000] @ R.T; pr2 = pr*pr
        for idxarr, slot in ((D5_idx, 0), (A2_idx, 1)):
            x = pr[:, idxarr]; x2 = pr2[:, idxarr]
            vals = {"E2": x2.sum(2), "E4": (x2*x2).sum(2),
                    "E6": (x2*x2*x2).sum(2), "E1abs": np.abs(x).sum(2)}
            vals["Emin"] = -vals["E2"]
            for f in FORMS: out[f][slot].append(vals[f])
        if s < 10000:
            compE4.append((pr2*pr2) @ comp.T)
    res = {f: (np.vstack(a), np.vstack(b)) for f, (a, b) in out.items()}
    res["compE4_A2"] = np.vstack(compE4)[:10000]
    return res

def wilson(k, n, z=1.959964):
    p = k/n; den = 1+z*z/n
    c = (p+z*z/(2*n))/den
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return [max(0.0, c-h), c+h]

def target_stats(sc, target, uniform):
    n = len(sc); top = sc.max(axis=1)
    tie = sc > (top-1e-9)[:, None]; tsz = tie.sum(axis=1)
    tt = tie[:, target].sum(axis=1)
    strict = (tsz == 1) & (tt == 1)
    k = int(strict.sum()); frac = float(np.sum(tt/tsz)/n)
    credit = (tie/tsz[:, None]).mean(axis=0)
    return {"n": n, "strict_wins": k, "strict_prob": k/n,
            "wilson95": wilson(k, n), "frac_credit_prob": frac,
            "uniform": uniform, "enrichment_strict": (k/n)/uniform,
            "enrichment_frac": frac/uniform,
            "distinct_ever_top": int(tie.any(axis=0).sum())}, strict, credit

def orbit_report(credit, orbits, target_orb):
    shares = [float(credit[o].sum()) for o in orbits]
    enrich = [shares[i]/(len(orbits[i])/sum(len(o) for o in orbits))
              for i in range(len(orbits))]
    rank = 1 + sum(1 for e in enrich if e > enrich[target_orb] + 1e-12)
    return {"orbit_sizes": [len(o) for o in orbits],
            "frac_credit_share": [round(x, 6) for x in shares],
            "enrichment_vs_size": [round(x, 4) for x in enrich],
            "target_orbit_id": target_orb,
            "target_orbit_enrichment": enrich[target_orb],
            "target_orbit_rank_by_enrichment": rank,
            "orbits_ever_top": int(sum(1 for x in shares if x > 0)),
            "max_enrichment": max(enrich)}

# --- canonical root-orbit directions ---
canon = {}
for oi, orb in enumerate(root_orbits):
    g = R[orb[0]]/np.linalg.norm(R[orb[0]])
    sc = all_scores(g[None, :])
    entry = {"root_index": int(orb[0]), "orbit_size": len(orb),
             "root": [float(x) for x in R[orb[0]]]}
    for f in FORMS + ["compE4"]:
        if f == "compE4":
            a2sc = sc["compE4_A2"][0]; d5sc = None
        else:
            d5sc, a2sc = sc[f][0][0], sc[f][1][0]
        for label, row, target in (("D5", d5sc, [u_idx]),
                                   ("A2", a2sc, rep_idx)):
            if row is None: continue
            m = row.max(); ws = [int(i) for i in np.where(row > m-1e-9)[0]]
            non = [x for i, x in enumerate(row) if i not in ws]
            entry[f"{label}_{f}"] = {
                "winner_set_size": len(ws), "winners": ws[:12],
                "target_selected": ws == target or ws == [rep_self],
                "target_in_winners": any(t in ws for t in target),
                "rel_margin": float((m-max(non))/abs(m)) if non and m != 0 else None}
    entry["both_targets"] = [f for f in FORMS
                             if entry[f"D5_{f}"]["target_selected"]
                             and entry[f"A2_{f}"]["target_selected"]]
    canon[f"root_orbit_{oi}"] = entry

# --- Monte Carlo distributions ---
_, _, VtP = np.linalg.svd(P)
bases = {}
blocks = {"C": [0,1,2], "Phi": [4,5,6], "U": [3,7]}
for name, cols in [("C", blocks["C"]), ("Phi", blocks["Phi"]), ("U", blocks["U"]),
                   ("C+Phi", blocks["C"]+blocks["Phi"]),
                   ("C+U", blocks["C"]+blocks["U"]),
                   ("Phi+U", blocks["Phi"]+blocks["U"])]:
    bases[name] = np.eye(8)[cols]
bases["rowP"] = P; bases["kerP"] = VtP[3:]; bases["R8"] = np.eye(8)
rng = np.random.default_rng(5938)
mc = {}; joint = {}; orbit_rep = {}
JOINT_UNIFORM = (1/27)*(4/1120)
for dist, basis in bases.items():
    G = rng.normal(size=(20000, len(basis))) @ basis
    G /= np.linalg.norm(G, axis=1, keepdims=True)
    sc = all_scores(G)
    mc[dist] = {}; joint[dist] = {}; orbit_rep[dist] = {}
    for f in FORMS:
        d5st, d5strict, d5credit = target_stats(sc[f][0], [u_idx], 1/27)
        a2st, a2strict, a2credit = target_stats(sc[f][1], rep_idx, 4/1120)
        mc[dist][f] = {"D5": d5st, "A2": a2st}
        jk = int((d5strict & a2strict).sum())
        joint[dist][f] = {"n": 20000, "both_strict_wins": jk,
                          "both_strict_prob": jk/20000,
                          "wilson95": wilson(jk, 20000),
                          "baseline_indep_uniform": JOINT_UNIFORM,
                          "enrichment": (jk/20000)/JOINT_UNIFORM,
                          "P_A2_given_D5_strict":
                              float(a2strict[d5strict].mean()) if d5strict.any() else None,
                          "D5_strict_n": int(d5strict.sum())}
        # winner-pair compatibility among strict single winners
        dw = np.argmax(sc[f][0], axis=1); aw = np.argmax(sc[f][1], axis=1)
        d5single = (sc[f][0] > (sc[f][0].max(1)-1e-9)[:, None]).sum(1) == 1
        a2single = (sc[f][1] > (sc[f][1].max(1)-1e-9)[:, None]).sum(1) == 1
        both_single = d5single & a2single
        joint[dist][f]["winner_pair_compat_frac"] = (
            float(compat[dw[both_single], aw[both_single]].mean())
            if both_single.any() else None)
        joint[dist][f]["both_single_n"] = int(both_single.sum())
        orbit_rep[dist][f] = {
            "A2": orbit_report(a2credit, a2_orbits, rep_orb_id),
            "D5": orbit_report(d5credit, d5_orbits, d5_orb[u_idx])}
    a2st, _, a2credit = target_stats(sc["compE4_A2"], rep_idx, 4/1120)
    mc[dist]["compE4"] = {"A2": a2st}
    orbit_rep[dist]["compE4"] = {"A2": orbit_report(a2credit, a2_orbits, rep_orb_id)}

# --- grade per prereg bars ---
canon_both = [f"{k}/{f}" for k, v in canon.items() for f in v["both_targets"]]
canon_a2_new = [f"{k}/{f}" for k, v in canon.items()
                for f in ("E6", "E1abs", "Emin", "compE4")
                if v[f"A2_{f}"]["target_selected"]]
enriched_a2 = [f"{dist}/{f}" for dist in mc for f in ("E6", "E1abs", "Emin", "compE4")
               if mc[dist][f]["A2"]["enrichment_strict"] >= 2
               and mc[dist][f]["A2"]["wilson95"][0] > 4/1120]
enriched_joint = [f"{dist}/{f}" for dist in joint for f in FORMS
                  if joint[dist][f]["enrichment"] >= 2
                  and joint[dist][f]["wilson95"][0] > JOINT_UNIFORM]
if canon_both: grade = "SOLVED"
elif canon_a2_new or enriched_a2 or enriched_joint: grade = "PARTIAL"
else: grade = "NOT SOLVED"

summary = {
  "crew": 5938,
  "angle": "extremal A2 under gradient: other orbits/forms, both D5+A2 targets",
  "novelty_grep": {"extremal": "0/0", "sextic": "0/0", "complement": "14/13 generic",
                   "colour_subspace_block_union": "0/0",
                   "files": "CPQR-SOLVED.md / vortex_mechanics/STATUS.md"},
  "targets": {"unique_D5_index": u_idx, "rep_A2_index": rep_self,
              "rep_A2_orbit_indices": rep_idx, "rep_E6_positions": e6pos,
              "n_D5": 27, "n_A2": 1120, "A2_G_orbits": len(a2_orbits),
              "A2_orbit_sizes": sorted(Counter(len(o) for o in a2_orbits).items()),
              "root_G_orbits": [len(o) for o in root_orbits],
              "D5_subgroup_orbit_sizes": sorted(len(o) for o in d5_orbits),
              "target_pair_compat_uniqueD5_vs_rep_orbit": target_compat,
              "compat_pair_frac_all": float(compat.mean())},
  "canonical_root_orbit_dirs": canon,
  "monte_carlo": mc, "joint_both_targets": joint, "orbit_win_shares": orbit_rep,
  "bar_hits": {"canon_both_targets": canon_both,
               "canon_A2_new_forms": canon_a2_new,
               "A2_enriched_ge2x_new_forms": enriched_a2,
               "joint_enriched_ge2x": enriched_joint},
  "grade": grade,
  "ledger": "84 counted wins (42 SOLVED, 18 DERIVED, 22 VERIFIED, 2 CONSTRUCTED) unchanged; reported, not edited",
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "crew5938_summary.json")
with open(out, "w") as fh: json.dump(summary, fh, indent=2)
print("grade", grade)
print("canon_both", canon_both, "canon_A2_new", canon_a2_new)
print("enriched_A2", enriched_a2, "enriched_joint", enriched_joint)
for dist in mc:
    for f in FORMS + ["compE4"]:
        a = mc[dist][f]["A2"]
        line = f"{dist:6s} {f:7s} A2 strict {a['strict_prob']:.5f} enrich {a['enrichment_strict']:.2f} ever_top {a['distinct_ever_top']}"
        if f in FORMS:
            d5 = mc[dist][f]["D5"]; j = joint[dist][f]
            line += (f" | D5 {d5['strict_prob']:.5f} ({d5['enrichment_strict']:.2f}x)"
                     f" | joint {j['both_strict_wins']} enrich {j['enrichment']:.2f}"
                     f" compat {j['winner_pair_compat_frac']}")
        print(line)
