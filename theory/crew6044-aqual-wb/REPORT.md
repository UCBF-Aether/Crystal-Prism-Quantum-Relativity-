# Crew 6044 — AQUAL wide-binary PDE anisotropy refinement

**Grade: CONSTRUCTED refined frozen packet (B1–B5 pass, 13/13 checks).
NOT SOLVED physics, ledger untouched (84).** Prereg frozen before compute
(sha256 064926bd…), rerun byte-identical summary. Bins, s/M grid, and
kill/survive logic unchanged from Crew 6041; only the unscreened-branch
boost estimator is upgraded from algebraic perpendicular-EFE proxy to
full axisymmetric AQUAL PDE (point mass + uniform ge, dimensionless
GM=a0=1, solver family of Crew 6026). No data scored.

## Method / validation
Phi = Phi_sph(r) − eta·r·cos(theta) + delta(r,theta), eta=ge/a0=1.821,
mu_n n=pi/2, log-r × theta grid, Picard + sparse direct solve,
anisotropic-monopole outer BC, inner regularity d(delta)/ds=0.
(Dirichlet delta=0 at rmin, inherited from 6026 where it only caused a
fitted offset, forces a spurious monopole here — a constant +0.036
boost shift, caught by the small-r B→1 check and fixed; disclosed.)
Observable identical in definition to 6041: B_r(theta) = toward-source
internal accel / g_N at separation s, theta=angle(separation, ge);
<B> = isotropic angle average; B_t = non-central accel / g_N.
- B1: eta=0 PDE vs algebraic isolated boost within 0.05% at
  s=5/10/30 kAU M=1 (1.1372/1.6208/4.1253 vs 1.1378/1.6216/4.1267),
  B_t≈0; mu=1 control B_r=0.996.
- B2: resolution 220×100 → 320×150 changes B_r(theta=0,90) by
  ≤0.67% at s=10/30 kAU M=1 (pole values slowest, ~1% caveat).
- B3: anisotropy and asymptotics below.

## Results (M=1 Msun; full M=0.5/1/2 grid in prediction_v2.json)
| s kAU | B_par(0°) | B_perp(90°) | B_anti(180°) | <B> PDE | proxy 6041 | <B>/proxy−1 |
|---|---|---|---|---|---|---|
| 1 | 1.001 | 1.001 | — | 1.001 | 1.001 | 0.0% |
| 5 | 1.135 | 1.109 | 1.059 | 1.109 | 1.105 | +0.4% |
| 10 | 1.114 | 1.146 | 1.156 | 1.133 | 1.211 | −6.5% |
| 15 | 1.141 | 1.118 | 1.208 | 1.133 | 1.228 | −7.8% |
| 30 | 1.173 | 1.097 | 1.256 | 1.134 | 1.233 | −8.0% |
| 50 | 1.185 | 1.092 | 1.266 | 1.134 | 1.233 | −8.1% |

Key findings:
1. **Proxy overestimates the angle-averaged boost by 8% at large s.**
   The 6041 proxy saturates at 1.233 = 1/mu_e, which is the
   linearised-AQUAL tensor limit only along ge (B_par→1/mu_e=1.233;
   B_perp→1/(mu_e·sqrt(1+L))=1.090, L=0.281; PDE B_perp(r=9.38)=1.091).
   The isotropic angle average saturates at <B>=1.134, matching the
   tensor angle average 1.1341. Proxy is accurate (+0.4%) at 5 kAU,
   where the fork is sharpest, and increasingly high beyond.
2. **Anisotropy is large and signed.** At 30 kAU M=1: B ranges
   1.088 (min, theta≈70°) to 1.256 (anti-aligned, theta=180°);
   B_par−B_perp=0.076, B_anti−B_par=0.083 (upstream/downstream
   asymmetry), non-central B_t rms=0.097. Screened branches predict
   B=1.000 isotropic — anisotropy itself is a discriminator.
3. **Fork survives (B5).** <B>(10 kAU,M=1)=1.133 vs screened 1.000,
   separation 0.133 (6041 proxy claimed 0.211); min over theta at
   10 kAU is 1.075. Kill thresholds unchanged: angle-averaged
   B≥1.10 kills both screened branches, B≤1.03 kills U/A/B.
   Required precision tightens: sigma_B≤0.022/bin for 3σ midpoint
   branch call at 10 kAU (6041: 0.035), ≤0.044 vs fixed prediction.
   Orientation-resolved subsamples must use B_r(theta), not <B>:
   e.g. perp-only at 30 kAU predicts 1.097, anti-aligned 1.256.
4. Tidal-vs-Debye discriminator unchanged (screened branches are
   Newtonian/isotropic inside their transitions; 6041 packet stands).

## Honest scope
Test-particle internal-field boost, same definition as the 6041 proxy
(source mass M, test point at s); equal-mass two-body self-consistent
orbit correction not included (same limitation as 6041, now the
largest known estimator caveat). Pole-region B values carry ~1% grid
caveat. Branch premises P-Debye/P-tidal2 remain settings; WALLABY
loss, beta setting, settings boundary unchanged. Next: score a named
wide-binary sample against frozen bins with orientation split, or
two-body PDE orbit refinement.
