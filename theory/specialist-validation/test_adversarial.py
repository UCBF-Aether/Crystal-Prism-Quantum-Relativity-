#!/usr/bin/env python3
"""Adversarial: corruptions of either certificate must fail validate.check."""
import copy, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import validate
HERE = pathlib.Path(__file__).resolve().parent
c1 = json.loads((HERE.parent / "crew6071_higher/certificate.json").read_text())
c2 = json.loads((HERE.parent / "crew6072_mission006_audit/audit_certificate.json").read_text())
def rejected(a, b):
    try:
        bars, _, _ = validate.check(a, b)
        return not all(bars.values())
    except Exception:
        return True
cases = []
def case(name, fn):
    a, b = copy.deepcopy(c1), copy.deepcopy(c2); fn(a, b); cases.append((name, a, b))
case("orbit size +960", lambda a,b: a["orbits"][0].__setitem__("global_orbit_size", a["orbits"][0]["global_orbit_size"]+960))
case("stabilizer doubled", lambda a,b: a["orbits"][0].__setitem__("triple_stabilizer_order", a["orbits"][0]["triple_stabilizer_order"]*2))
case("invariant swapped in split", lambda a,b: [o.__setitem__("invariant_AD_minus_triple_pattern",[18,6]) for o in a["orbits"] if o["invariant_AD_minus_triple_pattern"]==[14,10]])
case("orbit dropped", lambda a,b: a["orbits"].pop())
case("audit table size altered", lambda a,b: b["orbit_table"][0].__setitem__("global_size", b["orbit_table"][0]["global_size"]+1))
case("A3+A1 rank 785", lambda a,b: [e.__setitem__("rank",785) for e in a["flattenings"]["A8-E6"] if e["type"]=="A3+A1"])
case("trace altered", lambda a,b: a["flattenings"]["A8-D8"][0].__setitem__("trace", a["flattenings"]["A8-D8"][0]["trace"]+1))
case("signature altered", lambda a,b: a["orbits"][0].__setitem__("signature",[32,22,32]))
results = [(n, rejected(a,b)) for n,a,b in cases]
control = all(validate.check(copy.deepcopy(c1), copy.deepcopy(c2))[0].values())
for n, r in results: print(n, "REJECTED" if r else "ACCEPTED-BAD")
print("positive control", "PASS" if control else "FAIL")
ok = control and all(r for _, r in results)
print(f"ADVERSARIAL {sum(r for _,r in results)+control}/{len(results)+1}")
sys.exit(0 if ok else 1)
