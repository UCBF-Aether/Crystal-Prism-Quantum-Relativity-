# Crew 6011B — Gauge+thermo bridges derive sharper F (β=0.887, screening)

**Grade: PARTIAL (candidate exponent found) / NOT SOLVED by preregistered bar.
Ledger untouched (84).** `PREREG.md` (with exploration disclosure),
`crew6011b.py`, `run.log`, rerun identical.
Bridges cited by step: gauge REPORT steps 6–8 (12 generators; photon 2
polarizations in unbroken Cartan; α a setting, chain unchanged for
α⁻¹=137/100/200); thermo REPORT steps 2,6,7,9 (DOS g(ω)∝ω², 3 acoustic
branches; Boltzmann freeze-out exp(−E/kT); phonon/photon u ratio exactly
1.5; Debye cutoff). Prior: 6010B (μ1 Solar δg→a0, Q2 16σ excess, μ_n
sharpness tradeoff), 6010C (μ1 β_eff=0.566, bar ±0.02, r0≈Ra0/2).

## Candidates from bridge steps (script-checked, u=0.1–10 profile fit)

| candidate | bridge source | β_eff | k=r0/Ra0 | rms | δg Earth | L_e | Q2 est |
|---|---|---|---|---|---|---|---|
| μ1 (6009) | — | 0.566 | 0.502 | 0.015 | 1.0e-10 | 0.354 | 3.1e-26 |
| μ_exp=1−e^{−x} | thermo 6 freeze-out | 1.541 | 1.258 | 0.070 | ~0 | 0.352 | — |
| μ2 | gauge 7 (2 pol) / thermo 2 (ω²) | 1.082 | 1.529 | 0.045 | ~0 | 0.232 | 1.8e-26 |
| μ3 | thermo 2/7 (3 branches, Cv∝T³) | 1.395 | 1.763 | 0.056 | ~0 | 0.142 | 1.2e-26 |
| μ_{3/2} | thermo 7 (u ratio 1.5) | 0.852 | 1.207 | 0.034 | 9.2e-15 | 0.289 | 2.2e-26 |
| μ_{π/2} | exploratory (π in DOS/gauge) | **0.889** | 1.269 | 0.036 | 2.5e-15 | 0.281 | 2.2e-26 |
| ⅕μ1+⅘μ_exp | exploratory (5 modes=3+2) | **0.889** | 1.157 | 0.034 | 2.1e-11 | 0.352 | μ1-like |
| μ20 | BN Solar-safe (6010B) | 2.189 | 1.893 | 0.079 | ~0 | 0.000 | 1.7e-27 |

μ_n(x)=x/(1+x^n)^{1/n}, F(y)=∫μ_n(√y)dy (deep F~(2/3)y^{3/2} BTFR exact,
large F~y); F_exp=y−2+2(1+√y)e^{−√y} verified. Q2 est = BN2011 anchors
(6010B) log-log interpolated in n, scaled (a0/1.2e-10)^{3/2} — order
estimate, not a BN recompute. Park2026 Q2=(1.6±1.8)e-27, 2σ upper 5.2e-27.

## What bridges earn / do not earn

- **Earn:** sharper F families with named bridge motivation; Solar *tail*
  screening fixed by any n>1 (δg Earth 1e-10 → ≤1e-14 for μ_{3/2}, μ_{π/2});
  β_eff rises monotonically with n, crossing 0.887 at n≈1.57.
- **Do not earn derivation:** bridge counts give n=2 (β=1.082, +0.195) and
  n=3 (β=1.395) — overshoot; thermo ratio 3/2 gives β=0.852 (−0.035,
  outside ±0.02 bar). n=π/2 hits β=0.889 (+0.0017) and the ⅕-mixture hits
  identically, but both were selected after seeing the crossing
  (PREREG disclosure). Census: 2/14 bridge-number menu entries hit
  ±0.02 (π/2, 8/5); random log-uniform n∈[1,3] hits 4.6%. π naming from
  DOS coefficient 1/(2π²) or gauge α=e²/4π is not a derivation of the
  exponent. Formally: gauge step 8 (α value free, chain unchanged) and
  thermo kB/ħ settings rescale x, never fix n; countermodels n=3/2, π/2,
  2, 3 all satisfy every bridge step — **n is a new named setting**
  (P-exponent), underdetermination relative to bridge premises.
- **Q2/EFE still fails:** β-matching n≈1.57 has L_e=0.28, Q2 est
  2.2e-26 ≈ 4.2× Park 2σ upper (~11σ excess). Tail screening ≠ EFE
  screening; only n~20 passes Q2, at β_eff=2.19. Within universal μ(x),
  β=0.887 and Q2-safe are mutually exclusive in this family — the
  6010B tradeoff, now quantified at the β point. Mixture keeps μ1 tail
  (δg=2.1e-11, L_e=0.352): worse.
- **Profile shape:** β number matches but rms 0.036 vs μ1's 0.015 and
  k=1.27Ra0 (vs 6010C gas-law r0 median ≈2.98×0.5Ra0): β alone is not
  the shipped profile; gas-law r0 dependence still underived.

## Galaxy diagnostic (pure, CF4, cosmic a0, lab-seen — not blind)

Median/mean %: SPARC gaslaw 11.92/18.30, μ_{π/2} 11.37/18.46,
μ_{3/2} 11.32/18.45, μ_exp 11.17/18.56, mix 10.80/18.53;
OOS gaslaw 16.10/25.50, μ_{π/2} 15.75/25.31, μ_exp 15.45/25.26;
WALLABY gaslaw 16.15/25.88, μ_{π/2} 17.41/25.31, μ_exp 16.53/24.96.
Sharper μ improves SPARC/OOS median+mean vs μ1 (11.83/19.21, 16.23/26.85)
and shipped, worsens WALLABY median — shipped WALLABY dual-bar loss
stands, no per-set law swapping. Algebraic relation scored, not disk PDE.

## Verdict / upgrade

PARTIAL, ledger 84. Bar failed on derivation (post-hoc n) and Q2.
Upgrade: (1) derive n=π/2 (or 3/2 with β bar revised by Cory, not us)
from an actual DOS/free-energy integral, not coefficient naming;
(2) environment-dependent Debye-type screening sector (thermo step 9 +
gauge α) suppressing EFE Q2 by ≥4.2× (to bound) / 13.5× (to central)
in Solar environment while keeping galaxy β — named premise P-Debye
until constructed, galaxy/cluster legs rescored; (3) exact BN Q2
recompute for μ_{π/2} and disk nonlinear-Poisson profile. Until then
β=0.887 remains an effective setting with a candidate exponent address.
