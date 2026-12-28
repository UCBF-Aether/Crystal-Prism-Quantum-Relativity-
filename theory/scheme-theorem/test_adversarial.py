#!/usr/bin/env python3
"""Adversarial suite: corrupt certificate, verifier must reject."""
import copy, json, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
cert = json.loads((HERE / "certificate.json").read_text())

def run(c):
    with tempfile.NamedTemporaryFile("w", suffix=".json",
                                     delete=False) as f:
        json.dump(c, f); path = f.name
    r = subprocess.run([sys.executable, str(HERE / "verify_independent.py"),
                        path], capture_output=True, text=True)
    return r.returncode

cases = []
def case(name, fn):
    c = copy.deepcopy(cert); fn(c); cases.append((name, c))

case("dropped vertex", lambda c: c["a2_simples_per_vertex"].pop())
case("duplicated vertex",
     lambda c: c["a2_simples_per_vertex"].__setitem__(
         1, c["a2_simples_per_vertex"][0]))
case("altered A2 simple",
     lambda c: c["a2_simples_per_vertex"][0].__setitem__(
         0, c["roots_x2"][0]))
case("altered root", lambda c: c["roots_x2"].__setitem__(0, [2, 2, 2, 0, 0, 0, 0, 0]))
case("fake valency", lambda c: c["valencies"].__setitem__(1, 80))
case("fake pair count", lambda c: c["pair_counts"].__setitem__(1, 90721))
case("altered p entry",
     lambda c: c["intersection_numbers_p[k][i][j]"][1][1].__setitem__(1, 29))
case("swapped p matrices",
     lambda c: c["intersection_numbers_p[k][i][j]"].__setitem__(
         slice(1, 3), c["intersection_numbers_p[k][i][j]"][1:3][::-1]))
case("fake census",
     lambda c: c["intersection_size_census"].__setitem__("40", 90721))
case("altered Weyl simple",
     lambda c: c["e6_simples_weyl"].__setitem__(0, c["roots_x2"][5]))
case("fake vertex orbit", lambda c: c.__setitem__("vertex_orbit", 1119))
case("fake pair orbit", lambda c: c["pair_orbits"].__setitem__(0, 90721))
case("altered eigen entry", lambda c: c["eigenmatrix"][1].__setitem__(1, 34))
case("altered multiplicity", lambda c: c["multiplicities"].__setitem__(1, 36))

passed = 0
print("positive control:", "PASS" if run(cert) == 0 else "FAIL")
passed += run(cert) == 0
for name, c in cases:
    ok = run(c) != 0
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'} rejects: {name}")
print(f"{passed}/{len(cases)+1} adversarial PASS")
sys.exit(0 if passed == len(cases) + 1 else 1)
