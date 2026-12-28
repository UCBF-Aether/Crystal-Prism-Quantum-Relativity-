#!/usr/bin/env python3
"""Independent verifier: recompute E6 roots/energy/block counts from masks."""
import json,hashlib
from pathlib import Path
H=Path(__file__).resolve().parent
checks=[]
def ck(name,ok): checks.append((name,bool(ok))); print(('PASS' if ok else 'FAIL'),name)
cert=json.load(open(H/'certificate.json')); res=json.load(open(H/'search/results.json'))
ck('results hash',hashlib.sha256((H/'search/results.json').read_bytes()).hexdigest()==cert['results_sha256'])
ck('config count',len(res['configs'])==cert['main_configs']==184)
ck('orbit reps',sum(c['orbits'] for c in res['configs'])==cert['main_orbit_reps']==50820)
c25=[c for c in res['configs'] if c['config_id']==25][0]
ck('clean roles maximal-rank E6 k5',c25['roles']==['A5+A1','A5+A1','A2+A2+A2','D5','D5'])
ck('clean orbits/distinct',c25['orbits']==1241 and c25['analyses']['full_energy']['distinct']==1222)
ck('block separates clean',c25['analyses']['block_counts']['distinct']==1241)
# E6 roots independent construction
A=[[0]*6 for _ in range(6)]
for i in range(6):A[i][i]=2
for i,j in [(0,2),(2,3),(3,4),(4,5),(1,3)]:A[i][j]=A[j][i]=-1
R={tuple(1 if i==j else 0 for i in range(6)) for j in range(6)}; front=list(R)
while front:
 v=front.pop()
 for i in range(6):
  p=sum(v[j]*A[j][i] for j in range(6)); w=list(v);w[i]-=p;w=tuple(w)
  if w not in R:R.add(w);front.append(w)
roots=sorted(R); ck('E6 roots 72',len(roots)==72)
def ip(r,s):return sum(r[i]*A[i][j]*s[j] for i in range(6) for j in range(6))
pair=c25['analyses']['full_energy']['collisions'][0]
by={r['row_index']:r for r in c25['expanded_collision_rows']}
rows=[by[pair[0]],by[pair[1]]]
def energy_sizes_block(masks):
 colors=[]
 for idx in range(72):
  colors.append(sum(((m>>idx)&1)<<b for b,m in enumerate(masks)))
 E=[0]*32; sizes=[0]*32; block=[[0]*32 for _ in range(32)]
 for idx,c in enumerate(colors):sizes[c]+=1
 for i,r in enumerate(roots):
  hist=[0]*32
  for j,s in enumerate(roots):
   if ip(r,s)==1:hist[colors[j]]+=1;block[colors[i]][colors[j]]+=1
  E[colors[i]]+=sum(x*x for x in hist)
 return E,sizes,block
vals=[]
for row in rows:
 masks=[int(x,16) for x in row['masks_hex']]; E,sizes,block=energy_sizes_block(masks); vals.append((E,sizes,block))
 ck(f"row {row['row_index']} energy recomputed",E==row['energy'])
 ck(f"row {row['row_index']} sizes recomputed",sizes==row['sizes'])
ck('collision energies equal',vals[0][0]==vals[1][0])
ck('block counts differ => nonconjugate',vals[0][2]!=vals[1][2])
ck('outer fixed rows',all(r['outer_same'] for r in rows))
ck('skipped listed',len(res['skipped_configs'])==42918)
print(f"{sum(ok for _,ok in checks)}/{len(checks)} PASS")
raise SystemExit(0 if all(ok for _,ok in checks) else 1)
