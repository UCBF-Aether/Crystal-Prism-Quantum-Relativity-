#!/usr/bin/env python3
"""Independent verifier: orbit partition via scipy connected components (different
algorithm from generator label propagation); energies recomputed from selections."""
import collections, itertools, json, sys
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
# Rebuild root data independently from Cartan data duplicated here
def cartan(n,edges):
 A=[[0]*n for _ in range(n)]
 for i in range(n):A[i][i]=2
 for i,j in edges:A[i][j]=A[j][i]=-1
 return A
SYS={
 'E6':(cartan(6,[(0,2),(2,3),(3,4),(4,5),(1,3)]),[1,2,2,3,2,1],
       [('D5',('s',[0,1,2,3,4])),('A5+A1',('e',1)),('A2+A2+A2',('e',3))]),
 'E7':(cartan(7,[(0,2),(2,3),(3,4),(4,5),(5,6),(1,3)]),[2,2,3,4,3,2,1],
       [('E6',('s',[0,1,2,3,4,5])),('D6+A1',('e',0)),('A7',('e',1))]),
 'D8':(cartan(8,[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(5,7)]),[1,2,2,2,2,2,1,1],
       [('D7',('s',[1,2,3,4,5,6,7])),('A7',('s',[0,1,2,3,4,5,6])),('D4+D4',('e',3))]),
}
def build(A,theta,fams):
 n=len(A);R=set(tuple(1 if i==j else 0 for i in range(n)) for j in range(n));front=list(R)
 while front:
  v=front.pop()
  for i in range(n):
   w=list(v);w[i]-=sum(v[j]*A[j][i] for j in range(n));w=tuple(w)
   if w not in R:R.add(w);front.append(w)
 R=sorted(R);idx={r:i for i,r in enumerate(R)}
 plus=[0]*len(R)
 for i,v in enumerate(R):
  for j,w in enumerate(R):
   if sum(v[a]*A[a][b]*w[b] for a in range(n) for b in range(n))==1:plus[i]|=1<<j
 ext=[tuple(1 if i==j else 0 for i in range(n)) for j in range(n)]+[tuple(-x for x in theta)]
 gens=[]
 for i in range(n):
  g=[]
  for r in R:
   w=list(r);w[i]-=sum(r[j]*A[j][i] for j in range(n));g.append(idx[tuple(w)])
  gens.append(g)
 families=[]
 for fname,(kind,v) in fams:
  vecs=[ext[i] for i in v] if kind=='s' else [ext[i] for i in range(n+1) if i!=v]
  sub=set(vecs);front=list(vecs)
  while front:
   x=front.pop()
   for s in vecs:
    pair=sum(x[a]*A[a][b]*s[b] for a in range(n) for b in range(n))
    w=tuple(x[k]-pair*s[k] for k in range(n))
    if w not in sub:sub.add(w);front.append(w)
  seed=sum(1<<idx[r] for r in sub);seen={seed};front=[seed]
  while front:
   mask=front.pop();mem=[i for i in range(len(R)) if mask>>i&1]
   for g in gens:
    nm=0
    for i in mem:nm|=1<<g[i]
    if nm not in seen:seen.add(nm);front.append(nm)
  masks=sorted(seen);pos={m:i for i,m in enumerate(masks)};perms=[]
  for g in gens:
   perm=[]
   for mask in masks:
    nm=0
    for i in range(len(R)):
     if mask>>i&1:nm|=1<<g[i]
    perm.append(pos[nm])
   perms.append(np.array(perm,dtype=np.int64))
  families.append({'name':fname,'roots':len(sub),'masks':masks,'perms':perms})
 return R,plus,families
def components(sizes,gen_perms):
 strides=[];acc=1
 for s in reversed(sizes):strides.append(acc);acc*=s
 strides=list(reversed(strides));total=acc
 idx=np.indices(sizes,dtype=np.int64).reshape(len(sizes),-1)
 rows=[];cols=[]
 base=np.arange(total,dtype=np.int64)
 for gp in gen_perms:
  nb=np.zeros(total,dtype=np.int64)
  for p in range(len(sizes)):nb+=gp[p][idx[p]]*strides[p]
  rows.append(base);cols.append(nb)
 rows=np.concatenate(rows);cols=np.concatenate(cols)
 g=csr_matrix((np.ones(len(rows),dtype=np.int8),(rows,cols)),shape=(total,total))
 ncomp,labels=connected_components(g,directed=False)
 return ncomp,labels,strides
def energy(masks,plus,nroots):
 k=len(masks);nc=1<<k;full=(1<<nroots)-1;classes=[]
 for bits in range(nc):
  m=full
  for j,s in enumerate(masks):m&=s if bits>>j&1 else ~s
  classes.append(m&full)
 return [sum(sum(bin(plus[i]&classes[c]).count('1')**2 for c in range(nc))
             for i in range(nroots) if classes[b]>>i&1) for b in range(nc)],classes
def main():
 cert=json.loads((HERE/'certificate.json').read_text());checks=[]
 for name,(A,theta,fams) in SYS.items():
  R,plus,families=build(A,theta,fams);s=cert['systems'][name];n=len(A)
  checks.append((f'{name} roots',len(R)==s['roots']))
  checks.append((f'{name} families',[(f['name'],f['roots'],len(f['masks'])) for f in families]==
                 [(f['name'],f['subsystem_roots'],f['count']) for f in s['families']]))
  sizes=[len(f['masks']) for f in families]
  ncomp,labels,strides=components(sizes,[[families[p]['perms'][g] for p in range(3)] for g in range(n)])
  checks.append((f'{name} triple orbits',ncomp==len(s['triples']['rows'])))
  # energies of triple reps
  ok=True
  for r in s['triples']['rows']:
   masks=[families[p]['masks'][r['selection'][p]] for p in range(3)]
   e,_=energy(masks,plus,len(R));ok&=e==r['energy']
  checks.append((f'{name} triple energies',ok))
  total_q=0;ok=True;coll_ok=True
  for fourth in range(3):
   sizes4=sizes+[sizes[fourth]]
   ncomp,labels,strides=components(sizes4,[[families[p]['perms'][g] for p in range(3)]+[families[fourth]['perms'][g]] for g in range(n)])
   meta=s['quadruples']['by_fourth'][fourth]
   checks.append((f'{name} quad {meta["fourth_family"]} orbits',ncomp==meta['orbits']))
   total_q+=ncomp
   # collision reps in this fourth family must lie in different components
   rows=[r for r in s['quadruples']['rows'] if r['fourth_family']==meta['fourth_family']]
   for r in rows:
    masks=[families[p]['masks'][r['selection'][p]] for p in range(3)]+[families[fourth]['masks'][r['selection'][3]]]
    e,_=energy(masks,plus,len(R));ok&=e==r['energy']
   for coll in s['quadruples']['analysis']['collisions']:
    cr=[s['quadruples']['rows'][i] for i in coll if s['quadruples']['rows'][i]['fourth_family']==meta['fourth_family']]
    if len(cr)>1:
     states=[sum(cr_i['selection'][p]*strides[p] for p in range(4)) for cr_i in cr]
     coll_ok&=len({labels[st] for st in states})==len(states)
  checks.append((f'{name} quad total',total_q==len(s['quadruples']['rows'])))
  checks.append((f'{name} quad energies',ok))
  checks.append((f'{name} collisions nonconjugate',coll_ok))
  rows=s['quadruples']['rows']
  checks.append((f'{name} quad key distinct',
    len({tuple(r['energy'][:8]) for r in rows})==s['quadruples']['analysis']['key']['distinct']))
  checks.append((f'{name} quad full16 distinct',
    len({tuple(r['energy']) for r in rows})==len(rows)))
  trows=s['triples']['rows']
  checks.append((f'{name} triple key distinct',
    len({tuple(r['energy']) for r in trows})==len(trows)))
 for label,ok in checks:print(('PASS' if ok else 'FAIL'),label)
 print(f"{sum(ok for _,ok in checks)}/{len(checks)} PASS")
 assert all(ok for _,ok in checks)
if __name__=='__main__':main()
