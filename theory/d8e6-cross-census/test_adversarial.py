#!/usr/bin/env python3
"""Adversarial suite: corruptions of certificate.json must be rejected
mathematically by verify_independent.py (which never reads the
manifest, so hashes cannot save a corrupted certificate)."""
import copy, json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
base = json.loads((HERE / "certificate.json").read_text())

def run(cert):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(cert, f); path = f.name
    r = subprocess.run([sys.executable, str(HERE / "verify_independent.py"), path],
                       capture_output=True, text=True)
    Path(path).unlink()
    return r.returncode == 0

cases = []
def case(name, fn):
    c = copy.deepcopy(base); fn(c); cases.append((name, c))

case("drop a D8 subsystem", lambda c: c["d8_simples"].pop())
case("duplicate a D8 subsystem",
     lambda c: c["d8_simples"].__setitem__(1, c["d8_simples"][0]))
case("alter a D8 simple root",
     lambda c: c["d8_simples"][0].__setitem__(0, (c["d8_simples"][0][0] + 1) % 240))
case("drop an E6 centralizer", lambda c: c["e6_a2_simples"].pop())
case("duplicate an E6 centralizer",
     lambda c: c["e6_a2_simples"].__setitem__(1, c["e6_a2_simples"][0]))
case("alter an E6 A2 simple",
     lambda c: c["e6_a2_simples"][0].__setitem__(0, (c["e6_a2_simples"][0][0] + 1) % 240))
case("corrupt a root", lambda c: c["roots"][0].__setitem__(0, 3))
case("fake histogram", lambda c: c["histogram"].__setitem__("40", 30241))
case("swap histogram entries",
     lambda c: c["histogram"].update({"40": 120960, "32": 30240}))
case("fake total pairs", lambda c: c.__setitem__("total_pairs", 151201))
case("fake type label", lambda c: c["types"].__setitem__("32", "A4+A3"))
case("fake degrees D8", lambda c: c["degrees_per_d8"].__setitem__("40", 225))
case("fake degrees E6", lambda c: c["degrees_per_e6"].__setitem__("32", 107))
case("fake distinct count",
     lambda c: c["distinct_intersections"].__setitem__("32", 40321))
case("fake pairs per distinct",
     lambda c: c["pairs_per_distinct"].__setitem__("40", 3))
case("fake component pattern",
     lambda c: c["component_patterns"].__setitem__("32", [32]))
case("alter representative root",
     lambda c: c["representatives"]["40"]["roots"].__setitem__(0, 0))
case("fake representative rank",
     lambda c: c["representatives"]["32"].__setitem__("rank", 5))
case("fake orbit size", lambda c: c["pair_orbit_sizes"].__setitem__("40", 15120))
case("fake common neighbours D8",
     lambda c: c["common_d5_neighbours_d8"].__setitem__("56", 55))
case("fake common neighbours E6",
     lambda c: c["common_d5_neighbours_e6"].__setitem__("24", 0))
case("fake gram eigenvalue", lambda c: c["gram_eigenvalues"].__setitem__("288", 85))
case("fake rank", lambda c: c.__setitem__("incidence_rank", 86))
case("fake nullity", lambda c: c.__setitem__("gram_nullity_e6", 335))
case("fake family size", lambda c: c["family_sizes"].__setitem__("D8", 134))

passed = 0
pos = run(base)
print("positive control:", "accepted" if pos else "REJECTED (BAD)")
passed += pos
for name, cert in cases:
    ok = not run(cert)
    print(f"{'PASS' if ok else 'FAIL'} corruption rejected: {name}")
    passed += ok
print(f"{passed}/{len(cases) + 1} adversarial PASS")
sys.exit(0 if passed == len(cases) + 1 else 1)
