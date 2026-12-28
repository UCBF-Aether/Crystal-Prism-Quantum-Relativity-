#!/usr/bin/env python3
"""Corruptions of audit_certificate.json / Mission 006 claims must be rejected
by the audit's stated checks (pure arithmetic/table checks, no recomputation)."""
import copy, json
from pathlib import Path
HERE=Path(__file__).parent
cert=json.loads((HERE/"audit_certificate.json").read_text())
W=696729600
def check(c):
    t=c["orbit_table"]
    assert c["orbits"]==22 and len(t)==22
    assert sum(o["global_size"] for o in t)==145152000
    for o in t:
        assert o["global_size"]==960*o["block_size"]
        assert W//o["global_size"]==o["stabilizer"] and W%o["global_size"]==0
    keys=[(tuple(o["signature"]),o["type"],tuple(o["invariant"])) for o in t]
    assert len(set(keys))==22
    joint={}
    for o in t: joint.setdefault((tuple(o["signature"]),o["type"]),[]).append(o)
    assert len(joint)==20
    splits={k:v for k,v in joint.items() if len(v)>1}
    assert len(splits)==2 and all(k[0]==(32,22,32) for k in splits)
    return True
assert check(cert); print("control PASS")
def corrupt(fn,label):
    c=copy.deepcopy(cert); fn(c)
    try:
        check(c); print(label,"NOT REJECTED"); raise SystemExit(1)
    except AssertionError:
        print(label,"rejected")
corrupt(lambda c:c.update(orbits=21),"orbit count 21")
corrupt(lambda c:c["orbit_table"].pop(),"missing orbit")
corrupt(lambda c:c["orbit_table"][0].update(global_size=1),"global size")
corrupt(lambda c:c["orbit_table"][0].update(stabilizer=999),"stabilizer")
corrupt(lambda c:c["orbit_table"][0].update(invariant=c["orbit_table"][1]["invariant"],
        signature=c["orbit_table"][1]["signature"],type=c["orbit_table"][1]["type"]),"merged invariant class")
corrupt(lambda c:[o.update(signature=[32,22,40]) for o in c["orbit_table"]
        if o["signature"]==[32,22,32] and o["type"]=="A2+A1"],"split signature moved")
corrupt(lambda c:c["orbit_table"][0].update(block_size=1),"block size")
print("ADVERSARIAL 7/7 PASS")
