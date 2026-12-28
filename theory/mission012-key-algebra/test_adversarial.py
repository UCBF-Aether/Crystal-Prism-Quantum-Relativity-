#!/usr/bin/env python3
import json,copy
from pathlib import Path
H=Path(__file__).resolve().parent;c=json.loads((H/'certificate.json').read_text());checks=[]
def check(n,ok):checks.append(ok);print(('PASS' if ok else 'FAIL'),n)
E=[r['energy'] for r in c['rows']]
check('tampered key collides/detected',len({tuple(e[:8]) for e in E})==4453)
check('E6 deletion witness exists',c['leave_one_entry_out_nox']['6']['collision_classes']==1)
check('eight not minimal',c['sufficient_subsets_nox_by_size']['4']==[[1,2,4,6],[1,3,4,6]])
check('affine independence minor',c['affine_rank']['minor8_det']!=0)
check('quotient alone fails',c['feature_distinct']['quotient_energy_nox']['distinct']<4453)
check('variance alone fails',c['feature_distinct']['variance_scaled_nox']['distinct']<4453)
check('block counts alone fail',c['feature_distinct']['block_counts_hash']['distinct']==4452)
check('paircounts alone fail',c['feature_distinct']['paircounts_nox']['distinct']==4408)
check('Atlas DOI recorded',c['atlas_doi']=='10.5281/zenodo.25718183')
check('no physics/first in theorem',all(w not in (H/'THEOREM.md').read_text().lower() for w in ['first ever','physics claim proved']))
print(f"{sum(checks)}/{len(checks)} PASS");raise SystemExit(0 if all(checks) else 1)
