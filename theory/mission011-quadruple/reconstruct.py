#!/usr/bin/env python3
"""Mission 011 unified quadruple reconstruction engine.

Input: ordered quadruple (a,d,e,x), a A8, d D8, e E6, x fourth family
A/D/E, roles explicit. No parent label is supplied or consulted: the
engine computes the parent Mission 009 profile itself, computes the
complete invariant profile and the minimal color-energy key from root
sets only, and looks the key up in the certified profile table.
Cross-parent safety: the minimal key is globally unique across all
22 parents and 3 fourth families (4453 distinct values)."""
import argparse, functools, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from quadruple_core import *
HERE = Path(__file__).resolve().parent
EXPECTED = {'A': 72, 'D': 112, 'E': 72}
class InvalidInput(ValueError): pass

def validate(name, idxs):
    if not isinstance(idxs, list) or any(not isinstance(i, int) or isinstance(i, bool) for i in idxs):
        raise InvalidInput(f'{name}: root indices must be a list of integers')
    if any(i < 0 or i > 239 for i in idxs):
        raise InvalidInput(f'{name}: root index out of range')
    if len(set(idxs)) != len(idxs):
        raise InvalidInput(f'{name}: duplicate roots')
    if len(idxs) != EXPECTED[name]:
        raise InvalidInput(f'{name}: expected {EXPECTED[name]} roots, got {len(idxs)}')
    m = mask_of(idxs)
    if m not in families()[name + '_index']:
        raise InvalidInput(f'{name}: not an admissible family member')
    return m

@functools.lru_cache(maxsize=1)
def _cert(): return json.loads((HERE / 'certificate.json').read_text())
@functools.lru_cache(maxsize=1)
def _table(): return json.loads((HERE / 'table.json').read_text())['rows']
def parent_orbit_id(sig, typ, bit):
    cert = _cert()
    for p in cert['parents']:
        if p['signature'] == sig and p['type'] == typ and p['bit'] == bit:
            return p['parent_orbit']
    raise InvalidInput('base triple profile not attainable')

def reconstruct(a_i, d_i, e_i, x_i, fourth):
    if fourth not in ('A', 'D', 'E'):
        raise InvalidInput('fourth family must be A, D, or E')
    a = validate('A', a_i); d = validate('D', d_i)
    e = validate('E', e_i); x = validate(fourth, x_i)
    sig, typ, bit = parent_profile(a, d, e)
    if typ is None:
        raise InvalidInput('base triple type not admissible')
    parent = parent_orbit_id(sig, typ, bit)
    blocks = profile_blocks(a, d, e, x, fourth)
    block_hashes = {k: sha(v) for k, v in blocks.items()}
    complete_hash = sha([block_hashes[k] for k in BLOCKS_MAIN])
    table = _table()
    match = [r for r in table if r['energy_nox_hash'] == block_hashes['color_energy_nox']]
    if len(match) != 1:
        raise InvalidInput(f'minimal key matched {len(match)} extension orbits')
    r = match[0]
    if r['parent_orbit'] != parent or r['fourth_family'] != fourth:
        raise InvalidInput('parent-extension incompatibility: key row disagrees with computed parent/family')
    if r['complete_profile_hash'] != complete_hash:
        raise InvalidInput('complete profile disagrees with minimal-key row')
    return {
        'parent_orbit': parent, 'parent_signature': sig, 'parent_type': typ,
        'parent_bit': bit, 'fourth_family': fourth,
        'extension_orbit': r['extension_orbit'],
        'extension_orbit_size': r['size'],
        'quadruple_stabilizer_order': r['quadruple_stabilizer_order'],
        'canonical_representative_roots': r['representative_roots'],
        'color_energy_nox': blocks['color_energy_nox'],
        'minimal_key_hash': block_hashes['color_energy_nox'],
        'complete_profile_hash': complete_hash,
        'block_hashes': block_hashes,
        'ambiguity': 'W(E8) orbit of the ordered quadruple identified; original quadruple not uniquely reconstructed',
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input', nargs='?')
    ap.add_argument('--demo', type=int, help='extension orbit id demo')
    args = ap.parse_args()
    try:
        if args.demo:
            cert = json.loads((HERE / 'certificate.json').read_text())
            er = next(r for r in cert['extensions'] if r['extension_orbit'] == args.demo)
            parent = next(p for p in cert['parents'] if p['parent_orbit'] == er['parent_orbit'])
            rep = parent['representative']
            out = reconstruct(rep['A_roots'], rep['D_roots'], rep['E_roots'],
                              er['representative_roots'], er['fourth_family'])
        elif args.input:
            data = json.loads(Path(args.input).read_text())
            out = reconstruct(data['A_roots'], data['D_roots'], data['E_roots'],
                              data['X_roots'], data['fourth_family'])
        else:
            ap.error('give input JSON or --demo N')
    except (InvalidInput, KeyError, StopIteration) as exc:
        print(json.dumps({'error': str(exc)}), file=sys.stderr); return 2
    print(json.dumps(out, indent=2)); return 0

if __name__ == '__main__':
    sys.exit(main())
