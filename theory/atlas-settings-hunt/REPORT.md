# Crew 6085 — Atlas Numbers Hunt for Crystal Prism Settings

Date: 2026-12-28. Preregistered (PREREG.md, written before the search;
one disclosed amendment refining null magnitude matching only).
Atlas 1.0 frozen, DOI 10.5281/zenodo.25718183, untouched.
Ledger remains 84 pending Cory grading. Nobody contacted, Kit untouched.

## Verdict

**No discovery. Every hit is RHYME/FIT, none DERIVED.** No expression
passed the preregistered discovery bar (beat 99th percentile of matched
null at same tier, complexity <= 7, non-circular, mechanism +
falsifiable prediction). The surprising result is the sharpness of the
negative: the grammar itself manufactures ppm-level "hits" for arbitrary
targets, and the real settings are not closer to Atlas numbers than
random targets are.

## Best hits (discovery set)

| target | best simple (T1) | err % | null pct | best T2 | err % | null pct |
|---|---|---|---|---|---|---|
| alpha_inv | 137/1 | 0.0263 | 0.145 | 1+136 | 0.0263 | 0.250 |
| alpha | 1/137 | 0.0263 | 0.265 | 1-136/137 | 0.0263 | 0.686 |
| beta | 54/61 | 0.1978 | 0.947 | 204/(204+26) | 0.0049 | 0.391 |
| kappa | 19/22 | 0.2596 | 0.991 | 1-28/202 | 0.0016 | 0.179 |
| Sigma | 54/61 | 0.0751 | 0.655 | 1-21/184 | 0.0047 | 0.377 |
| a0_ratio | 11/12 | 0.0703 | 0.631 | 1-11/133 | 0.0020 | 0.212 |
| S_coeff | 14/184 | 0.0223 | 0.222 | 7/(7+85) | 0.0223 | 0.467 |
| gas1 | 45/66 | 0.0267 | 0.323 | 103/(103+48) | 0.0175 | 0.792 |
| gas2 | 488/3108 | 0.0090 | 0.116 | 76/(76+408) | 0.0158 | 0.457 |
| gas3 | 7/22 | 0.0572 | 0.600 | 48/(48+103) | 0.0375 | 0.893 |

Null pct = fraction of magnitude-matched random targets whose best hit
at that tier is at least as close. Discovery required pct <= 0.01.
Best genuine value anywhere (discovery + holdout): alpha_s T2
27/(27+202), err 0.00333%, pct 0.077 — still 7.7x above the bar, and
alpha_s is a holdout target, so it cannot found a claim anyway.

T3 (256,573,440 nominal trials) reaches rel err ~1e-7 for essentially
every target — and for random targets too: null T3 median best err
1.27e-7, 1st percentile 7.6e-10. T4 (3,337,536 trials) reaches ~1e-6.
These tiers prove grammar density, not physics. Two T3 hits are exact
(gas2 = (18/300)(785/300) = 0.157, gas3 = (4/11200)(4452/5) = 0.318):
decimal artifacts of 3-significant-figure fitted targets, capped by
their precision floors (0.32% / 0.16%), not discoveries.

PSLQ over [target, 1, pi, phi, ln2, sqrt2, sqrt3, H] found no small
relation for any target (only trivial decimal relations for gas1/gas3
with coefficient 500).

## Null controls

- Random targets (800): T1 median best err 0.060%, T2 median 0.013%,
  T3 median 1.27e-7. Real discovery targets sit inside these
  distributions (matched pcts 0.116-0.991 at T1/T2).
- Random decade-matched atom sets (50 sets x 18 targets): T1 median
  best err 0.070%, T2 median 0.015% — statistically the same as the
  real Atlas atoms against real targets. The Atlas atom set is not
  specially tuned to the settings.

## Circularity and calibration flags

- Sigma is DEFINED with the factor 136/240 in the scaffold, so Atlas
  numbers inside Sigma are construction, not discovery.
  Sigma/(136/240) = 1.5633729379860062, itself no simple Atlas ratio
  at T1 (best 54/61-type closeness only for Sigma as a whole).
- 137 positions vs alpha_inv (0.0263%) remains the known rhyme:
  matched null pct 0.145, i.e. about 1 in 7 random targets of similar
  magnitude gets a T1 hit that close. 137 + 1/28 = 137.035714
  (err 0.000208%) is closer but is one of ~2.6e8 T3 expressions;
  T3 null median is far closer still. Rhyme, not derivation.
- beta vs Sigma differ by 0.123%: two scaffold settings near each
  other, both fitted/derived inside CPQR, not an Atlas identity.
- Core-atoms sensitivity (72 atoms, excluding Mission 014/015 meta
  counts and distinct-value counts): T1 best hits degrade or stay
  (beta 16/18 err 0.213%, kappa 6/7 err 0.494%, Sigma 16/18 err
  0.336%, S_coeff 240/3150 err 0.158%; alpha 137, a0_ratio 11/12,
  gas1 45/66, gas3 7/22, sin2 512/2215 unchanged). No hidden core
  identity was being masked by meta atoms.

## Holdout

Holdout targets behaved like discovery targets (T1 errs 0.012%-0.76%,
matched pcts 0.087-0.964), confirming the grammar produces these
closenesses generically. No family of expressions hit discovery and
holdout jointly beyond null.

## What would change the verdict

A mechanism deriving a setting from Atlas invariant algebra with a
prediction confirmed on a target not used in its construction; or a
preregistered single expression (not a search) landing inside its
precision cap. Post-hoc search closeness, at any tier tried here,
cannot do it: the nulls show the grammar is too dense.

## Files

PREREG.md, atoms.py, hunt.py, hunt.log, certificate.json,
verify_independent.py, test_adversarial.py, PAPER.md/.pdf, POST.txt,
poster.png, build_paper_pdf.py, manifest.sha256.
Run: `python3 hunt.py` (regenerates certificate), then
`python3 verify_independent.py` and `python3 test_adversarial.py`.
Dependencies: numpy, mpmath (hunt/verifier), reportlab (PDF), PIL (poster).
