# Crew 5958 prereg — 1-BIT AS INITIAL / BOUNDARY CONDITION (creation postulate)

Date 2026-12-23, before computing. Prior fixed, closed 5918-5956 not
repeated: 5940 C+U minority support {w_i<1/2}={1,2,3,4,8}, joint 42.3x
(E6; 38.9x E4) conditional on the bit, majority Phi+U joint 0 (5938);
5953 bit necessary, P-free dynamics cannot supply it; 5955 measurement
relocates it (soft diag(1-w) dephasing joint only 0.945x — hard support
is what works, taken as given, not rerun). No annealing/measurement/
saturation rerun here.

Novelty grep (before compute, word-boundary): "5958" 0 in
CPQR-SOLVED.md and 0 in STATUS.md. "initial condition" 6/6 and
"boundary condition" 7/5 hits are unrelated (charge density, voxel
energy, Crew 193 cosmological BC, closed-crystal pressure, galaxy
solver BC); "minority" 0 in ledger, 5 in STATUS all galaxy-sample
usage; "C+U" 0/0. Creation/boundary formalisation of THIS bit is new.
Geometry reused 5918/5920/5935/5940 (credited in script).

## Postulate to formalise (two strengths, kept distinct)
P-INIT (initial condition): at creation t=0, supp(g0) subseteq C+U
  exactly (g_Phi(0)=0), direction isotropic in C+U. Nothing said
  about t>0.
P-BC (boundary/constraint): g_Phi(t)=0 for all t (maintained
  codim-3 constraint / superselection), direction isotropic in C+U.
Majority mirrors: supp subseteq Phi+U (g_C=0).
Question: does naming it "creation" derive the bit, what does it
actually cost in inputs, does P-INIT survive generic mixing long
enough to matter, and is there any observable in galaxy/particle
data already in CPQR that distinguishes minority from majority?

## Tests (script crew5958_check.py, seed 5958)
T1 Input accounting (exact combinatorics): bits to specify support
  (a) conditional on G-invariant dim-5 transversal class {C+U,Phi+U}
  (5940: exactly 2), (b) unconditional 5-subset of 8 coords,
  (c) exact direction+scale if g0 itself specified (continuous dof),
  (d) persistence: P-BC = 3 exact constraints maintained; P-INIT
  needs a mixing rate/timescale input to say when it stops holding.
T2 Leakage tolerance (new): ensemble Cov(m)=(1-m)Cov_S + m I/8,
  Cov_S=(1/5)diag(1_S), m in {0,.05,.1,.2,.35,.5,.75,1}, S=C+U and
  Phi+U, g Gaussian normalised, E4 strict-win D5/A2-orbit/joint
  (baselines 1/27, 4/1120, product), N=8000/cell. m=0 is P-BC /
  pristine P-INIT; m>0 is P-INIT after generic isotropic mixing
  (m=1 fully mixed). Report m* where joint crosses 10x and 2x.
  Exact check: majority m=0 rep-A2 score identically 0.
T3 Observable audit: (i) in-model distinguisher stated exactly
  (joint embedding selection present vs exactly 0; block-energy
  zero on Phi vs C) and its circularity (target defined from the
  observed embedding) assessed; (ii) textual audit of selection
  chain builds 5935-5956 + ledger/STATUS grep for any galaxy/
  particle observable formula depending on the support bit
  (mass/alpha/hypercharge/galaxy claims). Scope stated honestly:
  audit covers the selection chain + ledger/STATUS, not every
  CPQR file ever.
Independent rerun crew5958_verify.py: fresh seed 777, direct root-sum
E6 scoring at m=0 and m=0.2 minority + m=0 majority, N=4000.

## Bars
SOLVED: creation postulate derives the bit (minority forced, not
  assumed) OR an existing galaxy/particle observable in CPQR
  distinguishes minority vs majority with a numeric prediction,
  total extra input <=1 bit including persistence. (Not expected:
  a postulate that assumes supp=C+U cannot derive supp=C+U.)
PARTIAL: postulate formalised exactly with honest cost (1 bit only
  conditional on the transversal class; unconditional + direction +
  persistence costs named), leakage tolerance m*>0 quantified
  (joint >=10x for some m>0, majority joint 0 at m=0 and <2x at
  all m), and observable audit completed: distinguisher exists
  in-model but is target-circular, and no existing galaxy/particle
  formula in the audited scope depends on the bit (difference 0).
  I.e. bit precisely relocated to creation + persistence, not derived.
NOT SOLVED: joint <2x already at m=0.05 (P-INIT useless even as a
  postulate without P-BC strength), or majority enriches joint
  >=2x somewhere (bit not distinguishing), or cost accounting
  shows even the conditional claim exceeds 1 bit.
Kill criteria: majority joint >=2x kills "bit distinguishes";
m=0.05 joint <2x kills P-INIT (leaves only maintained P-BC);
an audited observable depending on the bit kills "no observable"
and must be reported as the prediction instead.
Ledger 84 (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED) reported,
not edited, unless SOLVED-grade; STATUS untouched.
