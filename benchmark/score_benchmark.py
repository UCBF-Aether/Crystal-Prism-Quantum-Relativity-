#!/usr/bin/env python3
"""score_benchmark.py — the CPQR rotation-curve benchmark scorer.

Fixed protocol (the lab's, locked 2026-12-03):
  per-galaxy score = median |Vpred - Vobs| / Vobs over that galaxy's
  points, in %. Headline = MEDIAN across galaxies (median-of-medians);
  mean across galaxies (mean-of-medians) also reported.
  M/L fixed at 0.5 disk / 0.7 bulge for every law. Vbar comes from the
  test-set file (rotmod components for SPARC, Freeman model disks
  elsewhere — see build_testsets.py and README.md).

Modes:
  shape  vortex-form laws only: law r0, Vf = median of last 5 Vobs.
         0 knobs fitted. Scores the law's SHAPE with the flat speed
         taken from the data.
  pure   0 knobs fitted. Vortex-form: law r0 + law Vf (BTFR from the
         mass the test set flags in vf_source). Direct laws (MOND,
         RAR): the law's own Vpred from Vbar. The pure prediction.
  runb   vortex-form laws only: r0 fitted per galaxy by golden-section
         on log10(r0), median-|%| objective, Vf from the outer points.
         1 knob. The fit ceiling.

Built-in laws: gaslaw (locked Gas Law), mond_cosmic (a0=1.043442e-10),
mond_textbook (a0=1.2e-10), rar (McGaugh et al. 2016, g_dagger=1.2e-10).

Adding your own law: import this module and call register_law with
either
  * r0_fn + vf_pure_fn (vortex form: V^2 = Vbar^2 + Vf^2(1-exp(-(R/r0)^0.9))),
    each taking a galaxy dict (see load_testset) and returning a float, or
  * predict_fn (direct law: takes a galaxy dict, returns Vpred array).
Example (in your own script):
    from score_benchmark import register_law, score_file, LAWS
    register_law('my_r0', knobs=0,
                 r0_fn=lambda g: 1.5 * g['Rdisk'],
                 vf_pure_fn=lambda g: (6.67430e-11 * g['Mbar']
                                       * 1.98847e30 * 1.043442e-10) ** 0.25 / 1000.0)
    print(score_file('sparc171.csv', ['my_r0']))

Usage:
  python3 score_benchmark.py               score all four test sets,
                                           write scoreboard.csv
  python3 score_benchmark.py FILE ...      score the given test-set CSVs
  python3 score_benchmark.py --validate    reproduce the locked SPARC
                                           numbers and report PASS/FAIL
Only numpy + scipy are needed (scipy for the Freeman-free parts? No —
the scorer itself needs only numpy; scipy is NOT imported here).
"""
import csv
import glob
import math
import os
import statistics
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- constants (only literals) ----
G_SI = 6.67430e-11
MSUN = 1.98847e30
G_PC = 4.3009e-3
G_KPC = 4.3009e-6
KPC_M = 3.08567758e19
A0_COSMIC = 1.043442e-10
A0_TEXTBOOK = 1.2e-10
G_DAGGER_RAR = 1.2e-10          # McGaugh et al. 2016
UPS_D, UPS_B = 0.5, 0.7
GASLAW = (-0.015, 0.682, 0.157, -0.318)
EXPONENT = 0.9

# Locked SPARC numbers the scorer must reproduce (fair-run script).
LOCKED_SPARC = {
    ('gaslaw', 'shape'): 7.31,
    ('gaslaw', 'pure'): 11.13,
    ('gaslaw', 'runb'): 3.50,
    ('mond_cosmic', 'pure'): 11.54,
    ('mond_textbook', 'pure'): 11.95,
}


def fnum(x):
    try:
        v = float(str(x).strip())
        return v if math.isfinite(v) else None
    except Exception:
        return None


# ---- physics ----
def gaslaw_r0(gal):
    return 10.0 ** (GASLAW[0] + GASLAW[1] * math.log10(gal['RHI'])
                    + GASLAW[2] * math.log10(gal['Rdisk'])
                    + GASLAW[3] * gal['gasfrac'])


def mbar_percentile(vb2, R_kpc):
    return max(np.percentile(np.asarray(vb2) * (np.asarray(R_kpc) * 1000.0),
                             90) / G_PC, 1e-5)


def vf_btfr(mbar):
    return (A0_COSMIC * G_SI * mbar * MSUN) ** 0.25 / 1000.0


def vf_btfr_gal(gal):
    """Pure-prediction Vf. Which mass it uses is flagged per galaxy in
    the test set (vf_source): 'percentile' = 90th pct of Vbar^2*R/G
    (SPARC / WALLABY / THINGS / LT / PHANGS / Apertif), 'photometric'
    = 0.5*L36 + 1.33*MHI (GHASP / PROBES)."""
    if gal.get('vf_source') == 'photometric':
        return vf_btfr(gal['Mbar'])
    return vf_btfr(mbar_percentile(gal['Vbar'] ** 2, gal['R']))


def vf_outer(gal):
    return float(np.median(gal['Vo'][-5:]))


def vortex_pred(gal, r0, vf):
    vb2 = gal['Vbar'] ** 2
    vv = vf * (1.0 - np.exp(-(gal['R'] / r0) ** EXPONENT))
    return np.sqrt(np.maximum(vb2, 0.0) + vv ** 2)


def mond_pred(gal, a0):
    vb2 = gal['Vbar'] ** 2
    gN = vb2 * 1e6 / np.maximum(gal['R'] * KPC_M, 1e-10)
    y = np.maximum(gN / a0, 1e-30)
    nu = 0.5 + np.sqrt(0.25 + 1.0 / y)
    return np.sqrt(np.maximum(vb2, 0.0) * nu)


def rar_pred(gal):
    """Radial acceleration relation (McGaugh, Lelli & Schombert 2016):
    g_obs = g_bar / (1 - exp(-sqrt(g_bar / g_dagger)))."""
    vb2 = gal['Vbar'] ** 2
    gbar = vb2 * 1e6 / np.maximum(gal['R'] * KPC_M, 1e-10)
    x = np.sqrt(np.maximum(gbar / G_DAGGER_RAR, 0.0))
    # Guard the exact-zero-baryon point (0/0): Vpred = 0 there.
    denom = 1.0 - np.exp(-np.maximum(x, 1e-12))
    nu = np.where(vb2 > 0, 1.0 / np.maximum(denom, 1e-12), 0.0)
    return np.sqrt(np.maximum(vb2, 0.0) * nu)


def score_med_pct(pred, Vo):
    return float(np.median(np.abs(np.asarray(pred) - np.asarray(Vo))
                           / np.asarray(Vo)) * 100.0)


def golden_min(f, a, b, tol=1e-5, maxit=80):
    gr = (math.sqrt(5.0) - 1.0) / 2.0
    c = b - gr * (b - a)
    d = a + gr * (b - a)
    fc, fd = f(c), f(d)
    for _ in range(maxit):
        if abs(b - a) < tol:
            break
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - gr * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + gr * (b - a)
            fd = f(d)
    return (a + b) / 2.0


# ---- law registry ----
LAWS = {}


def register_law(name, knobs, r0_fn=None, vf_pure_fn=None,
                 vf_shape_fn=None, predict_fn=None):
    """Register a law. Vortex form needs r0_fn + vf_pure_fn (vf_shape_fn
    optional, defaults to the outer-median Vf). Direct laws (MOND, RAR)
    need predict_fn only. knobs = fitted numbers per galaxy (0 for a
    prediction, 1 for a Run B-style r0 fit)."""
    if predict_fn is None and (r0_fn is None or vf_pure_fn is None):
        raise ValueError('a law needs predict_fn or (r0_fn + vf_pure_fn)')
    LAWS[name] = {'name': name, 'knobs': knobs, 'r0_fn': r0_fn,
                  'vf_pure_fn': vf_pure_fn, 'vf_shape_fn': vf_shape_fn,
                  'predict_fn': predict_fn}


register_law('gaslaw', 0, r0_fn=gaslaw_r0, vf_pure_fn=vf_btfr_gal)
register_law('mond_cosmic', 0,
             predict_fn=lambda g: mond_pred(g, A0_COSMIC))
register_law('mond_textbook', 0,
             predict_fn=lambda g: mond_pred(g, A0_TEXTBOOK))
register_law('rar', 0, predict_fn=rar_pred)


# ---- test-set loading ----
def _testset_files(path):
    """Resolve a test-set path to the file(s) to read. A missing file
    falls back to its uploaded parts (<base>_partN.csv in the same
    directory): oos.csv is 12 MB, over the GitHub upload size limit,
    so it ships split as oos_part1..4.csv and the scorer reassembles
    it here. Parts are split by galaxy, so no galaxy's points are
    divided; aggregation by (galaxy, survey) below is identical
    either way."""
    if os.path.exists(path):
        return [path]
    base, ext = os.path.splitext(path)
    parts = sorted(glob.glob(base + '_part*' + ext))
    if parts:
        return parts
    return [path]


def load_testset(path):
    """Long-format test-set CSV -> list of galaxy dicts (sorted by
    (survey, name), points sorted by R).

    Galaxies are keyed by (galaxy, survey), NOT by name alone: 4
    galaxies appear under two surveys with different curves and
    inputs (e.g. NGC3627 is both a PHANGS galaxy and the
    THINGS-oos-extra entry; NGC1385 is PHANGS and PROBES). They are
    distinct measurements and must stay distinct entries."""
    gals = {}
    for fpath in _testset_files(path):
        with open(fpath) as f:
            for r in csv.DictReader(f):
                key = (r['galaxy'], r['survey'])
                g = gals.setdefault(key, {
                    'galaxy': r['galaxy'], 'survey': r['survey'],
                    'RHI': fnum(r['RHI']), 'Rdisk': fnum(r['Rdisk']),
                    'gasfrac': fnum(r['gasfrac']), 'MHI': fnum(r['MHI']),
                    'L36': fnum(r['L36']), 'Mbar': fnum(r['Mbar']),
                    'rhi_estimated': r.get('rhi_estimated', '0') == '1',
                    'vf_source': r.get('vf_source', 'percentile'),
                    'vbar_kind': r.get('vbar_kind', ''),
                    'inc_deg': fnum(r.get('inc_deg', '')),
                    'extra': r.get('extra', '0') == '1',
                    '_pts': []})
                g['_pts'].append((fnum(r['R_kpc']), fnum(r['Vobs']),
                                  fnum(r['Vbar'])))
    out = []
    for key in sorted(gals):
        g = gals[key]
        pts = sorted(p for p in g['_pts'] if all(v is not None for v in p))
        if len(pts) < 3:
            continue
        g['R'] = np.array([p[0] for p in pts])
        g['Vo'] = np.array([p[1] for p in pts])
        g['Vbar'] = np.array([p[2] for p in pts])
        g['npts'] = len(pts)
        del g['_pts']
        out.append(g)
    return out


# ---- scoring ----
def score_galaxy(gal, law, mode):
    """Per-galaxy median |%| for one law in one mode. Returns None if
    the law has no prediction in this mode."""
    if law['predict_fn'] is not None:
        if mode != 'pure':
            return None
        return score_med_pct(law['predict_fn'](gal), gal['Vo'])
    r0_fn, vf_pure_fn = law['r0_fn'], law['vf_pure_fn']
    if mode == 'shape':
        vf = law['vf_shape_fn'](gal) if law['vf_shape_fn'] else vf_outer(gal)
        return score_med_pct(vortex_pred(gal, r0_fn(gal), vf), gal['Vo'])
    if mode == 'pure':
        return score_med_pct(vortex_pred(gal, r0_fn(gal), vf_pure_fn(gal)),
                             gal['Vo'])
    if mode == 'runb':
        vf = law['vf_shape_fn'](gal) if law['vf_shape_fn'] else vf_outer(gal)
        f = lambda lr: score_med_pct(
            vortex_pred(gal, 10.0 ** lr, vf), gal['Vo'])
        r0f = 10.0 ** golden_min(f, math.log10(0.05), math.log10(60.0))
        return score_med_pct(vortex_pred(gal, r0f, vf), gal['Vo'])
    raise ValueError(f'unknown mode {mode}')


def score_law(galaxies, law_name, modes=('shape', 'pure', 'runb')):
    """Score one law on a galaxy list. Returns {(law, mode): (median,
    mean, n)} for the modes the law supports."""
    law = LAWS[law_name]
    out = {}
    for mode in modes:
        vals = []
        for g in galaxies:
            try:
                s = score_galaxy(g, law, mode)
            except Exception:
                s = None
            if s is not None and math.isfinite(s):
                vals.append(s)
        if vals:
            out[(law_name, mode)] = (float(np.median(vals)),
                                     float(np.mean(vals)), len(vals))
    return out


def score_file(path, law_names=None, modes=('shape', 'pure', 'runb')):
    """Score laws on one test-set file. Returns {(law, mode):
    (median, mean, n)}."""
    galaxies = load_testset(path)
    names = law_names or sorted(LAWS)
    out = {}
    for ln in names:
        out.update(score_law(galaxies, ln, modes))
    return out


def validate(tol=0.02):
    """Reproduce the locked SPARC numbers. Returns True if all pass."""
    print('VALIDATION — locked SPARC numbers (fair-run script, n=171)')
    gals = load_testset(os.path.join(HERE, 'sparc171.csv'))
    print(f'  test set: {len(gals)} galaxies')
    ok = True
    for (law_name, mode), expect in sorted(LOCKED_SPARC.items()):
        res = score_law(gals, law_name, modes=(mode,))
        got = res[(law_name, mode)][0]
        n = res[(law_name, mode)][2]
        passed = abs(got - expect) <= tol and n == 171
        ok = ok and passed
        print(f"  {law_name:14s} {mode:5s} got {got:6.2f}%  "
              f"expect {expect:6.2f}%  n={n}  {'PASS' if passed else 'FAIL'}")
    print('  VALIDATION ' + ('PASSED' if ok else 'FAILED'))
    return ok


# Rows the scorer cannot compute itself, carried as reported figures
# with their source named. NFW is a 3-free-parameter halo fit
# (M/L_disk, M200, concentration); the lab's earlier run is reported in
# ~/workspace/theory/sparc-baseline-results.md, line 122.
REPORTED = [
    {'testset': 'sparc171.csv', 'law': 'nfw', 'mode': 'runb', 'knobs': 3,
     'n': 171, 'median_pct': '2.58', 'mean_pct': '7.04',
     'source': 'reported: sparc-baseline-results.md L122'},
]


def main(argv):
    if '--validate' in argv:
        return 0 if validate() else 1
    files = [a for a in argv[1:] if not a.startswith('--')]
    if not files:
        files = [os.path.join(HERE, f) for f in
                 ('sparc171.csv', 'oos.csv', 'apertif333.csv',
                  'wallaby188.csv')]
    rows = []
    for path in files:
        name = os.path.basename(path)
        res = score_file(path)
        gals = load_testset(path)
        n_extra = sum(1 for g in gals if g['extra'])
        print(f'== {name}  ({len(gals)} galaxies'
              + (f', {n_extra} extras' if n_extra else '') + ') ==')
        for (law_name, mode) in sorted(res):
            med, mean, n = res[(law_name, mode)]
            knobs = LAWS[law_name]['knobs']
            if mode == 'runb':
                knobs = 1
            print(f'  {law_name:14s} {mode:5s} knobs={knobs} '
                  f'median {med:6.2f}%  mean {mean:6.2f}%  n={n}')
            rows.append({'testset': name, 'law': law_name, 'mode': mode,
                         'knobs': knobs, 'n': n,
                         'median_pct': f'{med:.2f}',
                         'mean_pct': f'{mean:.2f}', 'source': 'computed'})
        # OOS in-pool subset (extras excluded) — the headline number the
        # coverage-expansion crew reported (18.21% locked, n=1588).
        if name == 'oos.csv':
            inpool = [g for g in gals if not g['extra']]
            for law_name in ('gaslaw', 'mond_cosmic', 'mond_textbook', 'rar'):
                sub = score_law(inpool, law_name, modes=('pure',))
                if (law_name, 'pure') in sub:
                    med, mean, n = sub[(law_name, 'pure')]
                    print(f'  {law_name:14s} pure  (in-pool, n={n}) '
                          f'median {med:6.2f}%  mean {mean:6.2f}%')
                    rows.append({'testset': 'oos_inpool.csv', 'law': law_name,
                                 'mode': 'pure', 'knobs': 0, 'n': n,
                                 'median_pct': f'{med:.2f}',
                                 'mean_pct': f'{mean:.2f}',
                                 'source': 'computed'})
        print()
    for r in REPORTED:
        rows.append(r)
        print(f"  {r['law']:14s} {r['mode']:5s} knobs={r['knobs']} "
              f"median {r['median_pct']}%  mean {r['mean_pct']}%  "
              f"n={r['n']}  (REPORTED, {r['source']})")
    out_path = os.path.join(HERE, 'scoreboard.csv')
    cols = ['testset', 'law', 'mode', 'knobs', 'n', 'median_pct',
            'mean_pct', 'source']
    with open(out_path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f'wrote {out_path} ({len(rows)} rows)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
