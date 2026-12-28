#!/usr/bin/env python3
"""Mission 012 generator: algebra behind color_energy_nox.
Inputs H3 Mission010 reps + Mission011 energies. Exact integer arithmetic."""
import collections, hashlib, itertools, json
from fractions import Fraction
from pathlib import Path
HERE=Path(__file__).resolve().parent
M010=HERE.parent/'crew6079_mission010_extension'/'certificate.json'
M011=HERE.parent/'crew6080_mission011_quadruple'/'certificate.json'
ROOTS=[]
for i,j in itertools.combinations(range(8),2):
 for si in (2,-2):
  for sj in (2,-2):
   v=[0]*8;v[i]=si;v[j]=sj;ROOTS.append(tuple(v))
for s in itertools.product((1,-1),repeat=8):
 if s.count(-1)%2==0:ROOTS.append(s)
def dot(a,b):return sum(x*y for x,y in zip(a,b))//4
MASKS={t:[0]*240 for t in (-2,-1,0,1,2)}
for i in range(240):
 for j in range(240):MASKS[dot(ROOTS[i],ROOTS[j])][i]|=1<<j
def pop(m):return bin(m).count('1')
def mask(idxs):
 m=0
 for i in idxs:m|=1<<i
 return m
def sha(o):return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def distinct(keys):
 c=collections.Counter(keys);return {'distinct':len(c),'collision_classes':sum(v>1 for v in c.values()),'orbits_in_collisions':sum(v for v in c.values() if v>1)}
def rank_mod(rows,p=1000003):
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
def minor_rows(rows,n):
 chosen=[];cur=0
 for i,r in enumerate(rows):
  if rank_mod([rows[j] for j in chosen]+[r])>cur:
   chosen.append(i);cur+=1
   if cur==n:break
 return chosen
def det_int(mat):
 m=[r[:] for r in mat];n=len(m);det=1;prev=1
 for k in range(n-1):
  if m[k][k]==0:
   piv=next(i for i in range(k+1,n) if m[i][k]);m[k],m[piv]=m[piv],m[k];det=-det
  for i in range(k+1,n):
   for j in range(k+1,n):m[i][j]=(m[i][j]*m[k][k]-m[i][k]*m[k][j])//prev
  prev=m[k][k]
  for i in range(k+1,n):m[i][k]=0
 return det*m[-1][-1]
def main():
 c010=json.loads(M010.read_text());c011=json.loads(M011.read_text())
 parents={p['parent_orbit']:p for p in c010['parents']}
 e011={r['extension_orbit']:r['color_energy'] for r in c011['extensions']}
 rows=[]
 for er in c010['extensions']:
  rep=parents[er['parent_orbit']]['representative']
  sets=[mask(rep[k]) for k in ('A_roots','D_roots','E_roots')]+[mask(er['representative_roots'])]
  classes=[]
  for bits in range(16):
   m=(1<<240)-1
   for k,s in enumerate(sets):m&=s if bits>>k&1 else ~s
   classes.append(m&((1<<240)-1))
  sizes=[pop(m) for m in classes]
  block=[[sum(pop(MASKS[1][i]&classes[c]) for i in range(240) if classes[b]>>i&1) for c in range(16)] for b in range(16)]
  energy=[]
  for b in range(16):
   total=0
   for i in range(240):
    if classes[b]>>i&1:total+=sum(pop(MASKS[1][i]&classes[c])**2 for c in range(16))
   energy.append(total)
  assert energy==e011[er['extension_orbit']]
  paircounts=[]
  for b in range(16):
   paircounts.append([sum(pop(MASKS[t][i]&classes[b]) for i in range(240) if classes[b]>>i&1) for t in (-2,-1,0,1,2)])
  # quotient/variance scaled integers: |b|E_b-sum_c e_bc^2
  variance=[sizes[b]*energy[b]-sum(block[b][c]**2 for c in range(16)) for b in range(16)]
  quotient=[[str(Fraction(sum(block[b][c]**2 for c in range(16)),sizes[b])) if sizes[b] else '0' for b in range(16)]]
  rows.append({'extension_orbit':er['extension_orbit'],'parent_orbit':er['parent_orbit'],'fourth_family':er['fourth_family'],
   'sizes':sizes,'energy':energy,'block_hash':sha(block),'paircounts_nox':paircounts[:8],
   'variance_scaled_nox':variance[:8],'quotient_energy_nox':quotient[0][:8]})
 E=[r['energy'] for r in rows]
 features={
  'sizes_nox':[tuple(r['sizes'][:8]) for r in rows],
  'sizes_16':[tuple(r['sizes']) for r in rows],
  'block_counts_hash':[r['block_hash'] for r in rows],
  'quotient_energy_nox':[tuple(r['quotient_energy_nox']) for r in rows],
  'variance_scaled_nox':[tuple(r['variance_scaled_nox']) for r in rows],
  'paircounts_nox':[tuple(tuple(x) for x in r['paircounts_nox']) for r in rows],
  'energy_nox':[tuple(e[:8]) for e in E],
  'energy_x':[tuple(e[8:]) for e in E],
  'energy_16':[tuple(e) for e in E]}
 for t in range(5):features[f'paircount_t{t-2}_nox']=[tuple(r['paircounts_nox'][b][t] for b in range(8)) for r in rows]
 summary={k:distinct(v) for k,v in features.items()}
 subsets={}
 for n in range(1,9):
  suff=[list(s) for s in itertools.combinations(range(8),n) if len({tuple(e[i] for i in s) for e in E})==4453]
  subsets[str(n)]=suff
  if suff:break
 leave={str(b):distinct([tuple(e[i] for i in range(8) if i!=b) for e in E]) for b in range(8)}
 affine8=[e[:8]+[1] for e in E];affine16=[e+[1] for e in E]
 minor8=minor_rows(affine8,9);minor16=minor_rows(affine16,17)
 cert={'mission':'012 algebra behind eight-integer key','atlas_doi':'10.5281/zenodo.25718183',
 'hypotheses':['H1 family completeness 960/135/1120','H2 22 triple orbits','H3 Mission010 4453 extension orbits','H4 Mission011 color_energy values'],
 'totals':{'orbits':len(rows),'by_family':{f:sum(r['fourth_family']==f for r in rows) for f in 'ADE'}},
 'feature_distinct':summary,'leave_one_entry_out_nox':leave,'sufficient_subsets_nox_by_size':subsets,
 'affine_rank':{'nox8':rank_mod(affine8),'energy16':rank_mod(affine16),
  'minor8_rows':minor8,'minor8_det':det_int([affine8[i] for i in minor8]),
  'minor16_rows':minor16,'minor16_det':det_int([affine16[i] for i in minor16])},
 'entry_ranges':[[min(e[i] for e in E),max(e[i] for e in E),len({e[i] for e in E})] for i in range(16)],
 'rows':rows}
 (HERE/'certificate.json').write_text(json.dumps(cert,sort_keys=True,separators=(',',':'))+'\n')
 print(json.dumps({'totals':cert['totals'],'feature_distinct':summary,'leave':leave,'subsets':subsets,'affine':cert['affine_rank']},indent=2))
if __name__=='__main__':main()
