#!/usr/bin/env python3
"""Mission 013: generalization challenge E6/E7/D8. Exact integer arithmetic.
Orbit partition by vectorized label propagation under simple-reflection generators."""
import collections, hashlib, itertools, json
from fractions import Fraction
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent

def cartan(n,edges):
 A=[[0]*n for _ in range(n)]
 for i in range(n):A[i][i]=2
 for i,j in edges:A[i][j]=A[j][i]=-1
 return A
SYSTEMS={
 'E6':{'A':cartan(6,[(0,2),(2,3),(3,4),(4,5),(1,3)]),'theta':[1,2,2,3,2,1],'weyl_order':51840,
       'families':[('D5',('s',[0,1,2,3,4])),('A5+A1',('e',1)),('A2+A2+A2',('e',3))]},
 'E7':{'A':cartan(7,[(0,2),(2,3),(3,4),(4,5),(5,6),(1,3)]),'theta':[2,2,3,4,3,2,1],'weyl_order':2903040,
       'families':[('E6',('s',[0,1,2,3,4,5])),('D6+A1',('e',0)),('A7',('e',1))]},
 'D8':{'A':cartan(8,[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(5,7)]),'theta':[1,2,2,2,2,2,1,1],'weyl_order':5160960,
       'families':[('D7',('s',[1,2,3,4,5,6,7])),('A7',('s',[0,1,2,3,4,5,6])),('D4+D4',('e',3))]},
}
def roots(A):
 n=len(A);R=set()
 for i in range(n):
  v=[0]*n;v[i]=1;R.add(tuple(v))
 front=list(R)
 while front:
  v=front.pop()
  for i in range(n):
   pair=sum(v[j]*A[j][i] for j in range(n));w=list(v);w[i]-=pair;w=tuple(w)
   if w not in R:R.add(w);front.append(w)
 return sorted(R)
def reflect(v,i,A):
 pair=sum(v[j]*A[j][i] for j in range(len(A)));w=list(v);w[i]-=pair;return tuple(w)
def subsystem(A,vecs):
 subset=set(vecs);front=list(vecs);n=len(A)
 while front:
  v=front.pop()
  for s in vecs:
   pair=sum(v[a]*A[a][b]*s[b] for a in range(n) for b in range(n))
   w=tuple(v[k]-pair*s[k] for k in range(n))
   if w not in subset:subset.add(w);front.append(w)
 return subset
def sha(o):return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def pop(m):return bin(m).count('1')

def orbit_labels(sizes,gen_perms):
 """sizes: list per position; gen_perms: list over generators of list over positions of perm arrays.
 Returns labels array, reps list, orbit sizes dict rep->size, iterations."""
 strides=[];acc=1
 for s in reversed(sizes):strides.append(acc);acc*=s
 strides=list(reversed(strides));total=acc
 idx=np.indices(sizes,dtype=np.int32).reshape(len(sizes),-1) if total<2**31 else None
 labels=np.arange(total,dtype=np.int64)
 # neighbor state arrays per generator
 neigh=[]
 for gp in gen_perms:
  nb=np.zeros(total,dtype=np.int64)
  for pos in range(len(sizes)):
   nb+=gp[pos][idx[pos]].astype(np.int64)*strides[pos]
  neigh.append(nb)
 it=0
 while True:
  new=labels.copy()
  for nb in neigh:np.minimum(new,labels[nb],out=new)
  it+=1
  if np.array_equal(new,labels):break
  labels=new
  assert it<10000
 reps=np.flatnonzero(labels==np.arange(total))
 counts=np.bincount(labels,minlength=total)
 return labels,reps.tolist(),{int(r):int(counts[r]) for r in reps},it,strides

def decode(state,sizes,strides):
 return [int(state//strides[i]%sizes[i]) for i in range(len(sizes))]

def features_for(masks,plus_masks,pair_masks,nroots):
 k=len(masks);nc=1<<k;full=(1<<nroots)-1
 classes=[]
 for bits in range(nc):
  m=full
  for j,s in enumerate(masks):m&=s if bits>>j&1 else ~s
  classes.append(m&full)
 sizes=[pop(m) for m in classes]
 block=[[sum(pop(plus_masks[i]&classes[c]) for i in range(nroots) if classes[b]>>i&1) for c in range(nc)] for b in range(nc)]
 energy=[]
 for b in range(nc):
  energy.append(sum(sum(pop(plus_masks[i]&classes[c])**2 for c in range(nc)) for i in range(nroots) if classes[b]>>i&1))
 variance=[sizes[b]*energy[b]-sum(block[b][c]**2 for c in range(nc)) for b in range(nc)]
 quotient=[str(Fraction(sum(block[b][c]**2 for c in range(nc)),sizes[b])) if sizes[b] else '0' for b in range(nc)]
 paircounts=[[sum(pop(pair_masks[t][i]&classes[b]) for i in range(nroots) if classes[b]>>i&1) for t in range(5)] for b in range(nc)]
 return {'sizes':sizes,'energy':energy,'block_hash':sha(block),'variance_scaled':variance,
         'quotient_energy':quotient,'paircounts':paircounts}

def distinct(keys):
 c=collections.Counter(keys)
 return {'distinct':len(c),'collision_classes':sum(v>1 for v in c.values()),
         'orbits_in_collisions':sum(v for v in c.values() if v>1),
         'max_collision_size':max(c.values()) if c else 0}
def rank_mod(rows,p=1000003):
 if not rows:return 0
 m=[[x%p for x in r] for r in rows];rank=0
 for col in range(len(m[0])):
  piv=next((i for i in range(rank,len(m)) if m[i][col]%p),None)
  if piv is None:continue
  m[rank],m[piv]=m[piv],m[rank];inv=pow(m[rank][col],-1,p);m[rank]=[x*inv%p for x in m[rank]]
  for i in range(len(m)):
   if i!=rank and m[i][col]:
    f=m[i][col];m[i]=[(x-f*y)%p for x,y in zip(m[i],m[rank])]
  rank+=1
 return rank

def analyze(rows,key_fn,nentries,label):
 keys=[key_fn(r) for r in rows]
 out={'orbits':len(rows),'key':distinct(keys)}
 # collision detail
 by=collections.defaultdict(list)
 for r,k in zip(rows,keys):by[k].append(r['id'])
 out['collisions']=[v for v in by.values() if len(v)>1]
 # comparators
 half=nentries//2
 comp={
  'sizes_keyhalf':[tuple(r['sizes'][:half]) for r in rows],
  'sizes_all':[tuple(r['sizes']) for r in rows],
  'block_counts':[r['block_hash'] for r in rows],
  'quotient_keyhalf':[tuple(r['quotient_energy'][:half]) for r in rows],
  'variance_keyhalf':[tuple(r['variance_scaled'][:half]) for r in rows],
  'paircounts_keyhalf':[tuple(tuple(x) for x in r['paircounts'][:half]) for r in rows],
  'energy_all':[tuple(r['energy']) for r in rows],
 }
 out['comparators']={k:distinct(v) for k,v in comp.items()}
 # minimal subsets of key entries
 E=[list(k) for k in keys];subs={}
 if out['key']['collision_classes']==0:
  for n in range(1,half+1):
   suff=[list(s) for s in itertools.combinations(range(half),n)
         if len({tuple(e[i] for i in s) for e in E})==len(rows)]
   subs[str(n)]=suff
   if suff:break
 out['sufficient_subsets_by_size']=subs
 out['leave_one_out']={str(b):distinct([tuple(e[i] for i in range(half) if i!=b) for e in E]) for b in range(half)}
 out['key_plus_one_entry_separates']=[e for e in range(len(rows[0]['energy']))
  if len({tuple(list(k)+[r['energy'][e]]) for r,k in zip(rows,keys)})==len(rows)]
 out['affine_rank_key']=rank_mod([list(k)+[1] for k in keys])
 out['affine_rank_energy_all']=rank_mod([r['energy']+[1] for r in rows])
 return out

def main():
 cert={'mission':'013 generalization challenge','atlas_doi':'10.5281/zenodo.25718183','systems':{}}
 for name,cfg in SYSTEMS.items():
  A=cfg['A'];n=len(A);R=roots(A);idx={r:i for i,r in enumerate(R)};nroots=len(R)
  # inner products: (v,w)=sum v_a A_ab w_b  (root length^2=2)
  plus=[0]*nroots;pair_masks=[[0]*nroots for _ in range(5)]
  for i,v in enumerate(R):
   for j,w in enumerate(R):
    ip=sum(v[a]*A[a][b]*w[b] for a in range(n) for b in range(n))
    assert ip in (-2,-1,0,1,2)
    pair_masks[ip+2][i]|=1<<j
    if ip==1:plus[i]|=1<<j
  ext=[tuple(1 if i==j else 0 for i in range(n)) for j in range(n)]+[tuple(-x for x in cfg['theta'])]
  root_gens=[[idx[reflect(r,i,A)] for r in R] for i in range(n)]
  families=[]
  for fname,(kind,v) in cfg['families']:
   vecs=[ext[i] for i in v] if kind=='s' else [ext[i] for i in range(n+1) if i!=v]
   sub=subsystem(A,vecs)
   seed=sum(1<<idx[r] for r in sub)
   seen={seed};front=[seed]
   while front:
    mask=front.pop();mem=[i for i in range(nroots) if mask>>i&1]
    for g in root_gens:
     nm=0
     for i in mem:nm|=1<<g[i]
     if nm not in seen:seen.add(nm);front.append(nm)
   masks=sorted(seen);pos={m:i for i,m in enumerate(masks)}
   gen_perms=[]
   for g in root_gens:
    perm=[]
    for mask in masks:
     nm=0
     for i in range(nroots):
      if mask>>i&1:nm|=1<<g[i]
     perm.append(pos[nm])
    gen_perms.append(np.array(perm,dtype=np.int32))
   families.append({'name':fname,'subsystem_roots':len(sub),'count':len(masks),'masks':masks,'gen_perms':gen_perms})
   print(name,fname,'roots',len(sub),'count',len(masks),flush=True)
  sys_out={'roots':nroots,'weyl_order':cfg['weyl_order'],
           'families':[{k:f[k] for k in ('name','subsystem_roots','count')} for f in families]}
  # triples
  sizes=[f['count'] for f in families]
  gen_perms=[[families[p]['gen_perms'][g] for p in range(3)] for g in range(n)]
  labels,reps,osizes,it,strides=orbit_labels(sizes,gen_perms)
  rows=[]
  for ri,rep in enumerate(reps):
   sel=decode(rep,sizes,strides)
   masks=[families[p]['masks'][sel[p]] for p in range(3)]
   f=features_for(masks,plus,pair_masks,nroots)
   rows.append({'id':ri,'selection':sel,'orbit_size':osizes[rep],
                'stabilizer_order':cfg['weyl_order']//osizes[rep],**f})
  sys_out['triples']={'states':int(np.prod(sizes)),'label_iterations':it,
                      'analysis':analyze(rows,lambda r:tuple(r['energy']),16,'triple'),'rows':rows}
  print(name,'triples states',sys_out['triples']['states'],'orbits',len(rows),
        'key',sys_out['triples']['analysis']['key'],flush=True)
  # quadruples per fourth family
  quad_rows=[];quad_meta=[]
  for fourth in range(3):
   sizes4=sizes+[families[fourth]['count']]
   gen4=[[families[p]['gen_perms'][g] for p in range(3)]+[families[fourth]['gen_perms'][g]] for g in range(n)]
   labels,reps,osizes,it,strides=orbit_labels(sizes4,gen4)
   qrows=[]
   for rep in reps:
    sel=decode(rep,sizes4,strides)
    masks=[families[p]['masks'][sel[p]] for p in range(3)]+[families[fourth]['masks'][sel[3]]]
    f=features_for(masks,plus,pair_masks,nroots)
    qrows.append({'id':len(quad_rows),'fourth_family':families[fourth]['name'],'selection':sel,
                  'orbit_size':osizes[rep],'stabilizer_order':cfg['weyl_order']//osizes[rep],**f})
    quad_rows.append(qrows[-1])
   quad_meta.append({'fourth_family':families[fourth]['name'],'states':int(np.prod(sizes4)),
                     'orbits':len(qrows),'label_iterations':it})
   print(name,'quad fourth',families[fourth]['name'],'states',quad_meta[-1]['states'],
         'orbits',len(qrows),flush=True)
  sys_out['quadruples']={'by_fourth':quad_meta,
    'analysis':analyze(quad_rows,lambda r:tuple(r['energy'][:8]),16,'quad'),'rows':quad_rows}
  print(name,'quad total orbits',len(quad_rows),'key',sys_out['quadruples']['analysis']['key'],flush=True)
  cert['systems'][name]=sys_out
 (HERE/'certificate.json').write_text(json.dumps(cert,sort_keys=True,separators=(',',':'))+'\n')
 for name,s in cert['systems'].items():
  print(name,'TRIPLE',s['triples']['analysis']['key'],s['triples']['analysis']['comparators'])
  print(name,'QUAD',s['quadruples']['analysis']['key'],s['quadruples']['analysis']['comparators'])
  print(name,'quad collisions',s['quadruples']['analysis']['collisions'][:20])
  print(name,'triple subsets',s['triples']['analysis']['sufficient_subsets_by_size'],
        'quad subsets',s['quadruples']['analysis']['sufficient_subsets_by_size'])
  print(name,'affine triple',s['triples']['analysis']['affine_rank_key'],
        'quad',s['quadruples']['analysis']['affine_rank_key'],s['quadruples']['analysis']['affine_rank_energy_all'])
if __name__=='__main__':main()
