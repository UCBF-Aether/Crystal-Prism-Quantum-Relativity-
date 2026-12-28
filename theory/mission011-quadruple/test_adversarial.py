#!/usr/bin/env python3
import copy, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from quadruple_core import *
from reconstruct import reconstruct, InvalidInput
HERE = Path(__file__).resolve().parent
cert = json.loads((HERE / 'certificate.json').read_text())
results = []
def check(name, cond):
    results.append(bool(cond)); print(('PASS' if cond else 'FAIL'), name)

# Cross-parent: one representative per parent x fourth family (66), no parent
# label supplied; engine must recover parent and extension orbit itself.
ok = True; ok_tr = True
for parent in cert['parents']:
    rep = parent['representative']
    for fam in 'ADE':
        er = next(r for r in cert['extensions']
                  if r['parent_orbit'] == parent['parent_orbit'] and r['fourth_family'] == fam)
        out = reconstruct(rep['A_roots'], rep['D_roots'], rep['E_roots'],
                          er['representative_roots'], fam)
        ok &= (out['parent_orbit'] == parent['parent_orbit']
               and out['extension_orbit'] == er['extension_orbit'])
        p = REFL[parent['parent_orbit'] % 240]
        tr = lambda idxs: sorted(p[i] for i in idxs)
        out2 = reconstruct(tr(rep['A_roots']), tr(rep['D_roots']), tr(rep['E_roots']),
                           tr(er['representative_roots']), fam)
        ok_tr &= (out2['parent_orbit'] == parent['parent_orbit']
                  and out2['extension_orbit'] == er['extension_orbit']
                  and out2['minimal_key_hash'] == out['minimal_key_hash'])
check('cross-parent reconstruction 66/66 (no parent label supplied)', ok)
check('Weyl-transformed cross-parent reconstruction 66/66, key invariant', ok_tr)

# Minimal key globally unique: no cross-parent/family confusion possible
keys = [r['energy_nox_hash'] for r in cert['extensions']]
check('minimal key 4453 distinct across all parents/families', len(set(keys)) == 4453)
ckeys = [r['complete_profile_hash'] for r in cert['extensions']]
check('complete profile 4453 distinct', len(set(ckeys)) == 4453)

# Sole collision preserved: without degree_sequence, 3064/3066 collide;
# minimal key separates them.
rows = {r['extension_orbit']: r for r in cert['extensions']}
r1, r2 = rows[3064], rows[3066]
sub = [b for b in BLOCKS_MAIN if b != 'degree_sequence']
rep11 = cert['parents'][10]['representative']
_a,_d,_e = (mask_of(rep11[k]) for k in ('A_roots','D_roots','E_roots'))
_b1 = profile_blocks(_a,_d,_e,mask_of(r1['representative_roots']),'E')
_b2 = profile_blocks(_a,_d,_e,mask_of(r2['representative_roots']),'E')
check('sole collision 3064/3066 without degree_sequence, separated by minimal key',
      all(sha(_b1[k]) == sha(_b2[k]) for k in sub)
      and r1['energy_nox_hash'] != r2['energy_nox_hash'])
parent = cert['parents'][10]; rep = parent['representative']
out = reconstruct(rep['A_roots'], rep['D_roots'], rep['E_roots'], r1['representative_roots'], 'E')
check('reconstruct sole-collision representative', out['extension_orbit'] == 3064 and out['parent_orbit'] == 11)

# Ablation necessity witnesses present
abl = cert['ablation']
check('degree_sequence necessary in complete profile (1 collision on removal)',
      abl['leave_one_out']['degree_sequence']['collision_classes'] == 1)
check('all other complete-profile blocks redundant given degree_sequence',
      all(v['collision_classes'] == 0 for k, v in abl['leave_one_out'].items() if k != 'degree_sequence'))
check('color_energy_nox sufficient alone; color_energy_x not',
      abl['single_block']['color_energy_nox']['sufficient_alone']
      and not abl['single_block']['color_energy_x']['sufficient_alone'])

# Invalid inputs
for name, args in [
    ('duplicate roots', (rep['A_roots'][:-1] + [rep['A_roots'][0]], rep['D_roots'], rep['E_roots'], r1['representative_roots'], 'E')),
    ('wrong count', (rep['A_roots'][:-1], rep['D_roots'], rep['E_roots'], r1['representative_roots'], 'E')),
    ('non-member fourth', (rep['A_roots'], rep['D_roots'], rep['E_roots'], list(range(72)), 'E')),
    ('bad family', (rep['A_roots'], rep['D_roots'], rep['E_roots'], r1['representative_roots'], 'Z')),
    ('out of range', (rep['A_roots'][:-1] + [240], rep['D_roots'], rep['E_roots'], r1['representative_roots'], 'E')),
    ('wrong fourth family label', (rep['A_roots'], rep['D_roots'], rep['E_roots'], r1['representative_roots'], 'D'))]:
    try:
        reconstruct(*args); check('reject ' + name, False)
    except InvalidInput:
        check('reject ' + name, True)

# Tamper detection
tam = copy.deepcopy(cert); tam['extensions'][0]['size'] += 1
check('tampered size breaks family sum',
      sum(r['size'] for r in tam['extensions'] if r['fourth_family'] == 'A') != 960 * 22)
tam2 = copy.deepcopy(cert)
tam2['extensions'][0]['energy_nox_hash'] = tam2['extensions'][1]['energy_nox_hash']
check('tampered minimal key creates duplicate',
      len({r['energy_nox_hash'] for r in tam2['extensions']}) < 4453)
print(f"{sum(results)}/{len(results)} adversarial PASS")
sys.exit(0 if all(results) else 1)
