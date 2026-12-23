# Crew 5961 prereg — SIDEBAND CUTOFF + MASS MAP from staircase folds 12/18/30 / triality under Kapitza drive
Date 2026-12-23. Written BEFORE computing.
Novelty grep (ledger CPQR-SOLVED.md / STATUS.md, case-insens. counts):
crew5961 0/0, "Crew 5961" 0/0, sideband 0/0, "chiral drive" 0/0,
"Bessel zero" 0/0, "mod 30" 0/0, "fold cutoff" 0/0; Coxeter 19/15,
Kapitza 6/4, triality 46/45, Magnus 10/9 (all prior generic/other
routes). Closed 5918-5959 NOT repeated; taken as given: 5959 Floquet
replicas = one state, '3' = hand truncation Nmax=1, additive tau/e
-88.1%, geometric +1129%, Bessel scan (fitted a) best -45.4%/+83.0%;
E8 triality 48 = 2x(8V+8S++8S-), e/mu degeneracy theorem (no E8
function splits 8a/8b); 5954 Kapitza drive, kappa*=0.45402316687,
s=delta/Omega candidates {0.1,0.3,0.5,1.0}. Ledger 84 unchanged
unless SOLVED-grade; do not edit ledger/STATUS otherwise.
Targets: mu/e=206.768, tau/e=3477.44, tau/mu=16.817. Bar: both
mu/e and tau/e within 1%, NO fitted continuous parameter.

## Question
Can (a) staircase folds h(E6)=12, h(E7)=18, h(E8)=30 (Coxeter
numbers) or D4 triality under the 5954 Kapitza drive supply a
model-internal generation-3 cutoff (exactly 3, not 1/2/4/6/inf,
no hand truncation), and (b) a sideband amplitude/energy mass map
with every parameter fixed discretely by folds/triality/5954 give
mu/e and tau/e both within 1%?

## Pre-listed routes (only these count)
R1 Fold identification cutoff: sideband index n in Z identified
   mod h for h in {12,18,30} singly; simultaneously (mod lcm);
   common identification (mod gcd); n mod 3 (triality quotient).
   Count classes each. Also staircase-step counting: E-series
   exceptional {E6,E7,E8}=3 vs E3..E8, vs all exceptional
   {G2,F4,E6,E7,E8}; exponent counts = ranks {6,7,8}. A cutoff
   derivation must not choose the list/start to land on 3.
R2 Triality x Kapitza symmetry class of Floquet-Magnus H_eff in
   generation space: (i) S3-invariant drive, (ii) drive picking
   one triality axis (S3->S2), (iii) chiral drive (cos/sin pair,
   commutator in A2 sign rep). Eigenvalue patterns derived
   symbolically (3x3 matrices, exact); test pattern relations
   against targets: degeneracy, 1+2 split, arithmetic progression
   (tau+e)/2 = mu.
R3 Bessel truncation theorem: phase-modulation weights J_n(a)^2.
   Claim to test: for every a>0 infinitely many J_n(a) != 0
   (first zero j_{n,1} > n, so J_n(a)>0 for n >= a, n>=1);
   a=0 gives 1 sideband. Hence exactly-3-nonzero impossible for
   ALL a (strengthens 5959 generic-a). Numeric check on grid
   a in {0.1,0.5,1,2.5,5,10}: sign of J_n for n>=ceil(a).
R4 Discrete-amplitude mass map (NO scan, NO fit): a in fixed set
   A = {kappa*=0.45402316687} U {0.1,0.3,0.5,1.0} (5954 s) U
   fold ratios {18/12, 30/18, 30/12, 12/18, 12/30, 18/30,
   (30-18)/12, 6/12, 6/18, 6/30}. Maps (e/mu/tau = n=2/1/0):
   mu/e=J1/J2, tau/e=J0/J2; squared variant (weights inverse).
   Report every a, both errors; hit = both within 1%.
R5 Fold-energy mass families (parameter-free relations):
   generations at h=12,18,30. Families: m ~ h^p p in {1,2,3,4};
   m ~ exp(c h) (c cancels in ln-ratio relation
   ln(tau/e)/ln(mu/e) = (30-12)/(18-12)); m ~ c^h same relation;
   additive m ~ alpha+beta h (relation (tau/e-1)/(mu/e-1)=3);
   power relation ln(tau/e)/ln(mu/e)=ln(30/12)/ln(18/12).
   Compare each predicted relation number vs observed.
   Note arbitrary f(h) through 3 points = interpolation, not
   prediction; only named families count.
R6 Sideband-energy map, fold-fixed spacing: m_n ~ (1+n*h)^p and
   m_n ~ (1+n/h)^p, n=0,1,2, h in {12,18,30}, p in {1,2}.
   mu/e, tau/e vs targets, both-within-1% test.

## Bars
SOLVED: R1/R2/R3 yields exactly 3 from model-internal rule (no
list/start/truncation chosen to land on 3) AND one R4/R5/R6 map
gives mu/e and tau/e both within 1% with zero fitted parameters.
Then ledger +1 (only then edit CPQR-SOLVED.md).
PARTIAL: quantified no-go — class counts !=3 / infinite tower per
sector, symmetry patterns miss by stated factors, discrete maps
all miss 1% bar by stated margins, relations in R5 miss.
NOT SOLVED: routes ill-defined or numbers fail to support no-go.
Independent verify script (different method: mpmath-free Bessel
series + exact rational/symbolic pattern algebra) must agree.
