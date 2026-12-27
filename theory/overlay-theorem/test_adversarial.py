#!/usr/bin/env python3
"""Adversarial tests: corrupt certificate, refresh manifest hash in the
copy's directory is bypassed by passing explicit path (verifier checks
manifest only for shipped certificate.json), so rejection must be
mathematical. Positive control must pass."""
import copy, json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
cert = json.loads((HERE / "certificate.json").read_text())

def run(c):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(c, f); path = f.name
    r = subprocess.run([sys.executable, str(HERE / "verify_independent.py"), path],
                       capture_output=True, text=True)
    return r.returncode

cases = []
def case(name, mutate):
    c = copy.deepcopy(cert); mutate(c); cases.append((name, c))

case("positive control", lambda c: None)
case("entry layer flipped", lambda c: c["entry_layer_of_root"][0].__setitem__(1, 8))
case("support flag flipped", lambda c: c.__setitem__("coeff_support_determines_entry", False))
case("step span root dropped", lambda c: c["steps"]["6"]["span_roots"].pop())
case("orth matrix altered", lambda c: c["orth_matrix_Si_cap_orthj"][6].__setitem__(3, 99))
case("chord cell count altered", lambda c: c["chord_cells_layer_layer_dot_count"][0].__setitem__(3, 999))
case("antipodal count altered", lambda c: c["antipodal_by_entry_layer"].__setitem__("8", 56))
case("E7 pair table altered", lambda c: c["e7_translates"]["pair_table_size_defdot_components_count"][0].__setitem__(3, 3781))
case("A2 witness dropped", lambda c: c["e6_translates"]["a2_witness_pairs"].pop())
case("E6 pair size altered", lambda c: c["e6_translates"]["pair_table_size_components_count"][0].__setitem__(0, 41))
case("relative table intersection altered",
     lambda c: c["a2_relative_position"]["table_shared_dim_cross_intersection_pairs"][0].__setitem__(3, 13))
case("canonical distribution altered",
     lambda c: c["canonical_vs_translates"]["6"]["vs_e6"].__setitem__("72", 2))
case("multiplicity altered", lambda c: c["multiplicity_algebra_steps"].__setitem__("6", 9))

passed = 0
for name, c in cases:
    rc = run(c)
    ok = (rc == 0) if name == "positive control" else (rc != 0)
    passed += ok
    print(("PASS " if ok else "FAIL ") + name + f" (verifier exit {rc})")
print(f"{passed}/{len(cases)} adversarial tests pass")
sys.exit(0 if passed == len(cases) else 1)
