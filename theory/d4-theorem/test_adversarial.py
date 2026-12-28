#!/usr/bin/env python3
"""Crew 6048 adversarial tests: corrupted certificates (written under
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
case("dropped left root", lambda c: c["left_roots"].pop())
case("altered right root", lambda c: c["right_roots"][0].__setitem__(4, 2))
case("fake decomposition", lambda c: c["decomposition"].__setitem__("vv", 63))
case("dropped weight", lambda c: c["weights"]["s"].pop())
case("duplicated weight",
     lambda c: c["weights"]["c"].__setitem__(1, c["weights"]["c"][0]))
case("swapped s/c weight",
     lambda c: c["weights"]["s"].__setitem__(0, c["weights"]["c"][0]))
case("altered sector root",
     lambda c: c["sector_entries"]["ss"][0]["root"].__setitem__(
         0, -c["sector_entries"]["ss"][0]["root"][0]))
case("swapped sector index",
     lambda c: c["sector_entries"]["vv"][0].__setitem__(
         "left", (c["sector_entries"]["vv"][0]["left"] + 1) % 8))
case("fake weight census",
     lambda c: c["weight_census"]["v"].__setitem__("diff_distinct", 32))
case("fake srg params",
     lambda c: c["weight_census"]["s"].__setitem__("srg_dot0",
                                                   [8, 6, 4, 5]))
case("fake incidence",
     lambda c: c["incidence"]["c"]["per_weight_root_dots"]
     .__setitem__("0", 11))
case("fake sector census",
     lambda c: c["sector_pair_census"]["vv_internal"]
     .__setitem__("0", 1215))
case("altered triality entry",
     lambda c: c["triality_matrix"][0].__setitem__(0, "-1/2"))
case("fake weight cycle",
     lambda c: c["triality"].__setitem__("weight_cycle", "v->s->c->v"))
case("dropped fixed root",
     lambda c: c["triality"]["fixed_d4_roots"].pop())
case("fake orbit count",
     lambda c: c["triality"]["e8_orbits"].__setitem__("3", 75))
case("fake chain count",
     lambda c: c["global"].__setitem__("ordered_chains", 3628801))
case("fake subsystem count",
     lambda c: c["global"].__setitem__("d4_subsystems", 3151))
case("altered simple",
     lambda c: c["left_simples"][0].__setitem__(0, 0))

passed = 0
for name, c, want in cases:
    got = run(c)
    ok = got == want
    passed += ok
    print(("PASS" if ok else "FAIL"), name,
          "accepted" if got else "rejected")
print(f"{passed}/{len(cases)} PASS")
sys.exit(0 if passed == len(cases) else 1)
