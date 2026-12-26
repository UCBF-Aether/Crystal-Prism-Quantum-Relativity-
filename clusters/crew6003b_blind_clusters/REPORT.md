# Crew 6003B — Blind/holdout uniform lensing cluster sample: screened vs MOND×2

**Grade: PARTIAL / NOT SOLVED. Ledger untouched (84).**
Script `crew6003b.py`, `run.log` (rerun identical), bar/model in
`PREREG.md` frozen before extracting holdout values.

## Blindness, stated plainly
Amplitude leg is a **holdout**, not double-blind: 12 clusters new to CPQR
scoring (none in the 5999B/6001A/6002B seven), model and bar frozen in
PREREG first, same agent extracted values. Offset leg is **seen**
(replication of the prior 6) — no uniform catalog with lensing-peak +
gas + galaxy separations *and* M500/fgas was located, so no blind offset
claim is made. Anyone quoting this as a fully blind test is overclaiming.

## Uniform amplitude sample
Corasaniti, Sereno & Ettori 2021, ApJ 911, 82 (VizieR J/ApJ/911/82):
table1 weak-lensing M500c × table2 fgas(r500) intersection = 12 clusters
(RX-J1347.5-1145 … RXC-J0232.2-4420, z=0.091–0.890, M500=4.4–22.2e14 Msun).
Uniform definitions throughout: obs boost = 1/(fgas+fstar),
fstar=0.015 for every cluster (named assumption), R500 from
M500=500·rho_c(z)·(4pi/3)R500^3 (flat LCDM H0=70, Om=0.3). Frozen screened
model exactly as 6002B d=1: N_eff=max(1,R500/Ra0), Ra0=sqrt(G·Mbar/a0),
N_eff range 2.35–4.77. MOND simple-nu as 5999B; MOND×2 = 1+2(nu−1).
No per-cluster tuning, no exclusions in primary score.

## Amplitude scores, n=12, median/mean/worst |pred−obs|/obs %
| model | median | mean | worst |
|---|---|---|---|
| baryons only | 85.3 | 85.5 | 94.5 |
| single vortex | 36.0 | 40.5 | 73.9 |
| two-component (6001A) | 22.9 | 28.4 | 66.2 |
| **screened d=1 (primary)** | **11.8** | **16.6** | **56.2** |
| MOND simple-nu | 42.9 | 47.1 | 76.5 |
| **MOND excess ×2 control** | **9.9** | **13.1** | **58.5** |

Screened signed errors −2% to −56%: **all 12 underpredicted** — the
one-signed shortfall 6002B mostly closed on the seen seven is back on
holdout. Screened beats MOND×2 on only 4/12 clusters. Worst case both
models is CL-J1226.9+3332 (fgas=0.040 at z=0.89, obs boost 18.2; screened
7.97, MOND×2 7.55) — kept in primary, per prereg. Excluding it
(sensitivity only): screened 10.0/13.0/37.0 vs MOND×2 9.8/9.0/32.5,
MOND×2 still ahead. fstar sensitivity: 0.010 → screened 16.7/21.7/60.1
vs MOND×2 8.4/13.5/60.5; 0.020 → screened 7.5/12.6/53.0 vs MOND×2
9.4/13.1/56.6. So the ranking flips with the uniform-fstar assumption —
measured per-cluster fstar is required before any win claim; at the
preregistered 0.015, MOND×2 wins median and mean.

Bar verdict: screened median 11.8 ≤ 15 passes; mean 16.6 > 15 and
worst 56.2 > 25 fail; does not beat MOND×2. **Amplitude bar missed.**
Holdout median (11.8%) does replicate the seen-sample median (12.4%)
closely — the screened amplitude scale is not a seen-sample fluke — but
mean/worst and the control comparison do not support SOLVED.

## Offset replication, n=6 seen (diagnostic, not blind)
Frozen 6001A peak model, sigma_gas=R500/2, sigma_star=R500/5; screened
variant multiplies stellar amplitude by sqrt(N_eff).
- Two-comp, A520 Jee branch (obs peak at gas): 7.8/160.6/923.5%,
  raw median 24 kpc, worst 462 kpc. Excl. A520: 5.9/8.0/15.8%.
  Clowe branch (obs at galaxies): 6.8/8.0/15.8%.
- Screened, Jee: 9.8/167.3/957.0%, raw med 25, worst 478 kpc.
  Excl. A520: 6.9/9.3/20.4%. Clowe: 5.6/8.5/20.4%.
Screening does not improve offset (slightly worse excl. A520); peak
position is concentration-driven, amplitude rescaling barely moves it.
Offset bar (median≤15, mean≤20 incl. A520 Jee) missed on mean, as before;
passes only excl. A520 or on Clowe branch. A520 counterexample stands.

## Verdict / upgrade
Uniform holdout confirms screened median amplitude ~12% with zero fitted
parameters, and confirms MOND×2 generic control still beats it at frozen
inputs, with all-underprediction and a low-fgas worst case. Clusters
remain NOT SOLVED; WALLABY dual-bar galaxy loss unchanged. Upgrade:
(1) measured per-cluster fstar + fgas errors in a uniform lensing sample
(fstar assumption currently decides the ranking), (2) derive R_a0
coherence/cell dimension from vortex field equation, (3) a true blind
offset catalog (uniform lensing peak/gas/galaxy separations) scored once,
(4) explain CL-J1226-class low-fgas systems or show fgas systematics —
without per-cluster tuning.
