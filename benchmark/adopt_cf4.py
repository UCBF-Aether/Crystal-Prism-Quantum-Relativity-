"""Adopt CF4 distances as the benchmark's canonical distance baseline.

Ordered by Cory 2026-12-06 11:43 ("adopt and next") after Crew 103 SOLVED
the measurement: pooled OOS Gas 17.38% -> 16.10%, zero-knob 16.90% ->
15.63%, MOND cosmic 17.27% -> 16.23% (SA-v3, pure mode, dual bar passed).

Method (exactness by construction, not re-implementation):
  1. Re-derive Crew 103's MATCHES dict by executing crew103_cf4.py
     truncated just before PART 3 (same CF4 table, same 60" KD-tree
     match, same ADOPTED-DM distances, same review-drop rule, same
     SPARC vetted-49 file). The crew's log path is redirected so its
     log is not touched.
  2. Save cf4_matches.csv (the adoption artifact) and the frozen
     SA-v3 flag list sa3_frozen_flags.csv (computed from the RAW
     testsets with the scorer's own sa3_sin; Crew 103 froze the flags
     so the comparison isolates the distance effect — the adoption
     freezes them too, and cross-checks them against the crew's own
     sa3_flags dict).
  3. Verification scoring: rescale + frozen SA-v3 + score, and require
     the pooled OOS numbers to reproduce Crew 103 exactly (within
     0.02 pp) before any scorer edit is made. If this fails, STOP —
     do not edit score_benchmark.py.
"""
import csv
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
VM = os.path.expanduser('~/workspace/theory/vortex_mechanics')
CREW103 = os.path.join(VM, 'crew103_cf4.py')

sys.path.insert(0, HERE)
import score_benchmark as sb


def main():
    # ---- Step 1: re-derive MATCHES from the crew's own code ----
    with open(CREW103) as f:
        lines = f.readlines()
    part3 = next(i for i, l in enumerate(lines) if l.startswith('# PART 3'))
    src = ''.join(lines[:part3])
    src = src.replace('crew103_cf4.log', 'adopt_cf4_prep.log')
    ns = {'__file__': CREW103, '__name__': 'crew103_truncated'}
    exec(compile(src, CREW103, 'exec'), ns)
    MATCHES = ns['MATCHES']
    print(f'MATCHES re-derived: {len(MATCHES)} entries')
    swapped = sum(1 for m in MATCHES.values() if m.get('D_new') is not None)
    print(f'  with D_new: {swapped} (expect 1300 OOS + 49 SPARC = 1349 '
          f'swapped galaxies across the two testsets)')

    # ---- Save the adoption artifact ----
    mpath = os.path.join(HERE, 'cf4_matches.csv')
    with open(mpath, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['galaxy', 'survey', 'D_old', 'D_new', 'ratio',
                    'method', 'sep_arcsec', 'D_grp'])
        for (gal, surv), m in sorted(MATCHES.items()):
            w.writerow([gal, surv, m.get('D_old'), m.get('D_new'),
                        m.get('ratio'), m.get('method'),
                        m.get('sep_arcsec'), m.get('D_grp')])
    print(f'wrote {mpath}')

    # ---- Step 2: frozen SA-v3 flags from the RAW baseline ----
    flags = {}  # (galaxy, survey) -> si
    for path in ('sparc171.csv', 'oos.csv'):
        gals = sb.load_testset(os.path.join(HERE, path), hygiene='raw')
        for g in gals:
            si = sb.sa3_sin(g)
            if si is not None:
                flags[(g['galaxy'], g['survey'])] = si
    print(f'frozen SA-v3 flags: {len(flags)} '
          f'(oos PROBES expect 273)')
    fpath = os.path.join(HERE, 'sa3_frozen_flags.csv')
    with open(fpath, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['galaxy', 'survey', 'sin_i'])
        for (gal, surv), si in sorted(flags.items()):
            w.writerow([gal, surv, f'{si:.6f}'])
    print(f'wrote {fpath}')
    # Cross-check against the crew's own frozen-flag dict, if present.
    crew_flags = ns.get('sa3_flags')
    if isinstance(crew_flags, dict) and crew_flags:
        mine = set(flags)
        theirs = set(crew_flags)
        print(f"crew sa3_flags: {len(theirs)}; "
              f"symmetric difference with mine: {len(mine ^ theirs)}")
        if mine ^ theirs:
            print('  MISMATCH — investigate before adopting')
            return 1
    else:
        print('  (crew sa3_flags not present in truncated namespace; '
              'flag count 273 is the check)')

    # ---- Step 3: verification scoring (rescale + frozen SA-v3) ----
    def rescale_gal(g, s):
        g2 = dict(g)
        g2['R'] = np.array(g['R']) * s
        g2['Vbar'] = np.array(g['Vbar']) * math.sqrt(s)
        for k in ('Rdisk', 'RHI'):
            if g2[k] is not None:
                g2[k] = g2[k] * s
        for k in ('MHI', 'L36', 'Mbar'):
            if g2[k] is not None:
                g2[k] = g2[k] * s * s
        return g2

    def adopt_galaxies(gals):
        out = []
        for g in gals:
            m = MATCHES.get((g['galaxy'], g['survey']))
            if m is not None and m.get('D_new') is not None:
                g2 = rescale_gal(g, m['D_new'] / m['D_old'])
            else:
                g2 = dict(g)
                g2['R'] = np.array(g['R'])
                g2['Vbar'] = np.array(g['Vbar'])
                g2['Vo'] = np.array(g['Vo'])
            key = (g['galaxy'], g['survey'])
            if key in flags:
                g2 = dict(g2)
                g2['Vo'] = np.asarray(g2['Vo']) / flags[key]
            out.append(g2)
        return out

    # Crew 103 targets (pooled OOS pure, SA-v3): median / MOM(mean).
    targets = {
        'oos.csv': {
            'gaslaw': (16.10, 25.50),
            'zeroknob': (15.63, 25.76),
            'mond_cosmic': (16.23, 26.85),
        },
        'sparc171.csv': {
            'gaslaw': (11.92, 18.30),
        },
    }
    ok = True
    for path, laws in targets.items():
        raw = sb.load_testset(os.path.join(HERE, path), hygiene='raw')
        adopted = adopt_galaxies(raw)
        for law, (t_med, t_mom) in laws.items():
            sub = sb.score_law(adopted, law, modes=('pure',))
            med, mean, n = sub[(law, 'pure')]
            good = abs(med - t_med) <= 0.02 and abs(mean - t_mom) <= 0.02
            ok = ok and good
            print(f'{path:14s} {law:12s} median {med:6.2f}% (target '
                  f'{t_med:.2f})  mean {mean:6.2f}% (target {t_mom:.2f})'
                  f'  n={n}  {"OK" if good else "MISMATCH"}')
    if not ok:
        print('VERIFICATION FAILED — do not edit the scorer.')
        return 1
    print('VERIFICATION PASSED — adoption machinery reproduces Crew 103.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
