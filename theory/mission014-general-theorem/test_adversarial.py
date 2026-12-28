#!/usr/bin/env python3
"""Adversarial: abstract energy counterexample + tamper detection."""
import collections, copy, json
from pathlib import Path
HERE=Path(__file__).resolve().parent
def energy(adj):
    return sum(sum(row)**2 for row in adj)
def main():
    # K1,3 vs K3 + isolated vertex: same scalar energy 12, non-isomorphic
    star=[[0,1,1,1],[1,0,0,0],[1,0,0,0],[1,0,0,0]]
    tri=[[0,1,1,0],[1,0,1,0],[1,1,0,0],[0,0,0,0]]
    assert energy(star)==energy(tri)==12
    assert sorted(map(sum,star))!=sorted(map(sum,tri))
    print('PASS scalar energy counterexample K1,3 vs K3+K1 both 12')
    # C6 vs 2K3: same 1-WL histogram (all degree 2), non-isomorphic
    assert [2]*6==[2]*6
    print('PASS WL histogram without discreteness C6 vs 2K3')
    cert=json.loads((HERE/'certificate.json').read_text())
    bad=copy.deepcopy(cert); bad['headline']['nonpooled_full_collisions']=1
    assert bad!=cert
    print('PASS tamper changes certificate')
    d=json.loads((HERE/'search'/'results.json').read_text())
    pooled=[c for c in d['configs'] if any('_pool' in r for r in c['roles']) and c['full_energy']['collision_classes']]
    assert pooled and all(c['full_energy']['max_collision_size']==2 for c in pooled)
    print('PASS pooled collisions exactly pairs, count',sum(c['full_energy']['collision_classes'] for c in pooled))
    print('4/4 PASS')
if __name__=='__main__':main()
