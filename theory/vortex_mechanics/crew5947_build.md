# Crew 5947 build — WEIGHT ILLUSION (inertia/equivalence from overlay)

Grade: PARTIAL (conditional), per prereg bars. Ledger 84 unchanged.
Script crew5947_check.py, seed 5947, rerun byte-identical summary.

T1 A_exp ∝ N^alpha, N=64..4096, MC rays, leaf r=1:
 D=1.5 alpha=1.057 (pred 1; >1 transient, A/N 2.47->3.08 approaching pi)
 D=2.0 alpha=0.997 (pred 1)   D=2.5 alpha=0.873 (pred 0.8)
 D=3.0 alpha=0.761 (pred 0.667; finite-size, A/N still falling 1.30->0.48)
 Shielding transition at D~2 confirmed qualitatively, exponents
 above asymptotic pred for D>2 at these N.

T2 equivalence eta=m_g/m_i variation across grid:
 I1 bare m_i∝N: eta max/min=6.44 (violation >>1e-12 bar)
 I2 wake-lag m_i=k*A_exp*tau_w, tau_w universal: eta max/min=1
    EXACT but by construction (same A_exp in weight and inertia) —
    conditional rescue, not derivation.
 I3 tau_w=L/c: eta max/min=30.1 (L 7.0..212)
 Composition r_leaf x2 at N=1024: A_exp ratio 1.26 (D3) .. 3.09 (D1.5);
 under I1 eta shifts by that factor, under I2 cancels.
 Differential compact vs diffuse, N=1024: I1 eta(D3)/eta(D1.5)=0.240;
 I2 =1.

T3 wake-lag tension (c_field=c stated): tau_w=eps*c/g.
 eps=0.5 -> tau_w=1.53e7 s; 1e-2 -> 3.06e5 s; 1e-4 -> 3056 s;
 1e-6 -> 30.6 s. tau_w<=1e-3 s needs eps<=3.27e-11 (Earth shadow
 fraction), tau_w<=1 s needs eps<=3.27e-8. So instantaneous inertia
 + push weight at c_field=c requires extreme transparency
 fine-tuning (named extra input / tension, not solved). Steady-v
 drag vanishes in lag model (wake adapts) — Galilean ok analytic.

T4 vortex relation: point-mass mu=a_bar/a_obs: x=0.1 mu=0.9988,
0.5:0.9055, 1:0.6127, 2:0.2288, 5:0.0390, 10:0.00991.
BTFR slope dlnVf/dlnM=0.25 exact (f->1).
Extended exp disks (M 1e9..1e11 Msun, Rd 1..5 kpc): mu at fixed
a_obs/a0 is NOT universal — bin 0.8-1.2: mu 0.00037..0.920,
max/min=2476, rel std 1.55; bin 2-4 max/min=1.39; 4-10: 1.12.
So additive vortex law != universal reduced-inertia mu(a_obs)
illusion; profile (r/r_M vs a_bar) carries separate information.

Verdict: weight-as-push + inertia-as-overlay-resistance CAN preserve
equivalence exactly, but only conditional on (i) inertia coupling to
the SAME exposed measure A_exp as weight, (ii) universal tau_w, and
(iii) eps<=3e-11 if tau_w<=1ms at c_field=c. Bare-count inertia and
size-lag inertia fail equivalence by factors 6.4 / 30 in-grid.
No derivation of (i)/(ii) from staircase/vortex data. Not SOLVED.
