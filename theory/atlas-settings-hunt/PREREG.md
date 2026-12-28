# Crew 6085 — Atlas Numbers Hunt for Crystal Prism Settings: Preregistration

Date: 2026-12-28. Written BEFORE the search script is run. Cory's order:
"Surprise me: Atlas numbers hunt for Crystal Prism settings", groundbreaking
aim, disciplined, no numerology.

## Question

Do Atlas invariant numbers (counts, ranks, eigenvalues, multiplicities,
valencies, collision numbers, distinct-value counts, entropy) combine in
simple exact expressions to give Crystal Prism / physics settings
(alpha, beta, kappa, Sigma, a0 ratio, gas-law coefficients, mass ratios),
beyond what chance produces under the same grammar?

## Targets (fixed now)

Discovery set (dimensionless only; dimensionful numbers excluded because
their values are unit conventions):
- alpha_inv = 137.035999177 (CODATA 2022), precision cap rel 1e-9
- alpha = 1/alpha_inv
- beta = 0.887 (canonical vortex exponent, fitted; 3 s.f.),
  precision cap rel 6e-4 (rounding floor; fit uncertainty larger)
- kappa = 0.8614 (scaffold), cap rel 6e-5
- Sigma = 0.8859113315254035 (scaffold; NOTE Sigma is DEFINED with a
  136/240 factor, so any hit using 136/240 is circular and flagged),
  cap rel 1e-4 (input-limited)
- a0_ratio = 1.043442/1.1375 (cosmic/local a0), cap rel 5e-5
- S_coeff = 0.07607 (Cory E=mc2 form S(theta) coefficient), cap rel 7e-5
- gas1 = 0.682, gas2 = 0.157, gas3 = 0.318 (gas-law coefficients, fitted,
  3 s.f.), caps rel 8e-4 / 3.2e-3 / 1.6e-3

Holdout set (same grammar, reported separately; never used to choose
grammar, atoms, or tiers):
- sin2_thetaW = 0.23122, Omega_Lambda = 0.6847, n_s = 0.9649,
  alpha_s = 0.1179, mp/me = 1836.15267343, mmu/me = 206.7682830,
  mtau/me = 3477.23, mn/mp - 1 = 0.00137841931

Known calibration rhyme, excluded from discovery claims: 137 Atlas
positions vs alpha_inv (rel err 2.6e-4), already known and already
labelled rhyme-only in the programme.

## Atoms (fixed now)

Atlas invariant values with provenance labels, listed in atoms.py:
family counts (960, 135, 1120, 2215), roots/positions/shells
(240, 136, 137, 11, 12), fibers (60, 64, 13), E6 positions
(35, 51, 64, 72, 80, 120, 408, 512), bridges/ranks (85, 785, 84, 26),
triples (145152000, 10, 20, 22, 11, 6), L values (6, 10, 12, 14, 16, 18),
quadruples (4453, 1761, 488, 2204, 483, 306, 1), distinct-value counts
(4452, 4451, 4437, 4408, 2844), eigenvalues/multiplicities
(56, 28, 8, 2, 4; 1, 8, 35, 112, 84), valencies/multiplicities
(81, 270, 648, 120; 35, 84, 700, 300), SRG (135, 64, 28, 32),
subsystem censuses (24192, 3150, 11200, 120, 40320, 7560, 30240, 27, 45,
192), pair orbitals 587, d2 values 76/77, overlay layers
(2, 4, 12, 20, 32, 54, 114), E7 census (126, 112), generalization
numbers (E6 204/202, E7 103/99, D8 17, 66 censuses), Mission 014/015
numbers (133, 3108, 184, 21, 19, 1241, 1222, 274, 1680, 50820),
ranks 1-8, 14 four-entry subsets, 16 energies, 24 D4 roots, 36/63/40
generalization family counts, 48, 49, 61, 77, 99, 103, and the entropy
H = 0.4132331253 bits (only non-integer atom).
No other integers may be introduced after seeing results. Small integers
that are not Atlas invariants (e.g. 9, 15, 25, 100) are NOT atoms.

## Grammar tiers (fixed now; complexity = node count)

- T1 (complexity 3): a/b for atoms a, b.
- T2 (complexity 4-5): sqrt(a/b), (a/b)^2, 1 - a/b, 1 + a/b, a/(a+b).
- T3 (complexity 5-7): a + c/d, a - c/d (a atom, c/d ratio);
  (a/b)*(c/d); (a/b)+(c/d); (a/b)-(c/d).
- T4 (complexity +2 per constant factor): T1/T2 expressions times
  pi^k phi^m e^n sqrt2^p sqrt3^q, exponents in {-2,-1,1,2} with at most
  two constant factors; also a + const and a - const for const in
  {pi, phi, e, sqrt2, sqrt3, ln2, H}.
- PSLQ: integer relations among [target, 1, pi, phi, ln2, sqrt2, sqrt3, H]
  with coefficient bound reported; a PSLQ hit counts only if coefficients
  are small (max |coeff| <= 30) AND it survives the null comparison.

## Scoring and verdict rules (fixed now)

- Report for every target and tier: best expression, value, relative
  error (and %), complexity, nominal trial count.
- Score_bits = -log2(rel_err) - 2*complexity. Higher is more surprising
  before trials correction; null controls supply the trials correction.
- Precision cap: a hit closer than the target's cap earns no extra
  credit; effective rel_err = max(rel_err, cap) for fitted targets.
- Null controls: (i) 400 random targets log-uniform in [0.05, 5000]
  plus 400 uniform in [0.05, 2], same grammar T1-T3, best-hit
  distribution per tier; (ii) 50 random atom sets (same count, log-uniform
  integer magnitudes matched to the real atom range) against the real
  targets, T1-T2.
- A discovery claim requires ALL of: best hit beats the 99th percentile
  of the matched null best-hit distribution at the same tier; complexity
  <= 7; not circular (no definitional factor); not the known 137 rhyme;
  and a mechanism story that makes a falsifiable prediction.
- Labels: DERIVED only with a mechanism + prediction confirmed on
  holdout; ANCHORED if a measured input is used; FIT if chosen post-hoc
  from many trials; RHYME if close but null-expected. Default label for
  anything found here is FIT/RHYME. No derivation claim from post-hoc
  search alone, whatever the error.
- Near misses and failures are reported, not hidden. Trial counts are
  nominal grammar sizes, stated per tier.

## Falsification

Any candidate relation is falsified by: a better null hit at same tier,
failure on holdout targets of the same family, dependence on a
non-Atlas integer, or a mechanism prediction failing. The hunt itself
is falsified as "groundbreaking" if no hit passes the discovery bar;
that negative result is a valid, reportable outcome.

Amendment (2026-12-28, after first run, before verdict): null controls
refined for magnitude matching only — random-target percentiles computed
within a factor-3 magnitude window, random atom sets decade-matched to
the real atom magnitude profile. Grammar, atoms, targets, tiers, and
verdict rules unchanged. Reason: unmatched nulls confound ratio density
with target magnitude.
