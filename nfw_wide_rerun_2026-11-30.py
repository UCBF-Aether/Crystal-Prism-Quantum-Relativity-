"""NFW rerun on the widened ups_d grid — same treatment as CPQR Run B.
Baseline (sparc_baseline.py, Nov 14 rerun): NFW (M200, c) fit by chi2 at
ups_d FIXED 0.5 -> median 3.46% / mean 8.89% (n=175).
Rerun: for each galaxy, for each ups_d in [0.005..5.0] (the Run B grid),
refit (M200, c) by chi2 with the IDENTICAL grid + Nelder-Mead machinery,
then pick best ups by med+mean % residual — the same selection criterion
as Run B. Same data, same mask (Vo>1, Ve>0), same error model.
Frozen: Run B 2.56/6.17 stays the published headline; this only re-runs
the comparator.
"""
import csv, math, os, sys
import numpy as np

sys.path.insert(0, os.path.expanduser("~/workspace/theory"))
import sparc_baseline as sb

T = os.path.expanduser("~/workspace/theory")
GRID = [0.005, 0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0]

C = sb.frozen_consts()
galaxies = sb.load_sparc(os.path.join(T, "sparc_data"))
names = sorted(galaxies)
print("galaxies:", len(names))

def nfw_predict_ups(R, Vd, Vb, Vg, M200, conc, ups_d, C):
    Vd_ml = Vd * math.sqrt(max(ups_d, 0.01))
    Vb_ml = Vb * math.sqrt(sb.UPS_BULGE)
    Vb2 = np.abs(Vg) ** 2 + Vd_ml ** 2 + Vb_ml ** 2
    return np.sqrt(Vb2 + sb.nfw_v2(R, M200, conc, C))

def fit_nfw_at_ups(gal, ups_d, C):
    R, Vo, Ve = gal["R"], gal["Vo"], gal["Ve"]
    Vd, Vb, Vg = gal["Vd"], gal["Vb"], gal["Vg"]
    mask = (Vo > 1.0) & (Ve > 0)
    if mask.sum() < 4:
        return None
    Vm = Vo[mask]
    e = np.sqrt(Ve[mask] ** 2 + (0.05 * Vm) ** 2)

    def chi2_nfw(theta):
        logM, logc = theta
        if not (8.0 <= logM <= 14.5 and -0.5 <= logc <= 2.0):
            return 1e12
        try:
            p = nfw_predict_ups(R, Vd, Vb, Vg, 10.0 ** logM, 10.0 ** logc,
                                ups_d, C)
        except Exception:
            return 1e12
        if not np.all(np.isfinite(p)):
            return 1e12
        return float(np.sum(((p[mask] - Vm) / e) ** 2))

    best = (None, 1e18)
    for logM in np.arange(9.0, 13.75, 0.25):
        for logc in np.arange(0.3, 1.5, 0.2):
            v = chi2_nfw((logM, logc))
            if v < best[1]:
                best = ((logM, logc), v)
    try:
        theta, v = sb.nelder_mead(chi2_nfw, np.array(best[0]),
                                  np.array([0.2, 0.15]))
        logM, logc = float(theta[0]), float(theta[1])
    except Exception:
        (logM, logc), v = best[0], best[1]
    if not (math.isfinite(v) and v < 1e11):
        return None
    M200, conc = 10.0 ** logM, 10.0 ** logc
    p = nfw_predict_ups(R, Vd, Vb, Vg, M200, conc, ups_d, C)
    pct = 100.0 * (p[mask] - Vm) / Vm
    dof = int(mask.sum()) - 3  # ups + M200 + c
    return {
        "med": float(np.median(np.abs(pct))),
        "mean": float(np.mean(np.abs(pct))),
        "chi2_red": float(v / dof) if dof > 0 else float("nan"),
        "M200": M200, "conc": conc, "logM": logM, "n": int(mask.sum()),
    }

rows = []
for i, name in enumerate(names):
    gal = galaxies[name]
    best = None
    for u in GRID:
        r = fit_nfw_at_ups(gal, u, C)
        if r is None:
            continue
        score = r["med"] + r["mean"]
        if best is None or score < best[0]:
            best = (score, u, r)
    if best is None:
        print("  FAIL", name)
        continue
    _, u, r = best
    rows.append({"galaxy": name, "ups": u, "med": r["med"], "mean": r["mean"],
                 "chi2_red": r["chi2_red"], "M200": r["M200"],
                 "conc": r["conc"], "logM": r["logM"], "n": r["n"]})
    if (i + 1) % 25 == 0 or i + 1 == len(names):
        print("  %d/%d ..." % (i + 1, len(names)), flush=True)

meds = [r["med"] for r in rows]
means = [r["mean"] for r in rows]
print("\nNFW WIDENED-GRID (ups refit [0.005..5.0], M200+c refit per ups)")
print("  n=%d  per-gal median %.2f%%  mean-of-medians %.2f%%  mean-of-means %.2f%%"
      % (len(rows), float(np.median(meds)), float(np.mean(meds)), float(np.mean(means))))
print("  baseline (ups fixed 0.5):     3.46%% / 8.89%%")
print("  Run B CPQR (wide grid):       2.56%% / 6.17%%")

# bound + extremity audit
low = [r for r in rows if r["ups"] == GRID[0]]
high = [r for r in rows if r["ups"] == GRID[-1]]
print("  ups at LOW bound (0.005): %d/175  | at HIGH bound (5.0): %d/175"
      % (len(low), len(high)))
extreme_c = [r for r in rows if r["conc"] < 1 or r["conc"] > 40]
print("  extreme concentrations (c<1 or c>40): %d/175 (baseline: 54/175)"
      % len(extreme_c))
at_m200_bound = [r for r in rows if r["logM"] <= 8.01 or r["logM"] >= 14.49]
print("  M200 at fit bounds: %d/175" % len(at_m200_bound))
print("  median chi2_red: %.3f" % float(np.median([r["chi2_red"] for r in rows])))

# head-to-head vs baseline per-galaxy NFW (from the Nov 14 CSV)
base = {}
with open(os.path.join(T, "sparc-baseline-per-galaxy.csv")) as f:
    for row in csv.DictReader(f):
        if row["nfw_med_abs_pct"]:
            base[row["galaxy"]] = (float(row["nfw_med_abs_pct"]),
                                   float(row["nfw_mean_abs_pct"]))
diffs = [(r["med"] - base[r["galaxy"]][0], r["galaxy"]) for r in rows
         if r["galaxy"] in base]
improved = [d for d, _ in diffs if d < -0.05]
worsened = [d for d, _ in diffs if d > 0.05]
print("  galaxies improved (med down >0.05): %d | worsened: %d | unchanged: %d"
      % (len(improved), len(worsened), len(diffs) - len(improved) - len(worsened)))
print("  median change in per-gal med: %+.2f points" % float(np.median([d for d, _ in diffs])))
rows_sorted = sorted(rows, key=lambda r: -r["med"])
print("  worst 5 (wide grid): " +
      ", ".join("%s %.1f%% (ups %.3g)" % (r["galaxy"], r["med"], r["ups"])
                for r in rows_sorted[:5]))

out = os.path.join(T, "nfw_wide_per_galaxy.csv")
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["galaxy", "ups", "med", "mean",
                                      "chi2_red", "M200", "conc", "n"])
    w.writeheader()
    for r in sorted(rows, key=lambda r: -r["med"]):
        w.writerow({k: r[k] for k in
                    ["galaxy", "ups", "med", "mean", "chi2_red", "M200", "conc", "n"]})
print("  per-galaxy CSV:", out)
