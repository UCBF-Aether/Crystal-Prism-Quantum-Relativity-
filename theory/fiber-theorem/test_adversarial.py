#!/usr/bin/env python3
"""Adversarial: corruptions must be rejected mathematically (verifier
given explicit path, so manifest does not save it); unrefreshed tamper
rejected by manifest in default mode."""
import copy, json, os, subprocess, sys, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
cert=json.load(open(os.path.join(HERE,"certificate.json")))
def run(obj=None,raw=None):
    with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
        if raw is not None: f.write(raw)
        else: json.dump(obj,f)
        path=f.name
    r=subprocess.run([sys.executable,os.path.join(HERE,"verify_independent.py"),path],
                     capture_output=True,text=True)
    os.unlink(path); return r.returncode
cases=[]
def case(name,fn):
    c=copy.deepcopy(cert); fn(c); cases.append((name,c))
case("dropped fiber root",lambda c:c["fibers"][10].pop())
case("altered multiplicity",lambda c:c["multiplicities"].__setitem__(10,3))
case("altered shell member",lambda c:c["shells"][4]["members"].__setitem__(0,0))
case("altered fiber type count",lambda c:c["fiber_table"][0].__setitem__("count",7))
case("altered incidence entry",lambda c:c["incidence_A"][5][4].__setitem__(4,c["incidence_A"][5][4][4]+1))
case("fake association scheme",lambda c:c["association_scheme"].__setitem__("is_association_scheme",True))
case("altered counterexample count",lambda c:c["association_scheme"]["counterexample_nontrivial"].__setitem__("count2",0))
case("merged orbitals",lambda c:[c["orbitals"]["relation_matrix"][i].__setitem__(j,0)
     for i in range(137) for j in range(137) if c["orbitals"]["relation_matrix"][i][j]==1])
case("altered orbital size",lambda c:c["orbitals"]["table"][3].__setitem__("size",99))
case("altered root",lambda c:c["roots_x2"][0].__setitem__(0,0))
case("altered group perm",lambda c:c["group_perms"][1].__setitem__(5,c["group_perms"][1][6]))
ok=0
assert run(cert)==0; ok+=1; print("PASS positive control")
for name,c in cases:
    rc=run(c); assert rc!=0,name; ok+=1; print("PASS rejected:",name)
print(f"{ok}/{len(cases)+1} adversarial tests pass")
