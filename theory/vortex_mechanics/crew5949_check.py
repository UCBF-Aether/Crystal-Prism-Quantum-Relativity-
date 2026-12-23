#!/usr/bin/env python3
"""Crew 5949: convergence multiplicity (2-photon smash -> generation masses).
Prereg: crew5949_prereg.md (written before computing)."""
import itertools, json, math
from collections import Counter
from pathlib import Path

TARGETS = {"mu/e": 206.768, "tau/e": 3477.44, "tau/mu": 16.817}
assert abs(TARGETS["tau/e"] / TARGETS["mu/e"] - TARGETS["tau/mu"]) < 0.01

# E8 roots, coords scaled x2 (integers): 112 integer-type + 128 half-integer
roots = []
for i, j in itertools.combinations(range(8), 2):
    for si, sj in itertools.product((2, -2), repeat=2):
        r = [0] * 8; r[i] = si; r[j] = sj; roots.append(tuple(r))
for signs in itertools.product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0:
        roots.append(signs)
assert len(roots) == 240 and len(set(roots)) == 240
assert all(sum(x * x for x in r) == 8 for r in roots)  # |r|^2=2 unscaled
ZERO = (0,) * 8
rootset = set(roots)
assert all(tuple(-x for x in r) in rootset for r in roots)

def err(pred, target):
    return 100.0 * (pred / target - 1.0)

def score_pair(label, pred_mu, pred_tau):
    return {"label": label, "pred_mu_e": pred_mu, "pred_tau_e": pred_tau,
            "err_mu_pct": err(pred_mu, TARGETS["mu/e"]),
            "err_tau_pct": err(pred_tau, TARGETS["tau/e"]),
            "both_within_1pct": abs(err(pred_mu, TARGETS["mu/e"])) <= 1
                                and abs(err(pred_tau, TARGETS["tau/e"])) <= 1,
            "both_within_5pct_one_within_1pct":
                abs(err(pred_mu, TARGETS["mu/e"])) <= 5
                and abs(err(pred_tau, TARGETS["tau/e"])) <= 5
                and (abs(err(pred_mu, TARGETS["mu/e"])) <= 1
                     or abs(err(pred_tau, TARGETS["tau/e"])) <= 1)}

# ---- F1 photon-number combinatorics, primary k=2,3,4 ----
F1_FUNCS = {
    "N": lambda n: n,
    "N^2": lambda n: n * n,
    "C(N,2)": lambda n: n * (n - 1) // 2,
    "N(N-1)": lambda n: n * (n - 1),
    "2^N": lambda n: 2 ** n,
    "N!": lambda n: math.factorial(n),
    "C(N,2)^2": lambda n: (n * (n - 1) // 2) ** 2,
}
f1 = [score_pair(name, f(3) / f(2), f(4) / f(2)) for name, f in F1_FUNCS.items()]

# ---- F2 zero-momentum convergence fibers ----
# A_k: ordered k-tuples with repetition summing to zero (convolution)
dist = Counter({ZERO: 1})
A = {}
for k in range(1, 7):
    new = Counter()
    for s, c in dist.items():
        for r in roots:
            new[tuple(a + b for a, b in zip(s, r))] += c
    dist = new
    if k >= 2:
        A[k] = dist[ZERO]
assert A[2] == 240, A

# Z_k: unordered k-subsets summing to zero, meet-in-the-middle (120/120 split)
def subset_sum_counts(half, maxk=3):
    counts = {0: Counter({ZERO: 1})}
    for k in range(1, maxk + 1):
        c = Counter()
        for combo in itertools.combinations(half, k):
            c[tuple(sum(col) for col in zip(*combo))] += 1
        counts[k] = c
    return counts

left, right = subset_sum_counts(roots[:120]), subset_sum_counts(roots[120:])
Z = {}
for k in range(2, 7):
    total = 0
    for i in range(max(0, k - 3), min(3, k) + 1):
        j = k - i
        for s, c in left[i].items():
            total += c * right[j][tuple(-x for x in s)]
    Z[k] = total
assert Z[2] == 120, Z

f2_primary = []
for name, counts in (("A_k", A), ("Z_k", Z)):
    f2_primary.append(score_pair(f"{name} linear",
                                counts[3] / counts[2], counts[4] / counts[2]))
    f2_primary.append(score_pair(f"{name} sqrt",
                                math.sqrt(counts[3] / counts[2]),
                                math.sqrt(counts[4] / counts[2])))

# F2 secondary: any k1<k2<k3, linear and sqrt, both count types (penalised)
f2_secondary = []
for name, counts in (("A_k", A), ("Z_k", Z)):
    for ks in itertools.combinations(range(2, 7), 3):
        for mode, g in (("linear", lambda x: x), ("sqrt", math.sqrt)):
            f2_secondary.append(score_pair(
                f"{name} {mode} k={ks}",
                g(counts[ks[1]] / counts[ks[0]]),
                g(counts[ks[2]] / counts[ks[0]])))
sec_both1 = [s for s in f2_secondary if s["both_within_1pct"]]

# ---- F3 pair-sum (2-photon convergence momentum) shells / fibers ----
pair_sums = Counter()
for a, b in itertools.combinations(roots, 2):
    pair_sums[tuple(x + y for x, y in zip(a, b))] += 1
fiber_hist = Counter(pair_sums.values())
shell_counts = Counter()
for s, c in pair_sums.items():
    shell_counts[sum(x * x for x in s) // 4] += c  # |r+s|^2 unscaled, integer
assert sum(pair_sums.values()) == 240 * 239 // 2
f3 = {
    "distinct_pair_sums": len(pair_sums),
    "fiber_size_min": min(pair_sums.values()),
    "fiber_size_max": max(pair_sums.values()),
    "fiber_size_mean": sum(pair_sums.values()) / len(pair_sums),
    "fiber_hist": {str(k): v for k, v in sorted(fiber_hist.items())},
    "fiber_max_min_ratio": max(pair_sums.values()) / min(pair_sums.values()),
    "shell_pair_counts_by_|r+s|^2": {str(k): v for k, v in sorted(shell_counts.items())},
    "shell_count_max_min_ratio": max(shell_counts.values()) / min(shell_counts.values()),
    "zero_sum_fiber_Z2": pair_sums[ZERO],
}

# ---- F4 required photon numbers (fitted diagnostic, 0 predictive dof) ----
def required(f_name, ratio):
    # solve f(N)/f(2) = ratio for real N
    if f_name == "N":
        return 2 * ratio
    if f_name == "N^2":
        return 2 * math.sqrt(ratio)
    if f_name == "C(N,2)":  # N(N-1)/2 = ratio (f(2)=1)
        return (1 + math.sqrt(1 + 8 * ratio)) / 2
    raise ValueError(f_name)

f4 = {}
for name, f in (("N", F1_FUNCS["N"]), ("N^2", F1_FUNCS["N^2"]),
                ("C(N,2)", F1_FUNCS["C(N,2)"])):
    row = {}
    for gen, ratio in (("mu", TARGETS["mu/e"]), ("tau", TARGETS["tau/e"])):
        n_req = required(name, ratio)
        n_int = round(n_req)
        row[gen] = {"N_required_real": n_req, "N_nearest_int": n_int,
                    "ratio_at_nearest_int": f(n_int) / f(2),
                    "err_pct": err(f(n_int) / f(2), ratio)}
    f4[name] = row

primary = f1 + f2_primary
solved = [s for s in primary if s["both_within_1pct"]]
partial = [s for s in primary if s["both_within_5pct_one_within_1pct"]]
f3_contrast = max(f3["fiber_max_min_ratio"], f3["shell_count_max_min_ratio"])
verdict = "SOLVED" if solved else ("PARTIAL" if partial or f3_contrast >= 100
                                   else "NOT SOLVED")

summary = {
    "crew": 5949, "targets": TARGETS,
    "F1_photon_number_primary_k234": f1,
    "F2_zero_momentum_fibers": {
        "A_k_ordered_with_repetition": {str(k): v for k, v in A.items()},
        "Z_k_unordered_subsets": {str(k): v for k, v in Z.items()},
        "primary_k234": f2_primary,
        "secondary_trials": len(f2_secondary),
        "secondary_both_within_1pct": sec_both1,
        "secondary_closest_by_max_abs_err": sorted(
            f2_secondary,
            key=lambda s: max(abs(s["err_mu_pct"]), abs(s["err_tau_pct"])))[:3],
    },
    "F3_pair_sum_shells_fibers": f3,
    "F4_required_photon_numbers_fitted_diagnostic": f4,
    "primary_constructions": len(primary),
    "verdict": verdict,
    "ledger": "84 counted wins (42/18/22/2) unchanged; not edited",
}
out = Path(__file__).with_name("crew5949_summary.json")
out.write_text(json.dumps(summary, indent=1) + "\n")

print(f"targets mu/e={TARGETS['mu/e']} tau/e={TARGETS['tau/e']} tau/mu={TARGETS['tau/mu']}")
print("F1 primary k=2,3,4:")
for s in f1:
    print(f"  {s['label']:8s} mu/e={s['pred_mu_e']:.4f} ({s['err_mu_pct']:+.2f}%)"
          f"  tau/e={s['pred_tau_e']:.4f} ({s['err_tau_pct']:+.2f}%)")
print(f"F2 A_k={A}")
print(f"F2 Z_k={Z}")
for s in f2_primary:
    print(f"  {s['label']:12s} mu/e={s['pred_mu_e']:.4f} ({s['err_mu_pct']:+.2f}%)"
          f"  tau/e={s['pred_tau_e']:.4f} ({s['err_tau_pct']:+.2f}%)")
print(f"F2 secondary trials={len(f2_secondary)} both<=1%: {len(sec_both1)}")
for s in summary["F2_zero_momentum_fibers"]["secondary_closest_by_max_abs_err"]:
    print(f"  closest secondary {s['label']}: mu/e={s['pred_mu_e']:.3f} "
          f"({s['err_mu_pct']:+.2f}%) tau/e={s['pred_tau_e']:.3f} ({s['err_tau_pct']:+.2f}%)")
print(f"F3 distinct pair sums={f3['distinct_pair_sums']} fiber min/max/mean="
      f"{f3['fiber_size_min']}/{f3['fiber_size_max']}/{f3['fiber_size_mean']:.3f} "
      f"max/min={f3['fiber_max_min_ratio']:.3f}")
print(f"F3 shell pair counts by |r+s|^2: {f3['shell_pair_counts_by_|r+s|^2']} "
      f"max/min={f3['shell_count_max_min_ratio']:.3f}")
print("F4 required N (fitted diagnostic):")
for name, row in f4.items():
    print(f"  f={name:6s} mu N={row['mu']['N_required_real']:.3f} "
          f"(int {row['mu']['N_nearest_int']}, {row['mu']['err_pct']:+.3f}%)  "
          f"tau N={row['tau']['N_required_real']:.3f} "
          f"(int {row['tau']['N_nearest_int']}, {row['tau']['err_pct']:+.3f}%)")
print(f"VERDICT: {verdict} (primary constructions={len(primary)}, "
      f"solved={len(solved)}, partial={len(partial)}, F3 contrast={f3_contrast:.2f}x)")
print(f"wrote {out}")
