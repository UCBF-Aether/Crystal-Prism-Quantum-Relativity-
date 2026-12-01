"""CROSS-TERM TEST — gamma * V_bar * V_vortex (2026-11-30).
Pre-registered protocol (before running):
  Model: V_pred^2 = V_bar^2 + V_vortex^2 + gamma * V_bar * V_vortex.
  gamma is ONE global parameter, same for all 175 galaxies, fitted once
  by grid search. Not per-galaxy. Everything else is the published Run B
  procedure (median-implied r0, ups_d refit on the wide grid [0.005, 5.0],
  best ups by med+mean, residuals scored on ALL valid radii).
  Inversion under gamma (self-consistent): for a radius with D^2 = Vobs^2
  - Vbar^2 > 0, solve Vv^2 + gamma*Vb*Vv - D^2 = 0 ->
  Vv = [-gamma*Vb + sqrt(gamma^2*Vb^2 + 4*D^2)] / 2, x = Vv/(alpha*V_flat).
  A radius enters the r0 median only if D^2 > 0 and 0.01 < x < 0.999
  (same entry rule as Run B; radii with D^2 <= 0 never set r0).
  Prediction: Vp = sqrt(Vb^2 + Vv^2 + gamma*Vb*Vv), Vv from r0.
  Control: gamma = 0 must reproduce the published Run B headline exactly
  (per-gal median 2.56%, mean-of-means 6.17%). If it does not, stop: the
  harness is wrong, not the model.
  Bar: POSITIVE if best gamma != 0 gives mean-of-means <= 5.87%
  (>= 0.3 points better than 6.17%) AND per-gal median <= 2.56%.
  Otherwise NULL: the quadrature sum holds, gamma = 0.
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
GAMMAS = [-1.0, -0.75, -0.5, -0.35, -0.25, -0.15, -0.1, -0.05, -0.02,
          0.0, 0.02, 0.05, 0.1, 0.15, 0.25, 0.35, 0.5, 0.75, 1.0]

def median(vals):
    s = sorted(vals); n = len(s)
    return s[n // 2] if n % 2 == 1 else 0.5 * (s[n // 2 - 1] + s[n // 2])

def mean(vals):
    return sum(vals) / len(vals)

def percentile(vals, q):
    s = sorted(vals); i = (len(s) - 1) * q / 100.0
    lo = int(i); hi = min(lo + 1, len(s) - 1); f = i - lo
    return s[lo] * (1 - f) + s[hi] * f

def vflat(R, Vb2):
    vals = [b2 * (r * 1000.0) for b2, r in zip(Vb2, R)]
    Mbar = max(percentile(vals, 90) / G_PC, 1e-5)
    return (A0 * G_SI * Mbar * MSUN) ** 0.25 / 1000.0

def run_galaxy_gamma(pts, ups_d, gamma):
    R = [p[0] for p in pts]; Vo = [p[1] for p in pts]
    Vb2 = []
    for p in pts:
        Vb2.append(abs(p[2]) ** 2 + (p[3] * math.sqrt(ups_d)) ** 2 + (p[4] * math.sqrt(UPS_B)) ** 2)
    Vbar = [math.sqrt(max(b, 0.0)) for b in Vb2]
    Vf = vflat(R, Vb2)
    r0s = []
    for i in range(len(pts)):
        if Vo[i] <= 0 or R[i] <= 0 or Vbar[i] <= 0:
            continue
        D2 = Vo[i] ** 2 - Vbar[i] ** 2
        if D2 <= 0:
            continue
        disc = gamma * gamma * Vbar[i] ** 2 + 4.0 * D2
        Vv = (-gamma * Vbar[i] + math.sqrt(disc)) / 2.0
        x = Vv / (ALPHA * Vf)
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
        Vp2 = Vbar[i] ** 2 + Vv ** 2 + gamma * Vbar[i] * Vv
        Vp = math.sqrt(max(Vp2, 0.0))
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
for gamma in GAMMAS:
    meds = []; means = []; pooled_n = 0
    n_low = 0; n_high = 0
    for name, pts in DATA.items():
        best = None
        for u in GRID:
            r = run_galaxy_gamma(pts, u, gamma)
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
    print("gamma=%+.2f: n=%d  per-gal median %.2f%%  mean-of-medians %.2f%%  mean-of-means %.2f%%  bound LOW %d HIGH %d"
          % (gamma, len(meds), median(meds), mean(meds), mean(means), n_low, n_high))
    results.append((gamma, median(meds), mean(meds), mean(means), len(meds), n_low, n_high))

g0 = [r for r in results if r[0] == 0.0][0]
print("CONTROL gamma=0: median %.2f%% mean %.2f%% (published Run B: 2.56%% / 6.17%%)"
      % (g0[1], g0[3]))
best = min(results, key=lambda r: r[3])
print("BEST gamma by mean: %+.2f -> median %.2f%% mean %.2f%%"
      % (best[0], best[1], best[3]))
if best[0] != 0.0 and best[3] <= 5.87 and best[1] <= 2.56:
    print("VERDICT: POSITIVE — gamma != 0 beats the bar.")
else:
    print("VERDICT: NULL — quadrature sum holds (gamma = 0).")
