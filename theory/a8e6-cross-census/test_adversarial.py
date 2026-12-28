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

case("drop an A8 subsystem", lambda c: c["a8_simples"].pop())
case("duplicate an A8 subsystem",
     lambda c: c["a8_simples"].__setitem__(1, c["a8_simples"][0]))
case("alter an A8 simple root",
     lambda c: c["a8_simples"][0].__setitem__(0, (c["a8_simples"][0][0] + 1) % 240))
case("drop an E6 centralizer", lambda c: c["e6_a2_simples"].pop())
case("duplicate an E6 centralizer",
     lambda c: c["e6_a2_simples"].__setitem__(1, c["e6_a2_simples"][0]))
case("alter an E6 A2 simple",
     lambda c: c["e6_a2_simples"][0].__setitem__(0, (c["e6_a2_simples"][0][0] + 1) % 240))
case("corrupt a root", lambda c: c["roots"][0].__setitem__(0, 3))
case("fake histogram", lambda c: c["histogram"].__setitem__("30", 80641))
case("swap histogram entries",
     lambda c: c["histogram"].update({"30": 268800, "18": 80640}))
case("fake total pairs", lambda c: c.__setitem__("total_pairs", 1075201))
case("fake type label", lambda c: c["types"].__setitem__("22", "A5+A1"))
case("fake degrees A8", lambda c: c["degrees_per_a8"].__setitem__("30", 85))
case("fake degrees E6", lambda c: c["degrees_per_e6"].__setitem__("18", 239))
case("fake distinct count",
     lambda c: c["distinct_intersections"].__setitem__("22", 241921))
case("fake pairs per distinct",
     lambda c: c["pairs_per_distinct"].__setitem__("18", 5))
case("fake component pattern",
     lambda c: c["component_patterns"].__setitem__("22", [22]))
case("alter representative root",
     lambda c: c["representatives"]["30"]["roots"].__setitem__(0, 0))
case("fake representative rank",
     lambda c: c["representatives"]["18"].__setitem__("rank", 5))
case("fake orbit size", lambda c: c["pair_orbit_sizes"].__setitem__("30", 40320))
case("fake common neighbours A8",
     lambda c: c["common_a5_neighbours_a8"].__setitem__("36", 20))
case("fake common neighbours E6",
     lambda c: c["common_a5_neighbours_e6"].__setitem__("24", 1))
case("fake gram eigenvalue", lambda c: c["gram_eigenvalues"].__setitem__("588", 85))
case("fake rank", lambda c: c.__setitem__("incidence_rank", 786))
case("fake nullity", lambda c: c.__setitem__("gram_nullity_e6", 300))
case("fake family size", lambda c: c["family_sizes"].__setitem__("E6", 1119))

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
