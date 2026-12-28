#!/usr/bin/env python3
"""Crew 6053: wide-binary same-sample pipeline head-to-head (injection-recovery).

CAL (calibration-style) vs FWD (forward-model) estimators on identical
synthetic catalogs with known truth. Prereg 02e297d8 frozen before compute.
numpy only. Deterministic seeds; rerun byte-identical summary.
"""
import json
import numpy as np

G = 6.674e-11; MSUN = 1.989e30; AU = 1.496e11; KAU = 1000 * AU
BINS = [(2, 4), (8, 15), (15, 30)]  # control, test (~10kAU fork), far
V3_S = np.array([5., 10., 15., 30.]); V3_B = np.array([1.064, 1.120, 1.133, 1.133])

def b_profile(s_kau, b10):
    """Unscreened profile scaled so B(10kAU)=b10; screened is b10=1 flat-ish
    only if caller passes flat=True via b10=1 and profile shape removed."""
    ls = np.log(s_kau)
    shape = np.interp(ls, np.log(V3_S), V3_B)
    below = ls < np.log(V3_S[0])
    slope = (V3_B[1]-V3_B[0])/(np.log(V3_S[1])-np.log(V3_S[0]))
    shape = np.where(below, V3_B[0] + slope*(ls-np.log(V3_S[0])), shape)
    return 1.0 + (shape - 1.0) * (b10 - 1.0) / (1.120 - 1.0)

def simulate(rng, n, b10, ftrip, vin_med=0.35, flat=False):
    a = np.exp(rng.uniform(np.log(0.5), np.log(120), n)) * KAU
    M = np.exp(rng.normal(0, 0.35, n))
    e = np.sqrt(rng.uniform(0, 0.9, n))
    man = rng.uniform(0, 2*np.pi, n); E = man.copy()
    for _ in range(8):
        E = E - (E - e*np.sin(E) - man) / (1 - e*np.cos(E))
    cosnu = (np.cos(E)-e)/(1-e*np.cos(E))
    sinnu = np.sqrt(1-e**2)*np.sin(E)/(1-e*np.cos(E))
    r = a*(1-e*np.cos(E)); px, py = r*cosnu, r*sinnu
    h = np.sqrt(G*M*MSUN*a*(1-e**2))
    vx = -(G*M*MSUN/h)*sinnu; vy = (G*M*MSUN/h)*(e+cosnu)
    Om = rng.uniform(0, 2*np.pi, n); inc = np.arccos(rng.uniform(-1, 1, n))
    om = rng.uniform(0, 2*np.pi, n)
    def rot(x, y):
        x1 = np.cos(om)*x - np.sin(om)*y; y1 = np.sin(om)*x + np.cos(om)*y
        y2 = np.cos(inc)*y1
        return np.cos(Om)*x1-np.sin(Om)*y2, np.sin(Om)*x1+np.cos(Om)*y2
    X, Y = rot(px, py); VX, VY = rot(vx, vy)
    s_kau = np.sqrt(X**2+Y**2)/KAU
    B = np.ones(n) if flat else b_profile(np.maximum(s_kau, 0.5), b10)
    VX *= np.sqrt(B); VY *= np.sqrt(B)
    trip = rng.uniform(size=n) < ftrip
    vin = np.exp(rng.normal(np.log(vin_med*1000), 0.6, n))
    ang = rng.uniform(0, 2*np.pi, n)
    VX = VX + trip*vin*np.cos(ang); VY = VY + trip*vin*np.sin(ang)
    u = (VX**2+VY**2)*np.sqrt(X**2+Y**2)/(G*M*MSUN)
    return s_kau, u

def stats(s, u):
    out = []
    for lo, hi in BINS:
        m = (s >= lo) & (s < hi)
        out += [np.log(np.median(u[m])), np.log(np.percentile(u[m], 90)), int(m.sum())]
    return out

def build_templates(vin_med=0.35):
    """FWD templates over (B10, f) grid; large N, fixed seed."""
    grid_b = np.round(np.arange(0.95, 1.2501, 0.025), 3)
    grid_f = np.round(np.arange(0.0, 0.4001, 0.05), 2)
    templ = {}
    for b10 in grid_b:
        for f in grid_f:
            rng = np.random.default_rng(6053000 + int(b10*1000)*10 + int(f*100))
            s, u = simulate(rng, 80000, b10, f, vin_med=vin_med,
                            flat=(b10 == 1.0))
            templ[(float(b10), float(f))] = stats(s, u)
    return grid_b, grid_f, templ

def fwd_fit(obs, grid_b, grid_f, templ, f_fixed=None):
    best = None
    for b10 in grid_b:
        for f in grid_f:
            if f_fixed is not None and abs(f - f_fixed) > 1e-9:
                continue
            t = templ[(float(b10), float(f))]
            chi2 = sum((obs[i]-t[i])**2 for i in (0, 1, 3, 4, 6, 7))
            if best is None or chi2 < best[0]:
                best = (chi2, float(b10), float(f))
    return best[1], best[2]

def main():
    grid_b, grid_f, templ = build_templates()
    _, _, templ_vin = build_templates(vin_med=0.525)  # assumed 1.5x truth
    results = {}
    for truth_name, b10_true, flat in [("screened", 1.0, True),
                                       ("unscreened", 1.120, False)]:
        for f_true in (0.0, 0.1, 0.2, 0.3):
            rows = []
            for rep in range(8):
                rng = np.random.default_rng(6053100 + rep*131 +
                                            int(f_true*100)*7 +
                                            (0 if flat else 5000))
                s, u = simulate(rng, 60000, b10_true, f_true, flat=flat)
                obs = stats(s, u)
                b_cal = float(np.exp(obs[3]-obs[0]))
                b_fwd, f_fwd = fwd_fit(obs, grid_b, grid_f, templ)
                f_wrong = float(np.clip(round((f_true+0.1)*20)/20, 0, 0.4))
                b_fwd_fw, _ = fwd_fit(obs, grid_b, grid_f, templ, f_fixed=f_wrong)
                b_fwd_vin, _ = fwd_fit(obs, grid_b, grid_f, templ_vin)
                rows.append(dict(b_cal=b_cal, b_fwd=b_fwd, f_fwd=f_fwd,
                                 b_fwd_fwrong=b_fwd_fw, b_fwd_vinwrong=b_fwd_vin,
                                 n_bins=[obs[2], obs[5], obs[8]]))
            key = f"{truth_name}_f{f_true}"
            agg = {}
            for k in ("b_cal", "b_fwd", "f_fwd", "b_fwd_fwrong", "b_fwd_vinwrong"):
                v = np.array([r[k] for r in rows])
                agg[k] = dict(median=float(np.median(v)),
                              sd=float(np.std(v, ddof=1)))
            agg["bias_cal"] = agg["b_cal"]["median"] - b10_true
            agg["bias_fwd"] = agg["b_fwd"]["median"] - b10_true
            agg["bias_fwd_fwrong"] = agg["b_fwd_fwrong"]["median"] - b10_true
            agg["bias_fwd_vinwrong"] = agg["b_fwd_vinwrong"]["median"] - b10_true
            agg["n_bins_median"] = [int(np.median([r["n_bins"][i] for r in rows]))
                                    for i in range(3)]
            results[key] = agg
            print(f"{key:18s} CAL {agg['b_cal']['median']:.3f} (bias {agg['bias_cal']:+.3f}) "
                  f"FWD {agg['b_fwd']['median']:.3f} (bias {agg['bias_fwd']:+.3f}, "
                  f"sd {agg['b_fwd']['sd']:.3f}, f_fit {agg['f_fwd']['median']:.2f}) "
                  f"FWDfwrong bias {agg['bias_fwd_fwrong']:+.3f} "
                  f"FWDvinwrong bias {agg['bias_fwd_vinwrong']:+.3f} "
                  f"n{agg['n_bins_median']}")
    bars = {}
    bars["bar1_fwd_recovery_pm003"] = all(
        abs(v["bias_fwd"]) <= 0.03 for v in results.values())
    bars["bar2_cal_bias_screened_f02"] = results["screened_f0.2"]["bias_cal"]
    bars["bar2_pass"] = abs(bars["bar2_cal_bias_screened_f02"]) >= 0.08
    bars["max_abs_bias_fwd_fwrong"] = max(
        abs(v["bias_fwd_fwrong"]) for v in results.values())
    bars["max_abs_bias_fwd_vinwrong"] = max(
        abs(v["bias_fwd_vinwrong"]) for v in results.values())
    bars["sigma_b_fwd_max"] = max(v["b_fwd"]["sd"] for v in results.values())
    bars["sigma_b_fwd_median"] = float(np.median(
        [v["b_fwd"]["sd"] for v in results.values()]))
    print(json.dumps(bars, indent=1, sort_keys=True))
    summary = dict(crew=6053, prereg_sha256_prefix="02e297d8",
                   grade="CONSTRUCTED design+validation / NOT SOLVED",
                   results=results, bars=bars)
    with open("summary.json", "w") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    print("wrote summary.json")

if __name__ == "__main__":
    main()
