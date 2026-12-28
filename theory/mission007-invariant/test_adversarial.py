#!/usr/bin/env python3
import copy, json
from pathlib import Path
from verify_independent import check
cert=json.loads(Path(__file__).with_name("certificate.json").read_text())
assert check(cert)==[], "clean certificate must pass"
tests=[]
def mut(name,fn):
    c=copy.deepcopy(cert); fn(c); tests.append((name,check(c)!=[]))
exc=lambda c:[r for r in c["orbit_table"] if r["signature"]==[32,22,32]
              and r["type"]=="A2+A1"]
mut("pattern swap between split orbits",
    lambda c: exc(c)[0].update(L_AD=exc(c)[1]["L_AD"]))
mut("pattern value corrupted",
    lambda c: exc(c)[0].update(L_AD=[14,11]))
mut("wrong leftover claimed as separator",
    lambda c: [r.update(L_AD=r["L_AE"]) for r in exc(c)])
mut("signature collision forged",
    lambda c: exc(c)[0].update(signature=[32,22,40]))
mut("type collision forged",
    lambda c: exc(c)[0].update(type="A3+A1"))
mut("root removed from representative (edge/set flip)",
    lambda c: exc(c)[0]["representative"]["D_roots"].pop())
mut("root added to representative",
    lambda c: exc(c)[0]["representative"]["E_roots"].append(
        next(i for i in range(240)
             if i not in exc(c)[0]["representative"]["E_roots"])))
mut("orbit size corrupted",
    lambda c: exc(c)[0].update(global_size=exc(c)[0]["global_size"]+960))
mut("stabilizer corrupted",lambda c: exc(c)[0].update(stabilizer=25))
mut("orbit row deleted",lambda c: c["orbit_table"].pop())
mut("other-leftover separation forged",
    lambda c: exc(c)[0].update(L_AE=[13]))
mut("root vector corrupted (orthogonality flip)",
    lambda c: c["roots"].__setitem__(0,[2,0,0,0,0,0,0,0]))
for name,ok in tests: print(("PASS" if ok else "FAIL"),name)
assert all(ok for _,ok in tests)
print(f"ADVERSARIAL {len(tests)}/{len(tests)} PASS")
