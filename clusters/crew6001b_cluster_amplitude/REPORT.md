# Crew 6001B — Cluster amplitude factor

**Grade: PARTIAL diagnostic / NOT SOLVED. Ledger untouched (84).**
Preregistered candidates/bars in `PREREG.md` (written before scoring),
script `crew6001b.py`, `run.log`. Sample/inputs identical to Crew 5999B
(7 merging clusters, heterogeneous apertures/mass definitions flagged).

## What the missing factor actually is
Two different shortfalls were being conflated:
- Bullet *profile* (5999A): Meff/Mlens 0.23–0.38 at R=1000 kpc, factor ~3,
  but that includes finite-r0 turn-on suppression, (1−exp(−(R/r0)^β))².
- Sample *asymptotic amplitude* (5999B, turn-on=1 envelope): needed excess
  factor (obs−1)/(vortex−1) per cluster = 1.39–1.95, **median 1.77,
  mean 1.71**. Not 3. Identity checked: vortex excess = sqrt(a0/gbar)
  exact, so factor 1.77 via a0 alone needs a0_eff = 3.13·a0 — no CPQR
  source (local/cosmic a0 ratio is only 1.09). Saturation cap V=234 km/s
  is wrong-signed: cluster Vf = 912–1571 km/s, a cap lowers amplitude.

## Frozen candidates scored (median/mean/worst %)
| candidate | factor | median | mean | worst |
|---|---|---|---|---|
| C0 baseline | 1 | 37.2 | 34.7 | 43.3 |
| C6 √2 merger superposition | 1.414 | 17.2 | 14.4 | 24.0 |
| C2 π/2 projection | 1.571 | 9.6 | 9.5 | 16.8 |
| C5 √3 quadrature | 1.732 | 9.1 | 8.5 | 18.2 |
| C1 κ=2 clock+ruler lensing | 2 | 11.2 | 15.0 | 32.6 |
| C3 κ·π/2 | π | 66.5 | 71.8 | 94.0 |
| C4 ×3 dimensions | 3 | 59.7 | 64.8 | 86.4 |
| MOND baseline | — | 43.9 | 41.9 | 48.4 |
| **MOND excess ×2 control** | 2 | **6.4** | **7.5** | **12.1** |

Excluding aperture-mismatched A2744: C5 8.1/6.9/10.3, C1 10.2/12.1/25.2.

## Honest verdict
Preregistered SOLVED bar failed on three counts: (1) no candidate beats
the MOND×2 control — the factor is generic lensing-vs-dynamics bookkeeping,
not CPQR-specific evidence; (2) κ=2 is conditional on P-frame-dyn
(5994A/5998), not derived; √3/π/2 have no derived mechanism here, and
with 7 preregistered candidates spanning the needed 1.39–1.95 range,
a good score is weak evidence (menu effect disclosed); (3) offset
(5999C/6000B) untouched, and sample Mtot mixes lensing/hydrostatic/sim
definitions so a lensing-only factor does not cleanly apply per row.
×3 and ×π are excluded on the sample; they only looked right on the
turn-on-suppressed Bullet profile.
Real advance: amplitude gap is a clean factor ~1.77 in excess
(a0_eff≈3.13 a0 equivalent), and κ=2 lensing bookkeeping is the only
candidate with a CPQR derivation path — conditional. Upgrade: uniform
lensing-only sample (same aperture, lensing masses only) scored blind
with κ=2 frozen vs MOND×2, plus derived turn-on/r0 for profiles.
WALLABY dual-bar galaxy loss stands (5999B); clusters remain NOT SOLVED.
