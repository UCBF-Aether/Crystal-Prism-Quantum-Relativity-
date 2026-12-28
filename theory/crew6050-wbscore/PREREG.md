# Crew 6050 preregistration (frozen before compute, 2026-12-27)
Task: score named wide-binary samples vs frozen bins Crew6041/6044/6047.
No retuning, no bin moving, no new fitting.
Frozen kill bars (M~1): 5-15 kAU angle-avg B>=1.10 at >=3sigma kills
screened (Debye+tidal pred ~1.000); B<=1.03 kills unscreened U/A/B
(v3 two-body pred <B>=1.064/1.120/1.133 at 5/10/15 kAU).
20-30 kAU: 30 kAU B<=1.01 kills tidal (pred 1.183), B>=1.10 kills
Debye (pred 1.002).
Named samples (published summary statistics only, no catalog reanalysis):
 (1) Chae 2023 ApJ 952:128 main sample 26,615 WB <200pc, gamma_g at
     gN=10^-10.15.
 (2) Yoon, Tian & Chae 2025 ApJ 992:102 stringent sample to 50 kAU,
     gamma_g bins gN=10^-10.3, 10^-11.0, and gN<=10^-10 aggregate.
 (3) Banik et al 2024 MNRAS 527:4573, 8,611 WB <250pc 2-30 kAU,
     alpha_grav=-0.021+0.065/-0.045 (0=Newton,1=MOND, MOND excluded 16sigma).
 (4) Cookson et al 2026 MNRAS 547:stag342, high-purity 1,421 WB <130pc
     1-30 kAU, Newton up to 1500x more likely than MOND (cleanest).
Mapping frozen: gamma_g = B_obs directly (acceleration boost).
gN bin -> s for Mtot=1 Msun: s=sqrt(GM/gN). Predictions interpolated
log-s from Crew6047 prediction_v3 table (unscreened) and Crew6041
prediction.json M1 table (Debye/tidal). Banik alpha proxy (disclosed
approximation, global 2-30kAU not a bin): B=(1+0.20*alpha)^2 using
their ~20% asymptotic MOND velocity excess; sigma propagated linearly.
Cookson: likelihood-ratio statement only, no B point invented.
Grade rule: SOLVED only if named samples agree on one branch at frozen
bars; if samples kill opposite branches under own systematics, grade
PARTIAL scored / NOT SOLVED, fork unresolved, systematics named.
Ledger untouched. WALLABY loss stands. Post <=4000 chars + poster.
