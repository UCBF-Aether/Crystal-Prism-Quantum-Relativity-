#!/usr/bin/env python3
"""Crew 6051 adversarial tests: corrupted certificates (written under
non-shipped names so manifest check is skipped) must be rejected
mathematically by verify_independent.py; positive control accepted."""
import json, subprocess, sys, tempfile, copy
from pathlib import Path
HERE = Path(__file__).resolve().parent
cert = json.loads((HERE / "certificate.json").read_text())

def run(c):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(c, f); path = f.name
    r = subprocess.run([sys.executable, str(HERE / "verify_independent.py"),
                        path], capture_output=True, text=True)
    return r.returncode == 0

cases = []
def case(name, fn):
    c = copy.deepcopy(cert); fn(c); cases.append((name, c, False))
cases.append(("positive control", copy.deepcopy(cert), True))
case("dropped factor root", lambda c: c["factor_roots"][0].pop())
case("altered factor root",
     lambda c: c["factor_roots"][2][0].__setitem__(0, 2))
case("altered simple", lambda c: c["simples"][1][0].__setitem__(3, 0))
case("swapped simples across factors",
     lambda c: c["simples"].__setitem__(
         0, [c["simples"][0][0], c["simples"][1][1]]))
case("fake decomposition",
     lambda c: c["decomposition"].__setitem__("mixed", 215))
case("fake split count",
     lambda c: c["decomposition"]["left_right_split"]
     .__setitem__("16/3,8/3", 107))
case("dropped weight", lambda c: c["weights"][0]["+"].pop())
case("duplicated weight",
     lambda c: c["weights"][1]["-"].__setitem__(1, c["weights"][1]["-"][0]))
case("swapped + / - weight",
     lambda c: c["weights"][3]["+"].__setitem__(0, c["weights"][3]["-"][0]))
case("altered weight entry",
     lambda c: c["weights"][2]["+"][0].__setitem__(0, "1/3"))
case("fake weight census",
     lambda c: c["weight_census"][0]["+"].__setitem__("diff_distinct", 6))
case("fake pattern",
     lambda c: c["patterns"].__setitem__(0, "+++-"))
case("dropped sector root",
     lambda c: c["sector_entries"]["+++0"].pop())
case("altered sector root",
     lambda c: c["sector_entries"]["+0--"][0]["root"].__setitem__(
         0, -c["sector_entries"]["+0--"][0]["root"][0]))
case("swapped sector weight index",
     lambda c: c["sector_entries"]["0+-+"][0]["weight_index"]
     .__setitem__(1, (c["sector_entries"]["0+-+"][0]["weight_index"][1] + 1) % 3))
case("moved root to conjugate sector",
     lambda c: c["sector_entries"]["---0"].__setitem__(
         0, c["sector_entries"]["+++0"][0]))
case("fake sector census",
     lambda c: c["sector_pair_census"]["+++0_internal"]
     .__setitem__("0", 161))
case("fake incidence",
     lambda c: c["incidence"][0].__setitem__("orth_complement_size", 71))
case("fake chain count",
     lambda c: c["global"].__setitem__("ordered_chains", 13441))
case("fake subsystem count",
     lambda c: c["global"].__setitem__("a2_subsystems", 1121))
case("fake orth pair count",
     lambda c: c["global"].__setitem__("orth_pairs", 67199))
case("fake quadruple count",
     lambda c: c["global"].__setitem__("quadruples", 11201))
case("fake completion count",
     lambda c: c["global"].__setitem__("completions_per_pair", 2))

passed = 0
for name, c, want in cases:
    got = run(c)
    ok = got == want
    passed += ok
    print(("PASS" if ok else "FAIL"), name,
          "accepted" if got else "rejected")
print(f"{passed}/{len(cases)} PASS")
sys.exit(0 if passed == len(cases) else 1)
