# Crew 5957 build log — tick driving canon (2026-12-23) — PARTIAL
Prereg crew5957_prereg.md before script. Novelty: Kapitza=642/648
vacuum + 5954; voxel=315/317; 5957 absent. Ledger 84 unchanged.

## Numbers
tau=a/c=4.5796e-24 s, f_tick=2.1836e23 Hz, fundamental (1-bit flip
each tick, period 2tau) Omega=pi/tau=6.8599e23 rad/s.
hbar c/a=143.726 MeV, h/tau=903.058 MeV.
L:=omega0*tau (omega0 = order-parameter curvature freq; NOT fixed
by any canon equation found in preregistered T4 set).
T1: square-wave Kapitza s_eff=L/sqrt(6) exactly (series=closed form);
L=1 => s=0.40825, A_eff=1/24=0.041667, averaged basin 0.408,
well depth 0.003472. Waveform controls at L=1: sinusoid s=1/pi=
0.31831, triangular s=0.25820. s=0.408 lies in 5954 sampled enrich
bracket s=0.3 (6.56x rowP) to 0.5 (7.18x), cliff by s=1.0.
T2: exact square-drive Floquet trace=2 cosh(L)cos(L); L=1 trace=
1.66746 stable; boundary L*=1.87510 (trace=-2), s(L*)=0.76551;
omega0<4.0944e23 rad/s, hbar omega0<269.50 MeV. Zone-edge reading
omega0=2c/a (L=2): trace=-3.13125 UNSTABLE. Cos-drive kappa equiv
at L=1: 1/pi^2=0.10132 < 5954 bound 0.45402.
T3: tick-harmonic E2 shift = s^2/8 = L^2/48; L=1: +1/48=0.020833.
Bare 1/4 -> eff 13/48=0.270833 (+8.33%); eff exactly 1/4 needs bare
11/48=0.229167. Bare 0 -> 1/48, reaching 1/4 needs L=sqrt(12)=3.464
(s=1.414) — outside Floquet window (max shift there 0.07325) and
past selection cliff. Square wave a2=0 exactly: no temporal-2nd-
harmonic route to 1/4. Ratio NOT derived; tick only shifts it.
T5 ODE (nonlinear, at-rest start, phase g=+1): L=1 q0=0.1 bounded
max|q|=0.250 over 400 ticks; q0=0.39 escapes. At-rest basin
threshold q0*=0.139 at L=1 (0.34x averaged basin s; phase-dependent,
micromotion not on slow manifold); scan L=0.2/0.5/1.0/1.5 thresholds
0.0309/0.0726/0.1390/0.1393. L=2 linear escapes (max>10).
Code bug caught+fixed during run: stability coded |trace|<=1,
correct |trace|<=2 per prereg |cosh cos|<=1; L* recomputed.
Verify script (numeric Fourier sine coeffs, RK4 monodromy, L* scan):
all_pass=true; trace RK vs exact agree 1e-15, s numeric vs 1/sqrt6
agree 2e-11, L* bracket [1.87,1.88].

## Grade: PARTIAL
Derived conditional structure: s_eff=L/sqrt(6), exact Floquet window
L<1.87510, ratio-shift bound L^2/48<=0.0733 in window (cannot make
1/4 from bare 0). L=1 (omega0=c/a) is dimensional analogy, not a
canon equation — s=0.408 conditional, not derived. E2/|E1|=1/4
remains input; tick predicts eff 13/48 if bare is 1/4 at L=1.
Files: crew5957_{prereg.md,check.py,check.log,verify.py,verify.log,
summary.json,build.md}. Ledger/STATUS untouched.
