# Crew 5961 build log — SIDEBAND CUTOFF + MASS MAP (folds 12/18/30, triality x Kapitza)
Date 2026-12-23. Grade: PARTIAL (quantified no-go). Ledger 84 unchanged, not edited; STATUS untouched.
Files: crew5961_prereg.md (before computing), crew5961_check.py/.log,
crew5961_verify.py/.log (independent: Bessel power series, numpy circulant
eig, exact fractions — ALL PASS), crew5961_summary.json. Rerun exit 0,
summary md5 identical (fdf2449d...), log identical.

## Results
R1 cutoff: sideband n mod h gives 12/18/30 classes; simultaneous mod
lcm=180; common mod gcd=6. Never 3. Mod-3 (triality quotient) gives 3
sectors only by inserting the triality order, and each sector is an
infinite tower n=3k+r — sectors, not generations. "3 staircase steps"
requires choosing the exceptional-E list {E6,E7,E8} by hand (E3..E8=6,
all exceptional incl G2/F4=5; exponent counts = ranks 6/7/8). No
model-internal generation-3 cutoff from folds.
R2 triality x Kapitza: symmetry fixes pattern class only. S3 or
Z3+time-reversal, or S2 axis drive: 1+2, one pair exactly degenerate
(e/mu theorem survives the drive). Chiral Z3 circulant: eigenvalues
a+2r cos(phi+2pi k/3), all split for general phi (phi=pi/2 arithmetic:
mu pred 1739.22, +741%). Exact mass fit needs r/a=0.91671,
phi=3.024 deg — 2 fitted params for 2 ratios, zero prediction, neither
fold/triality-discrete; 5954 kappa*/s fix neither phi nor r/a. Special
phi {0,pi/6,pi/4,pi/3,pi/2,2pi/12,2pi/18,2pi/30} with r fitted to mu
(diagnostic): tau misses -14.2% to -94.1% (fold phis -88.1/-82.9/-72.9%).
R3 theorem (strengthens 5959): first Bessel zero j_{n,1}>n, so
J_n(a)>0 for all n>=a, n>=1 — infinitely many nonzero sidebands for
EVERY a>0; a=0 gives 1. Exactly-3-nonzero impossible for all a, not
just generic a. Grid a={0.1,0.5,1,2.5,5,10} all-positive confirmed.
R4 discrete amplitude map (30 candidates, a from kappa*/5954 s/fold
ratios, linear+squared, zero fitting): 0 hits both-within-1%. Best
joint a=6/18 squared: mu -31.0%, tau +43.6%.
R5 fold-energy families: parameter-free relations miss — exp-in-h
predicts ln(tau/e)/ln(mu/e)=3 vs observed 1.529; power-in-h predicts
2.260; additive-in-h predicts (tau/e-1)/(mu/e-1)=3 vs observed 16.89;
h^p p=1..4 mu misses -99.3%..-97.6%. Arbitrary f(h) through 3 points
is interpolation, not prediction.
R6 sideband-energy fold spacing (1+n*h)^p / (1+n/h)^p, h=12/18/30,
p=1/2: 0 hits; closest mu h=12 p=2: 169 (-18.3%), tau 625 (-82.0%).

## What is missing (new, not re-runs)
A CPQR mechanism fixing the chiral-drive phase phi and r/a (or any
sideband amplitude a) at discrete values — currently phi, r/a, a are
all free inputs, and the values masses require (phi=3.024 deg,
r/a=0.9167) match no fold/triality number. Or a cutoff that is not
mod-h / mod-3 / list choice. Do not re-run: mod-h class counts,
circulant pattern classes, discrete-a Bessel menu, fold-family
relations (all closed here); 5918-5959 closed as before.
