#!/usr/bin/env python3
"""Crew 6057 adversarial tests: corrupt the certificate in ways that
keep it well-formed JSON; the independent verifier must reject each
corruption mathematically (nonzero exit), and accept the original."""
import copy, json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert = json.loads((HERE / "certificate.json").read_text())

def run(c):
    with tempfile.NamedTemporaryFile(
            "w", suffix=".json", delete=False) as f:
        json.dump(c, f)
        path = f.name
    r = subprocess.run([sys.executable, str(HERE / "verify_independent.py"),
                        path], capture_output=True, text=True)
    Path(path).unlink()
    return r.returncode

mutations = []
def mut(name, fn):
    c = copy.deepcopy(cert); fn(c); mutations.append((name, c))

mut("dropped A5 root", lambda c: c["a5_roots"].pop())
mut("altered A5 simple", lambda c: c["a5_simples"][0].__setitem__(0, 2))
mut("swapped complement simple",
    lambda c: c["a2_simples"].__setitem__(0, c["a1_simples"][0]))
mut("dropped sector root", lambda c: c["sectors"][0]["roots"].pop())
mut("sector root moved 72->90",
    lambda c: c["sectors"][1]["roots"].append(c["sectors"][0]["roots"].pop()))
mut("altered joint label",
    lambda c: c["sectors"][0]["joint_labels"][0][0].__setitem__(0, 9))
mut("altered weight",
    lambda c: c["sectors"][2]["weights"][0].__setitem__(0, "7/3"))
mut("dropped fiber root", lambda c: c["sectors"][1]["fibers"][0].pop())
mut("fake dominant label",
    lambda c: c["sectors"][0].__setitem__("dominant_labels", [[0,0,1,0,0]]))
mut("fake weight census",
    lambda c: c["weight_censuses"][0]["pair_dots"].__setitem__("2/3", 31))
mut("fake sector census",
    lambda c: c["sector_censuses"]["internal"][0].__setitem__("0", 1225))
mut("fake branching shadow",
    lambda c: c.__setitem__("branching_shadow", "248=(35,1,1)+213"))
mut("fake chain count",
    lambda c: c["global"].__setitem__("ordered_chains", 58060801))
mut("fake subsystem count",
    lambda c: c["global"].__setitem__("a5_subsystems", 40321))
mut("fake orbit hash",
    lambda c: c["global"].__setitem__("orbit_sha256", "0"*64))
mut("fake intersection distribution",
    lambda c: c["global"]["intersection_distribution"].__setitem__("6", 7651))
mut("fake intersection split",
    lambda c: c["global"]["intersection_typed_censuses"]["6"][1]
    .__setitem__("count", 91))
mut("fake intersection type",
    lambda c: c["global"]["intersection_typed_censuses"]["12"][0]
    .__setitem__("type", "A2xA2"))

results = []
rc = run(cert)
results.append(("positive control accepted", rc == 0))
print(("PASS " if rc == 0 else "FAIL ") + "positive control accepted")
for name, c in mutations:
    rc = run(c)
    ok = rc != 0
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + f"rejected: {name}")
passed = sum(1 for _, ok in results if ok)
print(f"{passed}/{len(results)} adversarial tests pass")
sys.exit(0 if passed == len(results) else 1)
