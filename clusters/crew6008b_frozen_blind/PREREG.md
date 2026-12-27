# Crew 6008B preregistration — frozen model B blind score
Date frozen: 2026-12-26. Written and hashed BEFORE extracting Table 2
gas masses or scoring. Disclosure: Table 1 (names/z/MWL) was glimpsed
during catalog search; no fgas values extracted, no scores computed.
Same-agent extraction: holdout, not double-blind. Grade ceiling PARTIAL.

## Frozen model B (6007A, unchanged)
Screened d=1 combined model: a0(z)=a0*E(z), a0=1.043442e-10 SI,
E(z)=sqrt(0.3(1+z)^3+0.7), fs=0.01875, FB=0.157.
w(M,fgas) = 0.31*min(1,(fgas+fs)/0.157)   [model B retained-fraction]
fg_src = fgas + w*max(0,FB-fs-fgas); fb=fgas+fs; fb_src=fg_src+fs
Mbar=fb_src*M500; R500 from M500,500*rho_c(z), H0=70
gbar=G*Mbar/R500^2; excess=sqrt(a0(z)/gbar)
Ra0=sqrt(G*Mbar/a0(z)); N=max(1,R500/Ra0); conv=fb_src/fb
pred_boost = conv*(1+excess*(sqrt(fg_src)+sqrt(N*fs))/sqrt(fb_src))
obs_boost = 1/fb
Control same-mechanism MONDx2: nu=0.5+sqrt(0.25+a0(z)/gbar);
pred = conv*(1+2*(nu-1)). Same w, fs, a0(z), inputs.

## Sample (new, direct weak lensing)
Mulroy et al. 2019 LoCuSS, MNRAS 484,60: 41 clusters 0.15<z<0.30,
Table 1 MWL = direct Subaru weak-lensing M500 (Okabe & Smith 2016),
Table 2 Mgas within r500,WL; fgas=Mgas/MWL.
Exclude seen-sample overlap before scoring: Abell0209, Abell0773,
Abell1689, Abell1763 (seen12). Expected n=37.
Deviation disclosed: no uniform direct-WL individual group+fgas catalog
located; LoCuSS spans transition+clusters (~2-16e14), no M<1e14 groups.
Score once. No tuning, no rescore-as-blind after seeing results.

## Bar
Median<=15% AND mean<=15% AND worst<=40% abs error, AND beat
same-mechanism MONDx2 on median and mean. Report median/mean/worst,
signed median, mass bins <3e14 / >=3e14, wins vs control.
