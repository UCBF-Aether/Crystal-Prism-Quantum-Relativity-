# Crew 6059 — orientation anisotropy, triple-immune wide-binary leg

**Grade: CONSTRUCTED design + injection-recovery validation, bars 5/5
PASS (one disclosed addendum) / NOT SOLVED physics, ledger untouched
(84).** Prereg 3373c2b4 frozen before production compute, scratch
disclosed in it; rerun byte-identical summary.json. No real data scored.

## Estimator
Slope A of winsorised log u on w=dB(s)(cos^2 phi-1/2), s=8-30 kAU,
per-bin intercepts, dB=B_par-B_perp from Crew 6047, phi vs projected
external-field direction. Triples enter only through isotropic jitter
and bin intercepts; the estimator never inputs f or Vin.

## Results (12 paired catalogues, n(s=8-30)=14,217)
- **Null immunity (bar 1 PASS):** screened median A in [-0.090,+0.057]
  across all f=0..0.3 x Vin=0.20/0.35/0.525 cells. Triples cannot
  manufacture the slope, at any fraction or jitter scale tested.
- **Signal (bar 2 PASS):** unscreened A = 0.614 (f=0), 0.481 (f=0.1),
  0.471 (f=0.2), 0.395 (f=0.3) at Vin=0.35. Nominal A=1 is attenuated
  to 0.61 even with no triples — projected phi vs true 3D theta plus
  winsorising — and triples attenuate further. Magnitude needs the
  triple prior + ge-dilution calibration; the null does not.
- **Placebos (bar 3 PASS after addendum):** unscreened f=0.2:
  A45=+0.001, A_shuffle=+0.047, A90=-0.471 (exact sign flip),
  control-bin unscaled slope -0.028. Original frozen control A was
  ill-posed (dB~0 at 2-4 kAU; screened 1.57 / unscreened 2.13, a
  scaling artefact in both truths) — addendum 1 in PREREG.md.
- **Power (bar 4):** sd(A)=0.31 at n=14.2k, f=0.2 (0.19 at f=0:
  triples inflate variance, not bias). Standalone 3-sigma needs
  ~54,800 systems at s=8-30 kAU at f=0.2. Far-bin log-median
  difference is +0.025+-0.023 unscreened vs -0.017 screened at f=0.2
  — same story, weaker. This leg breaks degeneracies inside the
  6053 forward fit and on RV-clean subsamples; alone it is expensive.
- **Comparator (bar 5 PASS):** screened angle-averaged far-minus-
  control log-median shift runs +0.006/+0.050/+0.126/+0.220 as
  f=0/0.1/0.2/0.3 — the hostage, reproduced — while A stays at null.

## Verdict
Orientation is the triple-immune direction: a positive A with clean
placebos kills screened branches without knowing f or Vin at all.
The price is sample size and covariate discipline (phi must not proxy
sky position/selection; DESIGN.md steps 1-3). Frozen thresholds from
6041/6044/6047 unchanged. Next: orientation cells inside the 6053
same-sample forward fit; ge-direction dilution simulation.
WALLABY loss stands.
