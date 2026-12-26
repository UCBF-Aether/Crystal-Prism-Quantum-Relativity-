# Crew 6005A preregistration (frozen before scoring new sample)
Date: 2026-12-26
Exact combined model from Crew 6004C, no changes:
- screened d=1 vortex, a0=1.043442e-10, a0eff=a0*E(z), Om=0.3,H0=70
- fstar=0.015/0.8=0.01875 (ICL leg, as frozen in 6004C)
- fg_src=max(fgas,0.157-fstar) reservoir
- R500 from M500=500 rho_c(z) 4pi/3 R^3; gbar=G*Mbar_src/R^2
- excess=sqrt(a0eff/gbar); Ra0=sqrt(G*Mbar_src/a0eff); N=max(1,R/Ra0)
- screened=(fb_src/fb)*(1+excess*(sqrt(fg_src)+sqrt(N*fstar))/sqrt(fb_src))
- control MONDx2 same mechanism: (fb_src/fb)*(1+2*(nu-1)), nu=0.5+sqrt(0.25+a0eff/gbar)
- obs boost=1/(fgas+fstar)
Sample: X-COP clusters not in 6003B/6004 seen 12 and not merging seen 7, complete uniform M500+fgas: A1644,A85,A2319,A3266,A3158,A1795,RXC1825,A644,A2029,Zw1215 (n=10; A2142 excluded seen, A2255 excluded incomplete fgas in sources used)
Bar: median<=15 mean<=15 worst<=25 AND beat same-mechanism MONDx2 median+mean.
Sensitivity (not primary): Chiu measured fstar scaling /0.8 ICL.
Honesty: same agent extracted sample after freezing formula in this file; hydrostatic M500 not weak-lensing, low-z so a0(z) leg weak; fstar assumed not measured primary.
