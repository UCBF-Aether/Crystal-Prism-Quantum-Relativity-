#!/usr/bin/env python3
"""Mission 001 adversarial tests: corrupt the certificate in ways that
keep it well-formed JSON; the independent verifier must reject each
mathematically (nonzero exit) and accept the original. The verifier
never reads the manifest, so rejection is never by hash."""
import copy, json, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert = json.loads((HERE / "certificate.json").read_text())

def run(c):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(c, f); path = f.name
    r = subprocess.run([sys.executable, str(HERE / "verify_independent.py"),
                        path], capture_output=True, text=True)
    Path(path).unlink()
    return r.returncode

mutations = []
def mut(name, fn):
    c = copy.deepcopy(cert); fn(c); mutations.append((name, c))

mut("root altered", lambda c: c["roots"][0].__setitem__(0, 0))
mut("canonical A8 simple altered",
    lambda c: c["canonical_a8_simples"][0].__setitem__(0, 0))
mut("canonical D8 simple altered",
    lambda c: c["canonical_d8_simples"][7].__setitem__(7, -2))
mut("A8 subsystem dropped", lambda c: c["a8"]["subsystems"].pop())
mut("D8 subsystem duplicated",
    lambda c: c["d8"]["subsystems"].__setitem__(1, c["d8"]["subsystems"][0]))
mut("A8 subsystem root swapped",
    lambda c: c["a8"]["subsystems"][1].__setitem__(
        0, (c["a8"]["subsystems"][1][0] + 1) % 240))
mut("D8 subsystem simple altered",
    lambda c: c["d8"]["subsystem_simples"][2].__setitem__(
        0, (c["d8"]["subsystem_simples"][2][0] + 1) % 240))
mut("fake A8 count", lambda c: c["a8"].__setitem__("count", 961))
mut("fake D8 incidence", lambda c: c["d8"].__setitem__("root_incidence", 64))
mut("fake chain identity",
    lambda c: c["a8"]["chain_identity"].__setitem__(0, 696729601))
mut("fake orbit hash", lambda c: c["d8"].__setitem__("orbit_sha256", "0" * 64))
mut("fake pair total", lambda c: c["cross"].__setitem__("pairs", 129601))
mut("fake A7 count",
    lambda c: c["cross"]["distribution"]["56"].__setitem__("count", 8641))
mut("fake A4+A3 type",
    lambda c: c["cross"]["distribution"]["32"].__setitem__("type", "D4+A2"))
mut("fake components",
    lambda c: c["cross"]["distribution"]["32"].__setitem__(
        "components", [24, 8]))
mut("fake rank",
    lambda c: c["cross"]["distribution"]["56"].__setitem__("rank", 8))
mut("fake per-A8 degree",
    lambda c: c["cross"]["distribution"]["56"].__setitem__("per_a8", 10))
mut("fake distinct sets",
    lambda c: c["cross"]["distribution"]["32"].__setitem__(
        "distinct_sets", 120959))
mut("example root altered",
    lambda c: c["cross"]["examples"]["56"]["intersection_roots"]
    .__setitem__(0, (c["cross"]["examples"]["56"]
                     ["intersection_roots"][0] + 1) % 240))
mut("fake pair orbit size",
    lambda c: c["cross"]["pair_orbit_sizes"].__setitem__(0, 8641))
mut("fake common neighbour",
    lambda c: c["cross"]["common_a7_neighbours"]
    ["a8_pairs_by_intersection_size"].__setitem__("36", 4))
mut("fake operator eigenvalue",
    lambda c: c["cross"]["incidence_operator"]
    ["nonzero_eigenvalues_BBt_BtB"].__setitem__("96", 83))
mut("fake operator rank",
    lambda c: c["cross"]["incidence_operator"].__setitem__("rank", 86))
mut("fake fixed-A8 census",
    lambda c: c["cross"]["fixed_a8_partner_pairs"]["adjacent"]
    .__setitem__("56", 35))

jobs = [("positive control", cert, 0)] + \
       [(name, c, None) for name, c in mutations]
def work(job):
    name, c, want = job
    rc = run(c)
    ok = (rc == 0) if want == 0 else (rc != 0)
    return name, rc, ok
with ThreadPoolExecutor(max_workers=8) as ex:
    results = list(ex.map(work, jobs))
passed = 0
for name, rc, ok in results:
    print(("PASS " if ok else "FAIL ") + f"{name} (exit {rc})", flush=True)
    passed += ok
print(f"{passed}/{len(results)} adversarial tests pass")
sys.exit(0 if passed == len(results) else 1)
