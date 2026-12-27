# Crew 6010C — beta/r0 from action F, action profile rescore

**Grade: PARTIAL / NOT SOLVED by preregistered bar. Ledger untouched (84).**
`PREREG.md` (sha256 189dd5da…) written before scoring; correction appended
before report: canonical CF4 distances (Crew 103), first catalog-distance
run discarded for mismatching scoreboard. `crew6010c.py` + `run.log`.
Benchmark data are lab-seen: frozen-model rescore, **not blind/new data**.

## Derivation attempt

Action (6009A): F(y)=y−2√y+2ln(1+√y), μ(x)=x/(1+x), x=g/a0.
Spherical point mass, u=R/Ra0, Ra0=√(GMbar/a0), Vf⁴=GMbar·a0:
μ(g/a0)g=gN gives exactly

    Vv/Vf = f(u) = sqrt((sqrt(4+1/u²) − 1/u)/2),   V²=Vbar²+Vv²

with f∼√u (u→0) and f→1−1/(4u) (u→∞). Fitting shipped form
1−exp(−(u/k)^β) to f alone (no galaxy data, log-uniform u):

| u range | β_eff | k=r0/Ra0 | rms f | max\|Δf\| |
|---|---|---|---|---|
| 0.03–30 | 0.579 | 0.507 | 0.0140 | 0.0256 |
| **0.1–10** | **0.566** | **0.502** | 0.0147 | 0.0237 |
| 0.3–3 | 0.549 | 0.474 | 0.0076 | 0.0157 |
| 0.3–10 | 0.512 | 0.464 | 0.0120 | 0.0241 |

β_eff≈0.51–0.59 in every window, **not 0.887** (diff −0.321 primary;
bar was ±0.02). Local slope β(u)=dln[−ln(1−f)]/dlnu runs 0.55–0.64
(u≤0.3) falling to 0.21 (u=30): no window gives 0.887. k≈0.50 is a
clean number (r0≈Ra0/2) but at the wrong β.
r0 from F is exactly k√(GMbar/a0): no RHI/Rdisk/gasfrac dependence,
so gas-law coefficients (0.682/0.157/−0.318) are **not derived**.
SPARC: median gas r0 4.445 kpc vs median kRa0 1.368 kpc, ratio 2.98
(IQR 0.226 dex); corr(log r0_gas, log Ra0)=0.967 but regression slope
0.716≠0.5, resid 0.089 dex — correlated scaling, different law.

## Frozen rescore (CF4, SA-v3, median/mean %)

Action algebraic V=Vbar√ν, ν=½+√(¼+a0/gN) is **mathematically identical
to simple-ν MOND** (script identity check 0.0) — known-form credit;
it is the exact spherical action relation applied point-wise, not a
disk nonlinear-Poisson solution (not computed here).

| set | shipped β.887 gas | action algebraic | action vortex f(u) | action effective β.566 | zero-knob | RAR |
|---|---|---|---|---|---|---|
| SPARC 171 | 11.85/18.27 | 11.83/19.21 | 14.38/24.31 | 14.55/24.66 | 11.08/18.24 | 11.75/19.99 |
| OOS 1700 | 16.08/25.48 | 16.23/26.85 | 17.22/30.82 | 16.91/30.61 | 15.63/25.76 | 16.53/27.49 |
| Apertif 333 | 13.55/28.02 | 13.79/29.32 | 13.74/30.25 | 13.89/30.30 | 13.62/28.20 | 14.15/30.32 |
| WALLABY 188 | 16.13/25.88 | 15.41/24.33 | 14.41/24.86 | 13.89/24.87 | 16.33/25.57 | 14.36/24.28 |
| pooled 2392 entries | 15.50/25.35 | 15.63/26.45 | 16.47/29.81 | 16.16/29.69 | 15.15/25.55 | 15.84/27.10 |

Worst per-galaxy medians are huge for every model (723–785%, driven
by near-zero Vobs points); mean is the honest second bar and action
forms lose it everywhere except WALLABY. WALLABY dual-bar loss of
shipped law stands; action/MOND forms win WALLABY, as already known.
Shipped β=0.9 scores essentially identical to β=0.887 (pooled
15.51/25.37). Canonical numbers reproduced exactly (SPARC gas
11.85/18.27, OOS 16.08/25.48), validating the pipeline.

## Verdict / upgrade

F as written does **not** derive β=0.887 or gas-law r0; its intrinsic
turn-on is β_eff≈0.57, r0≈Ra0/2, and forcing that profile into the
vortex decomposition scores worse than shipped. The algebraic action
relation scores near shipped on median, worse on mean — it is
simple-ν MOND, not a new CPQR profile win. β/r0 remain effective
settings in the action (6009A gap stands, now quantified).
Upgrade: (1) find F/μ family whose f(u) has β_eff=0.887 without
fitting galaxy data (state what crystal premise selects it), or
(2) solve true disk nonlinear Poisson for F and rescore — algebraic
point-wise application may misstate the disk profile; or (3) accept
β/r0 as named effective settings beside a0.
