# Crew 6010C preregistration (written before scoring run)
Question: derive shipped beta=0.887 and gas-law r0 from action F(y)=y-2sqrt(y)+2ln(1+sqrt(y)), mu=x/(1+x), or rescore action profile vs shipped.
Frozen: a0 cosmic 1.043442e-10 SI / 3219.73 (km/s)^2/kpc; benchmark loader/scorer protocol, SA-v3, catalog distances; files sparc171/oos/apertif333/wallaby188 (2392 entries). Per-galaxy median |pred-obs|/obs %, headline median/mean across galaxies.
Models frozen before run:
- shipped_gas_0887: Vf BTFR (scorer vf_btfr_gal), r0 gas law, beta .887
- shipped_gas_090: same beta .9 (scorer shipped)
- action_algebraic: V=Vbar*sqrt(nu), nu=.5+sqrt(.25+a0/gN) [exact spherical action relation applied point-wise; disk approximation]
- action_vortex: Vv=Vf*f(R/Ra0), f=sqrt((sqrt(4+1/u^2)-1/u)/2), Ra0=Vf^2/a0, V=sqrt(Vbar^2+Vv^2)
- action_effective: beta_eff/k from fitting f(u) only (no galaxy data), u log-grid 0.1-10, RMS in f; r0=k*Ra0
- controls: zeroknob scorer, mond_textbook, rar
Solve bar: beta_eff within 0.02 of .887 AND max |f_fit-f|<=0.02 on u .1-10 AND action/effective pooled median <= shipped_gas_0887 pooled median and mean, with WALLABY not worse on both. Otherwise PARTIAL/NOT SOLVED, ledger untouched.
Honesty: benchmark data seen by lab; this is frozen-model rescore, not blind/new data. Algebraic action = simple-nu MOND form mathematically; credit stated. True disk nonlinear Poisson solution not computed.

CORRECTION before report: canonical baseline is CF4 distances (benchmark README/DISTANCES, Crew 103); first run used catalog and mismatched scoreboard, rerun cf4. Models/bar unchanged.
