# Crew 6047 — equal-mass two-body AQUAL wide-binary correction

**Grade: CONSTRUCTED two-body refined packet (6/7 checks; B4 original eps
bar FAILED and recorded, B4b eps-extrapolation pass). NOT SOLVED physics,
ledger untouched (84).** Prereg 4f50a868 + addenda 1-5 (BC bug fix,
aligned-grid numerics, two-mass BC, core-resolution scaling, eps
extrapolation — all disclosed before production table finalized).
Bins/thresholds frozen from 6041/6044; no data scored.

## Method
3D AQUAL PDE, two equal Plummer masses m=Mtot/2 at separation s,
uniform EFE eta=1.8209, mu_{pi/2}, delta formulation, symmetry-reduced
quarter/half domain, Picard + volume-weighted Jacobi-PCG (solver.c),
aligned h=0.0625 (r_s<=1.99) / 0.03125 (r_s=3.979, core r_m=0.178s).
B_two=-(a1-a2).u/gN; angle avg cos^2 interpolation (theta45 validated
0.16%). r_s=3.979 table values eps->0 extrapolated B0+k eps^2
(eps=0.02/0.035/0.05, residuals <=0.04%).

## Validation
- B1 mu=1: B=0.99626064 vs softened-Newtonian 0.99626168 exact.
- B2 Newtonian r_s=0.133: 0.99913 vs tp 1.00114 (-0.20%).
- B3 linear-EFE r_s=6.632 perp: 1.08648 vs tensor/tp 1.09204 (-0.51%)
  at h=0.03125,eps=0.025 (h=0.0625 under-resolves core r_m=0.107s: 1.047).
- B4 convergence r_s=1.326 perp: h 0.0625 vs 0.03125 -0.07%, eps 0.03
  vs 0.05 -0.01%, L3 vs L4 +0.34%. Original eps bar at r_s=3.979 FAILED
  (-2.38%, eps=0.02 vs 0.05); B4b extrapolation residuals <=0.04%,
  eps=0.02 within 0.49% of B0. r_s=1.99 eps=0.02 check -0.31/-0.11%.

## Results (Mtot=1; C2=B_two/B_tp vs Crew 6044)
| s kAU | B_two par | B_two perp | <B_two> | <B_tp> | C2 avg |
|---|---|---|---|---|---|
| 5 | 1.049 | 1.071 | 1.064 | 1.109 | 0.959 |
| 10 | 1.138 | 1.111 | 1.120 | 1.132 | 0.989 |
| 15 | 1.190 | 1.104 | 1.133 | 1.133 | 1.000 |
| 30 | 1.227* | 1.087* | 1.133 | 1.134 | 1.000 |
*eps-extrapolated. Two-body self-field suppresses angle-averaged boost
by 4.1% at 5 kAU, 1.1% at 10 kAU, ~0% at >=15 kAU; anisotropy is
reshaped (par enhanced, perp suppressed vs tp at 10-30 kAU).

## Fork verdict (B6)
<B_two>(10 kAU,M=1)=1.120 vs screened 1.000: fork survives, thresholds
unchanged (B>=1.10 kills screened, B<=1.03 kills unscreened);
sigma_B<=0.020/bin for 3sigma midpoint (6044 tp: 0.022).
Orientation-resolved work must use B_two(theta), not tp values:
perp-only 10 kAU predicts 1.111 (tp 1.146), par 1.138 (tp 1.113).

## Honest scope
Equal-mass circular-proxy relative-accel boost, AQUAL mu_{pi/2} setting,
P-Debye/P-tidal2 screened branches unchanged, WALLABY loss stands.
Next: score named wide-binary sample vs prediction_v3.json bins with
orientation split; unequal-mass ratio scan.
