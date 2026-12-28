#!/usr/bin/env python3
"""Crew 6056: triple-prior measurement design for wide binaries.

Stdlib only, deterministic. See PREREG.md (sha256 c9d01685...).
Design targets, not claimed instrument performance. No real data.
"""
import json, math, random, statistics

OUT = {}

# --- 1. Sample size for f precision -------------------------------------
# p = f*eps + (1-f)*alpha ; Var(f_hat) = p(1-p)/N/(eps-alpha)^2
def n_for_sigma(f, eps, alpha, sigma):
    p = f * eps + (1 - f) * alpha
    return p * (1 - p) / ((eps - alpha) ** 2 * sigma ** 2)

table = {}
for f in (0.1, 0.2, 0.3):
    for eps in (0.4, 0.5, 0.6, 0.7, 0.8, 0.9):
        for alpha in (0.005, 0.01, 0.02, 0.05):
            table[f"f{f}_eps{eps}_a{alpha}"] = {
                "N_sigma0.020": math.ceil(n_for_sigma(f, eps, alpha, 0.020)),
                "N_95pct_hw0.020": math.ceil(n_for_sigma(f, eps, alpha, 0.020 / 1.96)),
            }
OUT["n_table"] = table
bar1 = all(table[f"f0.2_eps{e}_a{a}"]["N_sigma0.020"] <= 1500
           for e in (0.6, 0.7, 0.8, 0.9) for a in (0.005, 0.01, 0.02))
OUT["bar1_N_le_1500_eps_ge_0.6"] = bar1
OUT["headline_N_f0.2_alpha0.01"] = {
    str(e): table[f"f0.2_eps{e}_a0.01"]["N_sigma0.020"]
    for e in (0.4, 0.5, 0.6, 0.7, 0.8, 0.9)}

# --- 2. Calibration wall -------------------------------------------------
# df/deps = -f/(eps-alpha) approx (at truth); df/dalpha = -(1-f)/(eps-alpha)
cal = {}
for eps in (0.6, 0.8, 0.9):
    for f in (0.1, 0.2, 0.3):
        alpha = 0.01
        cal[f"eps{eps}_f{f}"] = {
            "delta_eps_for_sys0.010": round(0.010 * (eps - alpha) / f, 4),
            "delta_alpha_for_sys0.010": round(0.010 * (eps - alpha) / (1 - f), 4),
            "sys_sigma_f_if_delta_eps_0.05": round(f * 0.05 / (eps - alpha), 4),
        }
OUT["calibration"] = cal
OUT["bar2_delta_eps_le_0.05_at_eps0.8_f0.2"] = \
    cal["eps0.8_f0.2"]["delta_eps_for_sys0.010"] <= 0.05

# Total budget example: N=2000/bin, eps=0.8, alpha=0.01, f=0.2,
# delta_eps=0.03, delta_alpha=0.005
def total_sigma_f(N, f, eps, alpha, d_eps, d_alpha):
    p = f * eps + (1 - f) * alpha
    stat = math.sqrt(p * (1 - p) / N) / (eps - alpha)
    sys_e = f * d_eps / (eps - alpha)
    sys_a = (1 - f) * d_alpha / (eps - alpha)
    return {"stat": round(stat, 4), "sys_eps": round(sys_e, 4),
            "sys_alpha": round(sys_a, 4),
            "total": round(math.sqrt(stat**2 + sys_e**2 + sys_a**2), 4)}
OUT["budget_N2000_eps0.8"] = total_sigma_f(2000, 0.2, 0.8, 0.01, 0.03, 0.005)
OUT["budget_N10000_eps0.8_deltaeps0.08"] = total_sigma_f(10000, 0.2, 0.8, 0.01, 0.08, 0.005)
OUT["budget_N1000_eps0.6"] = total_sigma_f(1000, 0.2, 0.6, 0.02, 0.03, 0.005)

# --- 3. Vin median precision --------------------------------------------
sigma_ln = 0.6
meas_ln = 0.30
eff = math.sqrt(sigma_ln**2 + meas_ln**2)
n_det = math.ceil((1.2533 * eff / 0.12) ** 2)
n_det_nomeas = math.ceil((1.2533 * sigma_ln / 0.12) ** 2)
OUT["vin_median"] = {"n_det_needed": n_det, "n_det_no_meas_noise": n_det_nomeas,
                     "N_survey_at_f0.2_eps0.8": math.ceil(n_det / (0.2 * 0.8)),
                     "sigma_ln_at_ndet320": round(1.2533 * eff / math.sqrt(320), 4)}
OUT["bar3_ndet_le_100"] = n_det <= 100

# --- 4. Selection-bias MC ------------------------------------------------
rng = random.Random(6056)
MED, SLN, VIN50, WIDTH, N, F, REPS = 0.35, 0.6, 0.25, 0.35, 2000, 0.2, 400
def p_det(v, vin50=VIN50):
    return 1.0 / (1.0 + math.exp(-(math.log(v) - math.log(vin50)) / WIDTH))
def wmedian(pairs):
    pairs = sorted(pairs)
    tot = sum(w for _, w in pairs); acc = 0.0
    for v, w in pairs:
        acc += w
        if acc >= tot / 2:
            return v
    return pairs[-1][0]
naive, ipw, ipw_hi, ipw_lo, eps_real, ndet = [], [], [], [], [], []
for _ in range(REPS):
    det = []
    n_trip = 0
    for _ in range(N):
        if rng.random() < F:
            n_trip += 1
            v = math.exp(rng.gauss(math.log(MED), SLN))
            if rng.random() < p_det(v):
                det.append(v)
    naive.append(statistics.median(det))
    ipw.append(wmedian([(v, 1.0 / p_det(v)) for v in det]))
    ipw_hi.append(wmedian([(v, 1.0 / p_det(v, VIN50 * 1.2)) for v in det]))
    ipw_lo.append(wmedian([(v, 1.0 / p_det(v, VIN50 * 0.8)) for v in det]))
    eps_real.append(len(det) / n_trip); ndet.append(len(det))
def summ(xs):
    m = statistics.median(xs)
    return {"median_of_medians": round(m, 4),
            "bias_pct_vs_0.35": round(100 * (m / MED - 1), 2),
            "rep_sd_pct": round(100 * statistics.pstdev(xs) / MED, 2)}
OUT["selection_mc"] = {
    "mean_eps_realised": round(statistics.mean(eps_real), 4),
    "mean_n_det": round(statistics.mean(ndet), 1),
    "naive": summ(naive), "ipw_true_sel": summ(ipw),
    "ipw_vin50_plus20pct": summ(ipw_hi), "ipw_vin50_minus20pct": summ(ipw_lo)}
OUT["bar4_naive_bias_ge15_and_ipw_within6"] = (
    OUT["selection_mc"]["naive"]["bias_pct_vs_0.35"] >= 15 and
    abs(OUT["selection_mc"]["ipw_true_sel"]["bias_pct_vs_0.35"]) <= 6)

# --- 5. Channels + RV epochs ---------------------------------------------
ch = {"RV": 0.65, "astrometric": 0.55, "imaging": 0.35}
comb = 1 - math.prod(1 - e for e in ch.values())
OUT["channels"] = {"targets": ch, "combined_independent": round(comb, 4),
                   "combined_fully_correlated_lb": max(ch.values()),
                   "RV+astrometric_only": round(1 - (1 - .65) * (1 - .55), 4)}
OUT["rv_epoch_table_K0.5_5sigma"] = {
    str(n): round(0.5 * math.sqrt(n / 2) / 5, 3) for n in (3, 6, 12, 24)}

OUT["bars_pass"] = [OUT["bar1_N_le_1500_eps_ge_0.6"],
                    OUT["bar2_delta_eps_le_0.05_at_eps0.8_f0.2"],
                    OUT["bar3_ndet_le_100"],
                    OUT["bar4_naive_bias_ge15_and_ipw_within6"]]
print(json.dumps(OUT, indent=1, sort_keys=True))
with open("summary.json", "w") as fh:
    json.dump(OUT, fh, indent=1, sort_keys=True)
    fh.write("\n")
