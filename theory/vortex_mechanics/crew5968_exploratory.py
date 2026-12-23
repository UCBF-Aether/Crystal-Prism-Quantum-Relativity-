#!/usr/bin/env python3
"""Crew 5968 EXPLORATORY (post-prereg, labelled): Phi-block-only
monitoring. Prereg COORDW (w-weighted) failed joint bar; question:
must monitoring spare C (w_C=0.276>0) and damp only Phi block?
M=gamma*diag(0,0,0,0,1,1,1,0), trace=3gamma matched. Steady var:
Phi 1/(1+gamma), C=U=1 -> gamma->inf is exact C+U support.
Also threshold variant M propto diag(max(w-1/2,0)) rescaled trace 3gamma
(= Phi-only up to scale, since only Phi has w>1/2: identity check)."""
import json, pathlib
import numpy as np
here = pathlib.Path(__file__).parent
src = (here / "crew5955_check.py").read_text()
g = {}; exec(src.split("res = {}")[0], g)
P, w, score = g["P"], g["w"], g["score"]
rng = np.random.default_rng(59681); N = 200000
res = {}
for gm in (1, 3, 10, 30, 100):
    var = np.ones(8); var[[4, 5, 6]] = 1/(1+gm)
    r = score(rng.standard_normal((N, 8))*np.sqrt(var))
    S = np.diag(var)
    r.update(gamma=gm, leakage_frac=float(np.trace(P@S@P.T)/np.trace(S)))
    res[f"PHIONLY_g{gm}"] = r
    print("PHIONLY", gm, "joint %.2f D5 %.2f A2 %.2f leak %.4f count %d" %
          (r["joint_enrich"], r["D5_enrich"], r["A2_enrich"],
           r["leakage_frac"], r["joint_count"]))
thr = np.maximum(w-0.5, 0)
print("threshold weights", thr, "support", np.where(thr > 0)[0].tolist())
out = {"exploratory_post_prereg": True, "models": res,
       "threshold_support": np.where(thr > 0)[0].tolist()}
(here / "crew5968_exploratory.json").write_text(json.dumps(out, indent=1))
