#!/usr/bin/env python3
"""Build the CPQR rotation-curve benchmark test sets.

Reads the lab's plain data files and writes four long-format CSVs into
this directory (one row per radius point per galaxy):

  sparc171.csv    SPARC in-sample set (n=171)
  oos.csv         out-of-sample set, all OOS galaxies with Gas Law inputs
                  (n=1700: 1588 in-pool + 112 extras, flagged with extra=1)
  apertif333.csv  Apertif AWES scored set (n=333)
  wallaby188.csv  WALLABY combined (145 + 43 extras, n=188)

Each row carries: galaxy, survey, R_kpc, Vobs, Vbar, RHI, Rdisk,
gasfrac, MHI, L36, Mbar, rhi_estimated, vf_source, vbar_kind,
inc_deg, npts, extra. A scorer needs nothing else: Vbar is the
baryonic velocity at that radius (km/s), Mbar is the photometric
total baryonic mass (0.5*L36 + 1.33*MHI, Msun), vf_source says
which mass the pure-prediction Vf uses (percentile = 90th pct of
Vbar^2*R/G, photometric = Mbar), and rhi_estimated flags
Wang-estimated RHI (0.06 dex scatter, biased for PROBES — see README).

Loaders adapted (not imported) from:
  sparc175_gaslaw_fair_run_2026-12-03.py (SPARC protocol, exact)
  mond_oos/mond_oos.py (corpus / LT / GHASP / PHANGS loaders + recipes)
  mega_run/score_new_catalogs.py (PROBES _rc.prof loader)
  apertif/score_apertif.py (Apertif Vcirc + percentile Vf)
  unified_corpus_wallaby/score_extras.py (WALLABY extras, v7.3 curves)
  coverage_expansion/score_expanded.py (per-dataset Vbar/Vf recipes)

No pickles loaded. No worker modules imported. Only law constants
are literals; every number in the output CSVs is computed live from
the source files listed above.

Validation: after building each galaxy's (R, Vobs, Vbar) triple the
script recomputes the locked Gas Law pure score and compares it
against the worker's published per-galaxy score (expanded_scores.csv
pure_locked, apertif_scores.csv pure_t9, extras_scores.csv
pure_locked_v73). A build is trusted only if the median |diff| is
small; the report is printed, not hidden.
"""
import csv
import glob
import json
import math
import os
import re
import statistics
import sys
import xml.etree.ElementTree as ET

import numpy as np
from scipy.special import i0, i1, k0, k1

WS = os.path.expanduser('~/workspace/theory')
OUT = os.path.dirname(os.path.abspath(__file__))

# ---- constants (only literals) ----
G_SI = 6.67430e-11
MSUN = 1.98847e30
G_PC = 4.3009e-3            # (km/s)^2 pc / Msun
G_KPC = 4.3009e-6
KPC_M = 3.08567758e19
A0_COSMIC = 1.043442e-10
A0_TEXTBOOK = 1.2e-10
UPS_D, UPS_B = 0.5, 0.7     # M/L disk / bulge, fixed for all models
GASLAW = (-0.015, 0.682, 0.157, -0.318)
EXPONENT = 0.9


def norm_name(s):
    return re.sub(r'[^A-Z0-9]', '', str(s).upper())


def fnum(x):
    try:
        v = float(str(x).strip())
        return v if math.isfinite(v) else None
    except Exception:
        return None


# ---- physics (verbatim from the fair-run script / mond_oos) ----
def freeman_v2(R, S0_pc2, h_kpc):
    """V^2 of a razor-thin exponential disk (Freeman 1970). S0 in Msun/pc^2."""
    y = np.maximum(np.asarray(R, dtype=float) / (2.0 * h_kpc), 1e-9)
    S0 = S0_pc2 * 1e6  # Msun/kpc^2
    f = i0(y) * k0(y) - i1(y) * k1(y)
    return 4.0 * math.pi * G_KPC * S0 * h_kpc * y * y * f


def vexp2_M(R, M_msun, h_kpc):
    """Freeman disk parametrised by total mass M instead of S0."""
    S0 = M_msun / (2.0 * math.pi * (h_kpc * 1000.0) ** 2)
    return freeman_v2(R, S0, h_kpc)


def gasfrac_of(MHI, L36):
    mstar = UPS_D * L36
    mgas = 1.33 * MHI
    return mgas / (mstar + mgas) if (mstar + mgas) > 0 else 0.0


def mbar_phot(L36, MHI):
    return UPS_D * L36 + 1.33 * MHI


def gaslaw_r0(RHI, Rdisk, gasfrac):
    return 10.0 ** (GASLAW[0] + GASLAW[1] * math.log10(RHI)
                    + GASLAW[2] * math.log10(Rdisk) + GASLAW[3] * gasfrac)


def mbar_percentile(vb2, R_kpc):
    return max(np.percentile(np.asarray(vb2) * (np.asarray(R_kpc) * 1000.0),
                             90) / G_PC, 1e-5)


def vf_btfr(mbar):
    return (A0_COSMIC * G_SI * mbar * MSUN) ** 0.25 / 1000.0


def vortex_pred(R, vb2, r0, vf):
    vv = vf * (1.0 - np.exp(-(np.asarray(R, dtype=float) / r0) ** EXPONENT))
    return np.sqrt(np.maximum(vb2, 0.0) + vv ** 2)


def score_med_pct(pred, Vo):
    return float(np.median(np.abs(np.asarray(pred) - np.asarray(Vo))
                           / np.asarray(Vo)) * 100.0)


def vbar_freeman(R, Mstar, Rdisk, Mgas, h_gas):
    """Freeman stellar disk + gas disk; returns Vbar (km/s)."""
    vd2 = vexp2_M(R, Mstar, Rdisk)
    vg2 = vexp2_M(R, Mgas, h_gas)
    return np.sqrt(np.maximum(vd2, 0) + np.maximum(vg2, 0))


# ---- SPARC ----
def load_sparc():
    cat = {}
    with open(os.path.join(WS, 'sparc_catalog_2016.csv')) as f:
        for r in csv.DictReader(f):
            cat[r['Galaxy']] = {k: float(v) for k, v in r.items()
                                if k not in ('Galaxy', 'Ref')}
    rot = {}
    for fp in sorted(glob.glob(os.path.join(WS, 'sparc_data', '*_rotmod.dat'))):
        name = os.path.basename(fp).replace('_rotmod.dat', '')
        rows = []
        with open(fp) as fh:
            for line in fh:
                s = line.strip()
                if not s or s.startswith('#'):
                    continue
                p = s.split()
                if len(p) < 6:
                    continue
                try:
                    rows.append([float(x) for x in p[:6]])
                except ValueError:
                    continue
        if len(rows) < 3:
            continue
        d = np.array(rows)
        m = (d[:, 0] > 0) & (d[:, 1] > 0) & (d[:, 2] > 0)
        if m.sum() < 3:
            continue
        o = np.argsort(d[m, 0])
        d = d[m][o]
        rot[name] = {'R': d[:, 0], 'Vo': d[:, 1], 'Ve': d[:, 2],
                     'Vg': np.abs(d[:, 3]), 'Vd': d[:, 4], 'Vb': d[:, 5]}
    return cat, rot


# ---- unified corpus (WALLABY / THINGS) ----
def load_corpus():
    corp = {}
    with open(os.path.join(WS, 'turnon_siege_2026-11-18', 'data',
                           'rotation_curve_corpus_v7.jsonl')) as f:
        for line in f:
            d = json.loads(line)
            corp[norm_name(d['galaxy'])] = d
    return corp


def corpus_rc(entry, vkey='Vrot'):
    pts = [(float(d['Rad']), float(d[vkey])) for d in (entry.get('data') or [])
           if d.get('Rad') is not None and d.get(vkey) is not None]
    pts = [(R, V) for R, V in pts if R > 0 and V > 0]
    pts.sort()
    return (np.array([p[0] for p in pts]), np.array([p[1] for p in pts]))


# ---- LITTLE THINGS ----
def load_lt_json():
    with open(os.path.join(WS, 'littlethings_vobs_2026-11-30.json')) as f:
        lt = json.load(f)
    return {norm_name(g['galaxy']): g for g in lt}


# ---- GHASP ----
def read_vizier_tsv(path):
    """VizieR TSV: skip # comments/blank, header row, units + dashes rows."""
    lines = [l.rstrip('\n') for l in open(path) if not l.startswith('#')]
    lines = [l for l in lines if l.strip()]
    hdr = lines[0].split('\t')
    rows = []
    for l in lines[1:]:
        if l.startswith('---'):
            continue
        p = l.split('\t')
        if len(p) < len(hdr):
            p += [''] * (len(hdr) - len(p))
        d = dict(zip(hdr, p))
        if fnum(d.get('r', '')) is None:
            continue
        rows.append(d)
    return rows


def load_ghasp_curves():
    curves = {}
    for path in (os.path.join(WS, 'mega_run', 'raw', 'ghasp_tablef.tsv'),
                 os.path.join(WS, 'mega_run', 'raw', 'ghasp97_tablef.tsv')):
        for d in read_vizier_tsv(path):
            try:
                r = float(d['r'])
                v = float(d['Vrot'])
            except (ValueError, TypeError, KeyError):
                continue
            if not (r > 0 and v > 0):
                continue
            key = norm_name(d['Name'])
            curves.setdefault(key, []).append((r, v))
    out = {}
    for key, pts in curves.items():
        if len(pts) >= 5:
            pts.sort()
            out[key] = (np.array([p[0] for p in pts]),
                        np.array([p[1] for p in pts]))
    return out


# ---- PHANGS (frozen-run rebuild, adapted verbatim from mond_oos.py) ----
PHANGS_DIR = os.path.join(WS, 'phangs_scoping_2026-11-19')


def parse_vot(path):
    ns = {'v': 'http://www.ivoa.net/xml/VOTable/v1.3'}
    t = ET.parse(path)
    tbl = t.getroot().find('.//v:TABLE', ns)
    rows = [[(td.text or '').strip() for td in tr.findall('v:TD', ns)]
            for tr in tbl.findall('.//v:TR', ns)]
    return rows


def read_fits(path):
    with open(path, 'rb') as f:
        raw = f.read()
    hdr = {}
    pos = 0
    while True:
        block = raw[pos:pos + 2880]
        done = False
        for i in range(0, 2880, 80):
            card = block[i:i + 80].decode('ascii', 'replace')
            if card[:8].strip() == 'END':
                done = True
                break
            if '=' in card[:10]:
                k = card[:8].strip()
                v = card[10:].split('/')[0].strip()
                try:
                    hdr[k] = float(v) if ('.' in v or 'E' in v.upper()) else int(v)
                except ValueError:
                    hdr[k] = v.strip("'").strip()
        pos += 2880
        if done:
            break
    n1, n2 = int(hdr['NAXIS1']), int(hdr['NAXIS2'])
    bitpix = int(hdr.get('BITPIX', -32))
    dt, nb = {8: ('|u1', 1), 16: ('>i2', 2), 32: ('>i4', 4),
              -32: ('>f4', 4), -64: ('>f8', 8)}[bitpix]
    data = np.frombuffer(raw[pos:pos + n1 * n2 * nb],
                         dtype=dt).astype(np.float64).reshape((n2, n1))
    return hdr, data


def load_phangs_inputs():
    rc_rows = parse_vot(os.path.join(PHANGS_DIR, 'phangs_full.vot'))
    t1_rows = parse_vot(os.path.join(PHANGS_DIR, 'phangs_t1_full.vot'))
    geom = {}
    for r in t1_rows:
        geom[norm_name(r[1])] = {'dist': float(r[4]), 'vsys': float(r[5]),
                                 'pa': float(r[6]), 'incl': float(r[7]),
                                 'rco_r25': float(r[10]) if r[10] else None}
    leroy = {}
    with open(os.path.join(PHANGS_DIR, 'leroy_datafile4.txt')) as fh:
        for line in fh:
            if len(line) < 66 or not line[0:10].strip():
                continue
            try:
                name = norm_name(line[0:10])
                if not name.startswith(('NGC', 'IC', 'UGC', 'ESO')):
                    continue

                def fl(s):
                    s = s.strip()
                    return float(s) if s else None

                leroy[name] = {'logMstar': fl(line[13:18]), 'r25': fl(line[21:25]),
                               'Re': fl(line[26:29]), 'lstar': fl(line[30:34]),
                               'logLCO': fl(line[50:54]), 'Corr': fl(line[55:59]),
                               'logMHI': fl(line[60:66])}
            except ValueError:
                continue
    rc = {}
    for r in rc_rows:
        gid = norm_name(r[0])
        rc.setdefault(gid, []).append((float(r[1]), float(r[2]),
                                       float(r[3]), float(r[4])))
    return geom, leroy, rc


def s4g_profile(gid, geom, leroy):
    path = os.path.join(PHANGS_DIR, 's4g_p5', f'{gid}.stellar.fits')
    if not os.path.exists(path):
        return None
    g = geom[gid]
    L = leroy[gid]
    hdr, img = read_fits(path)
    cx, cy = hdr['CRPIX1'] - 1, hdr['CRPIX2'] - 1
    pix_as = abs(hdr['CD1_1']) * 3600.0
    kpc_per_as = g['dist'] * 1000.0 / 206265.0
    pa = math.radians(g['pa'])
    cosi = math.cos(math.radians(g['incl']))
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    dx = (xx - cx) * pix_as
    dy = (yy - cy) * pix_as
    xr = dx * math.sin(pa) + dy * math.cos(pa)
    yr = -dx * math.cos(pa) + dy * math.sin(pa)
    r_kpc = np.sqrt(xr ** 2 + (yr / cosi) ** 2) * kpc_per_as
    edges = np.arange(0, 12.01, 0.25)
    cen = 0.5 * (edges[:-1] + edges[1:])
    prof = np.full(len(cen), np.nan)
    for j, (lo, hi) in enumerate(zip(edges[:-1], edges[1:])):
        m = (r_kpc >= lo) & (r_kpc < hi) & np.isfinite(img)
        if m.sum() > 20:
            vals = img[m]
            med = np.median(vals)
            mad = np.median(np.abs(vals - med))
            keep = vals <= med + 5 * 1.4826 * max(mad, 1e-6)
            prof[j] = float(np.mean(vals[keep])) if keep.sum() > 20 else float('nan')
    lo_fit = max(1.5, 0.2 * (L['r25'] or 10.0))
    ok = np.isfinite(prof) & (prof > 0) & (cen >= lo_fit) & (cen <= 12.0)
    if ok.sum() < 6:
        return None
    A = np.vstack([np.ones(ok.sum()), -cen[ok]]).T
    coef, *_ = np.linalg.lstsq(A, np.log(prof[ok]), rcond=None)
    lnS0, inv_h = coef
    h = 1.0 / inv_h
    if not (0.3 < h < 20.0):
        return None
    S0_raw = math.exp(lnS0)  # MJy/sr
    pix_kpc2 = (pix_as * kpc_per_as) ** 2
    implied_factor = 10 ** L['logMstar'] / (float(np.nansum(img)) * pix_kpc2 * 1e6)
    S0 = S0_raw * implied_factor  # Msun/pc^2, anchored to Leroy Mstar
    return {'S0': S0, 'h': h}


def phangs_vbar(R, gid, geom, leroy):
    """Returns (Vbar^2, source). Frozen-run rebuild verbatim.

    NOTE the 0.6: the S4G map is at M/L=1 in the 3.6um band and the
    frozen run divides by sqrt(0.6) before applying UPS_D=0.5, so the
    effective stellar coefficient is 0.5/0.6 = 0.833. Kept verbatim.
    """
    L = leroy[gid]
    Mstar = 10 ** L['logMstar']
    prof = s4g_profile(gid, geom, leroy)
    if prof is not None:
        S0_s, h_s = prof['S0'], prof['h']
        src = 'S4G-map'
    else:
        h_s = L['lstar']
        S0_s = Mstar / (2 * math.pi * (h_s * 1000.0) ** 2)
        src = 'Leroy-exp'
    Vd2 = freeman_v2(R, S0_s, h_s)
    M_H2 = 0.0
    if L['logLCO'] is not None:
        M_H2 = 6.7 * (10 ** L['logLCO']) * (L['Corr'] if L['Corr'] else 1.0)
    M_HI = 10 ** L['logMHI'] if L['logMHI'] is not None else 0.0
    Mgas = 1.35 * (M_HI + M_H2)
    if Mgas > 0:
        h_g = 1.5 * h_s
        S0_g = Mgas / (2 * math.pi * (h_g * 1000.0) ** 2)
        Vg2 = freeman_v2(R, S0_g, h_g)
    else:
        Vg2 = np.zeros_like(np.asarray(R, dtype=float))
    Vd_ml1 = np.sqrt(np.maximum(Vd2, 0.0)) / math.sqrt(0.6)
    Vbar = np.sqrt(np.maximum(Vg2, 0.0) + UPS_D * Vd_ml1 ** 2)
    return Vbar ** 2, src


# ---- PROBES ----
def load_probes_distances():
    mt = {}
    with open(os.path.join(WS, 'mega_run', 'raw', 'probes_main_table.csv')) as f:
        lines = [l for l in f if not l.startswith('#')]
    import io
    # lines[0] is the header (the '#' units row was filtered out above).
    rdr = csv.DictReader(io.StringIO(''.join(lines)))
    for r in rdr:
        try:
            mt[r['name']] = float(r['distance'])
        except (KeyError, TypeError, ValueError):
            continue
    return mt


def load_probes_rc(name, dist_mpc):
    """PROBES _rc.prof: R arcsec, V km/s, both sides. Mega-run loader:
    R=|R|, V=|V|, keep R>0, V>0, finite, >=5 points; R_kpc = R*D/206.265."""
    path = os.path.join(WS, 'mega_run', 'raw', 'probes_profiles',
                        'profiles', f'{name}_rc.prof')
    if not os.path.exists(path):
        return None
    import pandas as pd
    try:
        rc = pd.read_csv(path, skiprows=1)
    except Exception:
        return None
    R = np.abs(pd.to_numeric(rc['R'], errors='coerce').values)
    V = np.abs(pd.to_numeric(rc['V'], errors='coerce').values)
    ok = np.isfinite(R) & np.isfinite(V) & (R > 0) & (V > 0)
    R, V = R[ok], V[ok]
    if len(R) < 5:
        return None
    Rkpc = R * float(dist_mpc) / 206.265
    o = np.argsort(Rkpc)
    return Rkpc[o], V[o]


# ---- input tables (worker-published Gas Law inputs + scores) ----
def load_expanded_inputs():
    """coverage_expansion/expanded_scores.csv: Gas Law inputs per galaxy
    for the whole OOS pool. Returns the row list (NOT a dict: 112
    galaxies appear under two datasets — e.g. NGC0024 is both a SPARC
    galaxy and a PROBES galaxy — and both rows are real, distinct
    measurements, so they must both survive)."""
    with open(os.path.join(WS, 'coverage_expansion', 'expanded_scores.csv')) as f:
        return list(csv.DictReader(f))


def load_extras_inputs():
    out = {}
    with open(os.path.join(WS, 'unified_corpus_wallaby',
                           'extras_scores.csv')) as f:
        for r in csv.DictReader(f):
            out[norm_name(r['Galaxy'])] = r
    return out


def load_apertif_inputs():
    """apertif_scores.csv (T9-corrected inputs) + kinem curves (Vcirc)."""
    gal = {}
    with open(os.path.join(WS, 'apertif', 'apertif_scores.csv')) as f:
        for r in csv.DictReader(f):
            gal[r['AWES']] = r
    kin = {}
    with open(os.path.join(WS, 'apertif', 'apertif_kinem.csv')) as f:
        for r in csv.DictReader(f):
            kin.setdefault(r['AWES'], []).append(r)
    return gal, kin


# ---- triple builders ----
def triple_freeman(R, Vo, L36, Rdisk, MHI, RHI, h_gas_factor):
    """Freeman disk+gas Vbar; returns (Vbar, vb2). h_gas_factor is either
    a number (h_gas = factor * Rdisk, LT) or the string 'RHI/3'."""
    h_g = h_gas_factor * Rdisk if isinstance(h_gas_factor, (int, float)) \
        else RHI / 3.0
    Vbar = vbar_freeman(R, UPS_D * L36, Rdisk, 1.33 * MHI, h_g)
    return Vbar, Vbar ** 2


def pure_gaslaw(R, Vo, vb2, RHI, Rdisk, gasfrac, L36, MHI, vf_source):
    """Locked Gas Law pure score for a built triple."""
    r0 = gaslaw_r0(RHI, Rdisk, gasfrac)
    if vf_source == 'photometric':
        vf = vf_btfr(mbar_phot(L36, MHI))
    else:
        vf = vf_btfr(mbar_percentile(vb2, R))
    return score_med_pct(vortex_pred(R, vb2, r0, vf), Vo)


OUT_COLS = ['galaxy', 'survey', 'R_kpc', 'Vobs', 'Vbar', 'RHI', 'Rdisk',
            'gasfrac', 'MHI', 'L36', 'Mbar', 'rhi_estimated', 'vf_source',
            'vbar_kind', 'inc_deg', 'npts', 'extra']


def write_testset(path, rows):
    with open(path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=OUT_COLS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, '') for k in OUT_COLS})
    return len(rows)


def emit_galaxy(rows_out, galaxy, survey, R, Vo, Vbar, inputs, vf_source,
                vbar_kind, inc_deg, extra):
    """Append one galaxy's points to the long-format row list."""
    n = len(R)
    for i in range(n):
        rows_out.append({
            'galaxy': galaxy, 'survey': survey,
            'R_kpc': f'{R[i]:.6g}', 'Vobs': f'{Vo[i]:.6g}',
            'Vbar': f'{Vbar[i]:.6g}',
            'RHI': f"{inputs['RHI']:.6g}", 'Rdisk': f"{inputs['Rdisk']:.6g}",
            'gasfrac': f"{inputs['gasfrac']:.6g}",
            'MHI': f"{inputs['MHI']:.6g}", 'L36': f"{inputs['L36']:.6g}",
            'Mbar': f"{inputs['Mbar']:.6g}",
            'rhi_estimated': int(inputs['rhi_estimated']),
            'vf_source': vf_source, 'vbar_kind': vbar_kind,
            'inc_deg': (f'{inc_deg:.4g}' if inc_deg is not None else ''),
            'npts': n, 'extra': int(extra),
        })


# ---- builders ----
def build_sparc():
    cat, rot = load_sparc()
    names = sorted(n for n in cat if cat[n]['RHI'] > 0 and n in rot)
    rows, missing = [], []
    for n in names:
        c, g = cat[n], rot[n]
        vb2 = g['Vg'] ** 2 + UPS_D * g['Vd'] ** 2 + UPS_B * g['Vb'] ** 2
        Vbar = np.sqrt(np.maximum(vb2, 0.0))
        gf = gasfrac_of(c['MHI'], c['L36'])
        inputs = {'RHI': c['RHI'], 'Rdisk': c['Rdisk'], 'gasfrac': gf,
                  'MHI': c['MHI'], 'L36': c['L36'],
                  'Mbar': mbar_phot(c['L36'], c['MHI']),
                  'rhi_estimated': False}
        emit_galaxy(rows, n, 'SPARC', g['R'], g['Vo'], Vbar, inputs,
                    'percentile', 'rotmod', c.get('Inc'), 0)
    print(f'SPARC: {len(names)} galaxies, {len(rows)} points')
    return rows, len(names)


def build_oos():
    """All OOS galaxies with Gas Law inputs (expanded_scores.csv).
    Returns (rows, n_galaxies, triples) where triples maps norm_name ->
    (R, Vo, Vbar, survey) for reuse by the WALLABY builder."""
    exp = load_expanded_inputs()
    corp = load_corpus()
    lt = load_lt_json()
    gh_curves = load_ghasp_curves()
    geom, leroy, rc_phangs = load_phangs_inputs()
    probes_dist = load_probes_distances()
    oos_rows = [r for r in exp if r['Dataset'] != 'SPARC']
    print(f'OOS inputs: {len(oos_rows)} rows from expanded_scores.csv')

    rows, triples = [], {}
    unmatched, verify = [], []
    for r in oos_rows:
        name, ds = r['Galaxy'], r['Dataset']
        key = norm_name(name)
        RHI, Rdisk = fnum(r['RHI']), fnum(r['Rdisk'])
        MHI, L36 = fnum(r['MHI']), fnum(r['L36'])
        gf = fnum(r['gasfrac'])
        if None in (RHI, Rdisk, MHI, L36, gf):
            unmatched.append((name, ds, 'missing inputs'))
            continue
        extra = 1 if (r.get('extra') == 'True'
                      or ds == 'THINGS-oos-extra') else 0
        R = Vo = Vbar = None
        vf_source, vbar_kind, inc = 'percentile', 'freeman', None
        try:
            if ds in ('WALLABY', 'THINGS', 'THINGS-oos-extra'):
                entry = corp.get(key)
                if entry is None:
                    unmatched.append((name, ds, 'not in corpus'))
                    continue
                R, Vo = corpus_rc(entry, 'Vrot')
                Vbar, _ = triple_freeman(R, Vo, L36, Rdisk, MHI, RHI, 'RHI/3')
                inc = fnum(entry.get('inc_deg'))
            elif ds == 'LITTLE_THINGS':
                g = lt.get(key)
                if g is None:
                    unmatched.append((name, ds, 'not in LT json'))
                    continue
                pts = sorted(g['data'], key=lambda p: p['Rad'])
                R = np.array([p['Rad'] for p in pts], dtype=float)
                Vo = np.array([p['Vobs'] for p in pts], dtype=float)
                m = (R > 0) & (Vo > 0) & np.isfinite(R) & np.isfinite(Vo)
                R, Vo = R[m], Vo[m]
                Vbar, _ = triple_freeman(R, Vo, L36, Rdisk, MHI, RHI, 1.5)
            elif ds == 'GHASP':
                if key not in gh_curves:
                    unmatched.append((name, ds, 'not in GHASP tables'))
                    continue
                R, Vo = gh_curves[key]
                Vbar, _ = triple_freeman(R, Vo, L36, Rdisk, MHI, RHI, 'RHI/3')
                vf_source = 'photometric'
            elif ds == 'PHANGS':
                if key not in rc_phangs or key not in geom or key not in leroy:
                    unmatched.append((name, ds, 'not in PHANGS inputs'))
                    continue
                pts = sorted(rc_phangs[key])
                R = np.array([p[0] for p in pts], dtype=float)
                Vo = np.array([p[1] for p in pts], dtype=float)
                Ve = 0.5 * (np.array([p[2] for p in pts])
                            + np.array([p[3] for p in pts]))
                m = (R > 0) & (Vo > 1.0) & (Ve > 0) & np.isfinite(R) & np.isfinite(Vo)
                R, Vo = R[m], Vo[m]
                if len(R) < 8:
                    unmatched.append((name, ds, f'only {len(R)} RC points'))
                    continue
                vb2, _src = phangs_vbar(R, key, geom, leroy)
                Vbar = np.sqrt(np.maximum(vb2, 0.0))
                vbar_kind = 's4g'
                inc = geom[key]['incl']
            elif ds == 'PROBES':
                if name not in probes_dist or not np.isfinite(probes_dist[name]) \
                        or probes_dist[name] <= 0:
                    unmatched.append((name, ds, 'no distance'))
                    continue
                got = load_probes_rc(name, probes_dist[name])
                if got is None:
                    unmatched.append((name, ds, 'no _rc.prof / <5 pts'))
                    continue
                R, Vo = got
                Vbar, _ = triple_freeman(R, Vo, L36, Rdisk, MHI, RHI, 'RHI/3')
                vf_source = 'photometric'
            else:
                unmatched.append((name, ds, 'unknown dataset'))
                continue
        except Exception as ex:
            unmatched.append((name, ds, f'build error: {ex}'))
            continue
        if R is None or len(R) < 3:
            unmatched.append((name, ds, 'too few points'))
            continue
        inputs = {'RHI': RHI, 'Rdisk': Rdisk, 'gasfrac': gf,
                  'MHI': MHI, 'L36': L36, 'Mbar': mbar_phot(L36, MHI),
                  'rhi_estimated': (str(r.get('rhi_estimated', '')).lower()
                                    in ('true', '1', 'yes'))}
        emit_galaxy(rows, name, ds, R, Vo, Vbar, inputs,
                    vf_source, vbar_kind, inc, extra)
        triples[(key, ds)] = (R, Vo, Vbar, ds)
        worker = fnum(r.get('pure_locked'))
        if worker is not None:
            vb2 = Vbar ** 2
            mine = pure_gaslaw(R, Vo, vb2, RHI, Rdisk, gf, L36, MHI,
                               vf_source)
            verify.append((name, ds, mine, worker, mine - worker))
    print(f'OOS built: {len(triples)} galaxies, {len(rows)} points; '
          f'unmatched: {len(unmatched)}')
    for u in unmatched[:20]:
        print('  UNMATCHED:', u)
    if verify:
        from collections import defaultdict
        by_ds = defaultdict(list)
        for _n, ds, mine, worker, diff in verify:
            by_ds[ds].append(abs(diff))
        print('  Gas Law pure vs worker pure_locked (reproduction check):')
        for ds in sorted(by_ds):
            d = by_ds[ds]
            print(f'    {ds:16s} n={len(d):5d} median|diff| '
                  f'{statistics.median(d):.3f}pp max {max(d):.3f}pp '
                  f'>0.5pp: {sum(1 for x in d if x > 0.5)}')
        bad = sorted(verify, key=lambda v: -abs(v[4]))[:5]
        for n, ds, mine, worker, diff in bad:
            if abs(diff) > 0.5:
                print(f'    DIFF>0.5pp: {n} {ds} mine={mine:.2f} '
                      f'worker={worker} diff={diff:+.2f}')
        all_d = [abs(v[4]) for v in verify]
        print(f'    ALL n={len(all_d)} median|diff| '
              f'{statistics.median(all_d):.3f}pp max {max(all_d):.3f}pp')
    return rows, len(triples), triples


def build_apertif():
    gal, kin = load_apertif_inputs()
    gal_inc = {}
    with open(os.path.join(WS, 'apertif', 'apertif_gal.csv')) as f:
        for r in csv.DictReader(f):
            gal_inc[r['AWES']] = fnum(r.get('IncKin'))
    rows, verify, missing = [], [], []
    for aw in sorted(gal):
        r = gal[aw]
        Rdisk, RHI = fnum(r['Rdisk']), fnum(r['RHI'])
        MHI, L36 = fnum(r['MHI']), fnum(r['L36_T9'])
        if None in (Rdisk, RHI, MHI, L36):
            missing.append((aw, 'missing inputs'))
            continue
        pts = []
        for k in kin.get(aw, []):
            Rk = fnum(k['rad-kpc'])
            Vc = fnum(k['Vcirc'])
            if Rk and Vc and Rk > 0 and Vc > 0:
                pts.append((Rk, Vc))
        pts.sort()
        if len(pts) < 3:
            missing.append((aw, 'too few points'))
            continue
        R = np.array([p[0] for p in pts])
        Vo = np.array([p[1] for p in pts])
        Vbar, vb2 = triple_freeman(R, Vo, L36, Rdisk, MHI, RHI, 'RHI/3')
        gf = gasfrac_of(MHI, L36)
        inputs = {'RHI': RHI, 'Rdisk': Rdisk, 'gasfrac': gf,
                  'MHI': MHI, 'L36': L36, 'Mbar': mbar_phot(L36, MHI),
                  'rhi_estimated': str(r.get('rhi_estimated', '')).lower()
                  in ('true', '1', 'yes')}
        emit_galaxy(rows, aw, 'APERTIF', R, Vo, Vbar, inputs,
                    'percentile', 'freeman', gal_inc.get(aw), 0)
        worker = fnum(r.get('pure_t9'))
        if worker is not None:
            mine = pure_gaslaw(R, Vo, vb2, RHI, Rdisk, gf, L36, MHI,
                               'percentile')
            verify.append((aw, mine, worker, mine - worker))
    print(f'APERTIF built: {len(verify)} galaxies, {len(rows)} points; '
          f'missing: {len(missing)}')
    for m in missing[:10]:
        print('  MISSING:', m)
    if verify:
        d = [abs(v[3]) for v in verify]
        print(f'  Gas Law pure vs worker pure_t9: n={len(d)} median|diff| '
              f'{statistics.median(d):.3f}pp max {max(d):.3f}pp '
              f'>0.5pp: {sum(1 for x in d if x > 0.5)}')
    return rows, len(verify)


def build_wallaby(oos_triples):
    """WALLABY-188: 145 from the OOS build + 43 extras (v7.3 corpus)."""
    exp = load_expanded_inputs()
    extras = load_extras_inputs()
    corp = load_corpus()
    rows, verify = [], []
    n145 = 0
    for r in sorted(exp, key=lambda r: r['Galaxy']):
        if r['Dataset'] != 'WALLABY':
            continue
        key = norm_name(r['Galaxy'])
        if (key, 'WALLABY') not in oos_triples:
            continue
        R, Vo, Vbar, _ds = oos_triples[(key, 'WALLABY')]
        RHI, Rdisk = fnum(r['RHI']), fnum(r['Rdisk'])
        MHI, L36 = fnum(r['MHI']), fnum(r['L36'])
        gf = fnum(r['gasfrac'])
        entry = corp.get(key)
        inc = fnum(entry.get('inc_deg')) if entry else None
        inputs = {'RHI': RHI, 'Rdisk': Rdisk, 'gasfrac': gf,
                  'MHI': MHI, 'L36': L36, 'Mbar': mbar_phot(L36, MHI),
                  'rhi_estimated': str(r.get('rhi_estimated', '')).lower()
                  in ('true', '1', 'yes')}
        emit_galaxy(rows, r['Galaxy'], 'WALLABY', R, Vo, Vbar, inputs,
                    'percentile', 'freeman', inc, 0)
        n145 += 1
        worker = fnum(r.get('pure_locked'))
        if worker is not None:
            mine = pure_gaslaw(R, Vo, Vbar ** 2, RHI, Rdisk, gf, L36, MHI,
                               'percentile')
            verify.append((r['Galaxy'], mine, worker, mine - worker))
    n43 = 0
    missing = []
    for key, r in sorted(extras.items()):
        entry = corp.get(key)
        if entry is None:
            missing.append((r['Galaxy'], 'not in corpus'))
            continue
        R, Vo = corpus_rc(entry, 'Vrot')
        RHI, Rdisk = fnum(r['RHI']), fnum(r['Rdisk'])
        MHI, L36 = fnum(r['MHI']), fnum(r['L36'])
        gf = fnum(r['gasfrac'])
        if None in (RHI, Rdisk, MHI, L36, gf):
            missing.append((r['Galaxy'], 'missing inputs'))
            continue
        Vbar, vb2 = triple_freeman(R, Vo, L36, Rdisk, MHI, RHI, 'RHI/3')
        inputs = {'RHI': RHI, 'Rdisk': Rdisk, 'gasfrac': gf,
                  'MHI': MHI, 'L36': L36, 'Mbar': mbar_phot(L36, MHI),
                  'rhi_estimated': str(r.get('rhi_estimated', '')).lower()
                  in ('true', '1', 'yes')}
        emit_galaxy(rows, r['Galaxy'], 'WALLABY', R, Vo, Vbar, inputs,
                    'percentile', 'freeman', fnum(entry.get('inc_deg')), 0)
        n43 += 1
        worker = fnum(r.get('pure_locked_v73'))
        if worker is not None:
            mine = pure_gaslaw(R, Vo, vb2, RHI, Rdisk, gf, L36, MHI,
                               'percentile')
            verify.append((r['Galaxy'], mine, worker, mine - worker))
    print(f'WALLABY built: {n145} (OOS pool) + {n43} (extras) = '
          f'{n145 + n43} galaxies, {len(rows)} points; missing: {len(missing)}')
    for m in missing:
        print('  MISSING:', m)
    if verify:
        d = [abs(v[3]) for v in verify]
        print(f'  Gas Law pure vs worker: n={len(d)} median|diff| '
              f'{statistics.median(d):.3f}pp max {max(d):.3f}pp '
              f'>0.5pp: {sum(1 for x in d if x > 0.5)}')
    return rows, n145 + n43


def main():
    print('CPQR ROTATION-CURVE BENCHMARK — test-set build')
    print(f'sources under {WS}')
    print()
    s_rows, s_n = build_sparc()
    write_testset(os.path.join(OUT, 'sparc171.csv'), s_rows)
    o_rows, o_n, triples = build_oos()
    write_testset(os.path.join(OUT, 'oos.csv'), o_rows)
    a_rows, a_n = build_apertif()
    write_testset(os.path.join(OUT, 'apertif333.csv'), a_rows)
    w_rows, w_n = build_wallaby(triples)
    write_testset(os.path.join(OUT, 'wallaby188.csv'), w_rows)
    print()
    print(f'WROTE sparc171.csv ({s_n} gals), oos.csv ({o_n} gals), '
          f'apertif333.csv ({a_n} gals), wallaby188.csv ({w_n} gals)')


if __name__ == '__main__':
    main()
