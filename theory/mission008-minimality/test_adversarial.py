#!/usr/bin/env python3
"""Adversarial suite: corrupted certificates must be rejected."""
import copy, json, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).parent
cert = json.loads((HERE / "certificate.json").read_text())

def run(c):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(c, f); name = f.name
    r = subprocess.run([sys.executable, str(HERE / "verify_independent.py"), name],
                       capture_output=True, text=True)
    Path(name).unlink(missing_ok=True)
    return r.returncode

cases = []
def case(name, fn):
    c = copy.deepcopy(cert); fn(c); cases.append((name, c))

case("bit flip exceptional", lambda c: c["exceptional_witnesses"][0].update(bit=1))
case("bit flip orbit row", lambda c: c["orbit_table"][3].update(bit=1-c["orbit_table"][3]["bit"]))
case("pattern swap", lambda c: c["exceptional_witnesses"][0].update(L_AD=[18, 6]))
case("threshold value tamper", lambda c: c["exceptional_witnesses"][1].update(L_AD=[14, 10]))
case("entropy tamper", lambda c: c["entropy"].update(
    H_orbit_given_joint_uniform_triples_bits=0.5))
case("boolean list tamper", lambda c: c.update(
    boolean_separators_on_exceptional_values=[[0, 0, 0, 0]]))
case("orbit size tamper", lambda c: c["orbit_table"][0].update(
    global_size=c["orbit_table"][0]["global_size"] + 960))
case("wrong leftover L_AE as L_AD", lambda c: c["exceptional_witnesses"][0].update(
    L_AD=c["exceptional_witnesses"][0]["L_AE"]))
case("edge count tamper", lambda c: c["exceptional_witnesses"][0]["graph_stats"].update(edges=999))
case("degree sequence tamper", lambda c: c["exceptional_witnesses"][0]["graph_stats"].update(
    degree_sequence=[0]*24))
case("representative root flip", lambda c: c["orbit_table"][0]["representative"].update(
    D_roots=c["orbit_table"][0]["representative"]["D_roots"][:-1] + [0]))
case("joint class count tamper", lambda c: c.update(joint_classes=21))
case("statistic verdict tamper", lambda c: c["simpler_statistic_audit"]["leftover_size"].update(
    separates_both_pairs=True))
case("stabilizer tamper", lambda c: c["exceptional_witnesses"][0].update(stabilizer=25))

passed = 0
for name, c in cases:
    rc = run(c)
    ok = rc != 0
    passed += ok
    print(("PASS reject " if ok else "FAIL accept ") + name)
print(f"adversarial {passed}/{len(cases)}")
assert passed == len(cases)
