# Crew 6041 PREREG — Wide-binary discriminator, tidal vs Debye (frozen before compute)

Question: freeze a quantitative, falsifiable wide-binary prediction packet
that separates the screening branches left standing by 6012B/6026/6030/
6033/6036, with kill/survive bars stated before any data look. No data
are scored in this crew; this is a prediction freeze, not a fit.

Frozen inputs (imported, not refit): a0=1.043442e-10 m/s2 (cosmic),
ge=1.9e-10 m/s2 (eta=1.821), mu_n(x)=x/(1+x^n)^(1/n), n=pi/2,
Debye chi_E=7e5 at 1 AU, lambda=1e4 AU (6026), Tc=1.85e-25 s^-2
(6033 Sun calibration), chi_gen>=43.7 Q2 threshold (6026/6030).

Frozen estimator: boost B(s,M)=g/g_N, g_N=GM/s^2, equal-mass pair.
Unscreened EFE branch U: algebraic AQUAL proxy, external field
perpendicular (angle-average stand-in, frozen): mu(sqrt(g^2+ge^2)/a0)*g=g_N.
Isolated (no EFE) shown only as upper bracket. Screened branches replace
a0 by a0eff=a0/(1+chi_mid) in the same equation.
- A/B (6012B threshold/scale): D~1 at wide binaries => B=B_U.
- Debye cloud: chi_mid = 2*chi_E*(AU/(s/2))*exp(-(s/2-AU)/lambda)
  (both stars, equal mass; chi_E mass-independent as frozen in 6026).
- Tidal scalar (6036): domain radius per star R_T=(2 G M_star/Tc)^(1/3);
  chi_mid = 43.7*(R_T/(s/2))^6 (T^2 profile, anchored at the minimum
  Q2-passing chi at domain edge; conservative minimum screening).

Grid frozen: s = 1,2,5,10,15,20,30,50 kAU; M_tot = 0.5,1,2 Msun.
Transition separation s_tr defined by chi_mid(s_tr)=43.7.

Bars:
B1 Separation: at s=5 and 10 kAU, M=1, |B_U - B_screened| >= 0.08
   for both screened branches (else discriminator is toothless).
B2 Branch split: s_tr(Debye) mass-independent (ratio s_tr(2)/s_tr(0.5)
   in [0.99,1.01]) while s_tr(tidal) scales M^(1/3) (ratio in
   [1.55,1.62]); and s_tr values differ by >=20% at M=1.
B3 Sharpness: tidal B rises from <=1.02 to >=0.9*B_U within a factor
   <=2.5 in s around s_tr; Debye transition is broader (factor >= tidal).
B4 Newtonian control: B_N=1 exactly; screened B at 5 kAU within 0.02 of 1.
B5 Packet completeness: kill/survive criteria per branch with required
   measurement precision, frozen bins, no post-hoc bin moving.
Grade: CONSTRUCTED frozen packet if B1-B5 pass; NOT a physics solve,
ledger untouched. Push to GitHub if CONSTRUCTED (standing rule).
