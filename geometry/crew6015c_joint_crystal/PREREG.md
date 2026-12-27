# Crew 6015C preregistration — FCC cuboctahedron / icosahedron joint census

Written before running crew6015c.py.

## Question
Exact joint census of the FCC nearest-neighbour cuboctahedron and the
icosahedron: (A) canonical orientations, (B) the alternate icosahedron
orientation, (C) the E8 phi-projection embedding (Crew 6013A/6014C
conventions: shells 5/10 cuboctahedron, shell 8 icosahedral axes),
(D) common signed-permutation symmetry of each pair.

## Method / bars
- Stdlib only; exact arithmetic in Q(phi) (Fraction pairs, phi^2=phi+1).
  Floats for display angles only, never for equality/count decisions.
- Known-math predictions asserted, not fitted: cuboctahedron V=12,E=24,
  F=14 (8 tri + 6 square), degree 4; icosahedron V=12,E=30,F=20,
  degree 5; 6 antipodal lines each.
- Cross censuses (vertex pairs, line pairs, cos^2 spectra, nearest
  cross-neighbours) reported as computed, whatever they are.
- E8 leg must reproduce 6014C shell identifications exactly or fail.
- No novelty/first claim; prior art credited in REPORT.md. Ledger
  untouched. Grade EXACT only if every assert passes and rerun identical.
