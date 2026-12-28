#!/usr/bin/env python3
"""Crew 6059: orientation-anisotropy wide-binary leg, triple-immune design.

Slope A of winsorised log u on w=dB(s)(cos^2 phi-1/2), s=8-30 kAU,
per-bin intercepts. Screened truth A=0 for any isotropic triple
population; unscreened A>0 from Crew 6047 B_par-B_perp table.
Prereg 3373c2b4 frozen before production compute. numpy only.
Deterministic seeds; rerun byte-identical summary.json.
"""
import json
import numpy as np

G = 6.674e-11; MSUN = 1.989e30; AU = 1.496e11; KAU = 1000 * AU
S_TAB = np.array([5., 10., 15., 30.])
PAR = np.array([1.04872103, 1.13793, 1.18982917, 1.22663376])   # 6047
PERP = np.array([1.07096204, 1.11072523, 1.10393896, 1.08690276])  # 6047
BINS = [(8, 11), (11, 15), (15, 21), (21, 30)]
REPS = 12; NGEN = 60000


def interp_tab(s, arr):
    ls = np.log(np.maximum(s, 0.5))
    out = np.interp(ls, np.log(S_TAB), arr)
    below = s < 5.0  # fade to B=1 at 1 kAU (control-bin placebo only)
    out = np.where(below, 1.0 + (arr[0] - 1.0) *
                   np.log(np.maximum(s, 1.0)) / np.log(5.0), out)
    return out


def base_catalog(rng, n):
    """Crew 6053 population, 3D positions kept; field along sky X."""
    a = np.exp(rng.uniform(np.log(0.5), np.log(120), n)) * KAU
    M = np.exp(rng.normal(0, 0.35, n))
    e = np.sqrt(rng.uniform(0, 0.9, n))
    man = rng.uniform(0, 2 * np.pi, n); E = man.copy()
    for _ in range(8):
        E = E - (E - e * np.sin(E) - man) / (1 - e * np.cos(E))
    cosnu = (np.cos(E) - e) / (1 - e * np.cos(E))
    sinnu = np.sqrt(1 - e**2) * np.sin(E) / (1 - e * np.cos(E))
    r = a * (1 - e * np.cos(E)); px, py = r * cosnu, r * sinnu
    h = np.sqrt(G * M * MSUN * a * (1 - e**2))
    vx = -(G * M * MSUN / h) * sinnu; vy = (G * M * MSUN / h) * (e + cosnu)
    Om = rng.uniform(0, 2 * np.pi, n)
    inc = np.arccos(rng.uniform(-1, 1, n)); om = rng.uniform(0, 2 * np.pi, n)

    def rot(x, y):
        x1 = np.cos(om) * x - np.sin(om) * y
        y1 = np.sin(om) * x + np.cos(om) * y
        y2 = np.cos(inc) * y1; z2 = np.sin(inc) * y1
        return (np.cos(Om) * x1 - np.sin(Om) * y2,
                np.sin(Om) * x1 + np.cos(Om) * y2, z2)
    X, Y, Z = rot(px, py); VX, VY, _ = rot(vx, vy)
    return dict(X=X, Y=Y, Z=Z, VX=VX, VY=VY, M=M,
                trip_u=rng.uniform(size=n),
                vin_z=rng.normal(size=n),
                ang=rng.uniform(0, 2 * np.pi, n),
                shuffle=rng.permutation(n))


def observables(cat, unscreened, ftrip, vin_med):
    X, Y, Z, M = cat["X"], cat["Y"], cat["Z"], cat["M"]
    s = np.sqrt(X**2 + Y**2) / KAU
    r3 = np.sqrt(X**2 + Y**2 + Z**2)
    cos2_theta = (X / r3)**2
    if unscreened:
        B = interp_tab(s, PERP) + (interp_tab(s, PAR) -
                                   interp_tab(s, PERP)) * cos2_theta
    else:
        B = np.ones_like(s)
    VX = cat["VX"] * np.sqrt(B); VY = cat["VY"] * np.sqrt(B)
    trip = cat["trip_u"] < ftrip
    vin = np.exp(np.log(vin_med * 1000) + 0.6 * cat["vin_z"])
    VX = VX + trip * vin * np.cos(cat["ang"])
    VY = VY + trip * vin * np.sin(cat["ang"])
    u = (VX**2 + VY**2) * np.sqrt(X**2 + Y**2) / (G * M * MSUN)
    phi = np.arctan2(Y, X)
    return s, u, phi


def slope_A(s, u, phi, lo=8.0, hi=30.0, bins=BINS):
    m = (s >= lo) & (s < hi)
    dB = interp_tab(s[m], PAR) - interp_tab(s[m], PERP)
    w = dB * (np.cos(phi[m])**2 - 0.5)
    y = np.clip(np.log(u[m]), -3.0, 2.0)
    cols = [w]
    for blo, bhi in bins:
        cols.append(((s[m] >= blo) & (s[m] < bhi)).astype(float))
    Xd = np.column_stack(cols)
    coef, *_ = np.linalg.lstsq(Xd, y, rcond=None)
    return float(coef[0]), int(m.sum())


def far_dlogmed(s, u, phi):
    m = (s >= 15) & (s < 30)
    al = np.abs(np.cos(phi)) > np.sqrt(0.5)
    return float(np.log(np.median(u[m & al])) -
                 np.log(np.median(u[m & ~al])))


def agg(vals):
    v = np.array(vals)
    return dict(median=float(np.median(v)), sd=float(np.std(v, ddof=1)),
                min=float(v.min()), max=float(v.max()))


def main():
    cats = [base_catalog(np.random.default_rng(6059000 + rep * 977), NGEN)
            for rep in range(REPS)]
    results = {}
    for truth, uns in [("screened", False), ("unscreened", True)]:
        for f in (0.0, 0.1, 0.2, 0.3):
            for vin in (0.20, 0.35, 0.525):
                A, dl, ns, comp = [], [], [], []
                for cat in cats:
                    s, u, phi = observables(cat, uns, f, vin)
                    a, n = slope_A(s, u, phi)
                    A.append(a); ns.append(n)
                    dl.append(far_dlogmed(s, u, phi))
                    far = (s >= 15) & (s < 30); ctrl = (s >= 2) & (s < 4)
                    comp.append(float(np.log(np.median(u[far])) -
                                      np.log(np.median(u[ctrl]))))
                key = f"{truth}_f{f}_vin{vin}"
                results[key] = dict(A=agg(A), far_dlogmed=agg(dl),
                                    n_s8_30=int(np.median(ns)),
                                    angleavg_far_minus_ctrl=agg(comp))
                print(f"{key:28s} A {results[key]['A']['median']:+.3f} "
                      f"sd {results[key]['A']['sd']:.3f}  "
                      f"dlogmed {results[key]['far_dlogmed']['median']:+.3f} "
                      f"sd {results[key]['far_dlogmed']['sd']:.3f}  "
                      f"n {results[key]['n_s8_30']}  "
                      f"angavg {results[key]['angleavg_far_minus_ctrl']['median']:+.3f}")

    # Placebos + control bin, unscreened f=0.2 vin=0.35 and screened twin
    placebos = {}
    for truth, uns in [("screened", False), ("unscreened", True)]:
        vals = dict(A45=[], A90=[], A_shuffle=[], A_ctrl=[])
        for cat in cats:
            s, u, phi = observables(cat, uns, 0.2, 0.35)
            vals["A45"].append(slope_A(s, u, phi - np.pi / 4)[0])
            vals["A90"].append(slope_A(s, u, phi - np.pi / 2)[0])
            vals["A_shuffle"].append(slope_A(s, u, phi[cat["shuffle"]])[0])
            # Addendum 1: unscaled control slope (dB~0 at 2-4 kAU)
            m = (s >= 2) & (s < 4)
            w = np.cos(phi[m])**2 - 0.5
            y = np.clip(np.log(u[m]), -3.0, 2.0)
            Xd = np.column_stack([w, np.ones(int(m.sum()))])
            vals["A_ctrl"].append(
                float(np.linalg.lstsq(Xd, y, rcond=None)[0][0]))
        placebos[truth] = {k: agg(v) for k, v in vals.items()}
        print(truth, {k: round(v["median"], 3)
                      for k, v in placebos[truth].items()})

    scr = [v for k, v in results.items() if k.startswith("screened")]
    bar1 = all(abs(v["A"]["median"]) <= 0.30 for v in scr)
    bar2 = all(results[f"unscreened_f{f}_vin0.35"]["A"]["median"] >= 0.40
               for f in (0.0, 0.1, 0.2))
    pu = placebos["unscreened"]
    bar3 = (abs(pu["A45"]["median"]) <= 0.30 and
            abs(pu["A_shuffle"]["median"]) <= 0.30 and
            pu["A90"]["median"] < 0 and
            abs(pu["A_ctrl"]["median"]) <= 0.10)
    # Power: sd(A) at simulated n, scale to 3-sigma vs attenuated A(f=0.2)
    ref = results["unscreened_f0.2_vin0.35"]
    sd_ref = max(ref["A"]["sd"],
                 results["screened_f0.2_vin0.35"]["A"]["sd"])
    a_ref = ref["A"]["median"]
    n_3sig = int(np.ceil(ref["n_s8_30"] * (3 * sd_ref / a_ref)**2)) \
        if a_ref > 0 else None
    bar4 = n_3sig is not None
    comp_scr = [results[f"screened_f{f}_vin0.35"]
                ["angleavg_far_minus_ctrl"]["median"]
                for f in (0.0, 0.1, 0.2, 0.3)]
    bar5 = (max(comp_scr) - min(comp_scr) >= 0.10) and bar1
    bars = dict(bar1_null_immunity=bool(bar1),
                bar2_signal_f_le_02=bool(bar2),
                bar3_placebos=bool(bar3),
                bar4_power=dict(sd_A_at_sim_n=float(sd_ref),
                                n_sim=int(ref["n_s8_30"]),
                                A_attenuated_f02=float(a_ref),
                                n_s8_30_for_3sigma=n_3sig,
                                pass_=bool(bar4)),
                bar5_comparator=dict(screened_angleavg_by_f=comp_scr,
                                     pass_=bool(bar5)))
    print(json.dumps(bars, indent=1, sort_keys=True))
    summary = dict(crew=6059, prereg_sha256_prefix="3373c2b4",
                   grade="CONSTRUCTED design+validation / NOT SOLVED",
                   results=results, placebos=placebos, bars=bars)
    with open("summary.json", "w") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    print("wrote summary.json")


if __name__ == "__main__":
    main()
