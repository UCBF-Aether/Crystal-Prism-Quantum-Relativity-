# Crew 6006A preregistration (frozen before extraction/scoring)
Date: 2026-12-26
Exact combined model from Crew 6004C/6005A, no changes:
- screened d=1 vortex, a0=1.043442e-10, a0eff=a0*E(z), Om=0.3,H0=70
- fstar=0.015/0.8=0.01875 primary (ICL leg frozen)
- fg_src=max(fgas,0.157-fstar) reservoir
- R500 from M500=500 rho_c(z) 4pi/3 R^3; gbar=G*Mbar_src/R^2
- excess=sqrt(a0eff/gbar); Ra0=sqrt(G*Mbar_src/a0eff); N=max(1,R/Ra0)
- combined=(fb_src/fb)*(1+excess*(sqrt(fg_src)+sqrt(N*fstar))/sqrt(fb_src))
- control MONDx2 same mechanism: (fb_src/fb)*(1+2*(nu-1)), nu=0.5+sqrt(0.25+a0eff/gbar)
- obs boost=1/(fgas+fstar)
Sample selection rule (before extraction): weak-lensing M500 + fgas from ONE uniform
published catalog, redshift-spanning (must include z<0.3 and z>0.5 if catalog allows),
excluding every cluster scored in 5999B merging 7, 6003B/6004 seen 12, 6005A X-COP 10.
Take ALL catalog clusters meeting completeness (z, WL M500, fgas) and exclusion rules,
up to n=20; if more, take every cluster sorted by name (no cherry-picking by score,
scores not computed during extraction). Minimum n=8 or report failure to meet sample bar.
Bar: median<=15 mean<=15 worst<=25 AND beat same-mechanism MONDx2 median+mean.
Sensitivity (not primary): Chiu measured fstar scaling /0.8 ICL, as 6005A.
Honesty: same agent extracts after hashing this file; holdout not double-blind;
coherence d=1 setting; fstar assumed primary; catalog systematics named.
