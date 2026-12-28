# Crew 6060 — Cooperative beta exponent mechanism

**Grade: PARTIAL (beta shape constructed conditional on P-coop-Z;
galaxy leg FAILED) / NOT SOLVED. Ledger untouched (84).**
PREREG.md sha256 85d8874a… frozen before final compute, exploratory
scratch disclosed there. crew6060.py + run.log, rerun byte-identical.
Anchors reproduce 6010C/6011B exactly (mu1 beta=0.5663, mu_3/2 0.8524,
mu_pi/2 0.8886, mu2 1.0817), validating the fit convention.

## Mechanism
Single-site action response mu1(x)=x/(1+x), x=g/a0 (6009A), with
cooperative mean-field neighbour feedback on the condensate amplitude:
  x_eff = x (1 + sum_j m_j^2),  m = mu1(x_eff),  m_j = m,
  m = x(1+12 m^2)/(1+x(1+12 m^2)),  inverse x(m)=m/((1-m)(1+12 m^2)).
p=2 from amplitude-squared (density) coupling, the quadratic structure
of the 6019 Landau sector; 12 = FCC coordination Z (6017/6018 exact).
**P-coop-Z = unit coupling per neighbour is a named premise, not
E8-derived.** This answers 6012A's upgrade request in form: positive
averaging broadens, but nonlinear feedback sharpens — computed below.

## Results by bar
- **B1 PASS (shape):** beta_eff = **0.8973** (target 0.887±0.02,
  diff +0.0103), rms 0.0333, max dev 0.0522 — comparable profile rms
  to mu_pi/2 (0.0363). Local slope runs 0.53 (u=0.1) → 1.37 (u=3) →
  0.53 (u=10): sharpening is a mid-crossover cooperative surge, not a
  uniform exponent. Curvature at x=1 is −0.123, *less* than mu1's
  −0.250 — the beta fit is carried by the surge location, not by
  local log-curvature at x=1. Beta number alone is not the profile.
- **B2 exact asymptotics:** deep m = x − x^2 + 13x^3 − … (mu~x, BTFR
  preserved); tail 1−m ~ 1/(13x), **tail exponent n=1 exact**.
  Solar delta_g Earth = a0/13 = **8.03e-12 m/s^2** (mu1 1.04e-10,
  mu_pi/2 2.49e-15): 13× better than mu1, still ~3000× worse than
  mu_pi/2 — Solar tail debt NOT closed. EFE: mu_e=0.956,
  L_e=0.0477 vs mu_pi/2 0.281 — derivative suppression is real, but
  no Q2 number is claimed; exact Blanchet–Novak recompute owed.
- **B3 exact stability:** spinodal gain g_c(p) = 27 (p=2, m*=1/3,
  x_c=1/8), 16 (p=3), 12.860 (p=4), from g(m)=1/[m^p(p(1−m)−1)]
  minimised at m*=(p−1)/(p+1). At g=12<27, min dx/dm=0.201>0:
  monotone, no hysteresis, no jump. Smooth crossover, as required.
- **B4 menu census:** p∈{1,2,3,4} × g∈{2,3,4,6,8,12}: **3/24 hits**
  within ±0.02 — (p2,g12)=0.897, (p3,g4)=0.876, (p4,g3)=0.885.
  Selection is therefore not unique by beta alone; p=2/Z=12 was the
  preregistered justification (density coupling + coordination),
  stated before final numbers. The other two hits were not scored on
  galaxies — scoring them now would be post-hoc selection.
- **B5 critical-gain route REFUTED:** beta at marginal stability
  g_c is 1.009 (p2), 1.181 (p3), 1.270 (p4) — all overshoot
  0.887+0.02 by 0.12–0.38. Self-organised criticality does not
  derive beta in this family; subcritical gain is required, and its
  value is furnishing (P-coop-Z), per the Settings pattern.
- **B7 sensitivity:** beta(g=10..14) = 0.874/0.886/0.897/0.908/0.918;
  beta=0.887 crossing at g*=11.09, near but not equal to Z=12
  (dbeta/dg≈0.011 per unit gain — beta is not finely tuned in g).
- **B6 galaxy leg FAILED:** algebraic relation, CF4, cosmic a0,
  lab-seen diagnostic, median/mean %:
  SPARC coop **19.73/22.93** vs gas-law 11.92/18.30, mu_pi/2 11.37/18.46;
  OOS **23.40/28.94** vs 16.10/25.50, 15.75/25.31;
  WALLABY **27.72/30.96** vs 16.15/25.88, 17.41/25.31.
  Cause is visible in B1: k=r0/Ra0=3.02, turn-on far too late
  (mu_pi/2 k=1.27). Cooperative feedback sharpens the shape but
  delays it; rescaling x to fix k would rescale a0 and break the
  BTFR/cosmic-a0 anchor — gain and scale trade against each other.
  WALLABY shipped dual-bar loss stands; 6012C PDE caveat applies
  (algebraic medians flattered, so PDE would not rescue this).

## Verdict / upgrade
Cooperative neighbour feedback is a real sharpening mechanism with
exact stability and asymptotics, and at the preregistered FCC gain
it lands beta inside the bar — but it misplaces the turn-on scale,
fails galaxies by ~8pp median, keeps an n=1 Solar tail, and needs
the unit-coupling premise. **Beta is not derived; P-exponent is
replaced by the sharper named premise P-coop-Z plus a scale debt.**
Upgrade paths, each needing fresh preregistration before scoring:
(1) derive unit neighbour coupling from kernel/Landau coefficients
(6019/6028 u,v,w,C) instead of naming it; (2) a cooperative form
whose surge sits at k≈1.3 Ra0 without rescaling a0 (the p3/g4 and
p4/g3 menu hits have k≈1.3/1.0 in scratch — freeze one on stated
grounds, then score); (3) exact BN Q2 recompute for the L_e=0.048
EFE suppression; (4) disk PDE score for any surviving candidate.
