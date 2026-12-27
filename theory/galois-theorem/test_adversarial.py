#!/usr/bin/env python3
"""Crew 6029 adversarial tests: manifest-refreshed corruptions must be
rejected mathematically by verify_independent.py (run with explicit
path, which skips the manifest), plus unrefreshed tamper rejected by
manifest in a copied directory. Positive control must pass."""
import copy, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
cert = json.load(open(os.path.join(HERE, "certificate.json")))

def run(c, tmp):
    p = os.path.join(tmp, "cert.json")
    json.dump(c, open(p, "w"), sort_keys=True)
    r = subprocess.run([sys.executable,
                        os.path.join(HERE, "verify_independent.py"), p],
                       capture_output=True, text=True)
    return r.returncode

def corruptions():
    c = copy.deepcopy(cert); c["positions_x2"] = c["positions_x2"][:-1]
    yield "dropped position", c
    c = copy.deepcopy(cert); c["fibers"][0] = c["fibers"][0][:-1]
    yield "dropped fiber root", c
    c = copy.deepcopy(cert); c["spectrum"][0]["count"] += 1
    yield "altered spectrum count", c
    c = copy.deepcopy(cert); c["spectrum"][0]["W"] += 2
    yield "altered spectrum W", c
    c = copy.deepcopy(cert)
    c["spectrum"][0]["conjugate_d2"] = c["spectrum"][1]["d2"]
    yield "fake conjugate pairing", c
    c = copy.deepcopy(cert); c["moments"][0]["M"] = ["43201", "0"]
    yield "altered moment M1", c
    c = copy.deepcopy(cert)
    c["t_pos_perm"][1], c["t_pos_perm"][2] = c["t_pos_perm"][2], c["t_pos_perm"][1]
    yield "altered T position permutation", c
    c = copy.deepcopy(cert); c["roots_x2"][0][0] = -c["roots_x2"][0][0]
    yield "altered root sign", c
    c = copy.deepcopy(cert); c["shells"][1]["conjugate_shell"] = 2
    yield "altered shell conjugate pairing", c
    c = copy.deepcopy(cert); c["trace_weighted_counts"]["1"] += 1
    yield "altered trace count", c

results = []
with tempfile.TemporaryDirectory() as tmp:
    rc = run(cert, tmp)
    results.append(("positive control accepted", rc == 0))
    for name, c in corruptions():
        rc = run(c, tmp)
        results.append((f"rejected: {name}", rc != 0))
    # unrefreshed tamper vs manifest, in a copied directory
    d = os.path.join(tmp, "pkg"); os.makedirs(d)
    for f in ("verify_independent.py", "certificate.json", "manifest.sha256"):
        shutil.copy(os.path.join(HERE, f), os.path.join(d, f))
    bad = copy.deepcopy(cert); bad["totals"]["pairs"] = 9317
    json.dump(bad, open(os.path.join(d, "certificate.json"), "w"),
              sort_keys=True)
    r = subprocess.run([sys.executable,
                        os.path.join(d, "verify_independent.py")],
                       capture_output=True, text=True)
    results.append(("rejected: unrefreshed tamper (manifest)",
                    r.returncode != 0 and "FAIL manifest" in r.stdout))

for name, ok in results:
    print(("PASS " if ok else "FAIL ") + name)
print(f"{sum(ok for _, ok in results)}/{len(results)} adversarial tests pass")
sys.exit(0 if all(ok for _, ok in results) else 1)
