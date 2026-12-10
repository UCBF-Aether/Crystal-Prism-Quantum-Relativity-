# Rotation-Curve Benchmark — the Gas Law test sets

Any curve fitter can download this directory, drop in a new law, and score
it against the same test sets and the same fixed protocol the lab uses.
No fitting the test sets, no moving the goalposts: one scorer, one
protocol, published numbers.

## The law this benchmark is built around

The vortex law:

    V^2 = Vbar^2 + Vv^2,   Vv = Vf * (1 - exp(-(R/r0)^0.9))

with the **Gas Law** for the turn-on radius r0 (locked 2026-12-03):

    log10(r0) = -0.015 + 0.682*log10(RHI) + 0.157*log10(Rdisk) - 0.318*gasfrac

r0 in kpc. RHI is the HI radius, Rdisk the stellar disk scale length,
gasfrac = 1.33*MHI / (0.5*L36 + 1.33*MHI). The Gas Law is the memorable,
usable thing: the first predictor of r0 from baryonic structure alone.
The benchmark is the package that lets anyone test it — or beat it.

## Test sets

Long-format CSVs, one row per radius point. Every row carries the galaxy,
the survey, R (kpc), Vobs (km/s), Vbar (km/s, M/L 0.5 disk / 0.7 bulge),
and the Gas Law inputs where available.

| file | galaxies | points | what it is |
|---|---|---|---|
| `sparc171.csv` | 171 | 3,346 | SPARC, in-sample. The Gas Law was fit here. 4 of the 175 SPARC galaxies (D512-2, D564-8, D631-7, NGC5907) are excluded: RHI <= 0, so the Gas Law cannot score them. |
| `oos.csv` | 1,700 | 96,542 | Out-of-sample pool: PROBES, GHASP, WALLABY, PHANGS, THINGS, LITTLE THINGS. 1,588 in-pool + 112 `extra=1` cross-check galaxies (see below). On GitHub this file ships split as `oos_part1.csv` … `oos_part4.csv` (12 MB, over the upload size limit); `score_benchmark.py` reassembles the parts automatically when `oos.csv` is absent. `build_testsets.py` still builds the single `oos.csv` locally. |
| `apertif333.csv` | 333 | 1,627 | Apertif AWES (Haubner et al. 2026, A&A 714, A250). 235 of the 568 Apertif curves have no L36/Rdisk and are unscored. |
| `wallaby188.csv` | 188 | 1,335 | WALLABY combined: 145 from the coverage-expansion pool + 43 extras from the Unified HI Rotation Curve Corpus v7.3. |

Per-survey counts inside `oos.csv`: PROBES 1,333 galaxies (1,222 in-pool,
111 extras), GHASP 147, WALLABY 145, PHANGS 46, THINGS 5 (+1
THINGS-oos-extra), LITTLE THINGS 23.
(The 112 `extra=1` rows are galaxies that appear in a second survey's
catalogue or in the corpus extras; they are scored in the headline
`oos.csv` number and excluded from the `oos_inpool` number.)

### Columns

| column | meaning |
|---|---|
| `galaxy`, `survey` | identity. A galaxy is keyed by (galaxy, survey): 4 galaxies appear under two surveys with different curves and inputs (NGC3627 PHANGS + THINGS-oos-extra; NGC1385 PHANGS + PROBES; NGC1566 PHANGS + PROBES; WLM LITTLE_THINGS + PROBES). They are distinct measurements. |
| `R_kpc`, `Vobs` | radius (kpc) and observed rotation speed (km/s). |
| `Vbar` | baryonic rotation speed (km/s) at M/L 0.5 disk / 0.7 bulge. SPARC: rotmod components. Elsewhere: Freeman model disks (S4G/Leroy for PHANGS, with the frozen-run 0.6 factor, effective stellar coefficient 0.5/0.6). |
| `RHI`, `Rdisk`, `gasfrac`, `MHI`, `L36`, `Mbar` | Gas Law inputs. Blank where unavailable. |
| `rhi_estimated` | 1 if RHI is Wang-estimated, not measured (680/1,700 OOS galaxies, 40%). Treat those scores as weaker evidence. |
| `vf_source` | how pure-prediction Vf is built: `percentile` = 90th percentile of Vbar^2*R/G (SPARC / WALLABY / THINGS / LT / PHANGS / Apertif); `photometric` = 0.5*L36 + 1.33*MHI (GHASP / PROBES). |
| `vbar_kind` | provenance of the Vbar model (rotmod / freeman / s4g-leroy / photometric). |
| `inc_deg` | inclination in degrees where known. |
| `npts` | points in this galaxy's curve. |
| `extra` | 1 for the 112 cross-check galaxies in `oos.csv`. |

### Sources

Built from plain data files only (`build_testsets.py` documents every
step): `~/workspace/theory/sparc_catalog_2016.csv` + `sparc_data/`
rotmod files (SPARC); `gaslaw_oos/gaslaw_oos_2026-12-04.csv` and
`coverage_expansion/expanded_scores.csv` (OOS pool);
`apertif/apertif_scores.csv` (Apertif);
`coverage_expansion/expanded_scores.csv` +
`unified_corpus_wallaby/extras_scores.csv` (WALLABY-188).
No pickles, no worker-module imports. Rebuild with
`python3 build_testsets.py` (needs the lab's source files, which are not
in this directory).

## Scoring protocol (exact)

Per-galaxy score = **median |Vpred - Vobs| / Vobs** over that galaxy's
points, in %. Headline = **median across galaxies** (median-of-medians);
mean across galaxies (mean-of-medians) is also reported. Galaxies with
fewer than 3 points are skipped. M/L is fixed at 0.5 disk / 0.7 bulge
for every law. a0 (cosmic) = 1.043442e-10 m/s^2; textbook a0 = 1.2e-10.

Modes:

| mode | knobs | definition |
|---|---|---|
| `shape` | 0 | Vortex-form laws only. Law's r0; Vf = median of the last 5 Vobs. Scores the law's shape with the flat speed taken from the data. |
| `pure` | 0 | The pure prediction. Vortex-form: law's r0 + law's Vf (Gas Law: BTFR Vf from the mass flagged in `vf_source`). Direct laws (MOND, RAR): the law's own Vpred from Vbar. |
| `runb` | 1 | Vortex-form laws only. r0 fitted per galaxy by golden-section on log10(r0), median-|%| objective, Vf from the outer points. The fit ceiling. |

The headline comparison is `pure`: zero knobs fitted, same masses, same
protocol for every law.

SA-v3 deprojection hygiene (adopted 2026-12-06, Crew 82): PROBES Vobs
is stored line-of-sight in a documented subset. By default the scorer
deprojects a PROBES galaxy (Vobs / sin(i_phot)) iff phot-i exists,
si in [0.05, 1.0], Vflat/Vf < 0.95, AND (Vflat/Vf)/sin(i) in
[0.80, 1.20] — the factor is photometric sin(i), fixed, not fitted.
It flags 273/1,333 PROBES galaxies. Raw scores (no deprojection) are
available with `--raw`. Blanket D1 is NOT adopted: deprojecting every
PROBES galaxy hurts the PROBES median (+0.89 pp). The phot-i table is
`probes_phot_inclination.csv` (extracted from the PROBES structural
parameters file). The PROBES rows in the scoreboard are reported both
raw (`oos_probes`) and VOBS-CLEAN (`oos_probes_clean`, clean5: galaxy
kept iff >= 5 clean points on the raw curve).

## How to run it

Requires Python 3 + numpy only.

    python3 score_benchmark.py --validate   # reproduce the locked SPARC numbers
    python3 score_benchmark.py              # score all four test sets, write scoreboard.csv
    python3 score_benchmark.py --raw        # same, with NO deprojection (raw scores)
    python3 score_benchmark.py oos.csv      # score one test set

## How to add a new law

One function. In your own script:

```python
from score_benchmark import register_law, score_file

# Vortex form: your r0 predictor + your Vf predictor.
register_law('my_r0', knobs=0,
             r0_fn=lambda g: 1.5 * g['Rdisk'],
             vf_pure_fn=lambda g: (6.67430e-11 * g['Mbar']
                                   * 1.98847e30 * 1.043442e-10) ** 0.25 / 1000.0)
print(score_file('sparc171.csv', ['my_r0']))

# Or a direct law: a function taking a galaxy dict, returning Vpred.
register_law('my_direct', knobs=0,
             predict_fn=lambda g: my_model(g['R'], g['Vbar']))
print(score_file('oos.csv', ['my_direct']))
```

A galaxy dict has `R`, `Vo`, `Vbar` (numpy arrays), `RHI`, `Rdisk`,
`gasfrac`, `MHI`, `L36`, `Mbar`, `vf_source`, `inc_deg`, `extra`.
`score_file` returns `{(law, mode): (median, mean, n)}`. Built-in laws:
`gaslaw`, `zeroknob` (the zero-knob law, r0 = (G·I1·V/a0^1.5)^(2/7),
V = 234 km/s — the locked base solver), `mond_cosmic` (simple interpolating
function, a0 cosmic), `mond_textbook` (a0 = 1.2e-10), `rar` (McGaugh et al. 2016,
g_dagger = 1.2e-10).

## Validation

`python3 score_benchmark.py --validate` reproduces the locked SPARC
numbers exactly (fair-run script, n=171):

| law | mode | got | locked |
|---|---|---|---|
| gaslaw | shape | 7.31% | 7.31% |
| gaslaw | pure | 11.13% | 11.13% |
| gaslaw | runb | 3.50% | 3.50% |
| mond_cosmic | pure | 11.54% | 11.54% |
| mond_textbook | pure | 11.95% | 11.95% |

All five PASS (tolerance 0.02 pp).

## Current scoreboard

All numbers computed live by `score_benchmark.py` (see `scoreboard.csv`),
except NFW, marked reported. Median % / mean %.

| test set | law | mode | knobs | n | median | mean |
|---|---|---|---|---|---|---|
| sparc171 | gaslaw | pure | 0 | 171 | 11.92 | 18.30 |
| sparc171 | gaslaw | runb | 1 | 171 | 3.42 | 4.48 |
| sparc171 | gaslaw | shape | 0 | 171 | 7.31 | 10.30 |
| sparc171 | mond_cosmic | pure | 0 | 171 | 11.83 | 19.21 |
| sparc171 | mond_textbook | pure | 0 | 171 | 11.51 | 20.19 |
| sparc171 | rar | pure | 0 | 171 | 11.75 | 19.99 |
| sparc171 | zeroknob | pure | 0 | 171 | 11.08 | 18.24 |
| sparc171 | zeroknob | runb | 1 | 171 | 3.42 | 4.48 |
| sparc171 | zeroknob | shape | 0 | 171 | 7.40 | 10.02 |
| oos (all) | gaslaw | pure | 0 | 1700 | 16.10 | 25.50 |
| oos (all) | gaslaw | runb | 1 | 1700 | 8.23 | 12.44 |
| oos (all) | gaslaw | shape | 0 | 1700 | 13.95 | 19.87 |
| oos (all) | mond_cosmic | pure | 0 | 1700 | 16.23 | 26.85 |
| oos (all) | mond_textbook | pure | 0 | 1700 | 16.88 | 27.82 |
| oos (all) | rar | pure | 0 | 1700 | 16.53 | 27.49 |
| oos (all) | zeroknob | pure | 0 | 1700 | 15.63 | 25.76 |
| oos (all) | zeroknob | runb | 1 | 1700 | 8.23 | 12.44 |
| oos (all) | zeroknob | shape | 0 | 1700 | 13.83 | 19.54 |
| oos (in-pool) | gaslaw | pure | 0 | 1588 | 16.18 | 24.82 |
| oos (in-pool) | zeroknob | pure | 0 | 1588 | 15.68 | 25.08 |
| oos (in-pool) | mond_cosmic | pure | 0 | 1588 | 16.31 | 25.99 |
| oos (in-pool) | mond_textbook | pure | 0 | 1588 | 16.84 | 26.87 |
| oos (in-pool) | rar | pure | 0 | 1588 | 16.51 | 26.54 |
| oos PROBES | gaslaw | pure | 0 | 1333 | 15.51 | 23.71 |
| oos PROBES | gaslaw | runb | 1 | 1333 | 8.60 | 12.19 |
| oos PROBES | gaslaw | shape | 0 | 1333 | 14.00 | 19.11 |
| oos PROBES | mond_cosmic | pure | 0 | 1333 | 15.77 | 25.46 |
| oos PROBES | mond_textbook | pure | 0 | 1333 | 16.60 | 26.59 |
| oos PROBES | rar | pure | 0 | 1333 | 16.28 | 26.21 |
| oos PROBES | zeroknob | pure | 0 | 1333 | 15.13 | 24.17 |
| oos PROBES | zeroknob | runb | 1 | 1333 | 8.60 | 12.19 |
| oos PROBES | zeroknob | shape | 0 | 1333 | 14.06 | 18.92 |
| oos PROBES (VOBS-CLEAN) | gaslaw | pure | 0 | 1325 | 14.96 | 20.94 |
| oos PROBES (VOBS-CLEAN) | mond_cosmic | pure | 0 | 1325 | 15.10 | 22.24 |
| oos PROBES (VOBS-CLEAN) | mond_textbook | pure | 0 | 1325 | 16.12 | 23.24 |
| oos PROBES (VOBS-CLEAN) | rar | pure | 0 | 1325 | 15.59 | 22.89 |
| oos PROBES (VOBS-CLEAN) | zeroknob | pure | 0 | 1325 | 14.76 | 21.24 |
| apertif333 | gaslaw | pure | 0 | 333 | 13.81 | 28.06 |
| apertif333 | gaslaw | runb | 1 | 333 | 2.73 | 8.61 |
| apertif333 | gaslaw | shape | 0 | 333 | 7.29 | 14.96 |
| apertif333 | mond_cosmic | pure | 0 | 333 | 13.79 | 29.32 |
| apertif333 | mond_textbook | pure | 0 | 333 | 14.21 | 30.60 |
| apertif333 | rar | pure | 0 | 333 | 14.15 | 30.32 |
| apertif333 | zeroknob | pure | 0 | 333 | 13.62 | 28.20 |
| apertif333 | zeroknob | runb | 1 | 333 | 2.73 | 8.61 |
| apertif333 | zeroknob | shape | 0 | 333 | 7.31 | 15.06 |
| wallaby188 | gaslaw | pure | 0 | 188 | 16.15 | 25.88 |
| wallaby188 | gaslaw | runb | 1 | 188 | 3.81 | 7.09 |
| wallaby188 | gaslaw | shape | 0 | 188 | 9.01 | 12.77 |
| wallaby188 | mond_cosmic | pure | 0 | 188 | 15.41 | 24.33 |
| wallaby188 | mond_textbook | pure | 0 | 188 | 14.35 | 24.29 |
| wallaby188 | rar | pure | 0 | 188 | 14.36 | 24.28 |
| wallaby188 | zeroknob | pure | 0 | 188 | 16.33 | 25.57 |
| wallaby188 | zeroknob | runb | 1 | 188 | 3.81 | 7.09 |
| wallaby188 | zeroknob | shape | 0 | 188 | 8.87 | 13.02 |
| sparc171 | nfw | runb | 3 | 171 | 2.58 | 7.04 (reported) |

Reading it honestly: on SPARC the Gas Law now trails MOND by 0.09 pp on pure
prediction (11.92% vs 11.83%) — a paired bootstrap CI includes 0, so
that gap is not statistically significant; the honest line is still "ties
MOND on prediction". Out of sample, zero-knob leads MOND by 0.60 pp on the
pooled median (15.63% vs 16.23%); the paired significance of that
head-to-head gap has not been measured. NFW (3 free parameters per galaxy) beats both on
the fit, as a fit should. Out of sample every zero-knob law degrades
together — the OOS failure is in the data/masses, not in one law's form.

## Known limits

- **OOS degradation is real and shared.** Pure prediction goes
  11.92% (SPARC) to 16.18% (OOS in-pool, SA-v3, CF4). MOND degrades by the same
  factor (11.83% to 16.31%). The bottleneck is the mass model: the
  BTFR Vf carries mass error, and no observable predicts per-galaxy
  M/L (colors null in every band tested). A new law will not beat this
  benchmark by changing the turn-on shape alone; it has to fix the
  masses.
- **PHANGS population effect.** The Gas Law over-predicts r0 ~2x on
  new PHANGS galaxies (median free/Gas-Law r0 0.485): massive,
  molecule-rich, often Virgo-truncated spirals. The Gas Law does not
  transfer to that population as-is.
- **Wang-estimated RHI.** 40% of the OOS pool rests on Wang-estimated
  RHI (`rhi_estimated=1`), biased for PROBES. Scores on those galaxies
  are weaker evidence; filter on the flag to check.
- **Inclination dependence.** Pure prediction falls monotonically with
  inclination (Apertif: 32.92% at inc < 30 deg to ~10.3% at inc >= 50
  deg). The catastrophic tail (worst Apertif galaxies, 154-712%) is
  all low-inclination galaxies even a free r0 cannot fit. Compare
  inclination-matched subsets, not raw headlines.
- **Corpus version sensitivity.** The Unified HI Corpus v7.0 (Zenodo)
  and the lab's v7.3 JSONL are not the same WALLABY data: distances
  differ (H0 75 vs 70), outer rings were pruned, fits revised. The
  same scorer on the same 145 galaxies differs by median 4.17 pp
  between versions. `wallaby188.csv` is v7.3.
- **Cross-survey overlaps.** 112 galaxies in `oos.csv` are flagged
  `extra=1`; 4 galaxies appear under two surveys with different
  curves. The scorer keys galaxies by (galaxy, survey) and never
  merges them. The `oos_inpool` row excludes the extras.
- **RAR, reported vs recomputed.** An earlier lab round reported RAR
  at 11.44% SPARC pure, but no workspace file carries that number and
  the canonical McGaugh implementation in this scorer gives 11.99%
  (g_dagger = 1.2e-10, n=171; 12.03% on n=175). g_dagger variants
  tested: 1.0e-10 gives 11.54%, 0.96e-10 gives 11.29%, 0.8e-10 gives
  11.34% — no standard value reproduces 11.44%. The 11.44% figure is
  therefore NOT in the scoreboard; the scorer's recomputed 11.99% is.
  If you can reproduce 11.44% under this protocol, that is itself a
  result worth reporting.
- **NFW is reported, not recomputed.** 2.58% median / 7.04% mean,
  SPARC Run B comparison, 3 free parameters per galaxy (M/L_disk,
  M200, concentration). Source: `~/workspace/theory/sparc-baseline-results.md`,
  line 122. The scorer does not fit halos.
- **Shape is not prediction.** `shape` mode takes Vf from the data
  (median of last 5 Vobs). It tests the curve shape only. Do not quote
  a shape number as a prediction.

## Files

- `sparc171.csv`, `oos.csv`, `apertif333.csv`, `wallaby188.csv` — test sets
- `score_benchmark.py` — the scorer (numpy only; run it, read it)
- `build_testsets.py` — how the test sets were built from the lab's sources
- `scoreboard.csv` — current scores, computed live by the scorer (+ NFW reported)
- `probes_phot_inclination.csv` — the SA-v3 phot-i table (name + 5 inclination columns, radians, as stored), extracted from the PROBES structural parameters file; the scorer reads it to apply SA-v3
- `README.md` — this file

Version: 2026-12-06. Gas Law locked 2026-12-03. Benchmark built 2026-12-04. SA-v3 deprojection adopted as canonical hygiene 2026-12-06 (Crew 82); scoreboard re-based (pooled OOS Gas 18.26% → 17.38%). CF4 distances adopted as canonical baseline 2026-12-06 (Crew 103, Cory's go); scoreboard re-based (pooled OOS Gas 17.38% → 16.10%, zero-knob 16.90% → 15.63%, MOND 17.27% → 16.23%). Pre-CF4 scoreboard preserved as scoreboard_pre_cf4.csv; method in DISTANCES.md.
