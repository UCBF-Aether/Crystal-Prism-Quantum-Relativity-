#!/usr/bin/env python3
"""Crew 6045 adversarial tests: corrupted certificates (written under
non-shipped names so manifest check is skipped) must be rejected
mathematically by verify_independent.py; positive control accepted."""
import json, subprocess, sys, tempfile, copy
from pathlib import Path
HERE = Path(__file__).resolve().parent
cert = json.loads((HERE / "certificate.json").read_text())

def run(c):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(c, f); path = f.name
    r = subprocess.run([sys.executable, str(HERE / "verify_independent.py"), path],
                       capture_output=True, text=True)
    return r.returncode == 0

cases = []
def case(name, fn):
    c = copy.deepcopy(cert); fn(c); cases.append((name, c, False))
cases.append(("positive control", copy.deepcopy(cert), True))
case("dropped A root", lambda c: c["a_roots"].pop())
case("altered B root", lambda c: c["b_roots"][0].__setitem__(0, 2))
case("fake decomposition", lambda c: c["decomposition"].__setitem__("mixed", 198))
case("fake root pair census",
     lambda c: c["root_pair_census_scaled"]["A"].__setitem__("4", 59))
case("dropped weight", lambda c: c["weights_a"].pop())
case("duplicated weight",
     lambda c: c["weights_b"].__setitem__(1, c["weights_b"][0]))
case("altered weight coordinate",
     lambda c: c["weights_a"][0]["weight"].__setitem__(0, "3"))
case("altered fiber root",
     lambda c: c["weights_a"][0]["fiber"][0].__setitem__(0, 2))
case("fake orbit tag",
     lambda c: c["weights_a"][0].__setitem__("orbit", "omega_2"))
case("altered mixed root",
     lambda c: c["mixed_entries"][0]["root"].__setitem__(0, 2))
case("swapped weight indices",
     lambda c: c["mixed_entries"][0].__setitem__(
         "a_weight", c["mixed_entries"][1]["a_weight"]))
case("fake sector count", lambda c: c["sectors"][0].__setitem__("count", 49))
case("fake weight census",
     lambda c: c["weight_censuses"]["A:omega_2"].__setitem__("diff_distinct", 50))
case("fake Petersen params",
     lambda c: c["petersen_srg"].__setitem__("A:omega_2", [10, 3, 1, 1]))
case("fake chain count",
     lambda c: c["global"].__setitem__("ordered_chains", 5806081))
case("fake subsystem count",
     lambda c: c["global"].__setitem__("a4_subsystems", 24193))
case("altered simple",
     lambda c: c["b_simples"][0].__setitem__(0, 0))

ok = 0
for name, c, want in cases:
    got = run(c); good = (got == want); ok += good
    print(("PASS " if good else "FAIL ") + name +
          f" (verifier {'accepted' if got else 'rejected'})")
print(f"{ok}/{len(cases)} PASS")
sys.exit(0 if ok == len(cases) else 1)
