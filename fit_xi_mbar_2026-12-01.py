#!/usr/bin/env python3
"""
FIT xi(M_bar) TO SPARC — TEST THE PREDICTION xi ~ M_bar^(-1/4).
Run 2026-12-01. Stdlib only, prints to console, never writes a file.
Data: local SPARC rotmod files (~/workspace/theory/sparc_data/).

PREDICTION (Cory, 2026-12-01): the vortex saturation velocity is the
critical velocity, alpha*V_flat ~ c_a. With c_a = hbar/(m*xi) (corrected
degeneracy, no sqrt(2)) and V_flat = (a0*G*M_bar)^(1/4), this gives
m*xi = hbar/(alpha*V_flat), so with m universal, xi ~ 1/V_flat ~
M_bar^(-1/4). Fit xi(M_bar) = xi_0 * (M_bar/M_0)^beta across the 175
SPARC galaxies and test whether beta = -0.25.

MODEL: same as fit_xi_sparc_2026-12-01 (Run B vortex + BEC core
suppression S(R; xi) = R/sqrt(R^2+xi^2)), but xi is now per-galaxy:
xi_i = xi_0 * (M_bar,i / M_0)^beta, M_0 = 1e10 Msun. M_bar,i is computed
once per galaxy at ups_d = 1.0 (fixed reference, so the mass is not
refit inside the loop). ups_d is refit per galaxy per (xi_0, beta) on
the wide grid [0.005..5.0]; ups_bulge = 0.7 fixed; alpha = 1.0441.

PREMISE FLAGS (stated before running — the test is the arbiter, but the
chain has two unproven links):
(1) alpha*V_flat ~ c_a requires the GALAXY sound speed to be ~100-200
km/s, far above the cosmological Lyman-alpha bound (c_a <= 14 km/s).
It can only hold if c_a is strongly density-dependent inside galaxies.
The sqrt(rho) scaling that would do it is DEAD (Paper 4, #17) — and the
actual DM density enhancement inside a galaxy (~3e5x over the cosmic
mean) would overshoot it to ~7,800 km/s under sqrt(rho). The scaling
needed is c_a ~ rho^0.19, which is assumed, not derived.
(2) alpha*V_flat is the ASYMPTOTIC collective vortex velocity, not the
core velocity. The core velocity of a quantum vortex is hbar/(m*xi) =
c_a (that identity is exact in the GPE). Equating the asymptotic
saturation velocity to the core velocity is an analogy, not an identity.
If the fit finds beta = -0.25, it is evidence FOR the chain; if beta ~ 0
or xi is unconstrained, the chain does not hold at SPARC scales.

PRE-REGISTERED BAR (before running):
- The prediction is beta = -0.25. It is SUPPORTED only if (a) the
  best-fit beta is consistent with -0.25, (b) beta = -0.25 beats beta = 0
  (same xi_0) AND beats the xi=0 baseline by >= 0.5 pp mean-of-means or
  >= 1.0 pp inner-tercile, and (c) the improvement is driven by the
  inner radii. (Same bar as the global xi fit, #16.)
- If beta ~ 0, or the improvement is below the bar, or xi_0 is at the
  low edge / unconstrained, report a NULL: the data cannot test the
  prediction at SPARC resolution (the global fit already found xi
  sub-resolution, best 0.50 kpc, +0.22 pp, below the bar).
- Uncertainty on beta: profile the mean-of-means over beta at the best
  xi_0; report the beta range within 1 SE of the best (SE = std of
  per-galaxy means / sqrt(n)).
"""
import math, os, glob

ALPHA = 1.0441
A0 = 1.1375295473059159e-10
G_SI = 6.67430e-11
MSUN = 1.98847e30
G_PC = 4.300917270e-3
UPS_B = 0.7
M0 = 1e10  # pivot baryonic mass, Msun
GRID = [0.005, 0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0]
XI0_GRID = [0.0, 0.3, 0.5, 1.0, 2.0, 3.0]
BETA_GRID = [-1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5]
DATA_DIR = os.path.expanduser("~/workspace/theory/sparc_data")

def median(vals):
    s = sorted(vals); n = len(s)
    return s[n // 2] if n % 2 == 1 else 0.5 * (s[n // 2 - 1] + s[n // 2])

def mean(vals):
    return sum(vals) / len(vals)

def stdev(vals):
    m = mean(vals)
    return math.sqrt(sum((v - m) ** 2 for v in vals) / max(1, len(vals) - 1))

def percentile(vals, q):
    s = sorted(vals); i = (len(s) - 1) * q / 100.0
    lo = int(i); hi = min(lo + 1, len(s) - 1); f = i - lo
    return s[lo] * (1 - f) + s[hi] * f

def mbar_of(R, Vb2):
    vals = [b2 * (r * 1000.0) for b2, r in zip(Vb2, R)]
    return max(percentile(vals, 90) / G_PC, 1e-5)

def run_galaxy_xi(pts, ups_d, xi):
    R = [p[0] for p in pts]; Vo = [p[1] for p in pts]
    Vb2 = [abs(p[2]) ** 2 + (p[3] * math.sqrt(ups_d)) ** 2 + (p[4] * math.sqrt(UPS_B)) ** 2 for p in pts]
    Vbar = [math.sqrt(max(b, 0.0)) for b in Vb2]
    Vf = (A0 * G_SI * mbar_of(R, Vb2) * MSUN) ** 0.25 / 1000.0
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
    res = []; inner = []
    idx = [i for i in range(len(pts)) if Vo[i] > 0 and R[i] > 0 and Vbar[i] > 0]
    order = sorted(idx, key=lambda i: R[i])
    n_in = max(1, len(order) // 3)
    inner_set = set(order[:n_in])
    for i in idx:
        Vv = ALPHA * Vf * (1 - math.exp(-R[i] / r0)) * S[i]
        Vp = math.sqrt(Vbar[i] ** 2 + Vv ** 2)
        r = abs(Vp - Vo[i]) / Vo[i] * 100.0
        res.append(r)
        if i in inner_set:
            inner.append(r)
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

DATA = load_data()
print("Galaxies loaded:", len(DATA))

# ---- M_bar per galaxy at fixed ups_d = 1.0 ----
MBAR = {}
for name, pts in DATA.items():
    R = [p[0] for p in pts]
    Vb2 = [abs(p[2]) ** 2 + (p[3] * 1.0) ** 2 + (p[4] * math.sqrt(UPS_B)) ** 2 for p in pts]
    MBAR[name] = mbar_of(R, Vb2)
mvals = sorted(MBAR.values())
print("M_bar range: %.2g - %.2g Msun (median %.2g)" % (mvals[0], mvals[-1], median(mvals)))
print("M_bar^-1/4 span across the sample: %.1fx (xi should span this if beta=-0.25)"
      % ((mvals[-1] / mvals[0]) ** 0.25))

def fit_all(xi0, beta):
    """Global (median med, mean-of-means, mean inner, SE of mean-of-means, n)."""
    meds = []; means = []; inners = []
    for name, pts in DATA.items():
        xi = 0.0 if xi0 == 0.0 else xi0 * (MBAR[name] / M0) ** beta
        best = None
        for u in GRID:
            r = run_galaxy_xi(pts, u, xi)
            if r is None:
                continue
            med, mn, r0, inner, n_r0, n_res = r
            score = med + mn
            if best is None or score < best[0]:
                best = (score, med, mn, inner)
        if best is None:
            continue
        _, med, mn, inner = best
        meds.append(med); means.append(mn); inners.append(inner)
    se = stdev(means) / math.sqrt(len(means)) if len(means) > 1 else float('nan')
    return median(meds), mean(means), mean(inners), se, len(meds)

print()
print("=== (xi_0, beta) GRID — xi_i = xi_0 * (M_bar/M_0)^beta, M_0=1e10 Msun ===")
print("xi_0 [kpc] | beta | per-gal med | mean-of-means | inner | SE(mean) | n")
results = []
for xi0 in XI0_GRID:
    for beta in BETA_GRID:
        med, mn, inner, se, n = fit_all(xi0, beta)
        results.append((xi0, beta, med, mn, inner, se, n))
        print("xi0=%4.1f | beta=%+5.2f | med %5.2f%% | mean %5.2f%% | inner %5.2f%% | SE %.3f | n=%d"
              % (xi0, beta, med, mn, inner, se, n))

base = [r for r in results if r[0] == 0.0][0]
print()
print("BASELINE xi=0: med %.2f%% mean-of-means %.2f%% inner %.2f%% (SE %.3f)"
      % (base[2], base[3], base[4], base[5]))
best = min(results, key=lambda t: t[3])
print("BEST by mean-of-means: xi0=%.1f kpc, beta=%+.2f -> med %.2f%% mean %.2f%% inner %.2f%%"
      % (best[0], best[1], best[2], best[3], best[4]))
print("Improvement vs xi=0: mean-of-means %.2f pp (%.1f SE), inner %.2f pp"
      % (base[3] - best[3], (base[3] - best[3]) / base[5] if base[5] else 0, base[4] - best[4]))
# beta = -0.25 at the best xi0, and beta = 0 at the best xi0
for xi0 in XI0_GRID:
    if xi0 == 0.0:
        continue
    row_m025 = [r for r in results if r[0] == xi0 and abs(r[1] + 0.25) < 1e-9][0]
    row_b0 = [r for r in results if r[0] == xi0 and abs(r[1]) < 1e-9][0]
    print("xi0=%.1f: beta=-0.25 -> mean %.2f%% inner %.2f%% | beta=0 -> mean %.2f%% inner %.2f%% | d(mean) %.2f pp"
          % (xi0, row_m025[3], row_m025[4], row_b0[3], row_b0[4], row_b0[3] - row_m025[3]))
# beta profile at the best xi0
print()
print("--- beta profile at best xi0=%.1f (mean-of-means, 1-SE band = best +/- %.3f) ---"
      % (best[0], best[5]))
for r in results:
    if r[0] == best[0]:
        flag = " <-- best" if abs(r[3] - best[3]) < 1e-9 else ""
        print("  beta=%+5.2f: mean %.2f%% (%.2f pp from best)%s" % (r[1], r[3], r[3] - best[3], flag))

# ---- secondary: xi per mass bin (3 bins), global-fit machinery per bin ----
print()
print("=== SECONDARY: single xi per M_bar bin (3 bins) ===")
names_sorted = sorted(DATA.keys(), key=lambda nm: MBAR[nm])
n = len(names_sorted)
bins = [names_sorted[:n // 3], names_sorted[n // 3:2 * n // 3], names_sorted[2 * n // 3:]]
XI_BIN = [0.0, 0.1, 0.3, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0]
for bi, bnames in enumerate(bins):
    mlo = MBAR[bnames[0]]; mhi = MBAR[bnames[-1]]
    brow = []
    for xi in XI_BIN:
        meds = []; means = []; inners = []
        for name in bnames:
            pts = DATA[name]
            best = None
            for u in GRID:
                r = run_galaxy_xi(pts, u, xi)
                if r is None:
                    continue
                med, mn, r0, inner, n_r0, n_res = r
                score = med + mn
                if best is None or score < best[0]:
                    best = (score, med, mn, inner)
            if best is None:
                continue
            _, med, mn, inner = best
            meds.append(med); means.append(mn); inners.append(inner)
        brow.append((xi, median(meds), mean(means), mean(inners)))
    bbest = min(brow, key=lambda t: t[2])
    print("bin %d: M_bar %.2g - %.2g Msun (n=%d): best xi=%.2f kpc (mean %.2f%%, inner %.2f%%); xi=0 mean %.2f%% inner %.2f%%"
          % (bi + 1, mlo, mhi, len(bnames), bbest[0], bbest[2], bbest[3], brow[0][2], brow[0][3]))
    print("   xi grid (mean-of-means): " + "  ".join("xi=%.1f:%.2f%%" % (t[0], t[2]) for t in brow))
print()
print("VERDICT BAR: beta=-0.25 supported only if it beats beta=0 and xi=0 by")
print(">=0.5 pp mean-of-means or >=1.0 pp inner, driven by inner radii.")
print("Otherwise NULL: the data cannot test xi(M_bar) at SPARC resolution.")
