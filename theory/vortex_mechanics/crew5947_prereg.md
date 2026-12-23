# Crew 5947 prereg — WEIGHT ILLUSION: inertia/equivalence from fractal overlay + push field

Date 2026-12-23. Cory vision: mass fractals combining = illusion of weight.
Fresh angle ONLY: resistance/inertia from overlay, equivalence-principle
consequence, push-field weight, relation to vortex law.
Given (not novelty): V^2=Vbar^2+Vv^2, Vv^2=a0*r*f, f=1-exp(-x^beta),
x=r/r_M, r_M=sqrt(G*Mbar/a0), beta=0.887, a0=1.043442e-10 m/s^2,
BTFR Vf^4=G*Mbar*a0. Context: 5932 push/Le Sage NOT SOLVED (attenuation
beta=1 vs 0.887, saturation exponents), 5931 fractal overlay NOT.
Closed, do not repeat 5918-5944: Le Sage saturation/attenuation shape
fits, fractal shell counting, ker/row/sign scans.
Novelty grep before compute: "weight illusion"/"equivalence principle"
absent as a crew result in CPQR-SOLVED.md; Crew 5931/5932 absent from
STATUS.md grep (their files exist); inertia-from-overlay / wake-lag /
reduced-inertia mu reinterpretation not in 5931/5932 summaries.

## Model under test (inputs named in advance)
Body = fractal cluster of N constituents, fractal dimension D, size L,
exposed (unshadowed) cross-section A_exp(N,D,composition).
Push weight: F_g = P * A_exp * eps_shadow(source)  [P=push pressure]
=> gravitational coupling m_g ∝ A_exp.
Inertia candidates:
 I1 bare:      m_i ∝ N                      (additive constituent mass)
 I2 wake-lag:  drag F=-k*A_exp*(v-v_wake), tau_w dv_wake/dt=v-v_wake
               => steady accel a: lag=a*tau_w, F=-k*A_exp*tau_w*a,
               m_i = k*A_exp*tau_w, tau_w UNIVERSAL (field constant)
 I3 size-lag:  same but tau_w = L/c_field (wake refills across body)
Equivalence ratio eta = (m_g/m_i) normalised; variation across
N, D, L, constituent radius = predicted Eotvos violation.
External bar used: eta variation must be <1e-12 (conservative;
MICROSCOPE-class bounds are ~1e-15, not re-derived here).

## Tests
T1 A_exp scaling: Monte-Carlo rays through hierarchical fractal
clusters (branching, D in {1.5,2.0,2.5,3.0} approx by construction,
N spanning >=2 dex). Fit A_exp ∝ N^alpha(D). Prediction to check:
alpha~1 for D<2 (transparent), alpha~2/D for D>2 (saturated surface).
T2 Equivalence: eta variation (max/min-1) across T1 grid for I1,I2,I3,
plus composition change (constituent radius x2 at fixed N,D).
T3 Wake-lag consistency: push momentum flux gives k~P/c_field, so
g = eps_shadow*c_field/tau_w => tau_w = eps*c_field/g (c_field=c
assumed, stated). Tabulate eps in {0.5,1e-2,1e-4,1e-6}: tau_w,
and eps required for tau_w<=1e-3 s (inertia effectively instantaneous
in lab). Also steady-velocity drag in lag model (must vanish as
wake adapts: Galilean check, analytic) vs transient damping time.
T4 Vortex relation, reduced-inertia reading: mu = a_bar/a_obs with
a_obs=a_bar+a0*f(x). Point mass: a_bar=a0/x^2, tabulate mu(x),
x in {0.1,0.5,1,2,5,10}, BTFR exponent check. Extended exp disk:
a_bar(r) analytic Bessel form, grid M,Rd; at fixed a_obs/a0 bins,
scatter of mu across profiles (is mu a universal function of
a_obs/a0, or profile-dependent?). Differential: compact (D=3,
saturated) vs diffuse (D=1.5) body in same vortex field under
I1 vs I2 — predicted differential acceleration.

## Bars (fixed before compute)
SOLVED: m_i ∝ A_exp DERIVED (not assumed via wake ansatz) with
tau_w universal from named field constants; eta variation <1e-12
across T1/T2 grid; tau_w<=1e-3 s without eps fine-tuning below
1e-6 or equivalent extra input; vortex mu universal (scatter <1%
at fixed a_obs) and BTFR exact. Ledger 84->85 (report only).
PARTIAL: equivalence exact CONDITIONAL on named extra input(s)
(e.g. I2 same-exposed-measure + universal tau_w), with quantified
failure of I1/I3 (eta variation >>1e-12), quantified T3 tension,
and T4 point-mass exactness + profile scatter number.
NOT SOLVED: no conditional route gives eta<1e-12, or T4 mu scatter
and T3 tension both fatal with no named rescue input.
No fitting beta/a0. No new free parameter credited as derivation.
