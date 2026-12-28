# Crew 6050 — wide-binary named samples scored vs frozen bins

**Grade: PARTIAL scored / NOT SOLVED, ledger untouched (84).**
Prereg 053e2069 frozen before compute; bins/thresholds unchanged from
6041/6044/6047; published summary statistics only, no catalog
reanalysis, no fitting, no bin moving. Rerun byte-identical.

## Scores (B_obs vs pred, z)
| sample | s kAU (M=1) | B_obs | unscreened v3 | Debye | tidal |
|---|---|---|---|---|---|
| Chae 2023 main n=26,615, gN=10^-10.15 | 9.15 | 1.43+-0.06 | 1.113 (z+5.3) | 1.000 (z+7.2) | 1.000 (z+7.2) |
| Yoon+2025 gN=10^-10.3 | 10.88 | 1.26+0.12/-0.10 | 1.122 (z+1.3) | 1.000 (z+2.4) | 1.001 (z+2.4) |
| Yoon+2025 gN<=10^-10 agg | 7.70 edge | 1.32+0.12/-0.11 | 1.099 (z+1.9) | 1.000 (z+2.8) | 1.000 (z+2.8) |
| Yoon+2025 gN=10^-11.0 | 24.35 | 1.61+0.37/-0.29 | 1.133 (z+1.4) | 1.001 (z+1.8) | 1.111 (z+1.5) |
| Banik+2024 n=8,611 alpha proxy global | 10 scored | 0.992+0.026/-0.018 | 1.120 (z-5.9) | 1.000 (z-0.4) | 1.000 (z-0.4) |
| Cookson+2026 n=1,421 cleanest | 1-30 | no B point | Newton up to 1500x more likely than MOND | | |

Banik mapping B=(1+0.20 alpha_grav)^2 is a disclosed approximation
(alpha=-0.021+0.065/-0.045, 0=Newton 1=MOND, ~20% asymptotic MOND
velocity excess; paper excludes MOND 16sigma, Newton preferred 19sigma).

## Verdict vs frozen kill bars
- Chae side: B>=1.10 at >3sigma in the 5-15 kAU-equivalent bin kills
  both screened branches IF Chae triple-calibration/deprojection
  systematics hold. But B=1.43 also overshoots unscreened v3 (1.113)
  by 5.3sigma, so v3 amplitude/a0/mu is not confirmed either; Yoon bins
  are closer (z+1.3 to +1.9 vs v3, z+2.4 to +2.8 vs screened).
- Banik/Cookson side: B~0.992<=1.03 kills unscreened U/A/B IF their
  triple forward-model systematics hold; screened/Newton survives
  (z-0.4). Cookson quality cuts shrink the signal to Newtonian.
- Tidal vs Debye: Yoon last bin crosses B>=1.10 at 24 kAU but at only
  1.8sigma vs Debye and 1.5sigma above tidal; no opposing 30 kAU B
  point published. Unresolved.
- Overall: named samples kill opposite branches under their own
  systematics. The controlling systematic is unseen-triple population
  modeling (calibration vs forward model), not statistics. Fork
  unresolved; screening branches neither confirmed nor refuted;
  unscreened amplitude not confirmed. NOT SOLVED.

## Honest scope
gamma_g (deprojected v^2/r ratio, eccentricity-model dependent) is not
identical to v3 relative-acceleration boost; gN->s uses Mtot=1 Msun;
CPQR a0=1.043e-10 vs MOND 1.2e-10 in source papers; Banik alpha proxy
approximate and global, not a bin; samples overlap Gaia DR3 (not
independent). Next decisive step: same-sample, same-cuts head-to-head
of calibration vs forward-triple pipelines, or Gaia DR4 / RV-clean
sample scored in frozen bins with orientation split. WALLABY stands.
