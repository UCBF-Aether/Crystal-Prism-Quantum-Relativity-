#!/usr/bin/env python3
"""Mission 019 search-arm summary: aggregate stage JSONs into
SUMMARY019.json + SUMMARY019.log. Exact counts as recorded per stage;
zero-collision claims scoped to searched domains only.
Rerunnable: python3 summary019.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    p = HERE / name
    return json.load(open(p)) if p.exists() else None


def main():
    s1 = load('stage1_structured.json')
    s2 = load('stage2_signflip.json')
    s3 = load('stage3_exhaustive.json')
    s4 = load('stage4_anneal.json')
    lines = []
    summary = {'mission': '019 binary near-half search arm',
               'locus': 'binary x on {0,1}^k, >=2 bad |N-2s_i|=2, no half s_i=N/2',
               'stages': {}}
    total_coll = 0
    if s1:
        subs = s1['subfamilies']
        gen = sum(v['generated'] for v in subs.values())
        inloc = sum(v['in_locus_generated'] for v in subs.values())
        classes = sum(v['translation_classes_analyzed'] for v in subs.values())
        flips = sum(v['flips_tested_total'] for v in subs.values())
        binflips = sum(v['binary_flips_total'] for v in subs.values())
        coll = sum(len(v['hist_collisions']) for v in subs.values())
        total_coll += coll
        summary['stages']['stage1_structured'] = {
            'subfamilies': {k: {kk: v[kk] for kk in
                                ('k', 'generated', 'in_locus_generated',
                                 'distinct_in_locus',
                                 'translation_classes_analyzed',
                                 'kernel_dim_hist', 'support_size_min',
                                 'flips_tested_total', 'binary_flips_total',
                                 'hist_checked_total') if kk in v}
                            for k, v in subs.items()},
            'scope_note': 'capped at coordinator instruction: subfamilies listed are complete; switching_k6/k7, random prescribed-margin and random subset subfamilies not completed',
            'totals': {'generated': gen, 'in_locus_generated': inloc,
                       'translation_classes_analyzed': classes,
                       'flips_tested': flips, 'binary_flips': binflips,
                       'hist_collisions': coll}}
        lines.append(f"Stage1 structured: generated={gen} in_locus={inloc} "
                     f"classes_analyzed={classes} flips_tested={flips} "
                     f"binary_flips={binflips} hist_collisions={coll}")
        for k, v in subs.items():
            lines.append(f"  {k}: gen={v['generated']} inloc={v['in_locus_generated']} "
                         f"classes={v['translation_classes_analyzed']} "
                         f"kerneldim={v['kernel_dim_hist']} minsupp={v['support_size_min']} "
                         f"binflips={v['binary_flips_total']} "
                         f"histcoll={len(v['hist_collisions'])}")
    if s2:
        subs = s2['substages']
        coll = sum(len(v['hist_collisions']) for v in subs.values())
        total_coll += coll
        summary['stages']['stage2_signflip'] = {
            'substages': {k: {kk: v[kk] for kk in v
                              if kk not in ('examples', 'hist_collisions')}
                          for k, v in subs.items()},
            'hist_collisions': coll,
            'scope_note': 'capped: spectrum_k5_T1/T2 complete; spectrum_k5_T3, k6/k7 spectrum and sparse-spectrum anneal not completed'}
        lines.append(f"Stage2 signflip: hist_collisions={coll}")
        for k, v in subs.items():
            if 'spectra_tested' in v:
                lines.append(f"  {k}: alpha_vec={v['alpha_vectors_tested']} "
                             f"spectra={v['spectra_tested']} binary={v['binary_tables']} "
                             f"binflips={v['binary_flips_total']} "
                             f"histcoll={len(v['hist_collisions'])}")
            else:
                lines.append(f"  {k}: proposals={v['proposals']} "
                             f"best_obj={v['best_objective']} "
                             f"zero_walkers={v['walkers_objective_zero']} "
                             f"inloc_best={v['in_locus_among_best']}/"
                             f"{v['distinct_best_analyzed']} "
                             f"kerneldim_best={v['kernel_dim_hist_best']} "
                             f"binflips={v['binary_flips_total_best']} "
                             f"histcoll={len(v['hist_collisions'])}")
    if s3:
        cases = s3['cases']
        coll = sum(len(v['hist_collisions']) for v in cases.values())
        total_coll += coll
        summary['stages']['stage3_exhaustive'] = {
            'cases': {k: {kk: v[kk] for kk in
                          ('k', 'N', 'subsets_total', 'in_locus',
                           'candidate_tables', 'exact_key_groups',
                           'candidate_pairs', 'translate_pairs',
                           'nontranslate_pairs',
                           'bispectrum_equal_nontranslate_pairs')}
                      for k, v in cases.items()},
            'count_only': s3.get('count_only', {}),
            'hist_collisions': coll,
            'scope_note': 'exhaustive only for listed (k,N); capped per '
                          'coordinator nudge after k5 N10 (23.5M candidate '
                          'pairs); k5 N22, k6, k7 exhaustive not completed'}
        lines.append(f"Stage3 exhaustive (capped): hist_collisions={coll}")
        for k, v in cases.items():
            lines.append(f"  {k}: subsets={v['subsets_total']} inloc={v['in_locus']} "
                         f"cand={v['candidate_tables']} pairs={v['candidate_pairs']} "
                         f"B_eq_nontrans={v['bispectrum_equal_nontranslate_pairs']} "
                         f"histcoll={len(v['hist_collisions'])}")
    if s4:
        runs = s4['runs']
        coll = sum(len(v.get('hist_collisions', [])) + (1 if v.get('collision_layers') else 0) for v in runs.values())
        total_coll += coll
        summary['stages']['stage4_anneal'] = {
            'runs': {k: {kk: v[kk] for kk in
                         ('k', 'margins', 'alpha', 'bad', 'support_size',
                          't3_kernel_dim', 'binary_flips', 'best_hist_dist')}
                     for k, v in runs.items()},
            'hist_collisions': coll,
            'scope_note': 'capped: k5 three all-bad targets complete (2x60000 steps each); k6 anneal not completed'}
        lines.append(f"Stage4 anneal Hist: hist_collisions={coll}")
        for k, v in runs.items():
            lines.append(f"  {k}: margins={v['margins']} supp={v['support_size']} "
                         f"t3dim={v['t3_kernel_dim']} binflips={v['binary_flips']} "
                         f"best_hist_dist={v['best_hist_dist']}")
    summary['total_hist_collisions'] = total_coll
    summary['verdict'] = ('zero Hist collisions in all searched domains '
                          '(scoped certificate only; no universality from '
                          'search alone)' if total_coll == 0 else
                          f'{total_coll} Hist collisions preserved in stage JSONs')
    lines.append(f"TOTAL hist_collisions={total_coll}")
    lines.append(summary['verdict'])
    json.dump(summary, open(HERE / 'SUMMARY019.json', 'w'), indent=1, default=str)
    open(HERE / 'SUMMARY019.log', 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
