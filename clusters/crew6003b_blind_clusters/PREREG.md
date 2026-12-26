# Crew 6003B preregistration (frozen before extracting holdout values)
Date: 2026-12-26. Model frozen from 6001A/6002B, no refit:
- a0=1.043442e-10 m/s2 cosmic. Amplitude boost obs=1/fb, fb=fgas+fstar.
- Single vortex excess = sqrt(a0/gbar), gbar=G*Mbar/R500^2, Mbar=fb*M500.
- Screened d=1 primary: N_eff=max(1,R500/Ra0), Ra0=sqrt(G*Mbar/a0);
  boost=1+excess*(sqrt(fgas)+sqrt(N_eff*fstar))/sqrt(fb).
- MOND simple-nu: nu=0.5+sqrt(0.25+a0/gbar); boost_mond=nu (as 5999B/6001B).
  MOND x2 control: 1+2*(nu-1). Baryons-only boost=1.
- Uniform inputs: weak-lensing M500c, fgas at r500 from same catalog pair
  (Corasaniti+2021 VizieR J/ApJ/911/82 table1 x table2 intersection),
  fstar=0.015 uniform for all (named assumption, sensitivity 0.010/0.020),
  R500 from M500=500*rho_c(z)*(4pi/3)R500^3, rho_c(z) flat LCDM
  H0=70, Om=0.3. No per-cluster tuning, no exclusions after scoring;
  sensitivity excl. worst disclosed only as sensitivity.
- Offset leg: frozen 6001A peak model sigma_gas=R500/2, sigma_star=R500/5,
  A_comp ~ sqrt(M_comp)/sigma_comp^2 (screened: stellar amplitude x sqrt(N_eff)
  variant disclosed), peak of sum of two Gaussians gas at 0, galaxies at D.
  Offset sample = prior 6 merging clusters (seen; NOT blind) because no uniform
  lensing-peak+gas+galaxy separation catalog with M500/fgas was located;
  offset therefore diagnostic replication, amplitude is the holdout leg.
  A520 both Jee (obs peak at gas, 0) and Clowe (obs at galaxies, D) branches.
- Bars: amplitude SOLVED-candidate requires screened median<=15, mean<=15,
  worst<=25 AND beats MOND x2 on median+mean. Offset bar median<=15,
  mean<=20 incl A520 Jee. Field-equation derivation of coherence still
  absent, so grade ceiling PARTIAL regardless (stated in advance).
- Blindness honesty: amplitude clusters are new to CPQR scoring (not in
  5999B 7), model/bar frozen above before values extracted; extractor is
  same agent, so this is holdout, not double-blind. Offset leg seen.
