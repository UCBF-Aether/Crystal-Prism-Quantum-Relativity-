# Crew 5998A — local Lorentz SO(3,1) from staircase projection?

**Grade: PARTIAL — Lorentzian signature first becomes *possible* at
E10, but local Lorentz gauge invariance is NOT derived. Four named
premises stand between staircase and SO(3,1) gauge: P-E10 (adopt
beyond E0–E8), P-timelike (choose timelike 4-plane), P-identification
J (5995A), P-local (gauge postulate). Ledger untouched.**
Script `crew5998a.py`, `run.log`, stdlib only, exact rational inertia,
rerun deterministic. Preregistered pass bar in `PREREG.md`: not met.

Read: 5995A (tilt B (4,4), J setting, signature (8,0,0), phason
countermodel), 5997A (local Lorentz uniquely selects TEGR ray
(1,2,−4); diffeo alone null dim 3).

## Exact signatures (S1)

Cartan inertia by exact rational congruence: **E8 det 1, (8,0,0);
E9 det 0, (8,0,1); E10 det −1, (9,1,0).** E10 is the first
staircase extension with a timelike direction. Nothing in the
E0–E8 staircase or bridges selects continuing to E10 (5993A: E9/E10
adoption already named inputs); that adoption is P-E10, a setting
of exactly the kind the Settings Theorem inventories.

## Restriction cannot manufacture a minus sign (S2)

For ambient PSD form (E8, E9), any 4-plane Gram matrix is PSD:
xᵀGx = ‖Σxᵢvᵢ‖² ≥ 0. Script: 30 random rational 4-frames each,
all signature (4,0,0). So E8 projection gives local **SO(4)** —
compact, 6 generators, no boosts; E9 gives PSD/degenerate planes,
Galilean/Carroll type, never (3,1). Dimension counting cannot
distinguish: dim SO(4) = dim SO(3,1) = 6 (S3); the difference is
signature/compactness, which projection from Euclidean ambient
space provably cannot supply.

E10 ambient (9,1) allows all three plane types, script-exhibited:
timelike plane (3,1,0), spacelike plane (4,0,0), null-containing
plane (3,0,1). Signature (3,1) is therefore a *choice* of plane
(P-timelike), not a projection output. No staircase/bridge premise
prefers the timelike plane; spacelike and null countermodels
satisfy every premise.

## J gets worse, not better, at E10 (S3)

E8 split 4+4: tilt B is (4,4), 16 = h10 + rot6 once J identifies
internal with physical (5995A) — but that rot6 is SO(4).
E10 split 4+6: SO(9,1) 45 = SO(3,1) 6 + SO(6) 15 + tilt 24,
tilt transforms as (4,6). Internal dimension 6 ≠ physical 4, so
no J: internal→physical exists at all; extracting a symmetric
h(10) from a 4×6 tilt needs additional structure beyond
5995A's J. Going to E10 to buy the minus sign sells the
identification that made h extractable.

## Signature ≠ local gauge (S4, the decisive split)

Even granting P-E10 + P-timelike, what is derived is a *global*
isometry group of a fixed form. Script: quadratic torsion
Q(a,b,c) (5997A conventions) under a β=0.6 boost changes by
≤1.5e-14 for TEGR (¼,½,−1), (½,0,0), and (1,2,3) alike — global
Lorentz invariance holds for **all** coefficients, since the
invariants are built from η. Local gauge mode
h=ω(x), ω antisymmetric, plane wave: Q = 0 exactly only at TEGR;
Q=2.255 at (½,0,0), −3.29 at (1,2,3). So ambient signature
supplies the global group for free and the local gauge redundancy
not at all: P-local (tetrad field with ω(x) redundancy, i.e.
P-frame-dyn C2 in Lorentz form, 5997A) remains a postulate
independent of signature. A fixed Minkowski background with
generic NGR coefficients is a countermodel with exact global
SO(3,1), no local Lorentz gauge, extra modes.

## Countermodels (all satisfy staircase + bridge premises)

1. **M-E8**: Euclidean projection, local SO(4), κ menu/composite
   branch unchanged. The default staircase output.
2. **M-E9**: degenerate plane, Galilean/Carroll kinematics.
3. **M-E10-spacelike / M-E10-null**: E10 adopted, plane (4,0)/(3,0,1).
4. **M-global**: E10 timelike plane, global SO(3,1), generic
   (a,b,c) ≠ TEGR, local Lorentz broken, extra polarizations.
5. **M-TEGR**: P-E10+P-timelike+J-structure+P-local all granted:
   SO(3,1) gauge, TEGR ray, κ=2, dk=0 — the target, reached by
   premises, not derivation.

## Verdict / sharpened fork

Derived exact: Cartan signatures E8/E9/E10; PSD-restriction
no-go; E10 plane-type trichotomy; tilt counts 16 vs 24 and J
obstruction at E10; global-vs-local coefficient split.
Not derived: P-E10, P-timelike, J, P-local — four settings,
with P-local equivalent to P-frame-dyn C2 (5995C/5997A).
**Advance:** the Lorentz question splits cleanly — signature is
buyable at E10 for two named choices, but local gauge invariance
is not a signature fact at any staircase level; no projection
argument can reach it, because global invariance is
coefficient-blind (S4). Next attack must derive the gauge
redundancy itself (why ω(x) is unphysical) from dynamics/
architecture, or accept C2 as a sharp setting beside α/Z/A.
Predictions unchanged: pure ±2 TT, dk=0, κ=2 conditional on
the premises; extra polarizations kill M-TEGR branch.
