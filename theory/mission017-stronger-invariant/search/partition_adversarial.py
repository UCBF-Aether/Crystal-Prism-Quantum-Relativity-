#!/usr/bin/env python3
import collections, json, random
from pathlib import Path
HERE=Path(__file__).resolve().parent
from partition_test import margins

def hist_key(x,k):
    ncol=1<<k; hist=[collections.Counter() for _ in range(ncol)]
    B=[[0]*ncol for _ in range(ncol)]
    for a in range(ncol):
        for b in range(ncol):
            w=x[a]*(x[b]-1) if a==b else x[a]*x[b]
            if not w: continue
            d=a^b; col=(~d)&(ncol-1)
            hc=[0]*ncol
            for e in range(ncol):
                hc[(~e)&(ncol-1)]=x[a^e]+x[b^e]-2*(e==0)-2*(e==d)
            hc=tuple(hc); hist[col][hc]+=w
            for c in range(ncol): B[col][c]+=w*hc[c]
    return (tuple(map(tuple,B)), tuple(tuple(sorted(h.items())) for h in hist))

def main():
    rng=random.Random(6087); found=[]; total=0; summary={}
    for k,N,trials in [(3,16,60000),(4,16,60000),(5,24,30000),(4,24,30000)]:
        seen={}
        for _ in range(trials):
            total+=1
            x=[0]*(1<<k)
            for _ in range(N): x[rng.randrange(1<<k)]+=1
            key=(margins(x,k),hist_key(x,k))
            if key in seen and seen[key]!=tuple(x):
                y=seen[key]
                if not any(all(y[a]==x[a^s] for a in range(1<<k)) for s in range(1<<k)):
                    found.append({'k':k,'N':N,'x':x,'y':list(y)})
                    print('COLLISION',k,N,x,y,flush=True)
            else: seen[key]=tuple(x)
        summary[f'k{k}_N{N}']={'trials':trials,'distinct':len(seen)}
        print(k,N,'distinct',len(seen),'found',len(found),flush=True)
    json.dump({'trials':total,'summary':summary,'found':found},
              open(HERE/'adversarial_results.json','w'),indent=1)
if __name__=='__main__': main()
