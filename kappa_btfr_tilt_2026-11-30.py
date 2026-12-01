"""KAPPA BTFR-TILT TEST (2026-11-30).
Pre-registered protocol (before running):
  V_flat = (a0 * G * M_bar)^(1/4) * (M_bar / 1e10 Msun)^kappa.
  kappa is ONE global parameter, same for all 175 galaxies, fitted once
  by grid search. Not per-galaxy. kappa = 0 recovers the published Run B.
  M_bar is the script's own M_bar (90th percentile of Vb2*R/G_PC, in
  Msun, ups_d-scaled as in Run B). Everything else is the published Run B
  procedure (median-implied r0, ups_d refit on the wide grid [0.005, 5.0],
  best ups by med+mean, residuals scored on ALL valid radii).
  Control: kappa = 0 must reproduce the published Run B headline exactly
  (per-gal median 2.56%, mean-of-means 6.17%). If it does not, stop: the
  harness is wrong, not the model.
  Bar: POSITIVE if best kappa != 0 gives mean-of-means <= 5.87%
  (>= 0.3 points better than 6.17%) AND per-gal median <= 2.56%.
  Otherwise NULL: no BTFR tilt; the anchor stands as published.
  Motivation: LITTLE THINGS BTFR check (2026-11-30) found median
  Vmax/V_flat = 0.98 but std 0.45, with 9/22 dwarfs spinning >10% faster
  than their baryon mass predicts (NGC 3738 2.30x, UGC 8508 1.97x,
  DDO 101 1.84x). A negative kappa raises V_flat for low-mass galaxies.
  NOTE: a global tilt cannot fix individual outliers; it can only tilt
  the whole relation. This test asks whether SPARC itself wants a tilt.
Data: local sparc_data (verified byte-identical to Zenodo Rotmod_LTG.zip).
"""
import math, os, glob

ALPHA = 1.0441
A0 = 1.1375295473059159e-10
G_SI = 6.67430e-11
MSUN = 1.98847e30
G_PC = 4.300917270e-3
UPS_B = 0.7
GRID = [0.005, 0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0]
KAPPAS = [-0.20, -0.15, -0.10, -0.07, -0.05, -0.03, 0.0, 0.03, 0.05, 0.07, 0.10, 0.15, 0.20]

def median(vals):
    s = sorted(vals); n = len(s)
    return s[n // 2] if n % 2 == 1 else 0.5 * (s[n // 2 - 1] + s[n // 2])

def mean(vals):
    return sum(vals) / len(vals)

def percentile(vals, q):
    s = sorted(vals); i = (len(s) - 1) * q / 100.0
    lo = int(i); hi = min(lo + 1, len(s) - 1); f = i - lo
    return s[lo] * (1 - f) + s[hi] * f

def vflat_kappa(R, Vb2, kappa):
    vals = [b2 * (r * 1000.0) for b2, r in zip(Vb2, R)]
    Mbar = max(percentile(vals, 90) / G_PC, 1e-5)
    base = (A0 * G_SI * Mbar * MSUN) ** 0.25 / 1000.0
    return base * (Mbar / 1e10) ** kappa

def run_galaxy_kappa(pts, ups_d, kappa):
    R = [p[0] for p in pts]; Vo = [p[1] for p in pts]
    Vb2 = []
    for p in pts:
        Vb2.append(abs(p[2]) ** 2 + (p[3] * math.sqrt(ups_d)) ** 2 + (p[4] * math.sqrt(UPS_B)) ** 2)
    Vbar = [math.sqrt(max(b, 0.0)) for b in Vb2]
    Vf = vflat_kappa(R, Vb2, kappa)
    r0s = []
    for i in range(len(pts)):
        if Vo[i] <= 0 or R[i] <= 0 or Vbar[i] <= 0:
            continue
        x = math.sqrt(max(0.0, Vo[i] ** 2 - Vbar[i] ** 2)) / (ALPHA * Vf)
        if 0.01 < x < 0.999:
            r0s.append(R[i] / (-math.log(1 - x)))
    if len(r0s) < 3:
        return None
    r0 = median(r0s)
    res = []
    for i in range(len(pts)):
        if Vo[i] <= 0 or R[i] <= 0 or Vbar[i] <= 0:
            continue
        Vv = ALPHA * Vf * (1 - math.exp(-R[i] / r0))
        Vp = math.sqrt(Vbar[i] ** 2 + Vv ** 2)
        res.append(abs(Vp - Vo[i]) / Vo[i] * 100.0)
    return median(res), mean(res), r0

DATA = {}
for f in glob.glob(os.path.expanduser("~/workspace/theory/sparc_data/*_rotmod.dat")):
    name = os.path.basename(f)[:-len("_rotmod.dat")]
    pts = []
    for line in open(f):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        p = s.split()
        if len(p) < 6:
            continue
        v = [float(x) for x in p[:6]]
        pts.append((v[0], v[1], v[3], v[4], v[5]))
    if pts:
        DATA[name] = pts
print("Galaxies loaded:", len(DATA), " total points:", sum(len(v) for v in DATA.values()))

results = []
for kappa in KAPPAS:
    meds = []; means = []
    n_low = 0; n_high = 0
    for name, pts in DATA.items():
        best = None
        for u in GRID:
            r = run_galaxy_kappa(pts, u, kappa)
            if r is None:
                continue
            med, mn, r0 = r
            score = med + mn
            if best is None or score < best[0]:
                best = (score, med, mn, r0, u)
        if best is None:
            continue
        _, med, mn, r0, u = best
        meds.append(med); means.append(mn)
        if u == GRID[0]:
            n_low += 1
        if u == GRID[-1]:
            n_high += 1
    print("kappa=%+.2f: n=%d  per-gal median %.2f%%  mean-of-medians %.2f%%  mean-of-means %.2f%%  bound LOW %d HIGH %d"
          % (kappa, len(meds), median(meds), mean(meds), mean(means), n_low, n_high))
    results.append((kappa, median(meds), mean(meds), mean(means), len(meds), n_low, n_high))

k0 = [r for r in results if r[0] == 0.0][0]
print("CONTROL kappa=0: median %.2f%% mean %.2f%% (published Run B: 2.56%% / 6.17%%)"
      % (k0[1], k0[3]))
best = min(results, key=lambda r: r[3])
print("BEST kappa by mean: %+.2f -> median %.2f%% mean %.2f%%"
      % (best[0], best[1], best[3]))
if best[0] != 0.0 and best[3] <= 5.87 and best[1] <= 2.56:
    print("VERDICT: POSITIVE — BTFR tilt improves the fit.")
else:
    print("VERDICT: NULL — no BTFR tilt; the anchor stands as published.")
