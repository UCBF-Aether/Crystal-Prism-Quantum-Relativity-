import json
from pathlib import Path
H=Path(__file__).parent; c=json.load(open(H/'certificate.json')); r=json.load(open(H/'search/results.json'))
tests=[]
def ck(n,ok):tests.append(ok);print('PASS' if ok else 'FAIL',n)
ck('counterexample not pooled',any(x['config_id']==25 and not x['is_pooled'] for x in r['configs']))
ck('genuine classes positive',c['classification']['genuine_outer_fixed']+c['classification']['genuine_no_outer']==275)
ck('no universality claim', 'remains open' in c['verdict'])
ck('skipped not hidden',c['skipped_configs']==42918)
ck('block rescue scoped',c['clean_counterexample']['block_distinct']==1241)
print(f"{sum(tests)}/{len(tests)} PASS");raise SystemExit(0 if all(tests) else 1)
