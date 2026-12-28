#!/usr/bin/env python3
"""Mission 006 (Crew 6071): higher-order incidence of A8/D8/E6 in E8.
Exact integer arithmetic; roots x2-scaled. Fixed-A8 block equivalence as
Mission 004. numpy only for exact int64 matrix products.
Named lemmas: family completeness/eigenmatrices (Crews 6064/6065,
Paper 11/6023, E6 scheme), Mission 004 census distinct-set counts,
Mission 005 rank-26 coherent configuration."""
import json
from itertools import combinations, product
from collections import Counter, deque
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
W_ORDER=696729600
roots=[]
for i,j in combinations(range(8),2):
 for si,sj in product((2,-2),repeat=2):
  v=[0]*8;v[i]=si;v[j]=sj;roots.append(tuple(v))
for s in product((1,-1),repeat=8):
 if s.count(-1)%2==0:roots.append(s)
roots=sorted(set(roots));assert len(roots)==240
idx={r:i for i,r in enumerate(roots)}
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def reflect(r,a):
 d=dot(r,a)//4;return tuple(r[k]-d*a[k] for k in range(8))
def closure(simples):
 S=set(simples);q=deque(simples)
 while q:
  r=q.popleft()
  for a in simples:
   s=reflect(r,a)
   if s not in S:S.add(s);q.append(s)
 return S
A8S=[(-2,-2,0,0,0,0,0,0),(0,2,-2,0,0,0,0,0),(0,0,2,-2,0,0,0,0),(0,0,0,2,-2,0,0,0),(0,0,0,0,2,-2,0,0),(0,0,0,0,0,2,-2,0),(0,0,0,0,0,0,2,-2),(1,-1,-1,-1,-1,-1,-1,1)]
D8S=[tuple(2 if k==i else -2 if k==i+1 else 0 for k in range(8)) for i in range(7)]+[(0,0,0,0,0,0,2,2)]
E8S=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0),(-2,2,0,0,0,0,0,0),(0,-2,2,0,0,0,0,0),(0,0,-2,2,0,0,0,0),(0,0,0,-2,2,0,0,0),(0,0,0,0,-2,2,0,0),(0,0,0,0,0,-2,2,0)]
perms=[tuple(idx[reflect(r,a)] for r in roots) for a in E8S]
def mask(idxs):
 m=0
 for i in idxs:m|=1<<i
 return m
def bits(m):return [i for i in range(240) if (m>>i)&1]
def orbit(canon):
 start=mask(idx[r] for r in canon);seen={start};q=deque([start])
 while q:
  cur=q.popleft();bb=bits(cur)
  for p in perms:
   nxt=mask(p[i] for i in bb)
   if nxt not in seen:seen.add(nxt);q.append(nxt)
 return sorted(seen,key=bits)
A=orbit(closure(A8S));D=orbit(closure(D8S))
a2=set()
for a,b in combinations(roots,2):
 if dot(a,b)==-4:
  s=frozenset(closure([a,b]))
  if len(s)==6:a2.add(s)
E=sorted({mask(i for i,r in enumerate(roots) if all(dot(r,t)==0 for t in s)) for s in a2},key=bits)
assert (len(A),len(D),len(E))==(960,135,1120)
canon=mask(idx[r] for r in closure(A8S));assert canon in set(A)
COMP={2:"A1",6:"A2",12:"A3",20:"A4",30:"A5"}
def pattern(m):
 unseen=set(bits(m));out=[]
 while unseen:
  seed=unseen.pop();stack=[seed];comp=[seed]
  while stack:
   x=stack.pop()
   for y in list(unseen):
    if dot(roots[x],roots[y])!=0:unseen.discard(y);stack.append(y);comp.append(y)
  out.append(len(comp))
 return tuple(sorted(out,reverse=True))
def tname(pat):return "+".join(COMP[s] for s in pat)
AD=[canon&d for d in D];AE=[canon&e for e in E]
# fixed block: joint, invariant, distributions
joint=Counter();inv_class=Counter();cls={};distAD={};distAE={}
for di,d in enumerate(D):
 for ei,e in enumerate(E):
  t=AD[di]&e;pat=pattern(t)
  sig=(AD[di].bit_count(),AE[ei].bit_count(),(d&e).bit_count())
  inv=pattern(AD[di]&~t)  # component pattern of (A cap D) minus triple
  joint[(sig,pat)]+=1;inv_class[(sig,pat,inv)]+=1;cls[(di,ei)]=(sig,pat,inv)
  distAD.setdefault(di,Counter())[pat]+=1
  distAE.setdefault(ei,Counter())[pat]+=1
assert sum(joint.values())==151200
types=sorted({p for _,p in joint},key=lambda p:(-sum(p),p))
assert len(types)==10 and len(joint)==20
# orbit partition under Stab(canon A): A8 simple reflections + antipode
Didx={m:i for i,m in enumerate(D)};Eidx={m:i for i,m in enumerate(E)}
gens=[]
for a in A8S+[None]:
 if a is None:p=tuple(idx[tuple(-x for x in r)] for r in roots)
 else:p=tuple(idx[reflect(r,a)] for r in roots)
 # generator fixes canon A8 setwise
 assert mask(p[i] for i in bits(canon))==canon
 gens.append(([Didx[mask(p[i] for i in bits(d))] for d in D],
              [Eidx[mask(p[i] for i in bits(e))] for e in E]))
seen=set();orbits=[]
for start in cls:
 if start in seen:continue
 orb={start};q=deque([start]);seen.add(start)
 while q:
  x,y=q.popleft()
  for gd,ge in gens:
   nxt=(gd[x],ge[y])
   if nxt not in seen:seen.add(nxt);orb.add(nxt);q.append(nxt)
 # invariant constant on orbit, orbit inside one invariant class
 assert len({cls[s] for s in orb})==1
 orbits.append((cls[start],len(orb),start))
assert len(seen)==151200
# invariant classes exactly equal orbits (sizes match per class)
assert Counter((c,n) for c,n,_ in orbits)==Counter((k,v) for k,v in inv_class.items())
orbit_rows=[]
for (sig,pat,inv),n,(di,ei) in sorted(orbits,key=lambda o:(o[0][0],-sum(o[0][1]),o[0][2])):
 glob=n*960;assert W_ORDER%glob==0
 orbit_rows.append({"signature":list(sig),"type":tname(pat),"pattern":list(pat),
  "invariant_AD_minus_triple_pattern":list(inv),"block_orbit_size":n,
  "global_orbit_size":glob,"triple_stabilizer_order":W_ORDER//glob,
  "representative":{"d8_index":di,"e6_index":ei,
   "triple_roots":bits(canon&D[di]&E[ei])}})
split=[r for r in orbit_rows if sum(1 for s in orbit_rows if s["signature"]==r["signature"] and s["type"]==r["type"])>1]
# flattening coefficients
def coeff_table(dist,fam,inter):
 rel={}
 for i in range(len(fam)):
  vec=tuple(dist[i].get(p,0) for p in types)
  key=inter[i].bit_count()
  if key in rel:assert rel[key]==vec
  else:rel[key]=vec
 return {k:list(v) for k,v in sorted(rel.items(),reverse=True)}
ADc=coeff_table(distAD,D,AD);AEc=coeff_table(distAE,E,AE)
DEpairs={40:30240,32:120960};DEc={40:[0]*10,32:[0]*10}
for (sig,pat),n in joint.items():
 assert (n*960)%DEpairs[sig[2]]==0
 DEc[sig[2]][types.index(pat)]+=n*960//DEpairs[sig[2]]
# relation matrices + Gram spectra
def relmat(F,G,size):
 M=np.zeros((len(F),len(G)),dtype=np.int64)
 for i,a in enumerate(F):
  for j,b in enumerate(G):
   if (a&b).bit_count()==size:M[i,j]=1
 return M
FAMS={"A8":(A,[72,36,24,18],[[1,84,315,560],[1,24,15,-40],[1,-12,27,-16],[1,0,-9,8]],[1,84,175,700]),
"D8":(D,[112,56,48],[[1,64,70],[1,4,-5],[1,-8,7]],[1,84,50]),
"E6":(E,[72,40,24,20,12],[[1,81,270,648,120],[1,33,30,-24,-40],[1,21,-30,-12,20],[1,-3,-6,12,-4],[1,-3,18,-24,8]],[1,35,84,700,300])}
def gram_spectrum(M,rowfam):
 fam,sizes,P,mult=FAMS[rowfam]
 G=M@M.T;coeff={}
 S=np.zeros((len(fam),len(fam)),dtype=np.int64)
 for i,a in enumerate(fam):
  for j,b in enumerate(fam):S[i,j]=(a&b).bit_count()
 for s in sizes:
  vals=np.unique(G[S==s]);assert len(vals)==1,(rowfam,s,vals)
  coeff[s]=int(vals[0])
 eigs=[sum(coeff[s]*p for s,p in zip(sizes,row)) for row in P]
 assert all(e>=0 for e in eigs)
 rank=sum(m for m,e in zip(mult,eigs) if e>0)
 return {"gram_relation_coefficients":{str(s):coeff[s] for s in sizes},
  "gram_eigenvalues":[[e,m] for e,m in zip(eigs,mult)],
  "rank":rank,"nullity_rows":len(fam)-rank,
  "trace":int(np.trace(G)),"frobenius_sq":int((M*M).sum())}
flattenings={}
for name,F,G,coeffs,rowfam in [("A8-D8",A,D,ADc,"A8"),("A8-E6",A,E,AEc,"A8"),("D8-E6",D,E,DEc,"D8")]:
 Bs={s:relmat(F,G,s) for s in coeffs};rows=[]
 for ti,pat in enumerate(types):
  M=sum(coeffs[s][ti]*Bs[s] for s in coeffs)
  spec=gram_spectrum(M,rowfam)
  # column nullity from rank
  spec["nullity_cols"]=len(G)-spec["rank"]
  rows.append({"type":tname(pat),"coefficients":{str(s):coeffs[s][ti] for s in coeffs},**spec})
 flattenings[name]=rows
# distinct triple-set stabilizers (Mission 004 census, named lemma)
DISTINCT={"A5":40320,"A4+A1":241920,"A4":24192,"A2+A2+A1":403200,"A3+A1":151200,
"A2+A2":67200,"A3":7560,"A2+A1+A1":302400,"A2+A1":40320,"A1+A1+A1":37800}
type_rows=[]
for pat in types:
 nm=tname(pat);glob=sum(n for (s,p),n in joint.items() if p==pat)*960
 type_rows.append({"type":nm,"pattern":list(pat),"roots":sum(pat),"global_triples":glob,
  "global_distinct_sets":DISTINCT[nm],"set_stabilizer_order":W_ORDER//DISTINCT[nm],
  "orbits":sum(1 for r in orbit_rows if r["type"]==nm)})
cert={"theorem":"Higher-order incidence of A8/D8/E6 in E8 (Mission 006, Crew 6071)",
"family_sizes":{"A8":960,"D8":135,"E6":1120},"total_triples":145152000,
"joint_signature_type_classes":len(joint),"triple_orbits":len(orbit_rows),
"split_joint_classes":sorted({(tuple(r["signature"]),r["type"]) for r in split},key=str),
"orbits":orbit_rows,"types":type_rows,
"flattening_coefficients":{"A8-D8":{str(k):v for k,v in ADc.items()},
 "A8-E6":{str(k):v for k,v in AEc.items()},"D8-E6":{str(k):v for k,v in DEc.items()}},
"type_order":[tname(p) for p in types],"flattenings":flattenings,
"structure":"22-class Schurian ternary orbital partition of A8xD8xE6; "
 "pairwise signature+triple type gives 20 classes, two of which split "
 "into two Weyl orbits each, separated by component pattern of "
 "(A cap D) minus triple intersection. Flattenings lie in rank-26 "
 "two-point algebra; ternary orbit label is the new information.",
"named_lemmas":["family completeness/eigenmatrices Crews 6064/6065/Paper 11/E6 scheme",
 "Mission 004 distinct-set census","Mission 005 rank-26 coherent configuration"]}
# JSON-ify split keys
cert["split_joint_classes"]=[{"signature":list(s),"type":t} for s,t in
 sorted({(tuple(r["signature"]),r["type"]) for r in split})]
out=json.dumps(cert,indent=1,sort_keys=True)+"\n"
(HERE/"certificate.json").write_text(out)
print("orbits",len(orbit_rows),"joint",len(joint),"split",cert["split_joint_classes"])
for name,rows in flattenings.items():
 print(name,[(r["type"],r["rank"]) for r in rows])
print("cert bytes",len(out))
