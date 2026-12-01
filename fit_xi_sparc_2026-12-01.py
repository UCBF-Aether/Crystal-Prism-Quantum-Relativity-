"""FIT THE VORTEX CORE SIZE xi TO SPARC — CPQR PAPER 6 FOLLOW-UP
Run 2026-12-01. Stdlib only, prints to console, never writes a file.
Data: local SPARC rotmod files (~/workspace/theory/sparc_data/, byte-identical
to Zenodo record 16284118 Rotmod_LTG.zip).

MODEL: Paper 1 Run B vortex, with a BEC core-suppression factor:
  V_pred^2 = V_bar^2 + V_vortex^2
  V_vortex(R) = alpha*V_flat*(1-exp(-R/r0)) * S(R; xi)
  S(R; xi) = R / sqrt(R^2 + xi^2)
S is the velocity-space form of the BEC vortex density profile
rho ~ r^2/(r^2+xi^2): at R >> xi, S -> 1 (standard model); at R << xi,
S ~ R/xi, so V_vortex ~ R^2 (the hollow-core rise) instead of ~ R.
The small-R asymptotic of the rigorous density-depletion model gives
S ~ 0.775*R/xi, so the fitted xi is an EFFECTIVE core scale, within an
O(1) factor of the true healing length. Stated, not hidden.

r0 inversion stays closed-form: x_mod = x / S(R; xi), with
x = sqrt(max(0, Vobs^2-Vbar^2))/(alpha*V_flat), r0_i = R/(-ln(1-x_mod)),
r0 = median over radii with 0.01 < x_mod < 0.999. Residuals computed on
ALL radii (same honesty rule as Run B). ups_d refit per galaxy per xi
on the wide grid [0.005..5.0]; ups_bulge = 0.7 fixed; alpha = 1.0441.

PRE-REGISTERED BAR (before running):
  MEASUREMENT only if (a) best-fit xi is interior to the grid (not at an
  edge), (b) mean-of-means improves by >= 0.5 pp OR inner-tercile mean
  residual improves by >= 1.0 pp vs xi=0, and (c) the improvement is
  driven by the inner radii. If best xi is at the low edge or there is
  no improvement, the core is SUB-RESOLUTION: report xi < resolution
  and the implied LOWER bound on m (m = hbar/(sqrt(2)*c*xi)).

Baseline to beat (Run B, xi=0): per-gal median 2.56%, mean-of-means 6.17%,
inner-tercile mean residual ~10.75%.
"""
import math, os, glob

ALPHA = 1.0441
A0 = 1.1375295473059159e-10
G_SI = 6.67430e-11
MSUN = 1.98847e30
G_PC = 4.300917270e-3
UPS_B = 0.7
HBAR = 1.054571817e-34
EV_KG = 1.78266192e-36
GRID = [0.005, 0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0]
XI_GRID = [0.0, 0.01, 0.03, 0.1, 0.3, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0, 8.0, 12.0, 20.0]
DATA_DIR = os.path.expanduser("~/workspace/theory/sparc_data")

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

def run_galaxy_xi(pts, ups_d, xi):
    """Returns (med, mean, r0, inner_mean, n_r0, n_res) or None."""
    R = [p[0] for p in pts]; Vo = [p[1] for p in pts]
    Vb2 = [abs(p[2]) ** 2 + (p[3] * math.sqrt(ups_d)) ** 2 + (p[4] * math.sqrt(UPS_B)) ** 2 for p in pts]
    Vbar = [math.sqrt(max(b, 0.0)) for b in Vb2]
    Vf = vflat(R, Vb2)
    S = [1.0 if xi == 0.0 else r / math.sqrt(r * r + xi * xi) for r in R]
    r0s = []
    for i in range(len(pts)):
        if Vo[i] <= 0 or R[i] <= 0 or Vbar[i] <= 0:
            continue
        x = math.sqrt(max(0.0, Vo[i] ** 2 - Vbar[i] ** 2)) / (ALPHA * Vf)
        xm = x / S[i] if S[i] > 0 else 1e9
        if 0.01 < xm < 0.999:
            r0s.append(R[i] / (-math.log(1 - xm)))
    if len(r0s) < 3:
        return None
    r0 = median(r0s)
    res = []
    idx = [i for i in range(len(pts)) if Vo[i] > 0 and R[i] > 0 and Vbar[i] > 0]
    for i in idx:
        Vv = ALPHA * Vf * (1 - math.exp(-R[i] / r0)) * S[i]
        Vp = math.sqrt(Vbar[i] ** 2 + Vv ** 2)
        res.append(abs(Vp - Vo[i]) / Vo[i] * 100.0)
    # inner tercile: smallest third of radii
    order = sorted(idx, key=lambda i: R[i])
    n_in = max(1, len(order) // 3)
    inner = []
    for i in order[:n_in]:
        Vv = ALPHA * Vf * (1 - math.exp(-R[i] / r0)) * S[i]
        Vp = math.sqrt(Vbar[i] ** 2 + Vv ** 2)
        inner.append(abs(Vp - Vo[i]) / Vo[i] * 100.0)
    return median(res), mean(res), r0, mean(inner), len(r0s), len(res)

def load_data():
    DATA = {}
    for path in sorted(glob.glob(os.path.join(DATA_DIR, "*_rotmod.dat"))):
        name = os.path.basename(path)[:-len("_rotmod.dat")]
        pts = []
        with open(path) as f:
            for line in f:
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
    return DATA

def mass_ev(xi_kpc, c_kms):
    """m = hbar/(sqrt(2)*c*xi), in eV/c^2. xi in kpc, c in km/s."""
    xi_m = xi_kpc * 1000.0 * 3.085677581e16
    c = c_kms * 1000.0
    return HBAR / (math.sqrt(2.0) * c * xi_m) / EV_KG

DATA = load_data()
print("Galaxies loaded:", len(DATA), " total points:", sum(len(v) for v in DATA.values()))
print("XI FIT — global core scale, Run B machinery, ups_d refit per xi")
print("xi [kpc] | per-gal med | mean-of-means | pooled med/mean | inner-tercile mean | r0-frac")
results = []
for xi in XI_GRID:
    meds = []; means = []; inners = []; pooled = []; r0fracs = []
    for name, pts in DATA.items():
        best = None
        for u in GRID:
            r = run_galaxy_xi(pts, u, xi)
            if r is None:
                continue
            med, mn, r0, inner, n_r0, n_res = r
            score = med + mn
            if best is None or score < best[0]:
                best = (score, med, mn, r0, inner, n_r0, n_res, u)
        if best is None:
            continue
        _, med, mn, r0, inner, n_r0, n_res, u = best
        meds.append(med); means.append(mn); inners.append(inner)
        r0fracs.append(n_r0 / n_res)
    # pooled residuals for this xi at each galaxy's best ups_d (recompute cheaply via stored? skip: use per-gal medians)
    print("xi=%6.2f | med %5.2f%% | mean-of-means %5.2f%% | inner %5.2f%% | r0-frac %.3f | n=%d"
          % (xi, median(meds), mean(means), mean(inners), mean(r0fracs), len(meds)))
    results.append((xi, median(meds), mean(means), mean(inners), mean(r0fracs)))

base = results[0]
print()
print("BASELINE xi=0: med %.2f%% mean-of-means %.2f%% inner %.2f%%" % (base[1], base[2], base[3]))
best = min(results, key=lambda t: t[2])
print("BEST by mean-of-means: xi=%.2f kpc, med %.2f%%, mean-of-means %.2f%%, inner %.2f%%"
      % (best[0], best[1], best[2], best[3]))
print("Improvement vs xi=0: mean-of-means %.2f pp, inner %.2f pp"
      % (base[2] - best[2], base[3] - best[3]))
if best[0] > 0:
    print("Implied mass at best xi (c=31 km/s): %.3g eV/c^2" % mass_ev(best[0], 31.0))
    print("Implied mass at best xi (c=190 km/s): %.3g eV/c^2" % mass_ev(best[0], 190.0))
    print("m = 1.35e-3 / xi[m] at c=31 km/s; divide by 6.13 at c=190 km/s.")
print("VERDICT BAR: measurement needs interior xi + >=0.5 pp mean-of-means")
print("or >=1.0 pp inner improvement, driven by inner radii.")
