#!/usr/bin/env python3
"""Crew 5965 independent rerun: fresh seed, direct per-candidate root sums
(no scores() reuse), analytic checks. Geometry head only for candidates."""
import json, math, pathlib
import numpy as np
here = pathlib.Path(__file__).parent
src = (here / "crew5942_check.py").read_text()
g = {}; exec(src.split("# ---- Crew 5942 tests")[0], g)
R, P, D5s, u_idx = g["R"], g["P"], g["D5s"], g["u_idx"]
rng = np.random.default_rng(777); N = 6000
Hh = rng.normal(size=(N, 3)); Hh /= np.linalg.norm(Hh, axis=1, keepdims=True)
G = Hh @ P
pr2 = (G @ R.T) ** 2
sc = np.empty((N, 27))
for i, S in enumerate(D5s):              # direct sums, candidate by candidate
    idx = sorted(S); Q = pr2[:, idx].sum(axis=1); F = (pr2[:, idx] ** 2).sum(axis=1)
    sc[:, i] = F / Q ** 2
win = sc.argmax(axis=1); p = np.bincount(win, minlength=27) / N
H = float(-(p[p > 0] * np.log2(p[p > 0])).sum())
wyler = 1 / ((9 / (8 * math.pi ** 4)) * (math.pi ** 5 / 1920) ** 0.25)  # expr=alpha
out = {"N": N, "seed": 777, "p_unique": float(p[u_idx]),
       "enrichment": float(p[u_idx] * 27), "entropy_bits": H,
       "eff_2H": float(2 ** H), "odds": float(p[u_idx] / (1 - p[u_idx])),
       "wyler": wyler, "uniform_H": math.log2(27),
       "counts_ok": all(len(S) == 40 for S in D5s)}
assert 2.0 < out["enrichment"] < 27 and out["p_unique"] < 0.5
assert abs(wyler - 137.03608245) < 1e-7 and out["counts_ok"]
print(json.dumps(out, indent=1)); print("verify PASS")
