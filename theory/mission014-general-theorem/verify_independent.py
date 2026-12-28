#!/usr/bin/env python3
"""Independent verifier: recount collisions/WL/pooled pairs directly from rows."""
import collections, hashlib, json, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
checks=[]
def ck(name,ok):checks.append((name,bool(ok)));print(('PASS' if ok else 'FAIL'),name)
def main():
    cert=json.loads((HERE/'certificate.json').read_text())
    raw=(HERE/'search'/'results.json').read_bytes(); d=json.loads(raw)
    ck('search hash',hashlib.sha256(raw).hexdigest()==cert['search_results_sha256'])
    ck('config count',len(d['configs'])==133==cert['configs'])
    rows=[r for c in d['configs'] for r in c['rows']]
    ck('row count',len(rows)==3108==cert['orbit_rows'])
    non=[c for c in d['configs'] if not any('_pool' in r for r in c['roles'])]
    pooled=[c for c in d['configs'] if any('_pool' in r for r in c['roles'])]
    def coll(cs):
        total=0
        for c in cs:
            k=collections.Counter(tuple(r['energy']) for r in c['rows'])
            total+=sum(v>1 for v in k.values())
            assert len(k)==c['full_energy']['distinct']
        return total
    ck('nonpooled zero full collisions',coll(non)==0)
    ck('pooled collisions all pairs',all(c['full_energy']['max_collision_size']<=2 for c in pooled) and coll(pooled)>0)
    ck('pooled only D6 D8',{c['system'] for c in pooled if c['full_energy']['collision_classes']}=={'D6','D8'})
    ck('skipped seven E7',len(d['skipped_configs'])==7 and all(c['system']=='E7' for c in d['skipped_configs']))
    ck('wl pair discrete count',sum(r['wl_pair_discrete'] for r in rows)==cert['wl']['pair_discrete']==48)
    ck('wl pair discrete only E6',all(c['system']=='E6' for c in d['configs'] for r in c['rows'] if r['wl_pair_discrete']))
    pb={p['label']:p for p in d['pooled_by_base']}
    ck('D8 pooled base 78->39',pb['D8 pooled-A7 base, fourth varies']['full16_energy']['distinct']==39)
    ck('D6 pooled base 84->42',pb['D6 pooled-A5 base, fourth varies']['full16_energy']['distinct']==42)
    ck('E7 A5+A2 fourth pooled 201',pb['E7 m013 base, fourth in base+A5+A2']['full16_energy']['distinct']==201)
    ck('outside fails A7 A8',pb["A7 base ['A6', 'A5+A1', 'A4+A2'], fourth varies"]['outside8_energy']['collision_classes']==5 and pb["A8 base ['A7', 'A6+A1', 'A5+A2'], fourth varies"]['outside8_energy']['collision_classes']==3)
    ck('m013 validation 12',len(d['m013_validation'])==12)
    print(f"{sum(ok for _,ok in checks)}/{len(checks)} PASS")
    return 0 if all(ok for _,ok in checks) else 1
if __name__=='__main__':sys.exit(main())
