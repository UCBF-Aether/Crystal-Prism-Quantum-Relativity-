# Crew 6062 — Cluster amplitude offset mechanism: PARTIAL pricing, one frozen candidate

**Grade: PARTIAL / CONSTRUCTED candidate, NOT SOLVED. Ledger 84
untouched.** Preregistration `PREREG.md` sha256 `4bc4a79f…` frozen
before compute (addendum disclosed after first splits). Target:
Crew 6058 clusters ≥3e14 stacked A=0.913, mu=−0.091±0.034, n=43,
seen sample — ceiling was candidate, never solve. Script
`crew6062.py` stdlib-only, rerun byte-identical, sample hash-verified.

## Derived elasticities (cluster median lnq, model B, gate=0 there)
dlnq/dln knob: a0 +0.576, FS +0.239, FB +0.030, reservoir w +0.033,
Mgas +0.154, M_WL −0.346, H0 −0.768. Required single-knob change
for +0.091: a0 ×1.170 → 1.221e-10; FS ×1.48 → 0.0277; w ×5.0 → 1.56
(impossible, w≤1 caps at +0.059); Mgas ×1.59 (implausible);
M_WL ×0.77 (implausible calibration); H0 → 62.2 (implausible);
FB cannot reach it at any factor in range. Local a0=1.1375e-10
gives +0.050, about half.

## Signature splits (per-system lnq, median split)
Mass: hi −0.165 vs lo +0.029 (diff −0.194±0.039). fgas and
aperture_ratio splits are equally large (+0.218, +0.241) but share
the WL-noise axis (fgas and r500_WL both carry M_WL), so they are
one signature, not three. Redshift: hi-z −0.107 vs lo-z −0.019
(diff −0.089±0.046). Pool: MENeaCS +0.029 (n=10, low-z) vs Okabe
−0.060 (n=33). sig_lnM split is flat (+0.043±0.046), against a
pure noise-driven story. Aperture correction
Mgas×aperture^−alpha moves cluster median only +0.003…+0.007 —
aperture is not the mechanism despite the split.

## Estimator bias (derived, simulation)
Truth lnq=0 synthetic with the same sig_lnM and Crew 6052 MC stack
recovers mu=−0.022±0.027; only 0.5% of trials reach −0.091. The
estimator contributes about a quarter of the offset, not all of it.

## Mechanism families priced
- **a0(z)=a0·E(z)^p**: required exponent p=2.08 by bisection.
  p=2 gives clusters +0.078 (86% of offset), transition +0.065,
  groups +0.032. Consistent with z and pool splits. Side effect
  declared: transition GD 0.990→~1.057, SGD worse there.
- **Eddington mass-function prior**: alpha≈1.3 reaches +0.091 at
  clusters but transition +0.13 and groups absurd (sig_lnM 1.22);
  flat sig_lnM split also argues against it alone. Fails side-effect bar.
- **Mass-growing FS(M)**: gamma=1 gives clusters +0.115 but
  transition −0.082, groups −0.32, and total stellar fraction is
  known to fall, not rise, with halo mass. Fails plausibility bar.
- Reservoir w=1 caps at +0.059; FS uniform breaks transition/groups.

## Verdict
No single mechanism passes all preregistered bars on this seen
sample. Strongest frozen candidate for a new blind:
**a0(z)=a0·E(z)^2** (a0 tracking H(z)^2 / critical density rather
than H(z)), plus the derived −0.022 estimator-bias correction in
the stack. Neither is adopted; both must be frozen before scoring
any new sample, with transition side effect as a named kill leg.
Clusters/gate NOT SOLVED; WALLABY loss stands.
