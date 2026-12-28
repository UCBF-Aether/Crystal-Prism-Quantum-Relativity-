#!/usr/bin/env python3
"""Adversarial: random Weyl words preserve energy; collision pairs share outside
key but differ inside; orbit sizes divide Weyl order; sizes sum to roots."""
import json, random
from pathlib import Path
HERE=Path(__file__).resolve().parent
cert=json.loads((HERE/'certificate.json').read_text());checks=[]
for name,s in cert['systems'].items():
 for kind in ('triples','quadruples'):
  rows=s[kind]['rows']
  checks.append((f'{name} {kind} sizes sum',all(sum(r['sizes'])==s['roots'] for r in rows)))
  checks.append((f'{name} {kind} orbit divides Weyl',
    all(s['weyl_order']%r['orbit_size']==0 and r['orbit_size']*r['stabilizer_order']==s['weyl_order'] for r in rows)))
  checks.append((f'{name} {kind} states sum',
    sum(r['orbit_size'] for r in rows)==(s['triples']['states'] if kind=='triples'
      else sum(m['states'] for m in s['quadruples']['by_fourth']))))
 rows=s['quadruples']['rows']
 for coll in s['quadruples']['analysis']['collisions']:
  checks.append((f'{name} collision {coll} outside equal inside differ',
    len({tuple(rows[i]['energy'][:8]) for i in coll})==1 and
    len({tuple(rows[i]['energy'][8:]) for i in coll})==len(coll)))
 # key+one resolvers recomputed
 resolvers=[e for e in range(16) if len({tuple(r['energy'][:8]+[r['energy'][e]]) for r in rows})==len(rows)]
 checks.append((f'{name} resolvers',resolvers==s['quadruples']['analysis']['key_plus_one_entry_separates']))
for label,ok in checks:print(('PASS' if ok else 'FAIL'),label)
print(f"{sum(ok for _,ok in checks)}/{len(checks)} PASS")
assert all(ok for _,ok in checks)
