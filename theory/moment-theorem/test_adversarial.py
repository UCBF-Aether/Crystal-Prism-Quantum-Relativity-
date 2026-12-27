#!/usr/bin/env python3
"""Crew 6035 adversarial: manifest-refreshed corruptions rejected
mathematically by verify_independent.py (explicit path skips manifest);
unrefreshed tamper rejected by manifest. Positive control must pass."""
import copy, json, os, shutil, subprocess, sys, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
cert=json.load(open(os.path.join(HERE,"certificate.json")))

def run(c,tmp):
    p=os.path.join(tmp,"cert.json"); json.dump(c,open(p,"w"),sort_keys=True)
    return subprocess.run([sys.executable,os.path.join(HERE,"verify_independent.py"),p],
                          capture_output=True,text=True).returncode

def corruptions():
    c=copy.deepcopy(cert); c["types"]=c["types"][:-1]; yield "dropped type",c
    c=copy.deepcopy(cert); c["types"][0]["W"]+=2; yield "altered type W",c
    c=copy.deepcopy(cert); c["types"][0]["count"]+=1; yield "altered type count",c
    c=copy.deepcopy(cert); c["types"][0]["s"]+=1; yield "altered s (breaks Galois symmetry)",c
    c=copy.deepcopy(cert); c["types"][0]["U"]="2"; yield "altered U",c
    c=copy.deepcopy(cert); c["moments"]["5"]="3491533"; yield "altered M5 (fake integrality shift)",c
    c=copy.deepcopy(cert); c["moments"]["4"]="927648"; yield "altered M4 (fake integer)",c
    c=copy.deepcopy(cert); c["unweighted_moments"]["2"]="38594"; yield "altered unweighted M2",c
    c=copy.deepcopy(cert); c["A_table"]["0,4"]="17902085"; yield "altered A04",c
    c=copy.deepcopy(cert); c["terms"]["4"][2]="223776"; yield "altered term (hidden denominator 5)",c
    c=copy.deepcopy(cert); c["delta"]["5"]="16633"; yield "altered Delta5 (breaks 55/3)",c
    c=copy.deepcopy(cert); c["iso"]["3"]="277201"; yield "altered Iso3",c
    c=copy.deepcopy(cert); c["coord3_delta"]["4"]="5401"; yield "altered coord3 Delta4",c
    c=copy.deepcopy(cert); c["inner_product_counts"]["1"]+=2; yield "altered inner-product census",c
    c=copy.deepcopy(cert); c["totals"]["weighted_pairs"]+=1; yield "altered totals",c

results=[]
with tempfile.TemporaryDirectory() as tmp:
    results.append(("positive control accepted",run(cert,tmp)==0))
    for name,c in corruptions():
        results.append((f"rejected: {name}",run(c,tmp)!=0))
    d=os.path.join(tmp,"pkg"); os.makedirs(d)
    for f in ("verify_independent.py","certificate.json","manifest.sha256"):
        shutil.copy(os.path.join(HERE,f),os.path.join(d,f))
    bad=copy.deepcopy(cert); bad["moments"]["1"]="43201"
    json.dump(bad,open(os.path.join(d,"certificate.json"),"w"),sort_keys=True)
    r=subprocess.run([sys.executable,os.path.join(d,"verify_independent.py")],
                     capture_output=True,text=True)
    results.append(("rejected: unrefreshed tamper (manifest)",
                    r.returncode!=0 and "FAIL manifest" in r.stdout))
for name,ok in results: print(("PASS " if ok else "FAIL ")+name)
print(f"{sum(ok for _,ok in results)}/{len(results)} adversarial tests pass")
sys.exit(0 if all(ok for _,ok in results) else 1)
