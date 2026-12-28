#!/usr/bin/env python3
"""Mission 015 supplement (PREREG amendment 3): pooled configs skipped
over_budget with states<=5M and boundary configs skipped over_budget
with states<=1M, run exactly as main search."""
import collections
import json
import time
from pathlib import Path

import sys
import counterexample_search015 as cs
sys.modules['__main__'].System = cs.System  # pickle cache compatibility

HERE = Path(__file__).resolve().parent
T0 = time.time()


def main():
    systems = cs.build_systems()
    main_results = json.loads((HERE / 'results.json').read_text())
    cands = []
    for s in main_results['skipped_configs']:
        if s['reason'] != 'over_budget':
            continue
        if (s['domain'] == 'pooled' and s['states'] <= 5_000_000) or \
           (s['domain'] == 'boundary' and s['states'] <= 1_000_000):
            cands.append({'domain': 'supplement_' + s['domain'],
                          'system': s['system'], 'roles': tuple(s['roles']),
                          'tier': s['tier'], 'sizes': s['family_sizes'],
                          'states': s['states']})
    cands.sort(key=lambda c: (c['domain'], -c['states'], c['roles']))
    print(f"supplement candidates: {len(cands)}", flush=True)
    entries = []
    for i, cand in enumerate(cands):
        entry = cs.run_config(systems, cand, 10000 + i)
        for r in entry['expanded_collision_rows']:
            r.pop('block', None)
        entries.append(entry)
        ana = entry['analyses']['full_energy']
        print(f"[{time.time()-T0:6.1f}s] {entry['domain']} {entry['system']} "
              f"{'|'.join(entry['roles'])} states={entry['states']} "
              f"orbits={entry['orbits']} full_distinct={ana['distinct']} "
              f"full_coll={ana['collision_classes']} "
              f"parity_distinct="
              f"{entry['analyses']['energy_plus_classlabels']['distinct']}",
              flush=True)
    out = {'mission': '015 supplement (prereg amendment 3)',
           'selection': 'skipped over_budget pooled states<=5M + boundary '
                        'states<=1M from main results.json',
           'configs': entries,
           'runtime_seconds': round(time.time() - T0, 2)}
    (HERE / 'supplement_results.json').write_text(
        json.dumps(out, sort_keys=True, separators=(',', ':')) + '\n')
    # append summary section
    L = ['\n## Supplement (prereg amendment 3)\n',
         f"{len(entries)} configs, "
         f"{sum(e['states'] for e in entries):,} states, "
         f"{sum(e['orbits'] for e in entries):,} orbits, "
         f"runtime {out['runtime_seconds']:.1f}s. "
         f"Exact rows in `supplement_results.json`.\n",
         '| domain | system | roles | orbits | full distinct | coll. '
         'classes | energy+parity distinct | block coll. | outer '
         'same/different |',
         '|---|---|---|---:|---:|---:|---:|---:|---|']
    for e in entries:
        ana = e['analyses']['full_energy']
        outer = (f"{e['outer']['reps_image_same_orbit']}/"
                 f"{e['outer']['reps_image_different_orbit']}"
                 if e['outer']['invariant'] else 'n/a')
        L.append(f"| {e['domain']} | {e['system']} | "
                 f"{'|'.join(e['roles'])} | {e['orbits']} | "
                 f"{ana['distinct']} | {ana['collision_classes']} | "
                 f"{e['analyses']['energy_plus_classlabels']['distinct']} | "
                 f"{e['analyses']['block_counts']['collision_classes']} | "
                 f"{outer} |")
    cls_tot = collections.Counter()
    for e in entries:
        if not e['is_pooled']:
            cls_tot.update(cs.classify_collisions(
                e, systems[e['system']].outer is not None))
    L.append(f"\nSupplement non-pooled collision classification: "
             f"{dict(cls_tot)}.\n")
    with open(HERE / 'SUMMARY.md', 'a') as fh:
        fh.write('\n'.join(L) + '\n')
    print('supplement done', flush=True)


if __name__ == '__main__':
    main()
