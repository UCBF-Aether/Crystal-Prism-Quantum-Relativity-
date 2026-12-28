#!/usr/bin/env python3
"""Crew 6064 adversarial tests: corrupt the certificate in ways that
keep it well-formed JSON; the independent verifier must reject each
corruption mathematically (nonzero exit), and accept the original.
The verifier never reads the manifest, so rejection is mathematical,
not by file hash."""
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

mut("dropped D8 root", lambda c: c["d8_roots"].pop())
mut("altered D8 simple", lambda c: c["d8_simples"][0].__setitem__(0, 0))
mut("spinor root sign flipped",
    lambda c: c["spinor_roots"][0].__setitem__(
        0, -c["spinor_roots"][0][0]))
mut("fake spinor census",
    lambda c: c["spinor_pair_census"].__setitem__("0", 4481))
mut("fake diff distinct",
    lambda c: c.__setitem__("spinor_diff_distinct", 3154))
mut("fake orth sets",
    lambda c: c["orth_sets_per_spinor"].__setitem__("distinct", 65))
mut("fake branching shadow",
    lambda c: c.__setitem__("branching_shadow", "248=120+127"))
mut("fake chain count",
    lambda c: c["global"].__setitem__("ordered_chains", 1393459201))
mut("fake canonical bases",
    lambda c: c["global"].__setitem__("canonical_bases", 10321921))
mut("fake subsystem count",
    lambda c: c["global"].__setitem__("d8_subsystems", 136))
mut("dropped subsystem",
    lambda c: c["global"]["subsystems"].pop())
mut("subsystem root swapped",
    lambda c: c["global"]["subsystems"][1].__setitem__(
        0, (c["global"]["subsystems"][1][0] + 1) % 240))
mut("subsystem simple altered",
    lambda c: c["global"]["subsystem_simples"][2].__setitem__(
        0, (c["global"]["subsystem_simples"][2][0] + 1) % 240))
mut("fake orbit hash",
    lambda c: c["global"].__setitem__("orbit_sha256", "0" * 64))
mut("fake pair distribution",
    lambda c: c["global"]["pair_intersection_sizes"].__setitem__(
        "56", 4321))
mut("fake intersection type",
    lambda c: c["global"]["pair_intersection_types"].__setitem__(
        "56", "D7"))
mut("fake triple census",
    lambda c: c["global"]["triple_intersection_sizes"].__setitem__(
        "24", 302401))
mut("fake valency",
    lambda c: c["scheme"]["valencies"].__setitem__(1, 65))
mut("altered p matrix entry",
    lambda c: c["scheme"]["p_matrices"][1][1].__setitem__(1, 29))
mut("swapped relation labels",
    lambda c: c["scheme"].__setitem__(
        "relations", ["I", "D4xD4-intersection", "A7-intersection"]))
mut("fake eigenvalue",
    lambda c: c["scheme"]["eigenmatrix"][1].__setitem__(1, 5))
mut("fake multiplicity",
    lambda c: c["scheme"]["multiplicities"].__setitem__(1, 85))
mut("fake SRG parameter",
    lambda c: c["scheme"]["srg"].__setitem__(2, 29))
mut("fake pair orbit size",
    lambda c: c["scheme"]["pair_orbit_sizes"].__setitem__(1, 8641))

results = []
rc = run(cert)
results.append(("positive control accepted", rc == 0))
print(("PASS " if rc == 0 else "FAIL ") + "positive control accepted",
      flush=True)
for name, c in mutations:
    rc = run(c)
    ok = rc != 0
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + f"rejected: {name}", flush=True)
passed = sum(1 for _, ok in results if ok)
print(f"{passed}/{len(results)} adversarial tests pass")
sys.exit(0 if passed == len(results) else 1)
