#!/usr/bin/env python3
"""Crew 6065 adversarial tests: corrupt the certificate in ways that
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

mut("dropped A8 root", lambda c: c["a8_roots"].pop())
mut("altered A8 simple", lambda c: c["a8_simples"][0].__setitem__(0, 0))
mut("complement root sign flipped",
    lambda c: c["complement_roots"][0].__setitem__(
        0, -c["complement_roots"][0][0]))
mut("fake complement census",
    lambda c: c["complement_pair_census"].__setitem__("0", 15121))
mut("fake sector size",
    lambda c: c["complement_sector_sizes"].__setitem__(0, 85))
mut("fake diff multiplicity",
    lambda c: c.__setitem__("complement_diff_multiplicity_on_a8", 41))
mut("fake branching shadow",
    lambda c: c.__setitem__("branching_shadow", "248=80+84+83bar"))
mut("fake chain count",
    lambda c: c["global"].__setitem__("ordered_chains", 696729601))
mut("fake chain total by length",
    lambda c: c["global"]["chain_totals_by_length"].__setitem__(3, 5806081))
mut("fake canonical bases",
    lambda c: c["global"].__setitem__("canonical_bases", 725761))
mut("fake subsystem count",
    lambda c: c["global"].__setitem__("a8_subsystems", 961))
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
mut("fake incidence",
    lambda c: c["global"].__setitem__("root_incidence", 287))
mut("fake coincidence",
    lambda c: c["global"]["coincidence_by_dot"].__setitem__("0", 95))
mut("fake pair distribution",
    lambda c: c["global"]["pair_intersection_sizes"].__setitem__(
        "36", 40321))
mut("fake intersection type",
    lambda c: c["global"]["pair_intersection_types"].__setitem__(
        "36", "D6"))
mut("fake distinct intersections",
    lambda c: c["global"]["distinct_intersection_sets"].__setitem__(
        "18", 44801))
mut("fake triple census",
    lambda c: c["global"]["triple_intersection_census"]["18"].__setitem__(
        "4", 487))
mut("fake valency",
    lambda c: c["scheme"]["valencies"].__setitem__(1, 85))
mut("altered p matrix entry",
    lambda c: c["scheme"]["p_matrices"][1][1].__setitem__(1, 19))
mut("swapped relation labels",
    lambda c: c["scheme"].__setitem__(
        "relations", ["I", "A3+A3-intersection", "A5+A2-intersection",
                      "A2+A2+A2-intersection"]))
mut("fake eigenvalue",
    lambda c: c["scheme"]["eigenmatrix"][1].__setitem__(1, 25))
mut("fake multiplicity",
    lambda c: c["scheme"]["multiplicities"].__setitem__(1, 85))
mut("fake pair orbit size",
    lambda c: c["scheme"]["pair_orbit_sizes"].__setitem__(1, 80641))
mut("fake primitivity",
    lambda c: c["scheme"].__setitem__("primitive", False))

results = []
code = run(cert)
results.append(("positive control accepted", code == 0))
print(("PASS " if code == 0 else "FAIL ") + "positive control accepted",
      flush=True)
for name, c in mutations:
    code = run(c)
    ok = code != 0
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + f"rejected: {name}", flush=True)

passed = sum(1 for _, ok in results if ok)
print(f"{passed}/{len(results)} adversarial tests pass")
sys.exit(0 if passed == len(results) else 1)
