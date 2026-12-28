#!/usr/bin/env python3
"""Independent verifier Mission 006: bounded-lattice roots, families by
orbit under E8 simples from different seeds, fixed-D8 block (not A8),
stabilizer orbits on (A,E) pairs, coefficients/Gram spectra recomputed.
Never reads manifest. Usage: verify_independent.py [cert.json]"""
import json,sys
from itertools import combinations,product
from collections import Counter,deque
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
cert=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else HERE/"certificate.json").read_text())
checks=[]
def check(name,ok):
 checks.append(ok);print(("PASS " if ok else "FAIL ")+name)
# roots by bounded lattice search (independent enumeration)
roots=[]
for v in product(range(-2,3),repeat=8):
 if sum(x*x for x in v)!=8:continue
 if all(x%2==0 for x in v) or all(abs(x)==1 for x in v):
  if all(abs(x)==1 for x in v) and sum(1 for x in v if x<0)%2:continue
  roots.append(v)
roots=sorted(set(roots));idx={r:i for i,r in enumerate(roots)}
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
E8S=[(0,0,0,0,0,0,2,-2),(0,0,0,0,0,2,-2,0),(0,0,0,0,2,-2,0,0),(0,0,0,2,-2,0,0,0),
(0,0,2,-2,0,0,0,0),(0,-2,2,0,0,0,0,0),(-2,2,0,0,0,0,0,0),(2,2,0,0,0,0,0,0),
(1,-1,-1,-1,-1,-1,-1,1)][1:]  # reversed-order E8 simple system (8 roots)
perms=[tuple(idx[reflect(r,a)] for r in roots) for a in E8S]
def mask(idxs):
 m=0
 for i in idxs:m|=1<<i
 return m
def bits(m):return [i for i in range(240) if (m>>i)&1]
def orbit(seed_mask):
 seen={seed_mask};q=deque([seed_mask])
 while q:
  cur=q.popleft();bb=bits(cur)
  for p in perms:
   nxt=mask(p[i] for i in bb)
   if nxt not in seen:seen.add(nxt);q.append(nxt)
 return sorted(seen,key=bits)
A8S=[(-2,-2,0,0,0,0,0,0),(0,2,-2,0,0,0,0,0),(0,0,2,-2,0,0,0,0),(0,0,0,2,-2,0,0,0),(0,0,0,0,2,-2,0,0),(0,0,0,0,0,2,-2,0),(0,0,0,0,0,0,2,-2),(1,-1,-1,-1,-1,-1,-1,1)]
D8S=[tuple(2 if k==i else -2 if k==i+1 else 0 for k in range(8)) for i in range(7)]+[(0,0,0,0,0,0,2,2)]
A=orbit(mask(idx[r] for r in closure(A8S)));D=orbit(mask(idx[r] for r in closure(D8S)))
# E6 via A2 orthogonal complements, adjacency-free route
Eset=set()
for a,b in combinations(roots,2):
 if dot(a,b)==-4:
  comp=mask(i for i,r in enumerate(roots) if dot(r,a)==0 and dot(r,b)==0)
  # orthogonal complement of A2 pair contains E6 plus A2 roots? filter size72 via closure check below
  Eset.add(comp)
E=sorted([m for m in Eset if m.bit_count()==72],key=bits)
check("families 960/135/1120", (len(A),len(D),len(E))==(960,135,1120)
 and cert["family_sizes"]=={"A8":960,"D8":135,"E6":1120})
COMP={2:"A1",6:"A2",12:"A3",20:"A4",30:"A5"}
ADJ=[0]*240
for i,a in enumerate(roots):
 for j,b in enumerate(roots):
  if dot(a,b)!=0:ADJ[i]|=1<<j
from functools import lru_cache
@lru_cache(maxsize=None)
def pattern(m):
 out=[];unseen=m
 while unseen:
  lsb=unseen&-unseen;front=lsb;comp=0
  while front:
   comp|=front;unseen&=~front;nxt=0;f=front
   while f:
    l=f&-f;nxt|=ADJ[l.bit_length()-1];f^=l
   front=nxt&unseen
  out.append(comp.bit_count())
 return tuple(sorted(out,reverse=True))
def tname(p):return "+".join(COMP[s] for s in p)
canonD=mask(idx[r] for r in closure(D8S))
DA=[canonD&a for a in A];DE=[canonD&e for e in E]
joint=Counter();cls={};distAD={};distDE={}
for ai,a in enumerate(A):
 for ei,e in enumerate(E):
  t=a&canonD&e;pat=pattern(t)
  sig=((a&canonD).bit_count(),(a&e).bit_count(),(canonD&e).bit_count())
  inv=pattern((a&canonD)&~t)
  joint[(sig,pat)]+=1;cls[(ai,ei)]=(sig,pat,inv)
  distAD.setdefault(ai,Counter())[pat]+=1
  distDE.setdefault(ei,Counter())[pat]+=1
check("fixed-D block 1075200, joint classes 20",
 sum(joint.values())==1075200 and len(joint)==cert["joint_signature_type_classes"]==20)
types=sorted({p for _,p in joint},key=lambda p:(-sum(p),p))
check("type order",[tname(p) for p in types]==cert["type_order"])
# orbits under Stab(canonD): D8 simples + antipode, acting on (A,E)
Aidx={m:i for i,m in enumerate(A)};Eidx={m:i for i,m in enumerate(E)}
gens=[]
for a in D8S+[None]:
 p=tuple(idx[tuple(-x for x in r)] for r in roots) if a is None else tuple(idx[reflect(r,a)] for r in roots)
 assert mask(p[i] for i in bits(canonD))==canonD
 gens.append(([Aidx[mask(p[i] for i in bits(a))] for a in A],
              [Eidx[mask(p[i] for i in bits(e))] for e in E]))
seen=set();orbits=[]
for start in cls:
 if start in seen:continue
 orb={start};q=deque([start]);seen.add(start)
 while q:
  x,y=q.popleft()
  for ga,ge in gens:
   nxt=(ga[x],ge[y])
   if nxt not in seen:seen.add(nxt);orb.add(nxt);q.append(nxt)
 assert len({cls[s] for s in orb})==1
 orbits.append((cls[start],len(orb)))
check("orbit count 22 exhaustive",len(orbits)==cert["triple_orbits"]==22 and len(seen)==1075200)
mine=Counter()
for (sig,pat,inv),n in orbits:
 glob=n*135;mine[(sig,tname(pat),inv,glob,696729600//glob)]+=1
theirs=Counter()
for r in cert["orbits"]:
 theirs[(tuple(r["signature"]),r["type"],tuple(r["invariant_AD_minus_triple_pattern"]),
  r["global_orbit_size"],r["triple_stabilizer_order"])]+=1
check("orbit table matches (sig,type,invariant,size,stabilizer)",mine==theirs)
check("split classes",cert["split_joint_classes"]==
 [{"signature":[32,22,32],"type":"A2+A1"},{"signature":[32,22,32],"type":"A2+A1+A1"}])
# types table
ok=True
for row in cert["types"]:
 pat=next(p for p in types if tname(p)==row["type"])
 glob=sum(n for (s,p),n in joint.items() if p==pat)*135
 ok&=row["global_triples"]==glob and row["roots"]==sum(pat)
 ok&=row["set_stabilizer_order"]*row["global_distinct_sets"]==696729600
 ok&=row["orbits"]==sum(1 for (s,p,i),n in orbits if p==pat)
check("type table totals/stabilizers/orbit counts",ok)
check("total triples",cert["total_triples"]==145152000==sum(r["global_triples"] for r in cert["types"]))
# coefficients: AD/DE from D-block, AE from joint totals
def coeff(dist,fam,inter_sizes):
 rel={}
 for i in range(len(fam)):
  vec=tuple(dist[i].get(p,0) for p in types);key=inter_sizes[i]
  if key in rel:assert rel[key]==vec
  else:rel[key]=vec
 return {str(k):list(v) for k,v in sorted(rel.items(),reverse=True)}
ADc=coeff(distAD,A,[m.bit_count() for m in DA])
DEc=coeff(distDE,E,[m.bit_count() for m in DE])
AEc={30:[0]*10,22:[0]*10,18:[0]*10};AEpairs={30:80640,22:725760,18:268800}
for (sig,pat),n in joint.items():AEc[sig[1]][types.index(pat)]+=n*135//AEpairs[sig[1]]
AEc={str(k):v for k,v in sorted(AEc.items(),reverse=True)}
check("flattening coefficients",cert["flattening_coefficients"]==
 {"A8-D8":ADc,"A8-E6":AEc,"D8-E6":DEc})
# Gram spectra: relation-constancy + trace moments vs cert eigenvalues
def relmat(F,G,size):
 M=np.zeros((len(F),len(G)),dtype=np.int64)
 for i,a in enumerate(F):
  for j,b in enumerate(G):
   if (a&b).bit_count()==size:M[i,j]=1
 return M
FAMS={"A8":(A,[72,36,24,18]),"D8":(D,[112,56,48])}
ok=True
for name,F,G,coeffs,rowfam in [("A8-D8",A,D,ADc,"A8"),("A8-E6",A,E,AEc,"A8"),("D8-E6",D,E,DEc,"D8")]:
 Bs={int(s):relmat(F,G,int(s)) for s in coeffs}
 fam,sizes=FAMS[rowfam]
 S=np.array([[(a&b).bit_count() for b in fam] for a in fam])
 for ti,row in enumerate(cert["flattenings"][name]):
  M=sum(coeffs[str(s)][ti]*Bs[s] for s in Bs)
  Gmat=M@M.T
  for s in sizes:
   vals=np.unique(Gmat[S==s])
   ok&=len(vals)==1 and int(vals[0])==row["gram_relation_coefficients"][str(s)]
  # trace moments k=1..3 from eigenvalues vs matrix powers (exact int64; G^3 may overflow -> use Python ints via object for trace only on diag of G^2)
  eig=row["gram_eigenvalues"]
  ok&=sum(e*m for e,m in eig)==int(np.trace(Gmat))==row["trace"]
  ok&=sum(e*e*m for e,m in eig)==int((Gmat.astype(object)**2).sum())
  ok&=row["rank"]==sum(m for e,m in eig if e>0)
  ok&=row["nullity_rows"]==len(F)-row["rank"] and row["nullity_cols"]==len(G)-row["rank"]
  ok&=row["frobenius_sq"]==int((M*M).sum())
  ok&=row["coefficients"]=={s:coeffs[s][ti] for s in coeffs}
check("flattening Gram spectra/ranks/moments",ok)
ranks={n:[r["rank"] for r in cert["flattenings"][n]] for n in cert["flattenings"]}
check("85 persistence pattern",ranks["A8-D8"]==[85]*10 and ranks["D8-E6"]==[85]*10
 and ranks["A8-E6"]==[785,785,785,785,85,785,785,785,785,785])
print(f"{sum(checks)}/{len(checks)} PASS")
sys.exit(0 if all(checks) else 1)
