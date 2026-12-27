# Crew 6012C — disk nonlinear-Poisson PDE for mu_{pi/2} vs shipped

**Grade: PARTIAL / NOT SOLVED by preregistered bar. Ledger untouched (84).**
`PREREG.md` (written before Vobs scoring; solver/reconstruction choices
disclosed there), `crew6012c.py`, `run.log`. Lab-seen benchmark, frozen
rescore, not blind. n=pi/2 remains post-hoc P-exponent (6011B); Q2/EFE
failure stands. This crew answers the narrower question 6010C/6011B left
open: those scores were the ALGEBRAIC relation mu(g/a0)g=gN applied
point-wise (exact only in spherical symmetry). What does the true
axisymmetric disk PDE do?

## Method in one paragraph
div(mu(|grad Phi|/a0) grad Phi) = 4 pi G rho_b(R,z),
mu_n(x)=x/(1+x^n)^(1/n), n=pi/2, a0=3219.73 (km/s)^2/kpc (cosmic).
Finite-volume half-domain z>=0, stretched grids (dR/R~6%, dZ/Z~10%),
box >= max(25 Rdisk, 4 Rmax, 8 Ra0), Dirichlet boundary = exact
spherical point-mass potential for same mu_n/total mass, quasi-Newton
tangent iteration. Benchmark gives Vbar(R) points, not rho_b, so rho_b
is reconstructed: 7 nonnegative razor-thin exponential disks
(scales Rdisk*[0.12..5.6], hz=0.015 Rdisk) NNLS-fit to Vbar^2 plus
soft photometric-mass row lambda=0.1. Reconstruction fits the INPUT
Vbar, never Vobs. PDE-vs-algebraic-on-same-density is therefore clean;
PDE-vs-shipped carries the reconstruction caveat (quantified below).
Protocol: CF4 + SA-v3, per-galaxy median |%|, median/mean/worst.

## Solver validation (synthetic)
- Newtonian exponential disk vs Freeman analytic: V err median 0.46%,
  max 2.66% (R/Rdisk 0.3–10, hz=0.015 Rdisk). hz=0.1 Rdisk: 2.21%/10.74%
  (real thickness suppression, not solver error).
- Spherical Plummer mu_{pi/2} PDE vs algebraic exact: median 0.10%,
  max 0.12% — solver reproduces algebraic relation where it is exact.
- Exponential disk mu_{pi/2}: PDE/algebraic V ratio 0.907, 0.932,
  0.957, 0.979, 0.994, 1.008, 1.008, 1.006 at R/Rdisk =
  0.3, 0.5, 1, 2, 3, 5, 8, 10. Disk geometry suppresses inner V by
  up to ~9% vs algebraic (vertical gradient carries flux; the
  algebraic relation overstates disk gravity in the transition zone),
  converging to +0.6–0.8% outside.
- BTFR far field V(10 Ra0)/Vf = 1.008. Grid fine/coarse/box-x2 change
  synthetic V by <=0.5 km/s; SPARC-subset (n=29) refinement score diff
  median +0.009 pp, mean +0.063, max |diff| 1.90 pp (one galaxy).

## Rescore (median/mean %, worst in run.log)
| set | shipped b.887 | alg mu_pi/2 (Vbar) | alg mu_pi/2 (recon) | **PDE mu_pi/2** | mu1 alg |
|---|---|---|---|---|---|
| SPARC 171 | 11.85/18.27 | 11.37/18.46 | 11.93/18.72 | **12.76/18.24** | 11.83/19.21 |
| OOS 1700 | 16.08/25.48 | 15.75/25.31 | 15.73/25.30 | **17.29/25.75** | 16.23/26.85 |
| APERTIF 333 | 13.55/28.02 | 13.33/27.14 | 13.66/27.30 | **13.75/27.07** | 13.79/29.32 |
| WALLABY 188 | 16.13/25.88 | 17.41/25.31 | 17.43/25.43 | **19.51/26.57** | 15.41/24.33 |
| pooled 2392 | 15.50/25.35 | 15.22/25.08 | 15.26/25.12 | **16.88/25.46** | 15.63/26.45 |

Shipped/algebraic numbers reproduce 6010C/6011B exactly, validating
the pipeline. Convergence: 2392/2392 in the clean run.log (initial run 2389/2392 —
three PROBES galaxies with absurd Rmin~1e-4 kpc points overflowed the
point-mass initial gradient; overflow-stable mu/tangent + grid floor
patched, then full rerun; numbers above are the clean rerun).

## Reading
- **Algebraic mu_{pi/2} scores were flattered by spherical symmetry.**
  Same-density PDE/algebraic per-galaxy median V ratio: SPARC 0.948
  (IQR 0.906–0.980), OOS 0.950, APERTIF 0.988, WALLABY 0.972, pooled
  0.958. Score PDE minus algebraic(same density): pooled median
  +0.88 pp, mean +0.35 pp. The PDE does not rescue mu_{pi/2}; it
  removes its algebraic edge over shipped (pooled median 15.22 ->
  16.88 vs shipped 15.50; mean 25.08 -> 25.46 vs shipped 25.35).
  Prereg bar leg 2 fails on pooled median and SPARC/OOS medians
  (+0.91/+1.21 pp vs shipped, bar was within 0.5).
- Mean is kinder than median (SPARC PDE mean 18.24 beats shipped
  18.27 and algebraic 18.46; APERTIF PDE mean best of the mu_pi/2
  forms) — geometry suppression helps the worst overpredictions,
  hurts the typical galaxy. WALLABY PDE median 19.51 is the worst
  headline; shipped WALLABY dual-bar loss stands, no law swapping.
- Reconstruction is not the driver: recon Vbar err median 2.84%
  SPARC, 0.02% OOS, 0.05% APERTIF, 0.19% WALLABY (non-SPARC Vbar is
  Freeman-model already); Mrecon/Mphot median 1.088 SPARC, ~1.000
  elsewhere. Algebraic-on-recon vs algebraic-on-Vbar scores differ
  <=0.56 pp median, while PDE-vs-algebraic(same density) is the
  +0.89 pp pooled median effect. Sensitivities SPARC/WALLABY PDE
  median: lambda=0: 13.70/19.77; lambda=0.3: 12.32/19.32;
  hz=0.1 Rdisk: 13.42/19.93 — reconstruction/thickness settings move
  ~0.4–0.9 pp, none reaches shipped median.
- Contrast mu1 (6009 action): PDE SPARC 11.57/17.69 beats shipped
  11.85/18.27 and mu1 algebraic 11.83/19.21; WALLABY PDE
  16.70/25.31 vs mu1 algebraic 15.41/24.33. Geometry suppression
  helps the softer mu1 on SPARC (its algebraic form overpredicts
  inner disks) but mu1 still carries the Solar/Q2 exclusion
  (6010B) — a galaxy-score win does not rehabilitate it.

## Verdict / upgrade
PARTIAL, ledger 84. Bar: validation leg passes, convergence leg
passes, score leg fails. The disk PDE is now a working, validated
instrument and it closes the 6011B upgrade item (3) with a negative
result for mu_{pi/2}: exponent sharpening tuned on the algebraic
profile does not survive disk geometry. Any future F/mu candidate
must be scored through the PDE, not the algebraic relation, before
claiming galaxy improvement — algebraic medians are biased ~0.9 pp
optimistic at n=pi/2 (pooled, +0.88 pp). Upgrade paths: (1) PDE-score the
mu_n family / mixture candidates to find what n the DISK profile
actually wants (post-hoc warning: that re-tunes P-exponent on seen
data, needs blind set to count); (2) derive n and EFE/Q2 screening
sector (6011B items 1–2) — PDE geometry alone does not fix Q2;
(3) true rotmod component densities for SPARC instead of NNLS
reconstruction if SPARC precision becomes the deciding leg.
