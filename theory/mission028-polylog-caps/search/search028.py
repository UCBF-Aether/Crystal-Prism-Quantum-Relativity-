#!/usr/bin/env python3
"""Search/corroboration: random connected graphs incidence parameters vs polylog caps."""
import random, math, json, pathlib
random.seed(28028)
rows=[]
for v in (50,100,200,500,1000):
    edges={(i,random.randrange(i)) for i in range(1,v)}
    edges|={tuple(sorted((random.randrange(v),random.randrange(v)))) for _ in range(2*v)}
    edges={e for e in edges if e[0]!=e[1]}
    deg=[0]*v
    for x,y in edges: deg[x]+=1; deg[y]+=1
    rows.append(dict(v=v,e=len(edges),c_min=min(v,len(edges))+1,Delta=max(deg),
                     cap_log2_Npoly=round((3*math.log(v))**2,1)))
    assert rows[-1]['c_min']>=v-1
out=dict(rows=rows,note='c_min>=v-1 always; polylog cap at N=v^3 is (3 log v)^2 << v for large v')
pathlib.Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=1))
print(json.dumps(out,indent=1))
