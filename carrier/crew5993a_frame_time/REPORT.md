# Crew 5993A — frame time theta from staircase

**Grade: PARTIAL (canonical grading candidate found; signature/coupling
relocate — dilemma narrowed, not closed).** Ledger untouched;
SOLVED/STATUS not edited. Preregistration before computing; script rerun
identical, exact rational arithmetic.

## Bridge steps used (~/workspace/theory/bridges/, live GitHub bridges/)
- Gauge bridge step 7: photon unbroken Q in Cartan/frame sector, 2 gauge
  polarizations — frame sector is where theta must live.
- GR bridge steps 2-3 clock kappa_t=1 anchored, steps 7-8 gamma=kappa_s,
  n=1+2s — theta foliation must supply clock sector without extra scalar.
- Thermo bridge: countable modes, sector speed labeled setting — dynamical
  modes exist, so nondynamical theta needs structural reason.

## Results (crew5993a.py, run.log)
- **T1 No invariant direction in E8:** commutant of simple reflections on
  8D Cartan is scalars only (dim 1, exact). Reflection representation
  irreducible => no Weyl-canonical theta direction inside E8 Cartan.
  Any chosen frame direction is a choice (foliation setting), orbit
  continuous.
- **T2 No timelike signature:** E8 form signature (8,0,0) exact.
  Positive-definite architecture supplies no timelike direction or
  gradient; Lorentzian sign for theta foliation is imported, not derived.
- **T3 Affine candidate:** extended E9 Cartan rank 8, nullity 1 exact,
  marks (1,2,3,4,6,5,4,3,2 in script node order), signature (8,0,1).
  Unique null direction = canonical discrete grading (affine derivation /
  degree operator), nondynamical by construction — the right *kind* of
  structure to close 5992A horn 2. But: (a) E9 is one step beyond the
  E0-E8 staircase premise, adopting it is a premise extension; (b) form
  is positive-semidefinite, still no timelike signature (E10 hyperbolic
  would supply Lorentzian, further extension); (c) grading is internal
  algebra degree, coupling to spacetime foliation hypersurfaces and to
  carrier tick c_ph is asserted, not derived; scale remains setting.
- **T4 Layer grading:** ranks 0..8 canonical discrete label, but it labels
  internal architecture depth (scale/RG-like), no derived map to spacetime
  hypersurfaces; countermodels assign layers to internal depth with any
  foliation, bridge premises unchanged.
- **T5 Countermodels:** same architecture + different theta direction
  (T1 orbit), different foliation boost, either signature convention,
  all satisfy bridge premises. Theta not forced by architecture alone.

## Meaning
Staircase gives a canonical *grading* candidate (affine null direction /
layer index), nondynamical by construction, which is exactly the shape
5992A asked for — but frame *time* needs three more named inputs:
adopt E9 (or E10 for signature), identify grading with spacetime
foliation, and tick scale c_ph. Dilemma narrowed from "background vs
dynamical" to those three named premises; not closed. Kappa=2 remains
conditional as before. Upgrade: derive foliation coupling from projection
(physical 4-plane splitting + signature) rather than asserting it.
