#!/usr/bin/env python3
import copy,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from extension_core import *
from reconstruct import reconstruct,InvalidInput
HERE=Path(__file__).resolve().parent
cert=json.loads((HERE/'certificate.json').read_text())
results=[]
def check(name,cond):
    results.append(cond);print(('PASS' if cond else 'FAIL'),name)
# sole P2 collision separates at P3
sole=cert['collisions']['P2'][0]
rows=[r for r in cert['extensions'] if r['extension_orbit'] in sole['extension_orbits']]
check('sole P2 collision: distinct orbits, same P2, distinct P3',
      len(rows)==2 and rows[0]['profile_hashes'][2]==rows[1]['profile_hashes'][2]
      and rows[0]['profile_hashes'][3]!=rows[1]['profile_hashes'][3])
check('collision counts preserved',cert['totals']['collision_classes']=={'P0':483,'P1':306,'P2':1,'P3':0})
check('orbit sizes sum by family',all(sum(r['size'] for r in cert['extensions'] if r['fourth_family']==f)==n
      for f,n in [('A',960*22),('D',135*22),('E',1120*22)]))
# reconstruction demo + Weyl invariance
parent=cert['parents'][10];rep=parent['representative']
er=next(r for r in cert['extensions'] if r['extension_orbit']==sole['extension_orbits'][0])
out=reconstruct(rep['A_roots'],rep['D_roots'],rep['E_roots'],er['representative_roots'],'E')
check('reconstruct sole-collision representative',out['extension_orbit']==er['extension_orbit'])
p=REFL[0]
def tr(idxs): return sorted(p[i] for i in idxs)
out2=reconstruct(tr(rep['A_roots']),tr(rep['D_roots']),tr(rep['E_roots']),tr(er['representative_roots']),'E')
check('Weyl-transformed quadruple same extension orbit',out2['extension_orbit']==er['extension_orbit'])
# invalid inputs
for name,args in [('duplicate roots',(rep['A_roots'][:-1]+[rep['A_roots'][0]],rep['D_roots'],rep['E_roots'],er['representative_roots'],'E')),
                  ('wrong count',(rep['A_roots'][:-1],rep['D_roots'],rep['E_roots'],er['representative_roots'],'E')),
                  ('non-member fourth',(rep['A_roots'],rep['D_roots'],rep['E_roots'],list(range(72)),'E')),
                  ('bad family',(rep['A_roots'],rep['D_roots'],rep['E_roots'],er['representative_roots'],'Z'))]:
    try:
        reconstruct(*args);check('reject '+name,False)
    except InvalidInput:check('reject '+name,True)
# tamper detection logic
tam=copy.deepcopy(cert);tam['extensions'][0]['size']+=1
check('tampered size breaks family sum',sum(r['size'] for r in tam['extensions'] if r['fourth_family']=='A')!=960*22)
tam2=copy.deepcopy(cert);tam2['extensions'][0]['profile_hashes'][3]=tam2['extensions'][1]['profile_hashes'][3]
check('tampered P3 hash creates duplicate key',
      len({(r['parent_orbit'],r['fourth_family'],r['profile_hashes'][3]) for r in tam2['extensions']})<4453)
print(f"{sum(results)}/{len(results)} adversarial PASS")
sys.exit(0 if all(results) else 1)
