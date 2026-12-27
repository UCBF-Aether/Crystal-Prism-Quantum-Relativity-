# Crew 6006A — Frozen combined model, weak-lensing-calibrated z-spanning sample

**Grade: PARTIAL / NOT SOLVED — preregistered bar FAILED. Ledger untouched (84).**
Files: `PREREG.md` sha256 `c1ea666d13b53c6aafcbf4e1c151f250f4c7eebc17cdc428895af226073eb799`
(hashed before extraction), `crew6006a.py`, `run.log`.

## Sample and disclosed deviation
XXL-100-GC, Eckert+2016 (XXL XIII) Table A.1, first 20 clusters sorted by name
(XLSSC001–061), z=0.054–1.050, none in seen merging 7 / 6003B 12 / 6005A X-COP 10.
Deviation: masses are WL-calibrated M–T estimates (M500,MT via Mgas/fgas from
table), not direct per-cluster weak-lensing M500 as prereg wording intended;
no uniform direct-WL+fgas catalog with new clusters was located (Corasaniti2021
WL∩fgas intersection is exactly the seen 12). Low-mass groups included
(M500 down to 0.17e14), fgas as low as 0.010, large table errors not propagated.

## Scores median/mean/worst % (scored once)
| model | median | mean | worst |
|---|---|---|---|
| combined frozen | 28.9 | 31.1 | 101.5 |
| MOND×2 same-mech | 37.4 | 39.2 | 104.8 |
| combined measured-fstar sensitivity | 30.2 | 34.1 | 140.1 |

Bar (≤15/≤15/≤25 + beat control) FAILED on all three error legs.
Combined beats control median+mean and on 20/20 clusters frozen.
All 20 signed errors positive (+8.9% to +101.5%): systematic overprediction,
opposite the seen weak-lensing sample underprediction. Reservoir floor
fg_src≥0.138 is the prime suspect at low measured fgas (groups), plus
WL-calibrated M–T mass scale vs direct WL.

## Verdict / upgrade
Combined stack does NOT generalize to low-mass/low-fgas XXL groups at frozen
form. Next: direct-WL uniform sample at cluster masses (M500≳3e14) spanning z,
or derive reservoir kernel suppression at low fgas/group scale before any
refit; do not tune on this sample and rescore it as blind. WALLABY loss unchanged.
