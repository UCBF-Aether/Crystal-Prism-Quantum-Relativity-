# Crew 6008B — frozen model B blind direct-WL score

**Grade: PARTIAL (strong, preregistered bar PASS) / NOT SOLVED.
Ledger untouched (84).**
`PREREG.md` sha256
`e65c9f30511432ba191992f7ee565c0dffc0d77d46b1d926df3e2d9d5ff9acc1`,
hashed before Table 2 extraction/scoring. `crew6008b.py`, `run.log`,
rerun identical.

## Frozen model
Model B (6007A) unchanged: screened d=1, a0(z)=a0·E(z), fs=0.01875,
**w(M,fgas)=0.31·min(1,(fgas+fs)/0.157)**,
fg_src=fgas+w·max(0,0.157−fs−fgas). Control: same-mechanism MOND×2,
identical w/fs/a0(z)/inputs. Scored once, no tuning.

## Sample
Mulroy et al. 2019 LoCuSS (MNRAS 484, 60), 41 clusters
0.15<z<0.30, Table 1 direct Subaru weak-lensing M500
(Okabe & Smith 2016), Table 2 Mgas(<r500,WL), fgas=Mgas/MWL.
Excluded seen overlap Abell0209/0773/1689/1763 → **n=37 new**,
M500 2.07–11.52×10¹⁴ M☉, fgas 0.076–0.200, w 0.187–0.310.
Disclosed deviations: Table 1 glimpsed during catalog search (no fgas
extracted, no scores before hash); same-agent extraction, holdout not
double-blind; **no true groups** — no uniform direct-WL individual
group+fgas catalog located, lowest mass 2.07×10¹⁴ (transition scale,
6007C M_trans≈3.4×10¹⁴), so group leg remains untested blind.

## Scores median/mean/worst % abs error
| sample | screened B | MOND×2 control | signed med | wins |
|---|---|---|---|---|
| all n=37 | **8.2/8.9/31.7** | 14.2/14.4/44.6 | +3.2 | 27/37 |
| M<3×10¹⁴ n=1 | 31.7 | 44.6 | +31.7 | 1/1 |
| 3–8×10¹⁴ n=26 | 7.2/8.1/27.5 | 15.0/15.6/43.4 | +7.2 | 23/26 |
| ≥8×10¹⁴ n=10 | 9.1/8.8/16.6 | **5.5/8.1/23.9** | −8.1 | 3/10 |

**Bar PASS:** median 8.2≤15, mean 8.9≤15, worst 31.7≤40, beats
control median and mean. Worst: ZwCl0857 (M=2.07×10¹⁴, fgas=0.164,
+31.7% overprediction — lowest-mass system, consistent with 6007C
transition overprediction sign, single object).

## Why not SOLVED
Bar pass on a new direct-WL sample is real, but: no M<2×10¹⁴ groups
(group/XXL failure regime untested here; XXL fgas 0.01–0.11 vs LoCuSS
0.076–0.200, w mostly near cap so suppression barely exercised);
coherence d=1, a0(z) tick-tracking, reservoir kernel remain named
settings/conditional (6003A/6005C/6006B/C); fs fixed, not measured
per cluster; MWL errors (~15–20%) not propagated; ≥8×10¹⁴ bin
control wins median (5.5 vs 9.1). WALLABY loss unchanged.

## Upgrade
Direct-WL group sample M500 0.3–3×10¹⁴ with measured fgas/fs scored
once under this same hash; measured per-cluster fs; error propagation.
Do not tune on LoCuSS and rescore as blind.
