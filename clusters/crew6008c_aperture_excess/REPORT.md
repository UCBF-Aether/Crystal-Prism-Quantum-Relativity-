# Crew 6008C — aperture excess turn-on derive R200

**Grade: PARTIAL (candidate stack passes seen-anchor bar) / NOT SOLVED.
Ledger untouched (84).** `PREREG.md` before final run, `crew6008c.py`,
`run.log` (rerun identical). Reads 6007B (aperture extrapolation broken
at R200, +36..+91%) and 6003C (cluster turn-on r0~181 kpc Bullet,
0.355 Ra0, setting). Anchors/inputs identical to 6007B: Perseus,
sample mean, low-fgas group — seen, diagnostic, no blind claim.

## Derivation: aperture-consistent excess profile
6007B reused the R500 asymptotic formula at each aperture:
B=1+N_enc·mult(N_enc), N_enc=R/Ra0(<R)=sqrt(a0/gbar(<R)). That
recomputes the system at every radius, so pred boost rises with
aperture while obs boost 1/fb(<R) falls. Aperture-consistent form:
excess mass profile with Vf,mult fixed by total baryons Mb(<R200),

  E(R) = mult·Vf²·T(R)·S(R)·R/G,   B(R) = 1 + E(R)/Mb(<R),

T(R)=(1-exp(-(R/r0)^beta))² vortex turn-on, beta=0.887, S(R) any
further radial factor. Identity: at R200 saturated (T=S=1) this
equals 6007B exactly (+47.5/+35.5/+79.2% err) — fixed-total alone
cannot move the R200 leg, it only worsens R500 (+35.1/+27.8/+64.4%)
because Mb(<R500)<Mb,tot inflates E/Mb there. Boost-ratio direction
is fixed (pred now falls R500→R200), magnitude is not.

## Proof: turn-on alone cannot fix R200
Required suppression on saturated excess, S_req=(obsB-1)/(B_sat-1):
Perseus 0.708→0.628, sample 0.755→0.705, group 0.591→0.527
(R500→R200). S_req<1 and decreasing outward, S200/S500=0.89-0.93.
Turn-on T is increasing, T200/T500>=1 for every r0 — wrong sign.
r0 scan (Perseus): r0=0.355Ra0,tot +34.5/+47.5%; r0=Ra0,tot
+13.9/+39.8%; r0=1.5Ra0,tot -6.2/+26.0%; r0=2Ra0,tot -22.1/+11.6%.
No r0 fits both apertures. What is needed is a turn-OFF: observed
excess mass E_obs=Mtot-Mb grows as R^alpha, alpha=0.72/0.84/0.73
(Perseus/sample/group), not isothermal alpha=1 (flat Vf). Excess
velocity squared must fall ~R^(alpha-1) beyond R500 — finite-domain /
external-field / coherence-loss physics, not in current premises.

## Candidate D: S = min(1, N_enc^-1/4)
S=(Ra0(<R)/R)^1/4 gives E~R^3/4 at fixed Ra0, alpha=0.75 inside the
required 0.72-0.84 band. With T(r0=0.355Ra0,tot)~1 at cluster
apertures: err500/err200 = Perseus +1.1/+9.6%, sample -4.3/-3.0%,
group +2.6/+14.3%. Six-leg |err| median/mean/worst 3.7/5.8/14.3%
vs A (6007B reuse) 28.3/31.7/79.2%, B/C 41.5/48/79.2%. Preregistered
bar passed on seen anchors. Honest caveats, all load-bearing:
- Exponent 1/4 is NOT derived. Sensitivity p=1/8: 21.7/23.4/42.8;
  p=1/4: 3.7/5.8/14.3; p=1/3: 9.9/7.8/12.9 (worst better, median
  worse); p=1/2: 26.3/26.1/34.9. Broad optimum, seen anchors only —
  post-hoc candidate, exactly the 6004C-stack situation.
- r0=0.355Ra0,tot is the 6003C Bullet setting, not derived; with
  r0=Ra0,tot instead D would underpredict R500 (T~0.82-0.87).
- S_req ratio 0.89-0.93 vs S ratio N_enc^-1/4 ~0.95-1.01: candidate
  matches absolute S at R500 better than its radial slope; R200
  residuals (+9.6/+14.3% Perseus/group) carry that mismatch.
- M200/R200 anchors are NFW c=4 extrapolations of M500 (6007B),
  fb profile two-point, fs held constant fraction — profile inputs
  are settings, uniform measured fgas(R)+lensing M(R) still owed.
- Group leg improves most, consistent with 6006A overprediction
  being partly this same missing suppression (S~0.61 at N_enc~7.3),
  but that is a consistency note, not a derivation of group domain.

## Prediction / verdict
Frozen candidate D predicts, for uniform lensing+gas profiles:
excess-mass slope alpha~0.75 between R500 and R200 (kill: alpha
consistent with 1.0, or alpha<0.5, on massive clusters), boost
falling with aperture at the D rate, and S suppression growing
toward groups as N_enc^-1/4. Blind-score D once on a new uniform
direct-WL sample with measured fb(R) at both apertures, R500 and
R200 legs separately, vs A and MOND controls; do not retune p/r0.
Upgrade to SOLVED needs S derived — finite vortex domain,
external-field cap, or coherence loss giving alpha=3/4 (or the true
alpha) from the field equation — plus blind pass. Until then:
turn-on derived insufficient, turn-off candidate named, PARTIAL.
WALLABY galaxy dual-bar loss unchanged.
