# Crew 6012C prereg — disk nonlinear-Poisson PDE for mu_{pi/2} vs shipped

Written before any Vobs scoring in this crew. Disclosure: solver was
prototyped/validated interactively on a synthetic exponential disk
(Newtonian limit vs Freeman analytic, mu_{pi/2} vs algebraic) and the
density-reconstruction basis/soft-mass weight were chosen from Vbar-input
reconstruction diagnostics only (no Vobs scores seen). Benchmark data are
lab-seen; this is a frozen-model rescore, NOT blind/new data. mu_{pi/2}
itself was selected post-hoc in 6011B (n is P-exponent setting); nothing
here can retroactively derive it.

## Question
6010C/6011B scored the ALGEBRAIC relation mu(g/a0)g = gN point-wise.
Does solving the true axisymmetric disk PDE
  div( mu(|grad Phi|/a0) grad Phi ) = 4 pi G rho_b(R,z),
  mu_n(x) = x/(1+x^n)^(1/n), n = pi/2, a0 = 3219.73 (km/s)^2/kpc
(cosmic a0 = 1.043442e-10 m/s^2), change the galaxy scores vs
(a) algebraic mu_{pi/2} on the same reconstructed density,
(b) algebraic mu_{pi/2} on the benchmark Vbar points (6011B numbers),
(c) shipped gas-law vortex law beta=0.887 (and beta=0.9)?

## Frozen method
- Sets/protocol: benchmark sparc171 + oos + apertif333 + wallaby188,
  CF4 distances, SA-v3 hygiene via score_benchmark.load_testset,
  per-galaxy median |Vpred-Vobs|/Vobs %, headline median/mean across
  galaxies, worst also reported. Pooled = all 2392 entries.
- Density reconstruction (benchmark gives Vbar(R) points, not rho):
  rho_b = sum of 7 razor-thin exponential disks, scales
  Rdisk*[0.12,0.25,0.5,1,1.8,3.2,5.6], nonnegative masses by NNLS fit
  to Vbar^2 points (weights 1/sqrt(Vbar^2+(0.15 max Vbar^2)^2)) plus
  soft total-mass row lambda=0.1 toward photometric Mbar
  (SPARC Mbar is in 1e9 Msun; others Msun). Gaussian z-thickness
  hz = 0.015 Rdisk (thin, matching rotmod/Freeman Vbar inputs).
  Reconstruction fits Vbar (input), never Vobs. Its error and
  M_recon/M_phot are reported per set; PDE-vs-shipped comparison
  carries this caveat, PDE-vs-algebraic-on-same-density does not.
- Solver: axisymmetric finite-volume, half-domain z>=0, stretched
  geometric grids (dR/R ~ 6%, dZ/Z ~ 10%), box >= max(25 Rdisk,
  4 Rmax_data, 8 Ra0) in R, >= max(12 Rdisk, 2 Rmax_data) in z.
  Dirichlet boundary = exact spherical point-mass potential for the
  same mu_n and total reconstructed mass. Quasi-Newton iteration
  (tangent coefficient mu[1+frac/(1+x^n)]), initial Phi = point-mass
  potential, converge max|delta Phi| < 1 (km/s)^2, max 30 iters;
  failures counted and reported, not dropped silently.
  Vpred(R) = sqrt(R * dPhi/dR|_{z~0}), log-log interpolation.
- Validation (synthetic, before scoring): Newtonian PDE vs Freeman
  exponential-disk V; mu_{pi/2} PDE spherical Plummer vs algebraic
  exact; grid refinement + box + thickness sensitivity on synthetic
  and a SPARC subset.
- Sensitivities (diagnostic, not headline): reconstruction lambda
  0 / 0.3 and hz=0.1 Rdisk on SPARC+WALLABY; algebraic mu1 (6009
  action) PDE on SPARC+WALLABY for geometry-effect comparison.

## Solve / verdict bar (all required for SOLVED; else PARTIAL)
1. Solver validation: Newtonian synthetic V within 2% median of
   analytic at R/Rdisk in [0.3,10]; spherical mu_{pi/2} PDE within
   2% median of algebraic; refinement changes SPARC-subset PDE
   scores by <0.2 pp median.
2. PDE mu_{pi/2} pooled median AND mean <= shipped beta=0.887
   pooled median/mean, and SPARC+OOS medians each within 0.5 pp of
   shipped; WALLABY reported separately (dual-bar loss of shipped
   law stands regardless; no per-set law swapping).
3. Convergence failures < 1% of galaxies.
Even if bar passes, grade is at most PARTIAL-strong / CONSTRUCTED
candidate: n=pi/2 is post-hoc (6011B), Q2/EFE failure stands,
reconstruction is a named setting. Ledger untouched unless parent
directs otherwise.
