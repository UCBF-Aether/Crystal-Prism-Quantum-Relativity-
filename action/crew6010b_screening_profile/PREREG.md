# Crew 6010B preregistration (written before script run)
Task: scalar screening / fifth force / external field / Solar System
constraints / action-profile galaxy rescore. Input action: 6009A/C
S_vortex, F(y)=y-2sqrt(y)+2ln(1+sqrt(y)), mu(x)=x/(1+x), x=|grad Phi|/a0,
cosmic a0=1.043442e-10 m/s2 (local 1.1375e-10 sensitivity).
Known-form honesty: AQUAL/simple-mu MOND; Blanchet&Novak Q2, Hees/Park
Cassini bounds, Desmond+ RAR-Q2 tension are imported known science.
Grade ceiling PARTIAL (screening mechanism not derived from crystal).
Bars:
1 Solar: predicted Q2 (mu1 literature value scaled to CPQR a0, order
  estimate) must be < Park+2026 2sigma upper 5.2e-27 s^-2 to pass;
  spherical anomalous accel + perihelion estimate reported either way.
2 Fifth force: scalar-tensor reading must satisfy Cassini gamma bound
  with coupling large enough for galaxy boost, or screening factor
  required is quantified.
3 Galaxy: action profile (algebraic simple-nu, cosmic a0) pure-mode
  rescore on benchmark sparc171/oos/apertif333/wallaby188 via
  score_benchmark.py protocol; compare shipped gaslaw (beta=0.9 in
  scorer), zeroknob, rar, mond_textbook. Pass = median within 1.0 pp
  of gaslaw on SPARC and OOS. WALLABY reported, loss not hidden.
4 Sharpness tradeoff: mu_n family n=1,2,5,10,20 rescore SPARC+OOS+
  WALLABY; Solar-safe sharpness cost in galaxy median quantified.
5 EFE: mu_e, L_e, G_eff/G, anisotropy at ge/a0=0.1,0.5,1,1.82;
  shipped vortex law EFE absence stated.
No tuning after seeing scores; a0 variants labeled sensitivity.
