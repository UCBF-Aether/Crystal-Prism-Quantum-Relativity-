#!/usr/bin/env python3
"""Aggregate stage0-3 checkpoints into SUMMARY020.json/.log.
Scoped claims only; no universality beyond stated domains."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
def load(name):
    p = HERE / name
    return json.load(open(p)) if p.exists() else None
s0, s1, s2, s3 = (load(f'stage{i}_{n}.json') for i, n in
                  [(0, 'verify'), (1, 'exhaustive'),
                   (2, 'structured'), (3, 'anneal')])
summary = {'mission': '020 search arm', 'ledger': 84,
           'scope': 'binary x on {0,1}^k, >=1 half margin s_i=N/2, '
                    'equal margins, Hist as defined, conjugacy = '
                    'per-bit flips (translations)',
           'stages_present': [bool(s) for s in (s0, s1, s2, s3)]}
lines = []
if s0:
    summary['stage0_verify_k3_k4'] = {
        k: {'half_tables_excl_empty': v['half_tables_excl_empty'],
            'by_N': v['by_N'],
            'hist_equal_equal_margin_pairs':
                v['hist_equal_equal_margin_pairs'],
            'translate_pairs': v['translate_pairs_among_them'],
            'nonconjugate_collisions': len(v['nonconjugate_collisions'])}
        for k, v in s0['cases'].items()}
    lines.append(f"stage0 k3/k4 verified: {summary['stage0_verify_k3_k4']}")
if s1:
    tot_coll = 0
    cases = {}
    for mk, v in s1['cases'].items():
        coll = sum(len(i['collisions'])
                   for i in v['interpretations'].values())
        tot_coll += coll
        cases[mk] = {
            'N_values': v['N_values'],
            'canonical_reps': v['records_canonical_reps'],
            'exact_key_multi_groups': v['exact_key_groups_multi'],
            'candidate_pairs': v['candidate_pairs'],
            'collisions': coll,
            'interpretations': {
                name: {'hist_hash_subgroup_pairs':
                           i['hist_hash_subgroup_pairs'],
                       'hist_equal_pairs': i['hist_equal_pairs'],
                       'collisions': len(i['collisions'])}
                for name, i in v['interpretations'].items()}}
    summary['stage1_k5_exhaustive'] = {
        'cases': cases, 'total_collisions': tot_coll,
        'claim': 'complete for binary k=5, all N (odd N no half; '
                 'N=0,32 singletons), >=1 half, equal margins, '
                 'nonconjugate Hist-equal: none' if tot_coll == 0
                 else 'collision found, see stage1 json'}
    lines.append(f"stage1 k5 exhaustive collisions={tot_coll} "
                 f"cases={ {k: v['candidate_pairs'] for k, v in cases.items()} }")
if s2:
    cases = {}
    for kk, v in s2['cases'].items():
        cases[kk] = {
            'unique_pool': v['unique_pool'], 'half_unique': v['half_unique'],
            'generated': v['generated'],
            'multi_groups': v['multi_groups'],
            'candidate_pairs': v['candidate_pairs'],
            'hist_equal_pairs': v['hist_equal_pairs'],
            'translate_pairs': v['translate_pairs'],
            'collisions': len(v['collisions']),
            'min_hist_dist_nontranslate_in_groups':
                v.get('min_hist_dist_nontranslate_in_groups'),
            'hist_check_completed': v.get('hist_check_completed', True),
            'signflip_sample': (
                {kk2: v['signflip_sample'][kk2] for kk2 in
                 ('sampled', 't3_dim_dist', 't4_dim_dist', 'max_t3_dim',
                  'flips_tested', 'binary_flips',
                  'hist_checked_binary_flips')}
                if 'signflip_sample' in v else None),
            'signflip_collisions': (
                len(v['signflip_sample']['nonconjugate_collisions'])
                if 'signflip_sample' in v else None)}
    summary['stage2_structured_k5_k7'] = cases
    if s2.get('status'):
        summary['stage2_status'] = s2['status']
        summary['stage2_cap_disclosure'] = s2.get('cap_disclosure')
    lines.append(f"stage2 structured: {json.dumps(cases, default=str)[:2000]}")
if s3:
    runs = s3['runs']
    summary['stage3_anneal'] = {
        'caps': s3['caps'], 'runs': len(runs),
        'collisions': len(s3['collisions']),
        'best_exact_hist_dist': min(
            min(r['exact']['hist_dist_ordered'],
                r['exact_best_smooth']['hist_dist_ordered']) for r in runs),
        'by_k_best': {
            f'k{k}': min(min(r['exact']['hist_dist_ordered'],
                             r['exact_best_smooth']['hist_dist_ordered'])
                         for r in runs if r['k'] == k)
            for k in (5, 6, 7)}}
    lines.append(f"stage3 anneal: {summary['stage3_anneal']}")
json.dump(summary, open(HERE / 'SUMMARY020.json', 'w'), indent=1, default=str)
open(HERE / 'SUMMARY020.log', 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
