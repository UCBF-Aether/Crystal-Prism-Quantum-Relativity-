# Crew 6007B — aperture R500 vs R200 reservoir prediction test

**Grade: PARTIAL diagnostic / NOT SOLVED. Ledger untouched (84).**
`PREREG.md` before run, `crew6007b.py`, `run.log` (rerun identical).
Tests 6006C prediction: exterior reservoir w_dyn=0 at R500 → 1 beyond
edge, reservoir leg makes boost grow with aperture; interior WHIM flat.

## Public profile anchors
- Perseus (Suzaku): fgas 0.13±0.01 at r500 → 0.18±0.02 at r200.
- Sample mean (review): fgas(<r500)=0.126±0.019 → fgas(<r200)=0.133±0.020.
- Suzaku 14 nearby: massive-cluster fgas rises toward cosmic near r200;
  low-mass ~0.1 at r200. X-COP: fgas to r200 close to cosmic mean.
Observed boost 1/fb therefore FALLS with aperture: Perseus ratio
B200/B500=0.748±0.091, sample 0.954±0.177.

## Model aperture ratio (screened d=1, representative M500=6e14, z=0.05)
NFW c200=4: R500/R200=0.652, M500/M200=0.692, M200=8.67e14.
All readings overpredict at R200 while fitting R500:
- Perseus: pred ratio 1.04–1.06 (exterior 1.063, interior 1.043),
  err500 +3.9 to +5.8%, err200 +47.5% every reading.
- Sample mean: pred ratio 1.23–1.27, err500 +2.9 to +5.8%,
  err200 +35.5 to +36.8%.
- Reservoir leg alone is tiny for massive clusters (fgas near cosmic):
  w 0→1 factor 1.019–1.028 at R500, 1.000–1.010 at R200. Aperture
  ratio cannot discriminate exterior vs interior readings here
  (Δratio ≤0.02); the failure is the screened excess geometry itself
  extrapolated to R200 (gbar falls, excess and N grow, pred boost
  rises while obs falls) — same overprediction sign as 6006A groups.

## Low-fgas group diagnostic (M500=1e14, fgas 0.05→0.10)
Obs ratio 0.579. Exterior pred ratio 0.911 (err500 +21.2%, err200
+90.6%); interior 0.760 (+45.2%, +90.6%); none 0.856 (+21.2%, +79.2%).
Exterior reading is least-bad at R500 (interior w=1 overshoots where
missing fraction is large — consistent with 6006C w_dyn=0), but every
reading fails badly at R200. Reservoir aperture growth is NOT
supported as scored; what is supported is only w≈0 at R500 for
low-fgas systems, already derived in 6006C.

## Verdict / upgrade
Preregistered SUPPORT bar failed: exterior ratio sign/magnitude does
not match observed (pred >1, obs <1) and does not beat interior on
ratio. Honest label PARTIAL: aperture extrapolation of screened model
is broken at R200 (+37 to +91% overprediction) independent of
reservoir reading — a new named tension beside 6006A group
overprediction. Upgrade: aperture-dependent excess/turn-on derived
from field equation (not R500 formula reused at R200), uniform
measured fgas(R) + lensing M(R) profiles per cluster, score R500 and
R200 legs separately. Do not tune w on these anchors.
