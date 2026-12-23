#!/usr/bin/env python3
"""Crew 5946 Hooke's law. Prereg: crew5946_prereg.md (bars before compute)."""
import json, math, random, statistics

C44 = 4.6205e34          # Pa, given
c = 299792458.0; hbar = 1.054571817e-34; G = 6.67430e-11
MeV = 1.602176634e-13    # J per MeV
masses = {"e": 0.510999, "mu": 105.658, "tau": 1776.86, "p": 938.272}
targets = {"mu/e": 206.768, "tau/e": 3477.44, "p/e": 1836.15, "1/alpha": 137.036}
a_vals = {"sqrt(pi)fm": math.sqrt(math.pi)*1e-15,
          "sqrt(3pi/5)fm": math.sqrt(3*math.pi/5)*1e-15}
out = {"crew": 5946, "C44_Pa": C44}

# T1 phonon/Einstein mass, rho from c_s = c
rho = C44 / c**2
out["T1_rho_kg_m3"] = rho
for name, a in a_vals.items():
    k = C44 * a; m_cell = rho * a**3
    omega = math.sqrt(k / m_cell); E = hbar * omega / MeV
    out[f"T1_{name}"] = {
        "a_m": a, "k_cell_N_per_m": k, "m_cell_kg": m_cell,
        "m_cell_over_mp": m_cell / (masses["p"]*MeV/c**2),
        "omega_E_rad_s": omega, "omega_over_c_over_a": omega/(c/a),
        "E_MeV": E, "E_over_e": E/masses["e"], "E_over_mu": E/masses["mu"],
        "E_over_p": E/masses["p"],
        "C44_cancel_check_omega_times_a_over_c": omega*a/c}
    # T3 strain-energy displacements, T5/T6 alpha + Lindemann
    xzp = math.sqrt(hbar/(2*m_cell*omega))
    out[f"T3_{name}_x_over_a"] = {
        p: math.sqrt(2*m*MeV/k)/a for p, m in masses.items()}
    alpha_a = hbar*c/(C44*a**4); alpha_b = (xzp/a)**2
    out[f"T5_T6_{name}"] = {
        "x_zp_over_a": xzp/a, "quartic_corr_scale_(xzp/a)^2": alpha_b,
        "alpha_a_hbarc_over_C44a4": alpha_a, "1/alpha_a": 1/alpha_a,
        "alpha_b_(xzp/a)^2": alpha_b, "1/alpha_b": 1/alpha_b,
        "alpha_c_sqrt_alpha_a_rhyme_only": math.sqrt(alpha_a),
        "1/alpha_c": 1/math.sqrt(alpha_a),
        "alpha_target": 1/targets["1/alpha"]}

# T2 generation spring ratios, three readings
out["T2_required_k_ratios"] = {}
for pair in ["mu/e", "tau/e"]:
    r = targets[pair]
    out["T2_required_k_ratios"][pair] = {
        "mass_ratio": r, "i_fixed_mosc_r^2": r**2,
        "ii_selfconsistent_r^3": r**3, "iii_fixed_x_r": r,
        "eligible_max": 10}
# T2(ii) absolute k implied by each mass: m=(hbar^2 k/c^4)^(1/3)
k_cell = C44 * a_vals["sqrt(pi)fm"]
out["T2ii_implied_k_N_per_m"] = {
    p: (m*MeV/c**2)**3 * c**4 / hbar**2 for p, m in masses.items()}
out["T2ii_implied_k_over_kcell"] = {
    p: v/k_cell for p, v in out["T2ii_implied_k_N_per_m"].items()}
# self-consistent mass from k_cell itself
m_sc = (hbar**2 * k_cell / c**4)**(1/3)
out["T2ii_selfconsistent_mass_from_kcell_MeV"] = m_sc*c**2/MeV

# T4 Hooke on S^7: direction-blind?
rng = random.Random(5946); N = 20000; vals = []
for _ in range(N):
    g = [rng.gauss(0, 1) for _ in range(8)]
    n = math.sqrt(sum(x*x for x in g)); g = [x/n for x in g]
    vals.append(0.5*sum(x*x for x in g))   # k=1 units
out["T4_hooke_on_S7"] = {"N": N, "mean_V_k1": statistics.mean(vals),
    "std_V": statistics.pstdev(vals),
    "hessian_eigenvalues_k_units": [1.0]*8,
    "pure_hooke_k_pos_min": "g=0 unique, no condensation, no selection"}

# verdict vs prereg bars
hits = []
E = out["T1_sqrt(pi)fm"]["E_MeV"]
for p, m in masses.items():
    if abs(E/m - 1) <= 0.01: hits.append(f"T1 E vs {p}")
for name in a_vals:
    d = out[f"T5_T6_{name}"]
    for key in ["alpha_a_hbarc_over_C44a4", "alpha_b_(xzp/a)^2"]:
        if abs(d[key]/d["alpha_target"] - 1) <= 0.001: hits.append(f"T5 {key} {name}")
gen_ok = all(v["iii_fixed_x_r"] <= 10 for v in out["T2_required_k_ratios"].values())
out["generation_springs_eligible_any_reading"] = gen_ok
out["hits_within_bars"] = hits
out["verdict"] = "SOLVED" if hits and gen_ok else ("PARTIAL" if hits else "NOT SOLVED")
out["ledger"] = "84 unchanged (reported, not edited)"
print(json.dumps(out, indent=1))
with open(__file__.replace("_check.py", "_summary.json"), "w") as f:
    json.dump(out, f, indent=1)
