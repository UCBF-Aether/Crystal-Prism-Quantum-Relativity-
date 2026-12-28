#!/usr/bin/env python3
"""Adversarial: corrupt certificate; verifier must reject each."""
import copy,json,subprocess,sys,tempfile
from pathlib import Path
HERE=Path(__file__).parent
cert=json.loads((HERE/"certificate.json").read_text())
def run(c):
 with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
  json.dump(c,f);path=f.name
 return subprocess.run([sys.executable,str(HERE/"verify_independent.py"),path],
  capture_output=True,text=True).returncode
cases=[]
def case(name,fn):
 c=copy.deepcopy(cert);fn(c);cases.append((name,c))
case("orbit count 21",lambda c:c.update(triple_orbits=21))
case("joint classes 22",lambda c:c.update(joint_signature_type_classes=22))
case("orbit size +960",lambda c:c["orbits"][0].update(global_orbit_size=c["orbits"][0]["global_orbit_size"]+960))
case("stabilizer altered",lambda c:c["orbits"][3].update(triple_stabilizer_order=c["orbits"][3]["triple_stabilizer_order"]+1))
case("invariant altered",lambda c:c["orbits"][0].update(invariant_AD_minus_triple_pattern=[99]))
case("split class dropped",lambda c:c.update(split_joint_classes=c["split_joint_classes"][:1]))
case("type total altered",lambda c:c["types"][0].update(global_triples=c["types"][0]["global_triples"]+960))
case("distinct sets altered",lambda c:c["types"][2].update(global_distinct_sets=24193))
case("coefficient altered",lambda c:c["flattening_coefficients"]["A8-D8"]["56"].__setitem__(0,29))
case("AE coefficient altered",lambda c:c["flattening_coefficients"]["A8-E6"]["30"].__setitem__(0,4))
case("rank 86",lambda c:c["flattenings"]["A8-D8"][0].update(rank=86))
case("A3+A1 rank 785",lambda c:c["flattenings"]["A8-E6"][4].update(rank=785))
case("gram eigenvalue altered",lambda c:c["flattenings"]["D8-E6"][0].update(gram_eigenvalues=[[387073,1],[1152,84]]))
case("gram coeff altered",lambda c:c["flattenings"]["A8-E6"][0]["gram_relation_coefficients"].update({"72":999}))
case("nullity altered",lambda c:c["flattenings"]["A8-D8"][0].update(nullity_rows=874))
case("total triples altered",lambda c:c.update(total_triples=145152001))
ok=run(cert)==0;print("positive control","PASS" if ok else "FAIL");passed=ok
for name,c in cases:
 rejected=run(c)!=0;print(name,"REJECTED" if rejected else "ACCEPTED-BAD");passed&=rejected
print(f"{len(cases)+1} cases, overall","PASS" if passed else "FAIL")
sys.exit(0 if passed else 1)
