# Crew 5949 prereg — CONVERGENCE MULTIPLICITY: 2-photon smash -> mass
Date: 2026-12-23. Written BEFORE computing.

## Vision / question
Cory: light has no mass until you smash 2 photons; single-point
convergence creates mass. Angle (2): can convergence counts /
multiplicities (photon number, shell multiplicity, fiber counts) give
generation ratios
  mu/e = 206.768,  tau/e = 3477.44,  tau/mu = 16.817
(two independent; third is quotient) within 1% WITHOUT fitting?
Assignment rule must be stated in advance; choosing integers to match
the targets is fitting and cannot grade SOLVED/PARTIAL.

## Novelty (grep before computing)
- CPQR-SOLVED.md and STATUS.md: "Crew 5949" 0, "crew5949" 0,
  "convergence multiplic*" 0, "convergence count" 0,
  "two-photon|2-photon|photon smash" 0 in both.
  "shell multiplic*" 2/2 and "fiber count" 6/0 are older unrelated hits;
  no convergence-count mass entry.
- Closed, NOT repeated: 5918-5947, in particular Crew 5945 mass overlay
  (uniform: Coxeter-plane multiplicity 1, 8 shells x 30, S(q)
  direction-invariant; NOT SOLVED) and the given e/mu degeneracy
  theorem (E8-invariant quantities give ratio 1). This crew does NOT
  rerun overlay density / staircase counts / alignment histograms /
  fractal branching. New ingredient only: (a) photon-number
  combinatorics of a single-point convergence (pairs/triples/... that
  must meet at one point), (b) zero-momentum convergence fibers:
  k-tuples/subsets of E8 root directions summing to zero (momentum
  conservation at the convergence point) — a fiber count over the
  zero vector, not a projected-density overlay.

## Physics frame (stated, not fitted)
2 photons energies E1,E2, angle theta: invariant mass
  m^2 c^4 = 2 E1 E2 (1 - cos theta).
Head-on equal E: m c^2 = 2E. Count alone fixes no scale; a count-only
theory needs (i) a photon-energy unit E0 (one scale, cancels in ratios)
and (ii) a rule m = E0 * f(N) or m = E0 * g(count_k), plus (iii) a
generation assignment rule. Primary assignment, fixed now:
generations = consecutive convergence orders k = 2,3,4 for e,mu,tau
(2-photon smash is the minimum that makes mass, per the vision).
Any other assignment is SECONDARY/selection-penalised, trials counted.

## Preregistered families
F1 Photon-number combinatorics, PRIMARY k=2,3,4, f in:
   N (energy sum), N^2 (coherent amplitude squared), C(N,2) (pairwise
   smashes), N(N-1) (ordered pairs), 2^N, N! , C(N,2)^2.
   Predicted mu/e=f(3)/f(2), tau/e=f(4)/f(2). 7 constructions.
F2 Zero-momentum convergence fibers on 240 E8 roots (directions a
   photon can arrive from; convergence at a point needs sum=0):
   A_k = # ordered k-tuples WITH repetition summing to 0, k=2..6;
   Z_k = # unordered k-subsets (distinct roots) summing to 0, k=2..5
   (k=6 only if enumeration is cheap via meet-in-the-middle counts,
   decided by runtime, reported either way).
   PRIMARY: e,mu,tau = k=2,3,4, mass ~ A_k resp. Z_k (also sqrt, as
   coherent-amplitude reading, stated now). SECONDARY: any k1<k2<k3
   in computed range, trials counted.
   Asserts: 240 roots, |r|^2=2, A_2 = 240 (each root's antipode unique),
   Z_2 = 120.
F3 Shell/fiber multiplicity of the convergence point: distribution of
   fiber sizes for root-pair sums r+s (the 2-photon convergence
   momentum shell): distinct sums, fiber-size histogram, max/min/
   mean fiber, counts by |r+s|^2 shell. Candidates: fiber-size ratios
   max/min, shell-count ratios — ONLY as a check that no shell/fiber
   contrast of order 206/3477 exists (5945 uniformity predicts none;
   a large contrast would be new). No generation assignment claimed
   from F3 alone.
F4 Required-count diagnostic (fitting, labelled as such): if e is the
   2-photon state and m ~ f(N), required N_mu, N_tau (real solutions)
   for f = N, N^2, C(N,2); nearest integers and their ratio errors.
   Two chosen integers for two ratios = 2 fitted params, 0 predictive
   dof: reported to show what photon numbers WOULD be needed, never
   graded as a hit. Also required count ratios directly: 206.768 and
   3477.44 vs F2 counts (are they near any A_k/Z_k ratio at all?).

## Bars (fixed now)
- Hit: |pred/target - 1| <= 1% (task bar); tight: <= 0.1%.
- SOLVED: ONE primary construction (F1 or F2, k=2,3,4 assignment,
  zero fitted parameters) gives BOTH mu/e and tau/e within 1%.
- PARTIAL: one primary construction gives both within 5% with at least
  one within 1%, zero fitted parameters; or F3 finds a shell/fiber
  contrast >= 100x (new structure contradicting uniformity) with a
  stated generation rule.
- NOT SOLVED: otherwise — including secondary/fitted-integer matches,
  single-ratio hits, or primary predictions off by >5%. Report closest
  primary predictions, required counts, and trial counts honestly.
- Ledger: 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED
  2 CONSTRUCTED) unchanged unless SOLVED-grade; do not edit
  ledger/STATUS, report instead.

## Outputs
crew5949_check.py, crew5949_summary.json, crew5949_build.md (+ logs),
independent rerun (crew5949_verify.py) in
~/workspace/theory/vortex_mechanics/.
