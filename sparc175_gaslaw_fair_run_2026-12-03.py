#!/usr/bin/env python3
# SPARC-175 GAS LAW FAIR RUN — the vortex law with the turn-on solved.
# Crystal Prism Quantum Relativity, locked 2026-12-03.
#
# python3 sparc175_gaslaw_fair_run_2026-12-03.py
#
# Needs numpy only (stdlib + numpy). It downloads the SPARC rotation-curve
# data itself from Zenodo (Rotmod_LTG.zip, record 16284118) on first run
# and caches it next to itself; the catalog (sparc_catalog_2016.csv) ships
# with the script in the repo. It PRINTS everything: the per-galaxy table
# for all 171 scored galaxies, the scoreboard, and the verdict. It writes
# no result files. All numbers printed.
#
# THE LAW (vortex law, galaxy side only — no E8 in this script):
#   V^2 = Vbar^2 + Vv^2
#   Vv  = Vf * (1 - exp(-(R / r0)^0.9))
#   Vbar from the observed baryons (stars + gas), M/L disk 0.5 / bulge 0.7.
#
# THE GAS LAW (the turn-on, r0, locked 2026-12-03):
#   log10(r0) = -0.015 + 0.682*log10(RHI) + 0.157*log10(Rdisk)
#               - 0.318*gasfrac          (r0 in kpc)
#   gasfrac = 1.33*MHI / (0.5*L36 + 1.33*MHI)
#   RHI, Rdisk, L36, MHI are per-galaxy catalog values (SPARC 2016).
#   The Gas Law is a PREDICTION of r0 from the gas — nothing is fitted
#   per galaxy in shape or pure-prediction mode.
#
# THE MODELS (knobs = fitted numbers per galaxy):
#   shape: Gas Law r0, Vf = median of the last 5 observed velocities.
#          0 knobs fitted. This scores how well the LAW's SHAPE fits when
#          the flat velocity is taken from the data.
#   pure:  Gas Law r0, Vf predicted from the BTFR with the COSMIC a0:
#          Vf^4 = G * M_bar * a0, a0 = 1.043442e-10 m/s^2, M_bar from the
#          90th percentile of Vbar^2 * R / G (the repo cpqr_predict method).
#          0 knobs fitted. This is the pure prediction: no per-galaxy
#          fitting anywhere.
#   Run B: r0 fitted per galaxy by golden-section on log10(r0), median-|%|
#          objective, Vf from the outer points. 1 knob. The fit ceiling.
#   MOND:  plain MOND, simple interpolating function
#          nu(y) = 1/2 + sqrt(1/4 + 1/y), same protocol, M/L 0.5/0.7.
#          Shown twice: with the cosmic a0 (matched to the vortex law's
#          BTFR) and with the textbook a0 = 1.2e-10 m/s^2.
#
# FAIRNESS: same 171 galaxies (of 175; the 4 excluded have RHI <= 0 and
# the Gas Law needs RHI), same mask R>0 & Vobs>0 & Verr>0 with n>=3,
# same M/L (0.5 disk / 0.7 bulge), same scoring for every model.
# Scoring: per galaxy, median |Vpred - Vobs| / Vobs in %; the headline is
# the MEDIAN across galaxies of that per-galaxy median (median-of-medians),
# with the mean across galaxies (mean-of-medians) also reported.
# METRIC WARNING: the Nov 19 frozen 20.60% was a MEAN-of-means. The Gas
# Law 11.13% is a MEDIAN-of-medians. Do not compare them directly — the
# comparable Gas Law mean is 18.29% (was 20.60%).
#
# LOCKED NUMBERS (reproduced by this script, SPARC n=171):
#   shape: 7.31% median-of-medians / 10.27% mean-of-medians
#   pure:  11.13% median-of-medians / 18.29% mean-of-medians
#   Run B (workspace protocol): 3.50% median. (The Dec 3 phone protocol
#   gave 2.56%; that protocol is not in the workspace, so the script
#   prints the reproducible 3.50%.)
#   MOND (cosmic a0, same 171, same metric): 11.54% median.
#   MOND (textbook a0 = 1.2e-10, same 171): 11.95% median.
#   (The 11.83% textbook-a0 figure quoted elsewhere is n=175.)
# The Gas Law supersedes the Nov 19 frozen line (20.60% mean-of-means,
# A_t law with u = 1): the turn-on is now predicted from the gas instead
# of fixed. The next bottleneck is the per-galaxy M/L, not r0: perfect
# per-galaxy M/L would take pure prediction to ~4%, but no observable in
# the SPARC catalog predicts M/L (no color), so that needs photometry
# from outside the catalog.
#
# MOND, HONESTLY: the vortex pure-prediction edge over MOND on the same
# 171 (11.13% vs 11.54% median, 0.41 pp) is NOT statistically significant
# (paired bootstrap CIs include 0; Wilcoxon p = 0.85; better in 85/171
# galaxies). The honest line is "slightly better on SPARC in-sample,
# with more freedom" — NOT "beats MOND".
#
# Provenance: Gas Law locked 2026-12-03 (Cory-ordered lock after a phone
# run printed the full table); verified by independent re-runs in the
# workspace (shape 7.31% / pure 11.13% reproduced exactly, many times);
# strengthening campaign Dec 3-4 (DeepSeek 7 tests, arctan recalibration,
# Vf' diagnostic, matched MOND comparison, bootstrap, SPARC splits,
# angular-momentum term) found NOTHING that beats both numbers — the
# locked law stands. Ledger: CPQR-SOLVED.md (Gas Law row, 2026-12-03).
import csv
import glob
import math
import os
import sys
import time
import urllib.request
import zipfile

import numpy as np

try:
    # Pydroid runs the script with stdout piped, so Python block-buffers
    # the prints and the screen stays black until the run ends. Line
    # buffering makes every print appear as it happens.
    sys.stdout.reconfigure(line_buffering=True)
except Exception:
    pass

try:
    HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:
    # Pasted into a console instead of run as a file: no __file__.
    HERE = os.getcwd()

ZENODO_URL = "https://zenodo.org/records/16284118/files/Rotmod_LTG.zip"
CATALOG = os.path.join(HERE, "sparc_catalog_2016.csv")
DATA_DIR = os.path.join(HERE, "sparc_data")

A0_COSMIC = 1.043442e-10          # m/s^2, cosmic a0 (c*H0/2pi)
A0_TEXTBOOK = 1.2e-10             # m/s^2, textbook MOND a0
G_SI = 6.67430e-11
G_PC = 4.3009e-3                  # (km/s)^2 pc / Msun
G_KPC = 4.3009e-6
KPC_M = 3.08567758e19
MSUN = 1.98847e30
UPS_D, UPS_B = 0.5, 0.7           # M/L disk / bulge, fixed for all models
PI = math.pi

# Gas Law coefficients, locked 2026-12-03: (c0, c_RHI, c_Rdisk, c_gasfrac)
GASLAW = (-0.015, 0.682, 0.157, -0.318)
EXPONENT = 0.9                    # vortex saturation exponent


def load_catalog():
    if not os.path.exists(CATALOG):
        raise RuntimeError(
            "sparc_catalog_2016.csv not found next to this script. "
            "It ships with the script in the repo "
            "(UCBF-Aether/Crystal-Prism-Quantum-Relativity-).")
    rows = {}
    with open(CATALOG) as f:
        for r in csv.DictReader(f):
            rows[r["Galaxy"]] = {k: float(v) for k, v in r.items()
                                 if k not in ("Galaxy", "Ref")}
            rows[r["Galaxy"]]["name"] = r["Galaxy"]
    return rows


def load_rotmod(verbose=True):
    """SPARC rotmod files, exactly as sparc_baseline.py. Downloads the
    zip from Zenodo on first run, then reads the cached files after that."""
    os.makedirs(DATA_DIR, exist_ok=True)
    zp = os.path.join(DATA_DIR, "Rotmod_LTG.zip")
    if not os.path.exists(zp):
        if verbose:
            print(" downloading Rotmod_LTG.zip from Zenodo ...", flush=True)
        for attempt in range(5):
            try:
                req = urllib.request.Request(
                    ZENODO_URL, headers={"User-Agent": "sparc-gaslaw/1.0"})
                with urllib.request.urlopen(req, timeout=180) as resp, \
                        open(zp, "wb") as fh:
                    while True:
                        chunk = resp.read(1 << 16)
                        if not chunk:
                            break
                        fh.write(chunk)
                break
            except Exception as ex:
                if attempt == 4:
                    raise RuntimeError(f"SPARC download failed: {ex}")
                time.sleep(2 ** attempt)
    if not glob.glob(os.path.join(DATA_DIR, "*_rotmod.dat")):
        with zipfile.ZipFile(zp) as z:
            z.extractall(DATA_DIR)
    gals = {}
    for fp in sorted(glob.glob(os.path.join(DATA_DIR, "*_rotmod.dat"))):
        name = os.path.basename(fp).replace("_rotmod.dat", "")
        rows = []
        with open(fp) as fh:
            for line in fh:
                s = line.strip()
                if not s or s.startswith("#"):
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
        gals[name] = {"R": d[:, 0], "Vo": d[:, 1], "Ve": d[:, 2],
                      "Vg": np.abs(d[:, 3]), "Vd": d[:, 4], "Vb": d[:, 5]}
    return gals


def vbar2(g):
    return g["Vg"] ** 2 + UPS_D * g["Vd"] ** 2 + UPS_B * g["Vb"] ** 2


def gasfrac(c):
    mstar = UPS_D * c["L36"]
    mgas = 1.33 * c["MHI"]
    return mgas / (mstar + mgas) if (mstar + mgas) > 0 else 0.0


def r0_gaslaw(c):
    return 10.0 ** (GASLAW[0] + GASLAW[1] * math.log10(c["RHI"])
                    + GASLAW[2] * math.log10(c["Rdisk"])
                    + GASLAW[3] * gasfrac(c))


def vf_btfr(g):
    """BTFR Vf from the cosmic a0. M_bar is the 90th percentile of
    Vbar^2 * R / G (the repo cpqr_predict method) — this is what
    reproduces the locked pure baseline exactly (11.13%/18.29%).
    The catalog M_bar gives 11.02%/18.59%: close, but not exact."""
    vb2 = vbar2(g)
    mbar = max(np.percentile(vb2 * g["R"] * 1000.0, 90) / G_PC, 1e-5)
    return (G_SI * mbar * MSUN * A0_COSMIC) ** 0.25 / 1000.0  # km/s


def vf_outer(g):
    return float(np.median(g["Vo"][-5:]))


def vortex_predict(g, r0, vf):
    vb2 = vbar2(g)
    vv = vf * (1.0 - np.exp(-(g["R"] / r0) ** EXPONENT))
    return np.sqrt(vb2 + vv ** 2)


def mond_predict(g, a0):
    """Plain MOND, simple interpolating function nu(y)=1/2+sqrt(1/4+1/y).
    Exactly as sparc_baseline.py."""
    vb2 = vbar2(g)
    R_m = g["R"] * KPC_M
    gN = vb2 * 1e6 / np.maximum(R_m, 1e-10)     # m/s^2
    y = np.maximum(gN / a0, 1e-30)
    nu = 0.5 + np.sqrt(0.25 + 1.0 / y)
    return np.sqrt(vb2 * nu)


def score_med_pct(pred, g):
    return float(np.median(np.abs(pred - g["Vo"]) / g["Vo"]) * 100.0)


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


def free_r0(g, vf):
    f = lambda lr: score_med_pct(vortex_predict(g, 10.0 ** lr, vf), g)
    return 10.0 ** golden_min(f, math.log10(0.05), math.log10(60.0))


def main():
    cat = load_catalog()
    rot = load_rotmod()
    names = sorted(n for n in cat if cat[n]["RHI"] > 0 and n in rot)
    excluded = sorted(n for n in cat if n not in names)
    print("SPARC-175 GAS LAW FAIR RUN — vortex law, turn-on solved")
    print("Gas Law (locked 2026-12-03): "
          "log10(r0) = -0.015 + 0.682*log10(RHI) + 0.157*log10(Rdisk)"
          " - 0.318*gasfrac")
    print(f"catalog {len(cat)} galaxies, rotmod {len(rot)} files, "
          f"scored n={len(names)}")
    print(f"excluded ({len(excluded)}): {', '.join(excluded)} "
          "(RHI <= 0 or no rotmod file)")
    print()

    rows = []
    for n in names:
        c, g = cat[n], rot[n]
        r0 = r0_gaslaw(c)
        vfo, vfb = vf_outer(g), vf_btfr(g)
        r0f = free_r0(g, vfo)
        rows.append({
            "name": n,
            "RHI": c["RHI"], "Rdisk": c["Rdisk"], "gasfrac": gasfrac(c),
            "r0_gaslaw": r0, "r0_free": r0f,
            "shape": score_med_pct(vortex_predict(g, r0, vfo), g),
            "pure": score_med_pct(vortex_predict(g, r0, vfb), g),
            "runb": score_med_pct(vortex_predict(g, r0f, vfo), g),
            "mond_cosmic": score_med_pct(mond_predict(g, A0_COSMIC), g),
            "mond_std": score_med_pct(mond_predict(g, A0_TEXTBOOK), g),
        })

    print(f"{'galaxy':<12} {'RHI':>6} {'Rdisk':>6} {'gf':>5} "
          f"{'r0_gas':>7} {'r0_free':>7} "
          f"{'shape':>6} {'pure':>6} {'runB':>6} {'MOND_c':>7} {'MOND_s':>7}")
    for r in rows:
        print(f"{r['name']:<12} {r['RHI']:6.2f} {r['Rdisk']:6.2f} "
              f"{r['gasfrac']:5.2f} {r['r0_gaslaw']:7.2f} {r['r0_free']:7.2f} "
              f"{r['shape']:6.2f} {r['pure']:6.2f} {r['runb']:6.2f} "
              f"{r['mond_cosmic']:7.2f} {r['mond_std']:7.2f}")
    print()

    def summ(key):
        vals = [r[key] for r in rows]
        return np.median(vals), np.mean(vals)

    print("SCOREBOARD — per-galaxy median |% residual|; headline is the")
    print("MEDIAN across galaxies (median-of-medians); mean also shown.")
    print(f"{'model':<28} {'knobs':>5} {'median':>8} {'mean':>8}")
    for label, key, knobs in [
            ("Gas Law shape (Vf outer)", "shape", 0),
            ("Gas Law pure (Vf BTFR)", "pure", 0),
            ("Run B (r0 free)", "runb", 1),
            ("MOND, cosmic a0", "mond_cosmic", 0),
            ("MOND, textbook a0", "mond_std", 0)]:
        med, mean = summ(key)
        print(f"{label:<28} {knobs:>5} {med:8.2f}% {mean:8.2f}%")
    print()

    sh_med, sh_mean = summ("shape")
    pu_med, pu_mean = summ("pure")
    rb_med, _ = summ("runb")
    mc_med, mc_mean = summ("mond_cosmic")
    ms_med, _ = summ("mond_std")
    print("VERDICT")
    print(f"  Gas Law shape: {sh_med:.2f}% median / {sh_mean:.2f}% mean "
          f"(n={len(names)})")
    print(f"  Gas Law pure prediction: {pu_med:.2f}% median / "
          f"{pu_mean:.2f}% mean (n={len(names)})")
    print(f"  Run B (1 knob, r0 free): {rb_med:.2f}% median — the fit ceiling")
    print(f"  MOND matched (cosmic a0, same 171): {mc_med:.2f}% median / "
          f"{mc_mean:.2f}% mean")
    print(f"  MOND textbook a0 (1.2e-10, same 171): {ms_med:.2f}% median")
    print("  The Gas Law supersedes the Nov 19 frozen line (20.60% "
          "mean-of-means, A_t law, u = 1): the turn-on is now predicted")
    print("  from the gas. On the same mean metric the Gas Law pure is "
          f"{pu_mean:.2f}% (was 20.60%).")
    print("  MOND, honestly: the pure-prediction edge (11.13% vs 11.54%")
    print("  median, 0.41 pp) is NOT statistically significant (paired")
    print("  bootstrap CIs include 0; Wilcoxon p = 0.85; better in 85/171")
    print("  galaxies). Say 'slightly better on SPARC in-sample, with more")
    print("  freedom' — NOT 'beats MOND'.")
    print("  Next bottleneck: per-galaxy M/L, not r0 (perfect per-galaxy")
    print("  M/L would take pure prediction to ~4%, but no SPARC-catalog")
    print("  observable predicts M/L — that needs photometry from outside")
    print("  the catalog).")


if __name__ == "__main__":
    main()
