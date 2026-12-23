#!/usr/bin/env python3
"""Crew 5965: single-state winner distribution under canonical pinning.
Geometry/score head reused from crew5942_check.py (stated input, prereg)."""
import json, math, pathlib
import numpy as np
here = pathlib.Path(__file__).parent
src = (here / "crew5942_check.py").read_text()
head = src.split("# ---- Crew 5942 tests")[0]
g = {}
exec(head, g)
R, P, D5s, D5_idx, u_idx, sig, scores = (g[k] for k in
    ["R", "P", "D5s", "D5_idx", "u_idx", "sig", "scores"])
print("unique D5", u_idx, "sig", sig(D5s[u_idx]))

def winner_stats(sc):
    win = np.argmax(sc, axis=1)
    p = np.bincount(win, minlength=27) / len(win)
    H = float(-(p[p > 0] * np.log2(p[p > 0])).sum())
    order = np.argsort(-p)
    return win, p, {
        "p_unique": float(p[u_idx]), "enrichment": float(p[u_idx] * 27),
        "posterior_odds_unique_other": float(p[u_idx] / (1 - p[u_idx])),
        "entropy_bits": H, "eff_candidates_2H": float(2 ** H),
        "eff_candidates_ipr": float(1 / (p ** 2).sum()),
        "unique_rank": int(np.where(order == u_idx)[0][0]) + 1,
        "top_p": float(p[order[0]]), "top_idx": int(order[0]),
        "second_p": float(p[order[1]]),
        "p_sorted_desc": [float(x) for x in p[order]],
        "p_by_index": [float(x) for x in p]}

rng = np.random.default_rng(5965); N = 40000
Hh = rng.normal(size=(N, 3)); Hh /= np.linalg.norm(Hh, axis=1, keepdims=True)
G_row = Hh @ P
CU = [0, 1, 2, 3, 7]
V = rng.normal(size=(N, 5)); V /= np.linalg.norm(V, axis=1, keepdims=True)
G_cu = np.zeros((N, 8)); G_cu[:, CU] = V

res = {"crew": 5965, "date": "2026-12-23", "N": N, "seed": 5965,
       "unique_D5": int(u_idx), "sig_unique": list(sig(D5s[u_idx]))}
for name, G in [("rowP", G_row), ("CplusU", G_cu)]:
    Q, F, H = scores(G)["D5"]
    sc = F / Q ** 2                      # canonical Qb=0, B<0: max F/Q^2
    _, p, st = winner_stats(sc)
    _, _, st_flip = winner_stats(-sc)    # B>0 control: min F/Q^2
    st["Bpos_control"] = {k: st_flip[k] for k in
                          ["p_unique", "enrichment", "entropy_bits"]}
    # strict-win p_unique (5942 definition) for cross-check
    tmax = sc[:, u_idx]; mask = np.ones(27, bool); mask[u_idx] = False
    st["p_unique_strict"] = float((tmax > sc[:, mask].max(axis=1) + 1e-9).mean())
    res[name] = st
    print(name, {k: st[k] for k in ["p_unique", "enrichment",
          "posterior_odds_unique_other", "entropy_bits",
          "eff_candidates_2H", "unique_rank", "top_p"]})

# T2 invariance across all 27 candidates
counts = [len(S) for S in D5s]
ranks = [int(np.linalg.matrix_rank(R[sorted(S)])) for S in D5s]
from collections import Counter
sig_mult = Counter(sig(S) for S in D5s)
wyler_alpha = (9 / (8 * math.pi ** 4)) * (math.pi ** 5 / (2 ** 4 * math.factorial(5))) ** 0.25
wyler = 1 / wyler_alpha  # expression itself is alpha; inverse is 137.036...
alpha_by_winner = np.full(27, wyler)     # R-type: depends on type only
p_u = res["rowP"]["p_unique"]
res["T2"] = {
    "root_counts_all": sorted(set(counts)), "ranks_all": sorted(set(ranks)),
    "n_signature_classes": len(sig_mult),
    "unique_signature_multiplicity": int(sig_mult[sig(D5s[u_idx])]),
    "wyler_inv_alpha": wyler,
    "wyler_ppm_vs_137.035999084": (wyler / 137.035999084 - 1) * 1e6,
    "alpha_variance_across_winners_Rtype": float(alpha_by_winner.var()),
    "I_alpha_winner_bits_Rtype": 0.0,   # likelihood identical for all 27
    "bayes_factor_alpha_Rtype": 1.0,
    "Runique_success_p_rowP": p_u, "Runique_failure_p_rowP": 1 - p_u,
    "enrichment_needed_p50_p90_p99": [0.5 * 27, 0.9 * 27, 0.99 * 27],
    "uniform_entropy_bits": math.log2(27), "uniform_p": 1 / 27}
res["grade"] = "PARTIAL" if (res["rowP"]["enrichment"] >= 2 and p_u < 0.99
                             and counts == [40] * 27 and ranks == [5] * 27) else "NOT SOLVED"
print(json.dumps(res["T2"], indent=1)); print("grade", res["grade"])
(here / "crew5965_summary.json").write_text(json.dumps(res, indent=1))
