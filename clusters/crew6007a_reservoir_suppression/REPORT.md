# Crew 6007A — reservoir suppression low fgas/group scale

**Grade: PARTIAL / NOT SOLVED. Ledger untouched (84).**
Diagnostic only: seen 12 + XXL 20 both already seen, **no blind claim**.
`PREREG.md` sha256 `4c0007f9…3653`, `crew6007a.py`, `run.log`.

## Derivation
6006C: exterior reservoir dynamical weight w_dyn(R500)=0 exact (shell
theorem), lensing weight w_lens~0.31 for extended beta/r^-2 reservoir to
2R500, w=1 exterior refuted. Low-fgas groups expelled more baryons
farther: retained fraction f_ret=fb_meas/0.157 is low exactly where
6006A overpredicted, so reservoir sits farther/less enclosed and its
kernel weight must fall with f_ret. Frozen candidate B:
**w = 0.31 * min(1, fb_meas/0.157)**, fg_src = fg + w*max(0,0.157-fs-fg),
rest of combined model unchanged (screened d=1, a0(z)=a0 E(z),
fs=0.01875). Alternatives preregistered: A w=0.31 constant, C mass
suppression, D expelled-shell cap formula, E w=0, F retained-squared.

## Scores median/mean/worst % diagnostic
| model | seen12 screened | XXL20 screened | XXL MONDx2 same |
|---|---|---|---|
| w=1 old | 5.7/7.1/17.9 | 28.9/31.1/101.5 | 37.4/39.2/104.8 |
| A kernel .31 | 5.1/8.2/31.2 | 12.3/17.2/80.2 | 11.6/12.6/51.8 |
| **B retained** | **5.7/8.8/35.6** | **9.2/13.9/74.3** | 7.4/9.3/32.8 |
| C mass | 5.1/8.2/31.2 | 9.8/14.2/71.9 | 6.8/7.5/22.7 |
| D shell | 5.6/8.9/36.6 | 9.5/13.6/73.1 | 7.6/9.7/37.7 |
| E w=0 | 6.0/9.4/38.3 | 6.4/11.5/71.5 | 5.8/8.5/40.0 |

Suppression direction is right and large: XXL median 28.9 -> 9.2 (B),
signed median +28.9 -> +9.2, seen median preserved. But worst-case
still ~71-74% on XXL for every suppression (one low-fgas group outlier
class), bar worst<=40 fails, and same-mechanism MONDx2 control beats
screened on XXL median/mean under every variant. Even w=0, the pure
field-equation kernel, scores XXL 6.4/11.5 — reservoir leg may be
mostly unnecessary at group scale, its seen-sample value concentrated
in CL-J1226-class worst case.

## Frozen for future blind
Model B above frozen as-is for next uniform direct-WL sample; do not
tune on seen/XXL and rescore as blind. Prediction: suppression grows
as f_ret falls, aperture boost growth R500->R200 smaller in groups
than massive clusters. Upgrade: measured gas profiles to R200 giving
w_lens per cluster, direct-WL group+cluster sample, separate
hydrostatic vs lensing legs. WALLABY loss unchanged.
