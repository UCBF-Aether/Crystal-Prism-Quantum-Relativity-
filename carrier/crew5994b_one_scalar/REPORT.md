# Crew 5994B — one-scalar frame sector, no tensor channel?

**Grade: PARTIAL (background one-scalar derived exact; response tensor
channel proved NOT forbidden — impossibility within premises by exact
channel counts + countermodels). Number: invariant frame tensors = 1
scalar; constitutive channels = 2 (E8 Weyl, isotropic) / 3 (cubic);
κ = 2 iff traceless-channel coefficient A = 0, bounded |A| < 1.54e-4
by Cassini, not by symmetry.** Ledger untouched; SOLVED/STATUS not
edited. Preregistered SUCCESS bar (A forced 0, no equivalent premise)
NOT met — stated plainly.

## Bridge steps used
GR bridge step 2 clock κ_t=1 anchored, step 7 γ=κ_s, step 8
n=(1+κ_s s)(1+κ_t s); gauge bridge step 7 photon Cartan/frame sector,
2 polarizations, step 8 α setting; thermo bridge step 2 sector speed
setting. Prior: 5993A grading candidate, 5993B conformal premise,
5992B P-frame/A=0, 5992C impedance.

## Results (crew5994b.py, run.log; exact rational unless noted)
- **T1–T2 Background is exactly one scalar — derived.** E8 Weyl
  invariant vectors dim 0, invariant symmetric tensors dim 1 (the
  invariant form G=A/2, exact under all reflections T7), invariant
  antisymmetric tensors dim 0. Any Weyl-canonical frame *background*
  is forced to be a single scalar multiple of identity. No invariant
  direction, no invariant tensor structure beyond scalar.
- **T3 E9 grading one scalar.** Extended Cartan rank 8, nullity 1
  exact (marks 2,3,4,6,5,4,3,2,1 in script node order) — 5993A
  candidate reconfirmed: canonical nondynamical grading is 1 scalar.
- **T4–T6 Response is NOT one scalar — category distinction.**
  A constitutive coupling is an *equivariant operator* Sym²→Sym²,
  not an invariant tensor, and equivariance permits more channels:
  cubic lattice 3 channels (p11, p12, p44) exact; isotropic 2
  (trace + traceless) exact; full E8 Weyl on Sym²(8)=36: 2 channels
  (numeric SVD, gap 0.083 vs 7.7e-15; identity + trace-projector
  exhibited exact, T7). Even maximal architecture symmetry leaves
  the traceless tensor channel open with free coefficient.
- **T8 Even scalar sector has 2 functions.** ε(θ), μ(θ): product
  fixes tick speed, ratio is impedance Z = α setting (5992C).
  One scalar θ does not mean one constitutive function.
- **T9 Countermodels.** Δε = a·tr(ε)I + A·ε_traceless (plus cubic
  third channel) preserves Weyl/cubic/isotropic symmetry, is a gauge
  singlet (5993B route 2), satisfies all bridge steps, and shifts
  κ = 2 + 2A/7 (5992B γ−1=2A/7): A=±0.01 → κ=2.0029/1.9971,
  A=0.10 → κ=2.0286, dk≠0 generically. Hence premises do not force
  A=0; Cassini |A|<1.54e-4 selects it observationally.

## Meaning
The upgrade asked for splits in two. Frame *background*: exactly one
scalar, derived — invariant-tensor count 1, E9 nullity 1, no tensor
background possible. Frame *response*: tensor channel cannot be
derived away by E8/E9/staircase symmetry or bridges, because symmetry
counts it in (2–3 channels) rather than out. Premise sharpened from
5993B "conformal tick geometry" to one named coefficient:
**P-response: traceless constitutive coefficient A = 0** (cubic: also
p44-channel relation), equivalently sector separation. κ=2, dk=0
remain exact conditional on P-response; prediction unchanged — any
vacuum birefringence or γ≠1 at Cassini-beating precision kills it.
Upgrade path is no longer symmetry: needs a dynamical mechanism
(e.g. frame sector has no strain field to couple to — foliation-only
ontology with displacement absent, which is P-response restated) or
accept A=0 as sharp bounded setting beside α/Z.
