# Crew 6055 — Sharpgate blind sample assembly: PARTIAL (design bars not met)

**Grade: PARTIAL assembly / NOT SOLVED. Ledger 84 untouched. Nothing scored.**
Preregistration `PREREG.md` sha256
`6d2eb90087353dd5f3763dcfe1298b4938fb64605cd2257db85d7650640dd515`,
frozen 2026-12-27 before table extraction. Assembly/audit only: no SGD/GD/B
q, A, or loglik was computed, so the sample stays blind for a later
one-shot score. Script `crew6055.py` (stdlib only), rerun byte-identical.
Assembled sample sha256 (sample.json):
`6c6b1f0aa19f79dbfc2d600b982c2a025c58859dfcaa2897462a2e1f9002e67e`.

## What was assembled

Against the Crew 6052 frozen design (direct weak-lensing M500, Mgas inside
the same r500, unseen vs Crews 6038/6039/6043, n>=90 with groups>=40,
transition>=35, clusters>=15, median sig_lnM<=0.40):

- **Okabe+2025** (arXiv:2503.09952), 78 eRASS1 clusters with individual
  HSC-SSP weak-lensing masses, no X-ray prior: 3 misassociated excluded,
  3 with no measurable mass (dash/upper-limit rows), 2 whose eRASS1 gas
  entry has no tabulated Mgas500, leaving **70 assembled** (8 of them
  poor-NFW-fit, flagged in the sample; excluding them leaves 73 total).
  Gas joined by exact J-name to Bulbul+2024 eRASS1 catalogue
  (VizieR J/A+A/685/A106/emain, 12,247 rows).
- **Herbonnet+2020 MENeaCS** (arXiv:1912.04414), 48 nearby clusters, CCCP
  half excluded as seen in Crew 6039: only **11 assembled** — 37 have no
  eRASS1 gas match within 5 arcmin (eRASS1 covers the western Galactic
  hemisphere; most MENeaCS fields fall outside or below its catalogue).
- **Umetsu+2026 AMALGAM** (arXiv:2606.24142), 41 CHEX-MATE Planck clusters
  with direct WL M500 (direct table values only, never the SZ-WL posterior):
  **gas-join-blocked, 0 assembled.** No public per-cluster CHEX-MATE
  Mgas(<r500) table was located (Bartalucci+2023 publishes profiles, not a
  gas-mass table), and the preregistration forbids substituting proxy or
  scaling-relation gas masses.

Total assembled: **n=81**, bins by observed WL M14: **groups 7,
transition 31, clusters 43**.

## Bar audit (Crew 6052 design)

| Leg | Requirement | Assembled | Verdict |
|---|---|---|---|
| n | >=90 | 81 | FAIL (short 9) |
| groups M14<1 | >=40 | 7 | FAIL (short 33) |
| transition 1-3 | >=35 | 31 | FAIL (short 4) |
| clusters >=3 | >=15 | 43 | PASS |
| median sig_lnM | <=0.40 | 0.496 | FAIL |
| direct WL only | clean | clean | PASS |
| same-aperture median ratio | [0.9, 1.1] | 1.028 (IQR 0.909-1.183) | PASS |
| unseen | clean | 0 seen/dedupe hits | PASS |
| gas errors tabulated | needed by 6052 estimator | absent in VizieR emain | FAIL |

Median sig_lnM by pool: Okabe 0.516, MENeaCS 0.429. The aperture leg is
the pleasant surprise: the eROCOP R500 inside which Mgas500 is tabulated
sits at a median 1.028x the WL r500, so the gas aperture is not the
problem. Audit fgas median 0.089, 15/81 above the cosmic 0.157 (noisy WL
denominators, as in Crew 6043). One Okabe gas match carries dz>0.05,
flagged in the sample.

## Why the design cannot be met from today's public catalogues

The binding constraint is groups. Direct per-cluster weak-lensing masses
below 1e14 Msun with a tabulated gas mass inside the same aperture barely
exist in public tables: lensing surveys publish individual masses for
massive clusters, and group-scale samples (HSC-XXL, eFEDS, eRASS1
population analyses) publish count-rate or richness masses calibrated by
lensing, which the frozen design correctly rejects as proxies. The
assembled pool is cluster-heavy (43 clusters vs 7 groups) and noisier than
the design noise (median sig_lnM 0.496 vs 0.40), so even scoring this
sample under the frozen estimator would run in the regime Crew 6052's
simulations showed degrades coverage.

## Honest next doors (each needs its own preregistration)

1. Score this frozen n=81 sample once under the Crew 6052 estimator as a
   PARTIAL-ceiling test, with the design shortfalls declared in advance —
   the gate's group leg would rest on 7 systems, so a pass could not
   confirm the sharper gate at group scale.
2. Wait for / assemble from a group-scale direct-WL release (e.g. future
   HSC-SSP or DES individual group lensing masses joined to eRASS gas),
   keeping the frozen design intact.
3. Re-preregister a revised design (fewer groups, relaxed sig_lnM with
   revalidated simulations) before looking at any scores — never retune
   the design on this assembled sample after scoring it.

WALLABY loss stands. Clusters and the sharper gate remain NOT SOLVED.
