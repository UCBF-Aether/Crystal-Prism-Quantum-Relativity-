#!/usr/bin/env python3
"""Adversarial tests: corrupt certificate fields; verifier must reject
mathematically (it never reads manifest/hash)."""
import json, subprocess, sys, copy
from pathlib import Path
HERE = Path(__file__).resolve().parent
cert = json.loads((HERE / "certificate.json").read_text())
def run(c, name):
    p = HERE / "adversarial_tmp.json"
    p.write_text(json.dumps(c))
    r = subprocess.run([sys.executable, str(HERE / "verify_independent.py"), str(p)],
                       capture_output=True, text=True)
    p.unlink()
    print(name, "exit", r.returncode, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "")
    return r.returncode
results = []
results.append(("positive control", run(cert, "positive") == 0))
def corrupt(name, fn):
    c = copy.deepcopy(cert); fn(c)
    results.append((name, run(c, name) != 0))
corrupt("total triples", lambda c: c.update(total_triples=145152001))
corrupt("family size", lambda c: c["family_sizes"].update(A8=961))
corrupt("census global count", lambda c: c["census"][0].update(global_=0) or c["census"][0].__setitem__("global", c["census"][0]["global"] + 960))
corrupt("census per-block", lambda c: c["census"][1].__setitem__("per_block", c["census"][1]["per_block"] + 1))
corrupt("census type label", lambda c: c["census"][0].update(type="A6"))
corrupt("census rank", lambda c: c["census"][0].update(rank=6))
corrupt("distinct in block", lambda c: c["census"][2].__setitem__("distinct_in_block", c["census"][2]["distinct_in_block"] + 1))
corrupt("representative root", lambda c: c["census"][0]["representative"]["roots"].__setitem__(0, (c["census"][0]["representative"]["roots"][0] + 1) % 240))
corrupt("joint table entry", lambda c: c["joint_signature_type_global"].__setitem__(next(iter(c["joint_signature_type_global"])), {"A5": 1}))
corrupt("determination flag", lambda c: c.update(pairwise_determines_triple=True))
corrupt("ambiguous count", lambda c: c.update(ambiguous_signatures=0))
corrupt("counterexample type", lambda c: c["counterexamples"][0]["examples"][0].update(type="A5"))
corrupt("global distinct", lambda c: c["census"][0].__setitem__("global_distinct", c["census"][0]["global_distinct"] + 1))
corrupt("cycle coefficient", lambda c: c["cycle_operators"]["A8"]["coefficients"].__setitem__(0, c["cycle_operators"]["A8"]["coefficients"][0] + 1))
corrupt("cycle eigenvalue", lambda c: c["cycle_operators"]["E6"]["eigenvalues"].__setitem__(0, 145153))
corrupt("cycle rank", lambda c: c["cycle_operators"]["D8"].update(rank=86))
passed = sum(1 for _, ok in results if ok)
print(f"{passed}/{len(results)} adversarial PASS")
sys.exit(0 if passed == len(results) else 1)
