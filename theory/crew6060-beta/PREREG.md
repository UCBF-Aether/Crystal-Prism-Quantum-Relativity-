# Crew 6060 — Cooperative beta exponent mechanism (preregistration)

Frozen before final compute, 2026-12-27. Exploratory scratch disclosed:
before this preregistration, mean-field feedback families
(poly x(1+g m^p), exp, additive, tanh, exp-additive, mixtures, GP vortex
profile, domain-wall shapes) were scanned in /tmp scratch with a coarse
profile fit. That scan found (a) poly feedback p=2,g=12 beta~0.90,
p=3,g=4 beta~0.87, p=4,g=3 beta~0.88; (b) critical (spinodal) gains
overshoot; (c) tanh/exp-additive/GP shapes miss or have large rms.
No galaxy data were scored in scratch. The final script recomputes
everything with the 6010C/6011B fit convention and scores galaxies once.

## Question
6012A left the upgrade: "a genuinely cooperative crystal mechanism
(nonlinear mode coupling with computed crossover function, beta fit
0.887+-0.02, no chosen ratio), or accept n~1.57 as setting."
Can cooperative neighbour feedback derive beta=0.887?

## Mechanism under test (named premise, not hidden)
Single-site action response mu1(x)=x/(1+x), x=g/a0 (6009A).
Cooperative mean field: the effective field is enhanced by the
condensate amplitude squared summed over neighbours,
  x_eff = x (1 + sum_j m_j^2),  m = mu1(x_eff),
mean field m_j=m, FCC coordination Z=12 (6017/6018 exact):
  m = x(1+12 m^2) / (1 + x(1+12 m^2))        [P-coop-Z]
p=2 is fixed by amplitude-squared (density) coupling, the same
quadratic structure as the 6019 quartic Landau sector. The unit
coefficient per neighbour is the named premise P-coop-Z; it is NOT
derived from E8. Inverse: x(m)=m/((1-m)(1+12 m^2)).

## Bars (all must pass for CONSTRUCTED; SOLVED requires no premise)
B1 beta_eff (6010C convention: fit 1-exp(-(u/k)^beta) to spherical
   f(u)=Vv/Vf, log-uniform u=0.1..10) within 0.887+-0.02, rms<=0.04.
B2 Exact asymptotics: mu~x deep (BTFR preserved); tail exponent and
   Solar delta_g / L_e computed exactly, whatever they give.
B3 Stability: x(m) monotone on (0,1) (no hysteresis/jump); spinodal
   critical gain g_c derived exactly and compared with g=12.
B4 Menu census: p in {1,2,3,4} x g in natural counts
   {2,3,4,6,8,12} (24 entries) beta table; hits within +-0.02 counted.
   Selection among hits, if any, disclosed; p=2/Z=12 justification
   stated before seeing final numbers (above).
B5 Critical-gain route: beta at g_c(p) for p=2,3,4 computed; if it
   misses 0.887+-0.02, marginal-stability derivation is refuted.
B6 Galaxy diagnostic (lab-seen, NOT blind): algebraic relation
   V=Vbar/sqrt(mu_coop(g/a0))... i.e. solve mu_coop(x)x=gN/a0,
   V=sqrt(R g), cosmic a0, CF4+SA-v3, SPARC/OOS/WALLABY median/mean,
   vs shipped gas-law beta.887, mu1, mu_pi/2 anchors from 6011B.
   WALLABY dual-bar loss of shipped law stands regardless.
B7 Sensitivity: beta(g=11,13), beta crossing gain g* for 0.887,
   dbeta/dg at 12. No retuning after scoring.

## Honest labels
Theorem: exact algebra (inverse, asymptotics, spinodal g_c).
Constructed: beta value conditional on P-coop-Z.
Not claimed: E8 derivation of unit neighbour coupling; Q2/EFE fix;
disk PDE score (6012C caveat: algebraic medians flattered ~0.9pp
at n=pi/2); gas-law r0 derivation (k computed, compared only).
Ledger untouched (84); parent grades. Push + varied post per Cory
2026-12-27 instruction (posts must not sound identical).
