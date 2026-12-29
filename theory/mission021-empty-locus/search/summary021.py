#!/usr/bin/env python3
"""Aggregate Mission 021 search stages into SUMMARY021.json/.log.
Preserves all collisions (full records) in collisions.json."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    p = HERE / name
    return json.load(open(p)) if p.exists() else None


def main():
    s0 = load('stage0_verify.json')
    s1 = load('stage1_structured.json')
    s2 = load('stage2_signflip.json')
    s3 = load('stage3_anneal.json')
    s4 = load('stage4_exhaustive_k6.json')
    collisions = []
    if s1:
        for c in s1['cases'].values():
            collisions += c['collisions']
    if s2:
        for c in s2['cases'].values():
            collisions += c['collisions']
    if s3:
        collisions += s3.get('pair_collisions', [])
        collisions += s3.get('sparse_collisions', [])
    if s4:
        for c in s4['cases'].values():
            for st in c['interpretations'].values():
                collisions += st['collisions']
    summary = {
        'mission': '021 search arm',
        'scope': ('binary x on {0,1}^k, k>=6 (k<=5 closed exhaustive '
                  'M020), >=1 half margin, equal margins, Hist A-model, '
                  'conjugacy=H-flips; J*=Hist+Step2+Triple'),
        'stages_present': [s is not None for s in (s0, s1, s2, s3, s4)],
        'stage1_structured': None if not s1 else {
            kk: {f: c[f] for f in
                 ('generated_total', 'unique_pool', 'half_unique',
                  'half_by_n_half', 'multi_groups', 'candidate_tables',
                  'candidate_pairs_in_groups', 'sketch_subgroups',
                  'translate_pairs_in_half_pool',
                  'rep_pairs_exact_checked', 'rep_pairs_skipped_cap',
                  'hist_check_completed', 'hist_equal_rep_pairs',
                  'min_hist_dist_sample', 'min_dist_pairs_checked')}
            | {'collisions': len(c['collisions']),
               'jstar_collisions': len(c['jstar_collisions'])}
            for kk, c in s1['cases'].items()},
        'stage2_signflip': None if not s2 else {
            kk: {f: c[f] for f in
                 ('unique_pool', 'half_unique', 'selected', 'caps',
                  'support_range_selected', 'analyzed',
                  'excess_dim_dist', 'excess_t4_dist', 'flips_tested',
                  'flips_exhaustive_tables', 'binary_flips',
                  'binary_translate_flips', 'binary_nontranslate_flips',
                  'hist_checked_nontranslate', 'tables_excess_positive',
                  'tables_excess_t4_positive',
                  'tables_binary_nontranslate')}
            | {'collisions': len(c['collisions']),
               'jstar_collisions': len(c['jstar_collisions']),
               'sketch_equal_nontranslate':
                   c.get('sketch_equal_nontranslate')}
            for kk, c in s2['cases'].items()},
        'stage3_anneal': None if not s3 else {
            'pair_caps': s3['pair_caps'],
            'pair_runs': len(s3['pair_runs']),
            'pair_best': s3.get('pair_best'),
            'pair_collisions': len(s3.get('pair_collisions', [])),
            'sparse_configs': {
                name: {f: c[f] for f in
                       ('k', 'kind', 'walkers', 'steps', 'proposals',
                        'valid_proposals', 'accepted', 'init_obj_min',
                        'best_obj_min', 'analyzed_best', 'excess_dim_dist',
                        'binary_nontranslate_flips')}
                | {'collisions': len(c['collisions'])}
                for name, c in s3['sparse_configs'].items()},
        },
        'stage4_exhaustive_k6_smallN': None if not s4 else {
            kk: {'enum_counts': c['enum_counts'],
                 'canonical_reps': c['canonical_reps'],
                 'exact_key_groups': c['exact_key_groups'],
                 'interpretations': {
                     name: {f: st[f] for f in
                            ('multi_groups', 'candidate_pairs',
                             'sketch_equal_pairs_exact_checked',
                             'hist_equal_pairs')}
                     | {'collisions': len(st['collisions'])}
                     for name, st in c['interpretations'].items()}}
            for kk, c in s4['cases'].items()},
        'stage4_claim': None if not s4 else s4.get('claim'),
        'total_collisions': len(collisions),
        'total_jstar_collisions': sum(1 for c in collisions
                                      if c.get('jstar_collision')),
    }
    json.dump(summary, open(HERE / 'SUMMARY021.json', 'w'), indent=1,
              default=str)
    json.dump(collisions, open(HERE / 'collisions.json', 'w'), indent=1,
              default=str)
    lines = []
    if s1:
        for kk, c in s1['cases'].items():
            lines.append(
                f"stage1 structured {kk}: generated={c['generated_total']} "
                f"unique={c['unique_pool']} half={c['half_unique']} "
                f"multi_groups={c['multi_groups']} "
                f"cand_pairs={c['candidate_pairs_in_groups']} "
                f"sketch_subgroups={c['sketch_subgroups']} "
                f"translate_pairs={c['translate_pairs_in_half_pool']} "
                f"rep_pairs_checked={c['rep_pairs_exact_checked']} "
                f"skipped={c['rep_pairs_skipped_cap']} "
                f"collisions={len(c['collisions'])}")
    if s2:
        for kk, c in s2['cases'].items():
            lines.append(
                f"stage2 signflip {kk}: half_pool={c['half_unique']} "
                f"analyzed={c['analyzed']} caps={c['caps']} "
                f"excess_pos={c['tables_excess_positive']} "
                f"excess_t4_pos={c['tables_excess_t4_positive']} "
                f"flips_tested={c['flips_tested']} "
                f"binary_flips={c['binary_flips']} "
                f"binary_nontranslate={c['binary_nontranslate_flips']} "
                f"collisions={len(c['collisions'])}")
    if s3:
        lines.append(
            f"stage3 pair anneal: runs={len(s3['pair_runs'])} "
            f"caps={s3['pair_caps']} best={s3.get('pair_best')} "
            f"collisions={len(s3.get('pair_collisions', []))}")
        for name, c in s3['sparse_configs'].items():
            lines.append(
                f"stage3 sparse {name}: proposals={c['proposals']} "
                f"obj {c['init_obj_min']:.4g}->{c['best_obj_min']:.4g} "
                f"analyzed={c['analyzed_best']} "
                f"excess={c['excess_dim_dist']} "
                f"collisions={len(c['collisions'])}")
    if s4:
        for kk, c in s4['cases'].items():
            lines.append(
                f"stage4 exhaustive k6 {kk}: {c['enum_counts']} "
                f"groups={c['exact_key_groups']} "
                f"collisions={sum(len(st['collisions']) for st in c['interpretations'].values())}")
    lines.append(f"TOTAL collisions={len(collisions)} "
                 f"jstar={summary['total_jstar_collisions']}")
    lines.append('zero collisions in searched domains only; no '
                 'universality from search alone (k>=6 general case '
                 'remains locus L1-L8 minus searched slices)')
    open(HERE / 'SUMMARY021.log', 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
