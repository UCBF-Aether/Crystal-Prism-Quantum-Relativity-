#!/usr/bin/env python3
"""Independent verifier: set-based, shares no code with generator.
Recomputes everything from certificate root sets."""
import json, sys
from pathlib import Path
TYPE={(30,):"A5",(20,2):"A4+A1",(20,):"A4",(6,6,2):"A2+A2+A1",
      (12,2):"A3+A1",(6,6):"A2+A2",(12,):"A3",(6,2,2):"A2+A1+A1",
      (6,2):"A2+A1",(2,2,2):"A1+A1+A1"}
def check(cert):
    fails=[]; roots=[tuple(r) for r in cert["roots"]]
    def dot(i,j): return sum(x*y for x,y in zip(roots[i],roots[j]))
    # scaled dot: orthogonal iff 0; norm check
    if len(roots)!=240 or len(set(roots))!=240: fails.append("roots")
    if any(dot(i,i)!=8 for i in range(240)): fails.append("norms")
    def pattern(idxs):
        rest=set(idxs); sizes=[]
        while rest:
            seed=rest.pop(); comp={seed}; stack=[seed]
            while stack:
                u=stack.pop()
                for v in list(rest):
                    if dot(u,v)!=0:
                        rest.discard(v); comp.add(v); stack.append(v)
            sizes.append(len(comp))
        return sorted(sizes,reverse=True)
    def values(A,D,E):
        T=A&D&E
        return ([len(A&D),len(A&E),len(D&E)],TYPE.get(tuple(pattern(T))),
                pattern((A&D)-T),pattern((A&E)-T),pattern((D&E)-T))
    rows=cert["orbit_table"]
    if len(rows)!=22: fails.append("orbit count")
    if sum(r["global_size"] for r in rows)!=145152000: fails.append("total")
    joint=set(); full=set()
    for r in rows:
        rep=r["representative"]
        A,D,E=(set(rep[k]) for k in ("A_roots","D_roots","E_roots"))
        if (len(A),len(D),len(E))!=(72,112,72): fails.append("rep sizes")
        sig,typ,lad,lae,lde=values(A,D,E)
        if sig!=r["signature"] or typ!=r["type"]: fails.append(f"sig/type {typ}")
        if lad!=r["L_AD"] or lae!=r["L_AE"] or lde!=r["L_DE"]:
            fails.append(f"L values {typ} {lad} {lae} {lde}")
        if r["global_size"]*r["stabilizer"]!=696729600:
            fails.append("orbit-stabilizer")
        joint.add((tuple(sig),typ)); full.add((tuple(sig),typ,tuple(lad)))
        # invariance: all 240 root reflections preserve L_AD
        idx={root:i for i,root in enumerate(roots)}
        for a in range(240):
            def refl_set(S):
                out=set()
                for i in S:
                    d=dot(i,a)//4
                    out.add(idx[tuple(roots[i][k]-d*roots[a][k]
                                      for k in range(8))])
                return out
            try:
                ok=values(refl_set(A),refl_set(D),refl_set(E))[2]==lad
            except KeyError:
                ok=False
            if not ok:
                fails.append("invariance"); break
    if len(joint)!=20: fails.append("joint classes")
    if len(full)!=22: fails.append("full classes")
    exc=[r for r in rows if r["signature"]==[32,22,32]
         and r["type"] in ("A2+A1","A2+A1+A1")]
    exp={("A2+A1",29030400):[14,10],("A2+A1",14515200):[18,6],
         ("A2+A1+A1",14515200):[16,6],("A2+A1+A1",7257600):[12,10]}
    if len(exc)!=4: fails.append("exceptional count")
    for r in exc:
        if r["L_AD"]!=exp.get((r["type"],r["global_size"])):
            fails.append("exceptional L")
    # other leftovers do NOT separate either split
    for typ in ("A2+A1","A2+A1+A1"):
        pair=[r for r in exc if r["type"]==typ]
        if len({tuple(r["L_AE"]) for r in pair})!=1: fails.append("L_AE sep")
        if len({tuple(r["L_DE"]) for r in pair})!=1: fails.append("L_DE sep")
        if len({tuple(r["L_AD"]) for r in pair})!=2: fails.append("L_AD sep")
    return fails
if __name__=="__main__":
    cert=json.loads(Path(__file__).with_name("certificate.json").read_text())
    fails=check(cert)
    print("FAILURES:",fails if fails else "none")
    print("ALL CHECKS PASS" if not fails else "VERIFIER FAIL")
    sys.exit(1 if fails else 0)
