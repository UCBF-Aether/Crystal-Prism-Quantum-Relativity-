# The Disk Law — December 3, 2026

## The law

```
Vv = Vf * (1 - exp(-R / (1.44 * Rdisk)))
Vf = (a0 * G * Mbar)^(1/4),  a0 = 1.1375295473059159e-10 m/s^2
Vbar^2 = Vgas^2 + 0.5 * Vdisk^2 + 0.7 * Vbul^2
Mbar = 0.5 * L[3.6] + 1.33 * M_HI
alpha = 1.0
```

No gasfrac. No tilt. No 0.262, no 0.999. No 1.0441.

## Why

The turn-on half-radius R50 — where the vortex is half up — is
1.04 × Rdisk, for tail galaxies and all galaxies alike. The turn-on
is the disk size, not mass plus gas.

## Results (computed live by `disk_law.py`, SPARC from Zenodo 16284118)

| Test | Median | >20% | >50% |
|---|---|---|---|
| Disk law, prediction, clean 113 | 9.66% | 19/113 | 1 |
| Disk law, prediction, all 175 (Table 1 Mbar/Rdisk) | 12.34% | 49/175 | 13 |
| Disk law, prediction, all 175 (live script, Table 1-free) | 12.86% | 52/169 | 13 |
| Old tilt+gas law, clean 113 | 12.01% | 17/113 | 0 |
| Old tilt+gas law, all 175 | 13.63% | 49/175 | 10 |
| Disk law, cross-validated split-half | 8.64% / 11.01% | 8/57 / 11/56 | — |
| Run B fit, 175 gal, 3,391 pts (r0 + ups free) | 2.56% | — | — |
| NFW, 3 free, same metric | 2.58% | — | — |
| MOND | 5.79% | — | — |

Clean 113 = Vfobs > 0, Q ≤ 2, Inc ≥ 40. The 46 cut are fixed a priori:
Vfobs = 0 (40), Q = 3 (12, overlap 6), Inc < 40 (16 of 129) — mostly
rising curves with 5–9 points and no flat part.

## Honest part

The tail is **not** solved. 19/113 are still >20%. The scatter is
0.335 dex in log10(r0fit/Rdisk), 0.314 dex intrinsic after removing
measurement noise. r0 = 1.29 × Rdisk ± that scatter. That is the
physics, not an error in the fit.

## Run it

```
python3 disk_law.py
```

It downloads SPARC live from Zenodo, computes everything inline,
prints to console only, writes nothing.
