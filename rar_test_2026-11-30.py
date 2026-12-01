"""RAR TEST — does CPQR naturally produce the McGaugh RAR? (2026-11-30).
Definitions:
  g_bar = V_bar^2 / R, g_obs = V_obs^2 / R, g_pred = V_pred^2 / R (m/s^2).
  V_bar with ups_d = 0.5 fixed, ups_bulge = 0.7 (standard SPARC values).
  McGaugh RAR: g_RAR = g_bar / (1 - exp(-sqrt(g_bar / g_dagger))),
  g_dagger = 1.2e-10 m/s^2 (McGaugh et al. 2016).
Models (all in the published Run B framework: fixed a0 = 1.1375e-10,
M_bar = 90th percentile of Vb2*R/G_PC, alpha = 1.0441):
  (a) FROZEN, 0 knobs, fully predictive: r_scale = r_t = V_flat^2 / a0,
      V_vortex = alpha * V_flat * (1 - exp(-R / r_t)).
  (b) RUN B, fitted: median-implied r0, ups_d refit on the wide grid.
      This one is a CONSISTENCY check, not a prediction: r0 is derived
      from V_obs, so g_pred tracks g_obs by construction wherever the
      fit is good. It only shows the model does not break the RAR.
  The real question is (a): does the 0-knob frozen CPQR trace the RAR?
Metric: log10(g_pred / g_RAR) and log10(g_obs / g_RAR), median + std,
overall and in g_bar bins. The data's own scatter around the McGaugh
curve is the reference (~0.11-0.13 dex in the literature).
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
GRID = [0.005, 0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0]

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

def vflat(R, Vb2):
    vals = [b2 * (r * 1000.0) for b2, r in zip(Vb2, R)]
    Mbar = max(percentile(vals, 90) / G_PC, 1e-5)
    return (A0 * G_SI * Mbar * MSUN) ** 0.25 / 1000.0, Mbar

def g_rar(gbar):
    return gbar / (1.0 - math.exp(-math.sqrt(gbar / G_DAGGER)))

def run_galaxy_r0(pts, ups_d):
    R = [p[0] for p in pts]; Vo = [p[1] for p in pts]
    Vb2 = []
    for p in pts:
        Vb2.append(abs(p[2]) ** 2 + (p[3] * math.sqrt(ups_d)) ** 2 + (p[4] * math.sqrt(UPS_B)) ** 2)
    Vbar = [math.sqrt(max(b, 0.0)) for b in Vb2]
    Vf, Mbar = vflat(R, Vb2)
    r0s = []
    for i in range(len(pts)):
        if Vo[i] <= 0 or R[i] <= 0 or Vbar[i] <= 0:
            continue
        x = math.sqrt(max(0.0, Vo[i] ** 2 - Vbar[i] ** 2)) / (ALPHA * Vf)
        if 0.01 < x < 0.999:
            r0s.append(R[i] / (-math.log(1 - x)))
    if len(r0s) < 3:
        return None
    return median(r0s), Vf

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

# Collect per-point accelerations
rows = []  # (g_bar, g_obs, g_frozen, g_runB)
for name, pts in DATA.items():
    # frozen: ups_d = 0.5
    R = [p[0] for p in pts]; Vo = [p[1] for p in pts]
    Vb2 = [abs(p[2]) ** 2 + (p[3] * math.sqrt(0.5)) ** 2 + (p[4] * math.sqrt(UPS_B)) ** 2 for p in pts]
    Vbar = [math.sqrt(max(b, 0.0)) for b in Vb2]
    Vf, Mbar = vflat(R, Vb2)
    rt_kpc = (Vf * 1000.0) ** 2 / A0 / KPC_M  # V_flat^2 / a0, in kpc
    # Run B best ups + r0
    best = None
    for u in GRID:
        r = run_galaxy_r0(pts, u)
        if r is None:
            continue
        r0, Vf_u = r
        # score with that ups
        res = []
        for i in range(len(pts)):
            if Vo[i] <= 0 or R[i] <= 0 or Vbar[i] <= 0:
                continue
            Vb2u = abs(pts[i][2]) ** 2 + (pts[i][3] * math.sqrt(u)) ** 2 + (pts[i][4] * math.sqrt(UPS_B)) ** 2
            Vbu = math.sqrt(max(Vb2u, 0.0))
            Vv = ALPHA * Vf_u * (1 - math.exp(-R[i] / r0))
            Vp = math.sqrt(Vbu ** 2 + Vv ** 2)
            res.append(abs(Vp - Vo[i]) / Vo[i] * 100.0)
        if not res:
            continue
        score = median(res) + mean(res)
        if best is None or score < best[0]:
            best = (score, u, r0, Vf_u)
    if best is None:
        continue
    _, u_best, r0_best, Vf_best = best
    for i in range(len(pts)):
        if Vo[i] <= 0 or R[i] <= 0 or Vbar[i] <= 0:
            continue
        Rm = R[i] * KPC_M
        gbar = (Vbar[i] * 1000.0) ** 2 / Rm
        gobs = (Vo[i] * 1000.0) ** 2 / Rm
        Vv_f = ALPHA * Vf * (1 - math.exp(-R[i] / rt_kpc))
        Vp_f = math.sqrt(Vbar[i] ** 2 + Vv_f ** 2)
        gfrozen = (Vp_f * 1000.0) ** 2 / Rm
        Vb2u = abs(pts[i][2]) ** 2 + (pts[i][3] * math.sqrt(u_best)) ** 2 + (pts[i][4] * math.sqrt(UPS_B)) ** 2
        Vbu = math.sqrt(max(Vb2u, 0.0))
        Vv_b = ALPHA * Vf_best * (1 - math.exp(-R[i] / r0_best))
        Vp_b = math.sqrt(Vbu ** 2 + Vv_b ** 2)
        grunb = (Vp_b * 1000.0) ** 2 / Rm
        rows.append((gbar, gobs, gfrozen, grunb))

print("points:", len(rows))
def report(label, idx):
    d = [math.log10(r[idx] / g_rar(r[0])) for r in rows]
    print("%s: log10(g/g_RAR) median %+.3f dex  std %.3f dex" % (label, median(d), stdev(d)))
    for lo, hi, nm in [(0, 1e-11, 'g_bar < 1e-11'), (1e-11, 1e-10, '1e-11..1e-10'), (1e-10, 1e9, 'g_bar > 1e-10')]:
        dd = [math.log10(r[idx] / g_rar(r[0])) for r in rows if lo <= r[0] < hi]
        if dd:
            print("   %-16s n=%4d  median %+.3f  std %.3f" % (nm, len(dd), median(dd), stdev(dd)))
report("DATA  g_obs", 1)
report("FROZEN g_pred (0 knobs)", 2)
report("RUN B g_pred (fitted)", 3)
