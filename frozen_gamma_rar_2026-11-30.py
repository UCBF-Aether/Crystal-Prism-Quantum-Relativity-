"""FROZEN + GAMMA RAR TEST (2026-11-30).
This is NOT a re-run of the cross-term test. The cross-term test
(cross_term_gamma_2026-11-30.py, 20:44 EST) already ran the gamma grid
on the FITTED Run B model and returned NULL (best gamma +0.25, mean
6.17% -> 6.05%, 0.12 points, inside noise). That result stands.
This test asks the NEW question the RAR result raises: does a global
gamma fix the FROZEN model's RAR tilt?
  Frozen model (0 knobs): V_flat from 90th pct of Vb2*R/G_PC (ups_d=0.5),
  r_t = V_flat^2/a0, V_vortex = alpha*V_flat*(1-exp(-R/r_t)).
  V_pred^2 = V_bar^2 + V_vortex^2 + gamma*V_bar*V_vortex.
  gamma is ONE global parameter, same for all 175 galaxies.
Metrics per gamma:
  (a) RAR scatter: std of log10(g_pred/g_RAR), g_RAR = McGaugh RAR.
  (b) Tail medians: low g_bar<1e-11, high g_bar>1e-10.
  (c) Rotation-curve mean |resid| % vs Vobs (frozen baseline ~20.60%).
Control: gamma=0 must reproduce the RAR result exactly
(RAR scatter 0.113 dex, low tail +0.085, high tail -0.050).
Bar: POSITIVE if best gamma != 0 gives RAR scatter <= 0.100 dex AND
|low tail| < 0.085 AND |high tail| < 0.050. Otherwise NULL.
Note: a positive gamma boosts V_pred where both V_bar and V_vortex are
large (high end); it cannot fix the low end, where V_bar -> 0 and the
cross-term vanishes. The low-end overprediction is the vortex term
itself (alpha*V_flat too large for the lowest-acceleration dwarfs).
Data: local sparc_data (verified byte-identical to Zenodo Rotmod_LTG.zip).
"""
import math, os, glob

ALPHA = 1.0441
A0 = 1.1375295473059159e-10
G_SI = 6.67430e-11
MSUN = 1.98847e30
G_PC = 4.300917270e-3
UPS_B = 0.7
KPC_M = 3.085677581e19
G_DAGGER = 1.2e-10
GAMMAS = [-1.0, -0.75, -0.5, -0.35, -0.25, -0.15, -0.1, -0.05, -0.02, 0.0,
          0.02, 0.05, 0.1, 0.15, 0.25, 0.35, 0.5, 0.75, 1.0]

def median(vals):
    s = sorted(vals); n = len(s)
    return s[n // 2] if n % 2 == 1 else 0.5 * (s[n // 2 - 1] + s[n // 2])

def mean(vals):
    return sum(vals) / len(vals)

def stdev(vals):
    m = mean(vals)
    return math.sqrt(sum((v - m) ** 2 for v in vals) / max(len(vals) - 1, 1))

def percentile(vals, q):
    s = sorted(vals); i = (len(s) - 1) * q / 100.0
    lo = int(i); hi = min(lo + 1, len(s) - 1); f = i - lo
    return s[lo] * (1 - f) + s[hi] * f

def g_rar(gbar):
    return gbar / (1.0 - math.exp(-math.sqrt(gbar / G_DAGGER)))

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
print("Galaxies loaded:", len(DATA))

# Precompute per-galaxy frozen quantities (ups_d = 0.5)
GALS = []
for name, pts in DATA.items():
    R = [p[0] for p in pts]; Vo = [p[1] for p in pts]
    Vb2 = [abs(p[2]) ** 2 + (p[3] * math.sqrt(0.5)) ** 2 + (p[4] * math.sqrt(UPS_B)) ** 2 for p in pts]
    Vbar = [math.sqrt(max(b, 0.0)) for b in Vb2]
    vals = [b2 * (r * 1000.0) for b2, r in zip(Vb2, R)]
    Mbar = max(percentile(vals, 90) / G_PC, 1e-5)
    Vf = (A0 * G_SI * Mbar * MSUN) ** 0.25 / 1000.0
    rt_kpc = (Vf * 1000.0) ** 2 / A0 / KPC_M
    Vv = [ALPHA * Vf * (1 - math.exp(-r / rt_kpc)) for r in R]
    GALS.append((R, Vo, Vbar, Vv))

results = []
for gamma in GAMMAS:
    logs = []; lows = []; highs = []; res = []
    for (R, Vo, Vbar, Vv) in GALS:
        for i in range(len(R)):
            if Vo[i] <= 0 or R[i] <= 0 or Vbar[i] <= 0:
                continue
            Vp2 = Vbar[i] ** 2 + Vv[i] ** 2 + gamma * Vbar[i] * Vv[i]
            if Vp2 <= 0:
                continue
            Vp = math.sqrt(Vp2)
            Rm = R[i] * KPC_M
            gbar = (Vbar[i] * 1000.0) ** 2 / Rm
            gp = (Vp * 1000.0) ** 2 / Rm
            l = math.log10(gp / g_rar(gbar))
            logs.append(l)
            if gbar < 1e-11:
                lows.append(l)
            elif gbar > 1e-10:
                highs.append(l)
            res.append(abs(Vp - Vo[i]) / Vo[i] * 100.0)
    print("gamma=%+.2f: RAR scatter %.3f dex  median %+.3f  low tail %+.3f  high tail %+.3f  rot-curve med %.2f%% mean %.2f%%"
          % (gamma, stdev(logs), median(logs), median(lows), median(highs), median(res), mean(res)))
    results.append((gamma, stdev(logs), median(lows), median(highs), median(res), mean(res)))

g0 = [r for r in results if r[0] == 0.0][0]
print("CONTROL gamma=0: RAR scatter %.3f dex (RAR test: 0.113), low %+.3f (+0.085), high %+.3f (-0.050), rot med %.2f%% (frozen: 20.60%%)"
      % (g0[1], g0[2], g0[3], g0[4]))
best = min(results, key=lambda r: r[1])
print("BEST gamma by RAR scatter: %+.2f -> %.3f dex, low %+.3f, high %+.3f"
      % (best[0], best[1], best[2], best[3]))
if best[0] != 0.0 and best[1] <= 0.100 and abs(best[2]) < 0.085 and abs(best[3]) < 0.050:
    print("VERDICT: POSITIVE — gamma fixes the frozen RAR tilt.")
else:
    print("VERDICT: NULL — gamma does not fix the frozen RAR tilt.")
