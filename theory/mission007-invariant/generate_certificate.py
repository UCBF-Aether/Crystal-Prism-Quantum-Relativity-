#!/usr/bin/env python3
"""Mission 007 certificate generator. Roots scaled x2 integers; dot/4 is
the E8 inner product (roots have norm 2). Families rebuilt from seeds and
orbited under all 240 root reflections. Fixed-A8 block exhaustive."""
import itertools, json, collections
from pathlib import Path
roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (2,-2):
        for sj in (2,-2):
            v=[0]*8; v[i]=si; v[j]=sj; roots.append(tuple(v))
for s in itertools.product((1,-1),repeat=8):
    if s.count(-1)%2==0: roots.append(s)
assert len(roots)==240
idx={r:k for k,r in enumerate(roots)}
def dot(a,b): return sum(x*y for x,y in zip(a,b))//4
refl=[]
for a in roots:
    refl.append([idx[tuple(r[k]-dot(r,a)*a[k] for k in range(8))] for r in roots])
def mask_of(s):
    m=0
    for i in s: m|=1<<i
    return m
def act(m,p):
    o=0
    while m:
        b=m&-m; o|=1<<p[b.bit_length()-1]; m^=b
    return o
def orbit(seed):
    seen={seed}; fr=[seed]
    while fr:
        c=fr.pop()
        for p in refl:
            n=act(c,p)
            if n not in seen: seen.add(n); fr.append(n)
    return sorted(seen)
Dseed=mask_of([i for i,r in enumerate(roots) if sum(1 for x in r if x)==2])
a2=next((i,j) for i in range(240) for j in range(240) if dot(roots[i],roots[j])==-1)
Eseed=mask_of([i for i,r in enumerate(roots)
               if dot(r,roots[a2[0]])==0 and dot(r,roots[a2[1]])==0])
chain=[]
def bt():
    if len(chain)==8: return True
    for i in range(240):
        if all(dot(roots[i],roots[c])==(-1 if k==len(chain)-1 else 0)
               for k,c in enumerate(chain)):
            chain.append(i)
            if bt(): return True
            chain.pop()
    return False
assert bt()
Aset=set(chain); fr=list(chain)
while fr:
    c=fr.pop()
    for ci in chain:
        n=refl[ci][c]
        if n not in Aset: Aset.add(n); fr.append(n)
Aseed=mask_of(Aset)
A_fam,D_fam,E_fam=orbit(Aseed),orbit(Dseed),orbit(Eseed)
assert (len(A_fam),len(D_fam),len(E_fam))==(960,135,1120)
adj=[0]*240
for i in range(240):
    for j in range(240):
        if i!=j and dot(roots[i],roots[j])!=0: adj[i]|=1<<j
def pattern(m):
    sizes=[]
    while m:
        b=m&-m; stack=[b.bit_length()-1]; m^=b; s=0
        while stack:
            u=stack.pop(); s+=1; nb=adj[u]&m
            while nb:
                bb=nb&-nb; stack.append(bb.bit_length()-1); m^=bb; nb^=bb
        sizes.append(s)
    return tuple(sorted(sizes,reverse=True))
TYPE={(30,):"A5",(20,2):"A4+A1",(20,):"A4",(6,6,2):"A2+A2+A1",
      (12,2):"A3+A1",(6,6):"A2+A2",(12,):"A3",(6,2,2):"A2+A1+A1",
      (6,2):"A2+A1",(2,2,2):"A1+A1+A1"}
A0=Aseed; W=696729600
records={}
for di,D in enumerate(D_fam):
    AD=A0&D
    for ei,E in enumerate(E_fam):
        T=AD&E
        records[(di,ei)]={
          "signature":(bin(AD).count('1'),bin(A0&E).count('1'),bin(D&E).count('1')),
          "type":TYPE[pattern(T)],
          "L_AD":pattern(AD&~T),"L_AE":pattern((A0&E)&~T),
          "L_DE":pattern((D&E)&~T)}
# stabilizer generators: A8 chain reflections + antipode
antipode=[idx[tuple(-x for x in r)] for r in roots]
D_index={m:i for i,m in enumerate(D_fam)}; E_index={m:i for i,m in enumerate(E_fam)}
gens=[]
for p in [refl[c] for c in chain]+[antipode]:
    assert act(A0,p)==A0
    gens.append(([D_index[act(D,p)] for D in D_fam],
                 [E_index[act(E,p)] for E in E_fam]))
parent=list(range(135*1120))
def find(x):
    while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
    return x
for dp,ep in gens:
    for di in range(135):
        for ei in range(1120):
            ra,rb=find(di*1120+ei),find(dp[di]*1120+ep[ei])
            if ra!=rb: parent[ra]=rb
orbits=collections.defaultdict(list)
for di in range(135):
    for ei in range(1120): orbits[find(di*1120+ei)].append((di,ei))
assert len(orbits)==22
def members(m): return [i for i in range(240) if m>>i&1]
orbit_rows=[]; exceptional=[]
for mem in orbits.values():
    vals={(records[m]["signature"],records[m]["type"],records[m]["L_AD"],
           records[m]["L_AE"],records[m]["L_DE"]) for m in mem}
    assert len(vals)==1, vals
    sig,typ,lad,lae,lde=next(iter(vals))
    di,ei=mem[0]; gsize=len(mem)*960
    row={"signature":list(sig),"type":typ,"L_AD":list(lad),
         "L_AE":list(lae),"L_DE":list(lde),"block_size":len(mem),
         "global_size":gsize,"stabilizer":W//gsize,
         "representative":{"A_roots":members(A0),
                           "D_roots":members(D_fam[di]),
                           "E_roots":members(E_fam[ei]),
                           "D_index":di,"E_index":ei}}
    orbit_rows.append(row)
    if sig==(32,22,32) and typ in ("A2+A1","A2+A1+A1"):
        exceptional.append(row)
orbit_rows.sort(key=lambda r:(r["signature"],r["type"],-r["global_size"]))
exceptional.sort(key=lambda r:(r["type"],-r["global_size"]))
joint={(r["signature"][0],r["signature"][1],r["signature"][2],r["type"])
       for r in orbit_rows}
assert len(joint)==20 and len(exceptional)==4
assert sum(r["global_size"] for r in orbit_rows)==145152000
exp={("A2+A1",29030400):([14,10],24),("A2+A1",14515200):([18,6],48),
     ("A2+A1+A1",14515200):([16,6],48),("A2+A1+A1",7257600):([12,10],96)}
for r in exceptional:
    assert (r["L_AD"],r["stabilizer"])==exp[(r["type"],r["global_size"])],r
cert={"mission":"007","invariant":"L(a,d,e)=sorted component sizes of "
  "non-orthogonality graph on (a cap d) minus (a cap d cap e)",
 "root_convention":"scaled x2 integer roots; inner product = scaled dot/4; "
  "roots norm 2; orthogonal iff inner product 0",
 "roots":roots,"family_sizes":{"A8":960,"D8":135,"E6":1120},
 "triples":145152000,"joint_classes":20,"orbits":22,
 "orbit_table":orbit_rows,"exceptional_witnesses":exceptional,
 "other_leftover_audit":[{"type":r["type"],"global_size":r["global_size"],
   "L_AD":r["L_AD"],"L_AE":r["L_AE"],"L_DE":r["L_DE"]}
   for r in exceptional],
 "hypotheses_imported":["family completeness (Missions 001-003 lemmas)",
   "20 joint classes / 22 orbits census (Mission 006 + hostile audit + "
   "specialist validation)","fixed-A8 block x960 lift by W(E8) transitivity"]}
out=Path(__file__).with_name("certificate.json")
out.write_text(json.dumps(cert,indent=1,sort_keys=True)+"\n")
print("orbits",len(orbit_rows),"joint",len(joint))
for r in exceptional:
    print(r["type"],r["global_size"],"L_AD",r["L_AD"],"L_AE",r["L_AE"],
          "L_DE",r["L_DE"],"stab",r["stabilizer"])
print("certificate bytes",out.stat().st_size)
