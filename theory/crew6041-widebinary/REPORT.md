# Crew 6041 — Wide-binary discriminator: tidal vs Debye frozen packet

**Grade: CONSTRUCTED frozen prediction packet (B1–B5 pass, 9/9 checks).
NOT SOLVED physics, ledger untouched (84).** Prereg frozen before compute
(sha256 ba3e24e8…), `crew6041.py` stdlib-only, rerun identical.
No data scored — this freezes the test that separates the screening
branches left by 6012B (threshold/scale D), 6026 (Debye cloud),
6033/6036 (tidal domain/scalar E:E).

## Frozen predictions (boost B=g/g_N, M=1 Msun equal pair)
| s kAU | B_U unscreened EFE (=A/B) | B_Debye | B_tidal |
|---|---|---|---|
| 2 | 1.010 | 1.000 | 1.000 |
| 5 | 1.105 | 1.000 | 1.000 |
| 10 | 1.211 | 1.000 | 1.000 |
| 15 | 1.228 | 1.000 | 1.005 |
| 20 | 1.232 | 1.001 | 1.043 |
| 30 | 1.233 | 1.002 | 1.183 |
| 50 | 1.233 | 1.017 | 1.230 |
Full M=0.5/1/2 grid in `prediction.json`/`summary.json`. B_U saturates
at 1.233 (EFE floor, ge=1.82 a0); isolated no-EFE bracket reaches
1.62 at 10 kAU, 4.13 at 30 kAU — EFE is doing heavy suppression in U.

## Discriminators
1. **Screened vs unscreened (sharpest):** at 5–15 kAU both screened
   branches predict B=1.000–1.005 (Newtonian) while U/A/B predict
   1.10–1.23. Separation 0.21 at 10 kAU; sigma_B<=0.035/bin gives a
   3-sigma midpoint branch call. B>=1.10 kills screened; B<=1.03
   kills U/A/B. This is the 6012B-vs-6026 fork, now numeric.
2. **Tidal vs Debye (transition location):** s_tr(chi=43.7) tidal
   9.5/12.0/15.1 kAU for M=0.5/1/2 (exact M^(1/3), ratio 1.587);
   Debye 21.7 kAU mass-independent (chi_E frozen mass-independent).
   At 30 kAU M=1: tidal B=1.183 vs Debye 1.002 — B<=1.01 kills
   tidal, B>=1.10 kills Debye.
3. **Sharpness:** tidal B rises 1.02->0.9 B_U over factor 1.35 in s
   (18.0->24.2 kAU, T^2 profile); Debye factor 1.55 and ~3x farther
   out (52->81 kAU). Mass-scaling of the step is the cleanest
   tidal signature: step moves M^(1/3), Debye step does not move.
4. **Anisotropy (secondary):** U carries EFE-direction dependence;
   screened branches are isotropic inside the transition.

## Honest scope
Algebraic perpendicular-EFE proxy (angle-average stand-in), not a full
AQUAL two-body PDE; equal-mass circular proxy B (velocity ratio
sqrt(B)); tidal chi anchored at minimum Q2-passing 43.7 at domain
edge (conservative — true tidal screening inside is stronger);
Debye chi_E mass-independence is the 6026 premise as frozen.
Branch premises (P-Debye lambda/chi_E, P-tidal2 gamma2) remain
settings; this packet prices their observable difference, it does
not derive them. WALLABY loss, beta setting, settings boundary
unchanged. Next: score against a named wide-binary sample with the
frozen bins (no bin moving), or full AQUAL binary PDE refinement
of B_U anisotropy before scoring.
