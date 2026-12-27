#!/usr/bin/env python3
"""Crew 6042 adversarial tests: corrupted certificates (written under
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
case("dropped weight", lambda c: (c["weights27"].pop(), c["fibers27"].pop()))
case("duplicated weight", lambda c: c["weights27"].__setitem__(1, c["weights27"][0]))
case("altered weight coordinate",
     lambda c: c["weights27"][0].__setitem__(0, "3"))
case("altered fiber root",
     lambda c: c["fibers27"][0][0].__setitem__(0, 2))
case("swapped fibers", lambda c: c["fibers27"].__setitem__(
     slice(0, 2), [c["fibers27"][1], c["fibers27"][0]]))
case("fake pair census", lambda c: c["pair_census_scaled"].__setitem__("4/3", 215))
case("fake decomposition", lambda c: c["decomposition"].__setitem__("mixed", 160))
case("fake dominant labels",
     lambda c: c.__setitem__("dominant_labels_nodes1_6",
                             ["0", "0", "0", "0", "0", "1"]))
case("dropped D5 set", lambda c: c["d5_orth_sets"].pop())
case("altered D5 root",
     lambda c: c["d5_orth_sets"][0][0].__setitem__(0, 2))
case("fake graph degree",
     lambda c: c["graphs"]["schlaefli_skew"].__setitem__("degree", [15]))
case("fake tritangent count", lambda c: c.__setitem__("zero_sum_triples", 44))
case("fake double six count", lambda c: c.__setitem__("double_sixes", 35))
case("fake branching size",
     lambda c: c["d5_branching_1_16_10"]["4/3"].__setitem__("size", 15))

ok = 0
for name, c, want in cases:
    got = run(c); good = (got == want); ok += good
    print(("PASS " if good else "FAIL ") + name +
          f" (verifier {'accepted' if got else 'rejected'})")
print(f"{ok}/{len(cases)} PASS")
sys.exit(0 if ok == len(cases) else 1)
