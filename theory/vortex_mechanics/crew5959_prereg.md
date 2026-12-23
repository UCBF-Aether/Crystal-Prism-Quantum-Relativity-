# Crew 5959 prereg — generations=3 from DRIVEN alternatives? Floquet sidebands/harmonics/classes + mass/alpha consequence
Date 2026-12-23. Written BEFORE computing.
Novelty grep (before prereg): ledger CPQR-SOLVED.md / STATUS.md counts:
crew5959 0/0, sideband 0/0, "Floquet replica" 0/0, quasienergy 0/0,
"generation class" 0/0, "driven alternative" 0/0; Floquet 6/3 (prior
635/638/894/1490 + 5954 driven stabilisation, none sidebands-as-
generations); harmonic 38/30 generic. Closed 5918-5956 not repeated:
5951 alternative-state postulate enrich 7.32x taken as given, 5956
canon does not imply it / 1 class or 2 with A2 bit (1+26) / mass-alpha
undetermined invariance taken as given, 5954 driven saddle stabilised
(s=delta/Omega, kappa*=0.45402, U_eff) taken as given.
Ledger 84 counted wins reported, not edited; STATUS untouched.

## Question
Does adding the 5954 periodic drive to the 5951 alternatives produce
EXACTLY 3 generation classes (not 1, 2, 4, 6, or infinite), and does it
then determine mu/e=206.768, tau/e=3477.44, alpha^-1=137.036, each
within 1%, with no fitted continuous parameter and no truncation chosen
to land on 3?

## Pre-listed routes (only these count; anything else = menu/numerology)
R1 Floquet replicas: quasienergy eps defined mod Omega; sidebands
   eps+n*Omega, n in Z. Count distinct states/classes (a) untruncated,
   (b) truncated |n|<=Nmax for Nmax=0,1,2,3, (c) under t->-t pairing
   n<->-n, (d) combined with the 5956 A2 bit (classes 1+26): signed
   and paired counts. A derivation of 3 requires a model-internal
   cutoff/selection rule, not Nmax=1 inserted by hand.
R2 Sideband weights: phase modulation weights w_n=J_n(a)^2, sum_n w_n=1.
   Check tail weight outside |n|<=1 for a in {0.1,0.3,0.5,1.0} (5954 s
   set) and a->0 limit: exactly-3-nonzero-sidebands possible?
R3 Spatial harmonics of driven f(t,x)=cos x-(1/4)cos2x
   -delta cos(Omega t)cos x: count spatial harmonics present; nonlinear
   response harmonic generation noted qualitatively (all orders).
R4 Mass formulas (generations = consecutive sidebands, in order):
   (i) additive Floquet ladder m_n=m0+n*Delta, n=0,1,2: parameter-free
       relation tau/e = 2*(mu/e)-1 tested against targets; also fit
       Delta/m0 to mu alone -> tau prediction, and to tau alone -> mu.
   (ii) geometric ladder m_n=m0*r^n: tau/e=(mu/e)^2 tested.
   (iii) Bessel-weight masses, e/mu/tau = n=2/1/0: mu/e=J1/J2,
       tau/e=J0/J2, and squared variant (J1/J2)^2,(J0/J2)^2. Scan
       a in (0,10] dense: does ANY single a put BOTH ratios within 1%
       (this grants a fitted a; failure is stronger, success is capped
       at PARTIAL unless a is in the discrete candidate set above)?
       Report best joint log-error and a at best.
R5 Alpha: (a) invariance: does any equation of the driven-alternative
   model (5951 functional + 5954 drive) contain alpha/charge? Derivative
   of every output wrt alpha. (b) Pre-listed candidate identifications
   only: alpha ?= A_eff=s^2/4, E2_eff=1/4+s^2/8, basin=s, depth=s^4/8
   for s in {0.1,0.3,0.5,1.0}; kappa*=0.45402 (5954); w_n(a)=J_n(a)^2,
   n=0,1,2, a in same set. Each vs alpha=1/137.036 within 1%?
   Count numerology outside this list not credited.

## Bars
SOLVED: exactly 3 classes from R1/R2/R3 with model-internal cutoff (no
hand truncation, no extra bit), AND R4 one formula gives mu/e and tau/e
both within 1% with parameters only from the discrete candidate set,
AND R5 alpha within 1% from a pre-listed identification with mechanism.
Ledger then +1 (only then edit CPQR-SOLVED.md).
PARTIAL: quantified no-go — replica identity/truncation arithmetic,
class counts !=3 or infinite, R4 formulas miss 1% bars by stated
factors, alpha undetermined by invariance + candidate menu misses.
NOT SOLVED: routes ill-defined or numbers do not support even the no-go.
Independent verify script (different method: explicit Floquet harmonic
matrix / mpmath-free Bessel series, seed-free identities) must agree.
