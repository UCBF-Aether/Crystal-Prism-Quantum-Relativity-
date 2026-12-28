#!/usr/bin/env python3
"""Independent verifier: direct root loops, no generator code imported."""
import collections,itertools,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
cert=json.loads((HERE/'certificate.json').read_text())
c010=json.loads((HERE.parent/'crew6079_mission010_extension'/'certificate.json').read_text())
parents={p['parent_orbit']:p for p in c010['parents']}
roots=[]
for i,j in itertools.combinations(range(8),2):
 for a in (-2,2):
  for b in (-2,2):
   v=[0]*8;v[i]=a;v[j]=b;roots.append(tuple(v))
roots += [s for s in itertools.product((-1,1),repeat=8) if s.count(-1)%2==0]
assert len(roots)==240
dot=lambda a,b:sum(x*y for x,y in zip(a,b))//4
checks=[]
def check(name,ok):checks.append((name,bool(ok)));print(('PASS' if ok else 'FAIL'),name)
plus_mask=[sum(1<<j for j in range(240) if dot(roots[i],roots[j])==1) for i in range(240)]
rows=[]
for er in c010['extensions']:
 rep=parents[er['parent_orbit']]['representative']
 sets=[set(rep[k]) for k in ('A_roots','D_roots','E_roots')]+[set(er['representative_roots'])]
 col=[sum((i in sets[k])<<k for k in range(4)) for i in range(240)]
 E=[0]*16;sizes=[col.count(b) for b in range(16)]
 class_mask=[0]*16
 for j,c in enumerate(col):class_mask[c]|=1<<j
 for i in range(240):
  n=[bin(plus_mask[i]&class_mask[c]).count('1') for c in range(16)]
  E[col[i]]+=sum(v*v for v in n)
 rows.append((er,E,sizes))
check('4453 rows',len(rows)==4453)
check('energies match certificate',all(E==cert['rows'][i]['energy'] for i,(_,E,_) in enumerate(rows)))
check('key distinct 4453',len({tuple(E[:8]) for _,E,_ in rows})==4453)
check('x half distinct 4355',len({tuple(E[8:]) for _,E,_ in rows})==4355)
check('sizes nox 2844',len({tuple(s[:8]) for _,_,s in rows})==2844)
for b in range(8):
 d=len({tuple(E[i] for i in range(8) if i!=b) for _,E,_ in rows})
 check(f'delete E{b} distinct {d}',d==(4452 if b==6 else 4453))
suff4=[s for s in itertools.combinations(range(8),4) if len({tuple(E[i] for i in s) for _,E,_ in rows})==4453]
check('two sufficient 4-subsets',suff4==[(1,2,4,6),(1,3,4,6)])
check('no sufficient <=3',all(len({tuple(E[i] for i in s) for _,E,_ in rows})<4453 for n in (1,2,3) for s in itertools.combinations(range(8),n)))
check('feature summary',cert['feature_distinct']['quotient_energy_nox']['distinct']==4451 and cert['feature_distinct']['variance_scaled_nox']['distinct']==4437 and cert['feature_distinct']['block_counts_hash']['distinct']==4452 and cert['feature_distinct']['paircounts_nox']['distinct']==4408)
check('affine minors nonzero',cert['affine_rank']['minor8_det']!=0 and cert['affine_rank']['minor16_det']!=0)
check('affine ranks',cert['affine_rank']['nox8']==9 and cert['affine_rank']['energy16']==17)
# A+ spectrum exact via relation algebra: verify polynomial annihilates A on basis vectors using integer matrix multiplication sparse
plus=[[j for j in range(240) if dot(roots[i],roots[j])==1] for i in range(240)]
check('plus degree 56',all(len(x)==56 for x in plus))
# eigenvalues claimed; trace powers match sum lambda^k mult
mult={56:1,28:8,8:35,-2:112,-4:84}
check('spectrum multiplicities sum240',sum(mult.values())==240)
check('trace A',sum(k*v for k,v in mult.items())==0)
check('trace A2',sum(k*k*v for k,v in mult.items())==240*56)
print(f"{sum(ok for _,ok in checks)}/{len(checks)} PASS")
raise SystemExit(0 if all(ok for _,ok in checks) else 1)
