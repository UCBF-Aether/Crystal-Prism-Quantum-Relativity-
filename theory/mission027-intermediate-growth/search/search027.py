#!/usr/bin/env python3
"""Checked corroboration: parameter values on encoding/padding families,
growth-regime table arithmetic. Not proof."""
import json, math, pathlib
rows=[]
for v in [8,16,32,64]:
    e=v*(v-1)//4  # representative dense-ish graph
    for alpha in [0.5,0.25]:
        N=int(v**(2/alpha))
        rows.append({"v":v,"alpha":alpha,"N":N,"cap_N_alpha":round(N**alpha,1),
                     "cmin_encoding":v+1,"padding":N-2*e,"poly_in_v":True})
for name,f in [("logN",lambda N:math.log(N)),("logN^2",lambda N:math.log(N)**2),
               ("sqrtN",lambda N:math.sqrt(N))]:
    N=10**12
    rows.append({"cap":name,"f(1e12)":round(f(N),2)})
out={"rows":rows,"note":"corroboration only; theorems in PAPER.md"}
pathlib.Path(__file__).with_name("results.json").write_text(json.dumps(out,indent=1))
print(f"search027 {len(rows)} rows written")
