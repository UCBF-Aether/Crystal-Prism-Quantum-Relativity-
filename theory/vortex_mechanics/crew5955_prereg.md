# Crew 5955 prereg — P-BREAKING INPUT: projection as observation/measurement

Date 2026-12-23, before computing. Cory vision: created realm/simulation,
all-seeing eye as scientist through microscope, projection as observation.
Question: does a measurement/observer/boundary postulate DERIVE the
1-bit minority-vs-majority input (5940/5944; necessity proved 5953:
E6-Weyl transitive 27/27, P-free dynamics capped at 1x D5), or relocate it?

Context fixed (closed 5918-5953, not repeated): unique D5 distinguished
only relative to P; quartic+pinning ~7x D5 in row(P) cell, joint 0 there;
C+U minority support {w_i<1/2}, w=||P e_i||^2 (C 0.276, Phi 0.724, U 0),
joint 42.3x conditional on the bit (5938); 5944 saturation derives C+U
conditionally on Gamma + per-coordinate quartic + fluctuations, joint
14.4x, isotropic quartic falls to ker(P) joint 0. No leakage/saturation/
annealing/co-evolution rerun here.

Novelty grep (before compute): "5955" word-count 0 in CPQR-SOLVED.md and
STATUS.md; observer/microscope/POVM/which-path hits are unrelated
(SPARC turnover, Crew 707 microscope gate, EP check). Measurement/
pointer-basis/dephasing-vs-collective-P distinction not in either file
as a selection mechanism. Geometry reused 5918/5920/5935/5940.

## Hypothesis
H1 (relocation, expected): An observer who sees ONLY the projection
(collective measurement of Px, POVM a function of Px; boundary Dirichlet
Px=const; Zeno pinning of row(P)) leaves fluctuations in ker(P) — the
wrong cell, joint ~0 — even though single-coordinate posterior variances
1-w_i are minority-weighted (C+U holds 4.17/5 of unobserved variance).
H2: Coordinate-wise dephasing/monitoring with strength w_i (independent
per-coordinate suppression, same marginal variances 1-w_i, zero pair
correlations) DOES enrich joint (minority sign derived given
suppression-proportional-to-w + survival of the unmeasured). The entire
difference between H1 and H2 is pair correlation: exact-P conditioning
forces Corr(x_i,x_{i+4}|y)=-1 per pair; dephasing forces 0. Hence the
bit relocates to (a) pointer basis / access model — collective 3D image
vs probing 8 internal coordinates separately — and (b) pin-vs-excite:
postselecting large |Px| (exciting the observed) shifts to majority/row,
pinning/small |Px| to ker; neither is C+U. Measurement alone, as
"seeing the projection", does not derive the bit.

## Models (E4 strict-win D5/A2/joint, baselines 1/27, 4/1120, product)
A isotropic Gaussian control.
B exact-P pinning: g = a*u_row + sqrt(1-a^2)*z_ker, z isotropic in
  ker(P), u_row random unit in row(P), a in {0,0.3,0.6,0.9}; a=0 is ker.
  (Dirichlet BC / Zeno / posterior given y, |y| fixed by a.)
C coordinate-dephased: g_i ~ N(0,1-w_i) independent. Marginals matched
  to B(a=0) exactly (diag(I-P^T P)=1-w_i); correlations differ only.
D majority mirror: g_i ~ N(0,w_i+0.01) independent (sign-flip control).
E row-only: g isotropic in row(P).
F shuffled-w: C with variances permuted across coordinates (same
  multiset, wrong assignment; fixed permutation swapping C<->Phi blocks).
G correlation interpolation: cov(rho)=(1-rho)diag(1-w)+rho(I-P^T P),
  rho in {0,0.25,0.5,0.75,0.9,1}; sample via Cholesky. Joint vs rho
  gives dephasing threshold rho* (joint crosses 10x, 2x).
H Born postselection: isotropic g conditioned on |Px|^2/|g|^2 in
  quantile bands (bottom/top decile, middle) — outcome selection test.
Exact checks: w values, diag(I-P^T P)=1-w, pair corr -1, unobserved
variance share C+U, ker/row dims, principal overlap ker vs Phi+U span
and row vs C span (reported, not a bar).
N=40000 per model, seed 5955. Independent rerun: fresh seed, direct
root-sum scoring on headline models B(a=0), C, G(rho=0.5), F.

## Bars
SOLVED: B (any a, no coordinate-basis input) joint >=10x with D5>=2x
and A2>=2x, robust in rerun — collective observation derives the bit.
Or a proof that P alone forces coordinate dephasing (none expected).
PARTIAL: B joint <2x at all a AND C joint >=10x AND F joint <2x AND
rho threshold quantified AND H shows pin/excite sign split with neither
band joint >=10x — bit precisely relocated to pointer-basis/correlation
+ pin-vs-excite; minority sign conditional on dephasing-suppression.
NOT SOLVED: C joint <2x (dephasing route dead), or F joint >=10x
(assignment claim dead), or B and C indistinguishable.
Kill criteria: B joint >=10x kills H1/relocation; C joint <2x kills H2;
F >=10x kills w-assignment story. No mass/alpha claim either way;
observable consequence = required pair-correlation ceiling + measurement-
strength dependence, stated as such. Ledger 84 (42/18/22/2) reported,
not edited; STATUS untouched.
