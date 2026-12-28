# Crew 6055 — Sharpgate blind sample assembly (PARTIAL, unscored)

Assembly/audit of a blind cluster sample against the Crew 6052 frozen
sharper-gate design. Nothing was scored; see REPORT.md for the bar audit.

## Reproduce

Python 3.10+ standard library only:

    python3 crew6055.py

Outputs `sample.json`, `sample.csv`, `summary.json`; rerun is
byte-identical. Inputs live in `data/` (not pushed: arXiv source tarballs
and the full eRASS1 catalogue):

- Okabe+2025, arXiv:2503.09952 (individual HSC-SSP WL masses, eRASS1)
- Umetsu+2026 AMALGAM, arXiv:2606.24142 (direct WL masses; gas-join-blocked)
- Herbonnet+2020, arXiv:1912.04414 (MENeaCS half only)
- Bulbul+2024 eRASS1 catalogue, VizieR J/A+A/685/A106/emain
  (Mgas500 inside eROCOP R500; no gas-mass error columns tabulated)

Result: n=81 assembled (groups 7 / transition 31 / clusters 43), median
sig_lnM 0.496, median gas-aperture ratio 1.028. Design bars for n, groups,
transition, sig_lnM, and gas errors fail; clusters, direct-WL,
same-aperture, and unseen legs pass. Grade PARTIAL, ledger untouched,
clusters/gate NOT SOLVED.
