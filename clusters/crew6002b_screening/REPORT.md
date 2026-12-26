# Crew 6002B — Per-galaxy unmerging screening limit

**Grade: PARTIAL (strong) / NOT SOLVED. Ledger untouched (84).**
Script `crew6002b.py`, `run.log`, `PREREG.md`. Inputs identical to
5999B/6000B/6001A (7 merging clusters, heterogeneous, diagnostic).
Disclosure: candidate family was explored in analysis before final
scoring — not a blind test. No parameter fitted to sample.

## Screening limit derived (structure, one named assumption)
Uncapped per-galaxy unmerging is excluded catastrophically: stellar
excess sqrt(N_gal M_star) with N_gal=M_star/1e11 Msun gives amplitude
median/mean/worst 171/238/687% — overshoot by factors, as 6001A warned.
Screening: discrete vortex components separated by less than the
coherence length R_a0 = sqrt(G Mbar/a0) (radius where baryonic
g = a0) merge into one coherent vortex; separated by more, they are
independent. A cluster's stellar component therefore counts as
N_eff = max(1, R500/R_a0) coherent cells (range 2.15–4.67 on sample),
gas stays one diffuse component. Excess ∝ sqrt(M_gas)+sqrt(N_eff M_star)
in sqrt-mass units. Factor-of-2 ambiguity (radius vs diameter cells)
and linear-vs-area-vs-volume cell counting are NOT derived from a field
equation — R_a0 coherence is the named assumption. d=2,3 variants scored
and disclosed below; d=1 is primary only by the preregistered choice.

## Scores, cluster amplitude n=7, median/mean/worst %
| model | median | mean | worst |
|---|---|---|---|
| single vortex | 37.2 | 34.7 | 43.3 |
| two-component (6001A) | 24.0 | 20.8 | 30.9 |
| **screened d=1 (primary)** | **12.4** | **11.5** | **15.4** |
| screened d=2 | 12.8 | 18.9 | 49.0 |
| screened d=3 | 49.1 | 67.7 | 131.9 |
| uncapped per-galaxy | 171.4 | 238.2 | 686.9 |
| MOND (6001B) | 43.9 | 41.9 | 48.4 |
| MOND excess ×2 control | 6.4 | 7.5 | 12.1 |

Signed d=1 errors −15% to +8%: systematic underprediction mostly closed,
no longer one-signed. Excl. aperture-mismatched A2744: 13.1/12.0/15.4%.
Numeric prereg bar (≤15/≤15/≤25) passes; SOLVED still withheld because
(1) coherence-length/cell-dimension not derived from field equation,
(2) MOND×2 generic control still beats it, (3) exploration-before-scoring
menu effect, (4) heterogeneous sample definitions.

## Galaxy leg
Criterion is component separation, not extent: star/gas in a disk are
co-spatial (separation ~0 << R_a0=1–20 kpc for Mbar 1e9–3e11 Msun), so
merged, Vf^4=G Mbar a0 exact, added BTFR error 0%. Note extent/R_a0>1
for typical disks — an extent-based criterion would wrongly split
galaxies; separation-based is required and stated. WALLABY dual-bar
loss unchanged. Offset peak mechanism unchanged from 6001A
(excl. A520 5.9/8.0/15.8%; A520 counterexample stands).

## Verdict / upgrade
24% gap closed to ~12% median with zero fitted parameters and a
physically named screening scale — strongest cluster amplitude yet
inside CPQR premises. Upgrade to SOLVED needs: derive R_a0 coherence
+ linear cell counting (or correct dimension) from vortex field
equation, then blind score on uniform lensing-only sample vs MOND×2.
