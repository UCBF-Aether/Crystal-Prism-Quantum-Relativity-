#!/usr/bin/env python3
"""Crew 5945 MASS OVERLAY check. Prereg: crew5945_prereg.md (written first)."""
import itertools, json, math
import numpy as np
from collections import Counter

T = {"mu/e": 206.768, "tau/e": 3477.44, "tau/mu": 16.817}
assert abs(T["mu/e"] * T["tau/mu"] / T["tau/e"] - 1) < 2e-4  # quotient consistency

# E8 roots: 112 integer + 128 half-integer (even # of minus signs)
roots = []
for i, j in itertools.combinations(range(8), 2):
    for si, sj in itertools.product([1, -1], repeat=2):
        r = np.zeros(8); r[i], r[j] = si, sj; roots.append(r)
for signs in itertools.product([1, -1], repeat=8):
    if signs.count(-1) % 2 == 0:
        roots.append(np.array(signs, float) / 2)
R = np.array(roots); assert len(R) == 240
assert np.allclose(np.sum(R**2, axis=1), 2)

def score(cands):
    """cands: list of (label, value). Return hits/near/closest per target."""
    out = {}
    for tname, tv in T.items():
        ranked = sorted(cands, key=lambda c: abs(c[1] / tv - 1))
        out[tname] = {
            "tight_hits_0.1pct": [c[0] for c in cands if abs(c[1] / tv - 1) <= 0.001],
            "near_1pct": [c[0] for c in cands if abs(c[1] / tv - 1) <= 0.01],
            "closest": [{"label": ranked[0][0], "value": ranked[0][1],
                         "err_pct": 100 * (ranked[0][1] / tv - 1)}],
        }
    return out

summary = {"crew": 5945, "targets": T, "families": {}}

# F1 staircase counts
stair = {"E8": 240, "E7": 126, "E6": 72, "E5=D5": 40, "E4=A4": 20, "E3=A2xA1": 8}
dims = [8, 7, 6, 5, 4, 3]; cox = [30, 18, 12, 8, 5, 3]
union = sorted(set(list(stair.values()) + dims + cox))
cands = []
for a, b in itertools.permutations(union, 2):
    if a > b:
        cands += [(f"{a}/{b}", a / b), (f"({a}/{b})^2", (a / b) ** 2)]
summary["families"]["F1_staircase"] = {"union_set": union, "trials": len(cands),
                                       "score": score(cands)}

# F2a Coxeter plane projection
a = []
v = np.array([1, -1, -1, -1, -1, -1, -1, 1], float) / 2; a.append(v)
a.append(np.array([1, 1, 0, 0, 0, 0, 0, 0], float))
for k in range(1, 7):
    v = np.zeros(8); v[k] = 1; v[k - 1] = -1; a.append(v)
A = np.array(a)
G = A @ A.T
assert np.allclose(np.diag(G), 2) and set(np.round(G[np.triu_indices(8, 1)], 6)) <= {0.0, -1.0}
C = np.eye(8)
for ai in A:  # Coxeter element = product of simple reflections
    C = (np.eye(8) - np.outer(ai, ai)) @ C  # |a|^2=2 so s(x)=x-<x,a>a
w, V = np.linalg.eig(C)
idx = np.argmin(np.abs(w - np.exp(2j * np.pi / 30)))
assert abs(w[idx] - np.exp(2j * np.pi / 30)) < 1e-8
u = V[:, idx]; u = u / np.linalg.norm(u)
proj = R @ np.conj(u)  # complex Coxeter-plane coordinates
keys = Counter((round(z.real, 6), round(z.imag, 6)) for z in proj)
shells = Counter(round(abs(z), 6) for z in proj)
rays = Counter(round(math.degrees(math.atan2(z.imag, z.real)) % 360, 4) for z in proj)
summary["families"]["F2a_coxeter_plane"] = {
    "distinct_points": len(keys), "multiplicity_hist": dict(Counter(keys.values())),
    "n_radius_shells": len(shells), "shell_counts": sorted(shells.values()),
    "shell_radii": sorted(shells), "n_angle_rays": len(rays),
    "ray_count_min_max": [min(rays.values()), max(rays.values())],
    "density_ratio_max_min": max(keys.values()) / min(keys.values())}

# F2b coordinate-support staircase overlay counts
support = {k: int(np.sum(np.all(R[:, k:] == 0, axis=1))) for k in range(2, 9)}
cands = [(f"N{k2}/N{k1}", support[k2] / support[k1])
         for k1, k2 in itertools.permutations(support, 2) if support[k2] > support[k1]]
cands += [(f"(N{k2}/N{k1})^2", (support[k2] / support[k1]) ** 2)
          for k1, k2 in itertools.permutations(support, 2) if support[k2] > support[k1]]
summary["families"]["F2b_support_counts"] = {"counts": support, "trials": len(cands),
                                             "score": score(cands)}

# F3 alignment counts + interference structure factor
r0 = R[0]; dots = np.round(R @ r0).astype(int)
align = Counter(dots.tolist())
assert align == Counter({-2: 1, -1: 56, 0: 126, 1: 56, 2: 1}), align
cands = [(f"align{a}/align{b}", align[a] / align[b])
         for a, b in itertools.permutations(align, 2) if align[a] > align[b]]
cands += [(f"(align{a}/align{b})^2", (align[a] / align[b]) ** 2)
          for a, b in itertools.permutations(align, 2) if align[a] > align[b]]
S_vals = {}
for s in [0.25 * i for i in range(1, 13)]:
    amp = np.sum(np.exp(1j * s * (R @ r0)))
    S_vals[f"s={s}"] = abs(amp) ** 2 / 240
# q = each root (dual lattice points): S identical by Weyl transitivity; verify spread
S_roots = [abs(np.sum(np.exp(1j * (R @ q)))) ** 2 / 240 for q in R[:24]]
summary["families"]["F3_alignment_interference"] = {
    "align_counts": {str(k): align[k] for k in sorted(align)},
    "trials": len(cands), "score": score(cands),
    "S_q_s_r0": S_vals, "S_q_root_first24_min_max": [min(S_roots), max(S_roots)],
    "S_max_min_nonzero_ratio": max(S_vals.values()) / min(v for v in S_vals.values() if v > 1e-9)}

# F4 fractal multiplicity
req = {"linear_M": [T["mu/e"], T["tau/e"]],
       "coherent_M_sqrt": [math.sqrt(T["mu/e"]), math.sqrt(T["tau/e"])],
       "sqrtM_M_squared": [T["mu/e"] ** 2, T["tau/e"] ** 2]}
subset_sums = sorted({sum(c) for n in range(7)
                      for c in itertools.combinations(stair.values(), n)})
# PRIMARY: consecutive depths, same b -> successive ratios equal by construction
succ = [math.log(T["mu/e"]), math.log(T["tau/mu"])]
primary = {"predicted_successive_log_ratios_equal": True,
           "observed_log_ratios": succ, "observed_ratio_of_logs": succ[0] / succ[1],
           "best_single_b_geometric_mean": math.exp(sum(succ) / 2),
           "err_pct_if_b_fit_to_geomean": [100 * (math.exp(sum(succ) / 2) / T["mu/e"] - 1),
                                            100 * (math.exp(sum(succ) / 2) / T["tau/mu"] - 1)]}
# SECONDARY: any depths, mass ~ b^n / cumulative, powers 1,2,1/2 (selection counted)
sec = []
for b in union:
    for mode in ["pow", "cum"]:
        M = [(b ** n if mode == "pow" else (b ** n - 1) / (b - 1) if b > 1 else n)
             for n in range(7)]
        for p, pname in [(1, "M"), (2, "M^2"), (0.5, "sqrtM")]:
            for n1, n2 in itertools.permutations(range(7), 2):
                if M[n2] > M[n1] > 0:
                    sec.append((f"b={b},{mode},{pname},n{n1}->{n2}", (M[n2] / M[n1]) ** p))
summary["families"]["F4_fractal_multiplicity"] = {
    "required_effective_M": req, "staircase_subset_sums": subset_sums,
    "required_linear_in_subset_sums": [round(x) in subset_sums for x in req["linear_M"]],
    "primary_consecutive": primary,
    "secondary_trials": len(sec), "secondary_score": score(sec)}

# F5 generation partitions
classes = {"integer_roots": 112, "half_integer_roots": 128,
           "dot_pos": int(np.sum(dots > 0)), "dot_zero": int(np.sum(dots == 0)),
           "dot_neg": int(np.sum(dots < 0))}
cands = [(f"{a}/{b}", classes[a] / classes[b])
         for a, b in itertools.permutations(classes, 2) if classes[a] > classes[b]]
summary["families"]["F5_partitions"] = {"classes": classes, "trials": len(cands),
                                        "score": score(cands)}

# Multiplicity accounting: expected false tight hits (log-uniform over candidate span)
total_trials = sum(f.get("trials", 0) for f in summary["families"].values()) \
    + summary["families"]["F4_fractal_multiplicity"]["secondary_trials"]
summary["total_candidate_trials_x3targets"] = total_trials * 3
summary["expected_false_tight_hits_rough"] = total_trials * 3 * 0.002 / math.log(4000)

# Grade per prereg bars: no family gives both independent ratios tight/near
# from one construction (checked in build log from score tables).
summary["verdict"] = "NOT SOLVED"
summary["ledger"] = "84 counted wins unchanged; not edited"
print(json.dumps(summary, indent=1))
with open("crew5945_summary.json", "w") as f:
    json.dump(summary, f, indent=1)
