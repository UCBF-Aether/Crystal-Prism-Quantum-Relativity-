#!/usr/bin/env python3
"""Crew 6040 adversarial tests: corrupted certificates (written under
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
case("dropped weight", lambda c: (c["weights"].pop(), c["fibers"].pop()))
case("duplicated weight", lambda c: c["weights"].__setitem__(1, c["weights"][0]))
case("altered weight coordinate",
     lambda c: c["weights"][0].__setitem__(0, "3"))
case("altered fiber root",
     lambda c: c["fibers"][0][0].__setitem__(0, 2))
case("swapped fibers", lambda c: c["fibers"].__setitem__(
     slice(0, 2), [c["fibers"][1], c["fibers"][0]]))
case("fake pair census", lambda c: c["pair_census_scaled"].__setitem__("2", 755))
case("fake quadruple count", lambda c: c.__setitem__("zero_sum_quadruples", 1007))
case("altered u", lambda c: c.__setitem__("u_a1_root", [2,2,0,0,0,0,0,0]))
case("fake decomposition", lambda c: c["decomposition"].__setitem__("mixed", 110))
case("fake dominant labels",
     lambda c: c.__setitem__("dominant_labels_nodes1_7", ["1"]+["0"]*6))
case("fake diff census", lambda c: c["diff_census_ordered"].__setitem__("distinct", 938))

ok = 0
for name, c, want in cases:
    got = run(c); good = (got == want); ok += good
    print(("PASS " if good else "FAIL ") + name +
          f" (verifier {'accepted' if got else 'rejected'})")
print(f"{ok}/{len(cases)} PASS")
sys.exit(0 if ok == len(cases) else 1)
