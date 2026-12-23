# Crew 5951 — candidate-local fixed norm, small background
Date 2026-12-23. Prereg `crew5951_prereg.md` before compute
(novelty: candidate-local/conditional-normal/alternative-sector/
trial-state/born-rule/state-normali/crew5951 = 0 in both
CPQR-SOLVED.md and STATUS.md; parallelogram 5/3, fixed norm 1/1
prior, not this argument). Script `crew5951_check.py` exit 0,
log `crew5951_check.log`, `crew5951_summary.json`; independent
verify `crew5951_verify.py` seed 777 N=4000 exit 0,
`crew5951_verify.log`. Closed 5918-5950 not repeated.

## Verdict: PARTIAL (all three prereg bars met; postulate remains)
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED
2 CONSTRUCTED) unchanged, not edited. SOLVED not met:
candidates-as-alternative-linear-states is an added postulate
(no canon hit on disk), B<0 still input, no mass/alpha/scale.

## Argument
Candidates are mutually exclusive alternative embeddings, not
simultaneous subsystems. A state norm applies per alternative
(each trial/eigenstate normalised to rho; F/Q^2 is the Rayleigh-
quotient form), so Qb=0 exactly by conditional normalisation —
not small by tuning. Simultaneous/root-counting density instead
double-counts and carries the complement background, which kills
selection. Only quadratic density can be that norm: by
Jordan-von Neumann a norm from an inner product iff parallelogram
law; p=4,6 functionals fail it, so Fx^2=rho / Hx^3=rho cannot be
state-norm constraints.

## Numbers (N=20000, seed 5951; verify seed 777 in brackets)
T1 Overlap: 27 D5s x 40 roots, union only 72 roots (the E6 set),
each union root in exactly 15 D5s (multiplicity hist 0:168,
15:72; mean over 240 = 4.5), unique-vs-other intersection
20-24, mean 21.54. Not a partition: simultaneous sharing
double-counts every root 15x; per-alternative normalisation is
the standard reading, simultaneous sum would be 27 rho.
T2 Parallelogram defect (unique D5, median/max): p=2 exactly
0.0/0.0 both spaces; p=4 rowP 0.01634/0.06444, C+U
0.00906/0.06857; p=6 rowP 0.01160/0.05649, C+U 0.00770/0.05868.
Verify medians p=4 0.01806/0.00929, p=6 0.01290/0.00807, p=2 0.
Only quadratic is an inner-product norm.
T3 Background: Q_unique rowP 11.5777 (std 4e-15), Q_all240
exactly 60.0 both spaces (tight frame), Q_complement rowP
48.4223 (const), C+U mean 53.6237. Enrichment vs Qb (5942 T2d
form): rowP 7.32 (Qb=0) -> 6.80 (1) -> 2.58 (3) -> 1.75 (5) ->
0.78 (10); thresholds enrich 5/2/1 at Qb=1.66/4.39/8.36
(2x threshold = 15.2 root-equivalents at per-root Q=0.2894).
C+U 7.59 -> 5.74 (1) -> 3.47 (3) -> 1.93 (10); thresholds
1.50/9.42/40.66. Natural complement Qb~48-54 >> thresholds.
T4 Contrast: Qb=0 enrich 7.32 rowP / 7.59 C+U [verify 7.08 /
7.93]; Qb=Q_complement per-sample 0.139 rowP / 0.875 C+U
[verify 0.162 / 0.958] — killed, as tasked background ~Q=11.58
already does (rowP at Qb=10: 0.78x).
Caveat disclosed: full-background variant (F_S+cQb^2)/(Q_S+Qb)^2
with c = unique's own mean F/Q^2: rowP thresholds 4.73/7.73/
8.87 (still << 48.4, kills), but C+U plateaus at 4.32x and
never crosses 2x — that variant credits the background with
the unique candidate's own quartic ratio, i.e. assumes a
unique-like background; it is not a neutral root background.
Bars were preregistered on the T2d form + complement contrast.

## What remains
One named postulate upgrades the 5942 inputs (candidate-local +
Qb<<11.58 + quadratic-only) to a single standard assumption:
candidates are alternative linear states/sectors, each
normalised. Then Qb=0 exactly, density is quadratic by
Jordan-von Neumann, enrichment ~7x magnitude-free. Still open:
deriving that postulate from CPQR canon, sign B<0, A2/joint,
E2 cancellation, any observable. Grade PARTIAL, ledger 84.
