#!/usr/bin/env python3
"""Mission 014 certificate: summarize search/results.json exactly."""
import collections, hashlib, json
from pathlib import Path
HERE=Path(__file__).resolve().parent
SRC=HERE/'search'/'results.json'
def main():
    raw=SRC.read_bytes(); d=json.loads(raw)
    systems={}
    for name in sorted(d['systems']):
        cs=[c for c in d['configs'] if c['system']==name]
        pooled=[c for c in cs if any('_pool' in r for r in c['roles'])]
        non=[c for c in cs if c not in pooled]
        systems[name]={
          'configs':len(cs),'orbit_rows':sum(c['orbits'] for c in cs),
          'nonpooled_configs':len(non),'nonpooled_rows':sum(c['orbits'] for c in non),
          'nonpooled_full_collision_classes':sum(c['full_energy']['collision_classes'] for c in non),
          'pooled_configs':len(pooled),'pooled_rows':sum(c['orbits'] for c in pooled),
          'pooled_full_collision_classes':sum(c['full_energy']['collision_classes'] for c in pooled),
          'pooled_max_collision_size':max([c['full_energy']['max_collision_size'] for c in pooled],default=0),
          'families':d['systems'][name].get('families',d['systems'][name])}
    rows=[r for c in d['configs'] for r in c['rows']]
    cert={'mission':'014 general reconstruction theorem','atlas_doi':'10.5281/zenodo.25718183',
      'search_results_sha256':hashlib.sha256(raw).hexdigest(),
      'configs':len(d['configs']),'orbit_rows':len(rows),'skipped_configs':d['skipped_configs'],
      'systems':systems,'pooled_by_base':[{k:p[k] for k in ('system','label','full16_energy','outside8_energy')} for p in d['pooled_by_base']],
      'wl':{'reps':len(rows),'pair_discrete':sum(r['wl_pair_discrete'] for r in rows),
            'pair_discrete_by_system':{s:sum(r['wl_pair_discrete'] for c in d['configs'] if c['system']==s for r in c['rows']) for s in sorted(d['systems'])},
            'max_wl_classes_by_system':{s:max(r['wl_classes'] for c in d['configs'] if c['system']==s for r in c['rows']) for s in sorted(d['systems'])}},
      'headline':{'nonpooled_full_collisions':sum(s['nonpooled_full_collision_classes'] for s in systems.values()),
                  'pooled_full_collision_classes':sum(s['pooled_full_collision_classes'] for s in systems.values())}}
    (HERE/'certificate.json').write_text(json.dumps(cert,sort_keys=True,separators=(',',':'))+'\n')
    print(json.dumps(cert['headline'],sort_keys=True)); print(cert['configs'],cert['orbit_rows'],cert['wl'])
if __name__=='__main__':main()
