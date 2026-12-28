#!/usr/bin/env python3
"""Adversarial suite: corrupt the certificate in every class named
in the directive; the independent verifier must reject each
corruption mathematically (its checks are ordered so table
corruptions fail on exact algebra identities, not on any hash --
the verifier never reads manifest.sha256)."""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert = json.loads((HERE / "certificate.json").read_text())


def run(c):
    with tempfile.NamedTemporaryFile("w", suffix=".json",
                                     delete=False) as f:
        json.dump(c, f)
        path = f.name
    r = subprocess.run([sys.executable,
                        str(HERE / "verify_independent.py"), path],
                       capture_output=True, text=True)
    return r.returncode


cases = []


def case(name, fn):
    c = copy.deepcopy(cert)
    fn(c)
    cases.append((name, c))


# directive classes
case("dropped E6 centralizer",
     lambda c: c["a2_simples_per_vertex"].pop())
case("duplicated E6 centralizer",
     lambda c: c["a2_simples_per_vertex"].__setitem__(
         1, c["a2_simples_per_vertex"][0]))
case("altered D5 containment (flags)",
     lambda c: c["d5_incidence"].__setitem__("flags", 30241))
case("altered D5 containment (per E6)",
     lambda c: c["d5_incidence"].__setitem__("d5_per_e6", 26))
case("altered intersection matrix entry",
     lambda c: c["intersection_numbers[k][i][j]"][1][1]
     .__setitem__(1, 29))
case("swapped relation labels (names)",
     lambda c: c["relation_names"].__setitem__(
         slice(1, 3), c["relation_names"][1:3][::-1]))
case("swapped relation labels (matrices)",
     lambda c: c["intersection_numbers[k][i][j]"].__setitem__(
         slice(1, 3),
         c["intersection_numbers[k][i][j]"][1:3][::-1]))
case("corrupted root",
     lambda c: c["roots_x2"].__setitem__(0, [2, 2, 2, 0, 0, 0, 0, 0]))
case("corrupted eigenvalue",
     lambda c: c["eigenmatrix_P[i][t]"][1].__setitem__(1, 34))
case("corrupted multiplicity",
     lambda c: c["multiplicities"].__setitem__(3, 701))
case("false extra relation",
     lambda c: c["relation_names"].append("R5"))
case("merged relations {1,3}|{2,4} claimed as the scheme",
     lambda c: (c.__setitem__("valencies", [1, 729, 390]),
                c.__setitem__("relation_names",
                              ["I(E6)", "D5+A4", "D4+A2+A2"])))
case("split relation R1 into 40+41",
     lambda c: c.__setitem__("valencies", [1, 40, 41, 270, 648, 120]))
case("altered orbital size",
     lambda c: c["pair_orbits"].__setitem__(0, 90721))
case("altered vertex orbit",
     lambda c: c.__setitem__("vertex_orbit", 1119))
# further layers of this package
case("altered A2 simple",
     lambda c: c["a2_simples_per_vertex"][0].__setitem__(
         0, c["roots_x2"][0]))
case("altered Weyl simple",
     lambda c: c["weyl_simples"].__setitem__(0, c["roots_x2"][5]))
case("fake valency",
     lambda c: c["valencies"].__setitem__(1, 80))
case("fake pair count",
     lambda c: c["pair_counts_ordered"].__setitem__(1, 90721))
case("fake intersection census",
     lambda c: c["intersection_size_census_ordered"]
     .__setitem__("40", 90721))
case("fake distinct D5 count",
     lambda c: c["distinct_intersections"]["40"]
     .__setitem__("distinct_sets", 7559))
case("altered Krein parameter",
     lambda c: c["krein_q[i][j][k]"][1][1].__setitem__(1, "1"))
case("negative Krein parameter",
     lambda c: c["krein_q[i][j][k]"][1][1].__setitem__(3, "-1"))
case("altered second eigenmatrix entry",
     lambda c: c["second_eigenmatrix_Q[t][i]"][1]
     .__setitem__(1, "14"))
case("fake fusion claimed valid",
     lambda c: c["valid_fusions_of_R1_R2_R3_R4"].append(
         [[1, 2], [3, 4]]))
case("fusion eigenmatrix altered",
     lambda c: c["fusion_13_24"]["eigenmatrix"][1]
     .__setitem__(1, 10))
case("primitivity denied",
     lambda c: c.__setitem__("primitive", False))
case("D5 spectrum altered",
     lambda c: c["d5_graph_spectrum"][3].__setitem__(1, 999))
case("relation rank altered",
     lambda c: c["relation_ranks"].__setitem__(1, 6))
case("component sizes altered",
     lambda c: c["relation_component_sizes"].__setitem__(4, [12]))

passed = 0
pos = run(cert) == 0
print("positive control:", "PASS" if pos else "FAIL")
passed += pos
for name, c in cases:
    ok = run(c) != 0
    passed += ok
    print(f"{'PASS' if ok else 'FAIL'} rejects: {name}", flush=True)
print(f"{passed}/{len(cases) + 1} adversarial PASS")
sys.exit(0 if passed == len(cases) + 1 else 1)
