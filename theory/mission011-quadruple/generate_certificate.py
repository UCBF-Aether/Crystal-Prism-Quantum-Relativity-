#!/usr/bin/env python3
"""Mission 011 generator: unified quadruple reconstruction + ablation.

Input hypothesis H3: Mission 010 certificate (4453 extension orbits,
representatives, sizes, stabilizers, parent representatives/generators).
Computes every profile block for every representative quadruple, the
complete-profile table, leave-one-out ablation, single-block sufficiency,
and color-energy entry ablation. No input-keyed labels: tables are keyed
by invariant profile hashes only."""
import collections, itertools, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from quadruple_core import *
HERE = Path(__file__).resolve().parent
CERT010 = HERE.parent / 'crew6079_mission010_extension' / 'certificate.json'

def distinct_coll(keys):
    g = collections.Counter(keys)
    return len(g), sum(1 for v in g.values() if v > 1), sum(v for v in g.values() if v > 1)

def main():
    c010 = json.loads(CERT010.read_text())
    parents = {p['parent_orbit']: p for p in c010['parents']}
    rows = []
    for er in c010['extensions']:
        rep = parents[er['parent_orbit']]['representative']
        a, d, e = (mask_of(rep[k]) for k in ('A_roots', 'D_roots', 'E_roots'))
        x = mask_of(er['representative_roots'])
        blocks = profile_blocks(a, d, e, x, er['fourth_family'])
        rows.append({
            '_hashes': {k: sha(v) for k, v in blocks.items()},
            '_bytes': {k: len(json.dumps(v, separators=(',', ':'))) for k, v in blocks.items()},
            'extension_orbit': er['extension_orbit'],
            'parent_orbit': er['parent_orbit'],
            'fourth_family': er['fourth_family'],
            'size': er['size'],
            'quadruple_stabilizer_order': er['quadruple_stabilizer_order'],
            'representative_roots': er['representative_roots'],
            'energy_nox_hash': sha(blocks['color_energy_nox']),
            'complete_profile_hash': sha([sha(blocks[k]) for k in BLOCKS_MAIN]),
            'color_energy': blocks['color_energy'],
        })
        if er['extension_orbit'] % 500 == 0:
            print('blocks', er['extension_orbit'], flush=True)
    all_blocks = list(rows[0]['_hashes'])
    def keys(sub): return [tuple(r['_hashes'][k] for k in sub) for r in rows]
    def avgbytes(sub): return round(sum(sum(r['_bytes'][k] for r in rows) / len(rows) for k in sub), 1)
    ablation = {}
    ablation['complete_profile'] = {'blocks': BLOCKS_MAIN,
        'distinct': distinct_coll(keys(BLOCKS_MAIN))[0],
        'collision_classes': distinct_coll(keys(BLOCKS_MAIN))[1],
        'avg_bytes': avgbytes(BLOCKS_MAIN)}
    ablation['leave_one_out'] = {}
    for k in BLOCKS_MAIN:
        sub = [b for b in BLOCKS_MAIN if b != k]
        dist, coll, covered = distinct_coll(keys(sub))
        wit = None
        if coll:
            g = collections.defaultdict(list)
            for r, key in zip(rows, keys(sub)): g[key].append(r['extension_orbit'])
            wit = next(v for v in g.values() if len(v) > 1)
        ablation['leave_one_out'][k] = {'distinct': dist, 'collision_classes': coll,
            'orbits_in_collisions': covered, 'witness_orbits': wit}
    ablation['single_block'] = {}
    for k in all_blocks:
        dist, coll, covered = distinct_coll(keys([k]))
        ablation['single_block'][k] = {'distinct': dist, 'collision_classes': coll,
            'orbits_in_collisions': covered, 'avg_bytes': avgbytes([k]),
            'sufficient_alone': dist == 4453}
    # hierarchy within parent+family (Mission 010 levels) vs global
    ablation['hierarchy_global'] = {}
    levels = {'P0': ['intersections','pair_patterns','pair_types','triple_patterns','triple_types','quad_pattern','quad_type'],
              'P1': ['intersections','pair_patterns','pair_types','triple_patterns','triple_types','quad_pattern','quad_type','venn_region'],
              'P2': ['intersections','pair_patterns','pair_types','triple_patterns','triple_types','quad_pattern','quad_type','venn_region','adjacency'],
              'P3': BLOCKS_MAIN}
    for name, sub in levels.items():
        dist, coll, covered = distinct_coll(keys(sub))
        ablation['hierarchy_global'][name] = {'distinct': dist, 'collision_classes': coll,
            'orbits_in_collisions': covered, 'avg_bytes': avgbytes(sub)}
    # color-energy entry ablation
    E = [r['color_energy'] for r in rows]
    def edist(idxs): return len({tuple(e[b] for b in idxs) for e in E})
    entry = {'full16_distinct': edist(range(16)), 'nox8_distinct': edist(range(8)),
             'x8_distinct': edist(range(8, 16)),
             'nox8_avg_bytes': round(sum(len(json.dumps(e[:8], separators=(',', ':'))) for e in E) / len(E), 1),
             'leave_one_entry_out_nox8': {}, 'min_entry_subset_size': None,
             'min_entry_subsets_16': [], 'min_entry_subsets_nox8': []}
    for b in range(8):
        idxs = [j for j in range(8) if j != b]
        g = collections.Counter(tuple(e[j] for j in idxs) for e in E)
        wit = None
        if any(v > 1 for v in g.values()):
            gg = collections.defaultdict(list)
            for r, e in zip(rows, E): gg[tuple(e[j] for j in idxs)].append(r['extension_orbit'])
            wit = next(v for v in gg.values() if len(v) > 1)
        entry['leave_one_entry_out_nox8'][str(b)] = {
            'distinct': len(g), 'collision_classes': sum(1 for v in g.values() if v > 1),
            'witness_orbits': wit}
    for n in range(1, 9):
        suff16 = [list(s) for s in itertools.combinations(range(16), n) if edist(s) == 4453]
        if suff16:
            entry['min_entry_subset_size'] = n
            entry['min_entry_subsets_16'] = suff16
            entry['min_entry_subsets_nox8'] = [s for s in suff16 if max(s) < 8]
            break
    ablation['color_energy_entries'] = entry
    cert = {
        'mission': '011 unified quadruple reconstruction',
        'title': 'A Minimal Complete Invariant System for Admissible E8 Quadruples (scoped relative to tested components)',
        'hypotheses': ['H1 family completeness 960/135/1120',
                       'H2 Missions 006-009: 22 triple orbits, signature+type+bit reconstruction',
                       'H3 Mission 010: 4453 extension orbits, stabilizer/orbit correspondence'],
        'parents': c010['parents'],
        'extensions': rows,
        'ablation': ablation,
        'totals': {'extension_orbits': len(rows),
                   'by_family': {f: sum(1 for r in rows if r['fourth_family'] == f) for f in 'ADE'},
                   'complete_profile_distinct': ablation['complete_profile']['distinct'],
                   'minimal_key_block': 'color_energy_nox',
                   'minimal_key_distinct': ablation['single_block']['color_energy_nox']['distinct']},
    }
    table = {'description': 'Mission 011 reconstruction: color_energy_nox hash -> extension orbit. '
                            'Keyed by invariant profile only, never by input quadruple or parent label.',
             'rows': [{'energy_nox_hash': r['energy_nox_hash'],
                       'complete_profile_hash': r['complete_profile_hash'],
                       'extension_orbit': r['extension_orbit'],
                       'parent_orbit': r['parent_orbit'],
                       'fourth_family': r['fourth_family'],
                       'size': r['size'],
                       'quadruple_stabilizer_order': r['quadruple_stabilizer_order'],
                       'representative_roots': r['representative_roots']} for r in rows]}
    for r in rows: del r['_hashes'], r['_bytes']
    (HERE / 'certificate.json').write_text(json.dumps(cert, sort_keys=True, separators=(',', ':')) + '\n')
    (HERE / 'table.json').write_text(json.dumps(table, sort_keys=True, separators=(',', ':')) + '\n')
    print(json.dumps(cert['totals'], indent=2))
    print('leave-one-out collisions:', {k: v['collision_classes'] for k, v in ablation['leave_one_out'].items()})
    print('sufficient alone:', [k for k, v in ablation['single_block'].items() if v['sufficient_alone']])
    print('entry:', entry['min_entry_subset_size'], len(entry['min_entry_subsets_16']), entry['min_entry_subsets_nox8'])

if __name__ == '__main__':
    main()
