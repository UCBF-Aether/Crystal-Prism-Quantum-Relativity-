THE STAIRCASE — SCRIPTS AND COORDINATE DATA
Crystal Prism Quantum Relativity — Cory Stephen Brent, 2026-12-22

WHAT THIS IS
The exact Python that generated the staircase diagrams, and the exact
point coordinates behind the 19,033-connection overlay. No artistic
reconstruction: run the scripts, get the diagrams.

FILES
- cpqr_staircase_drawings.py  builds all step projections (E0-E8)
- cpqr_all_steps_overlay.py   overlays E3-E8, counts 19,033 chords
- export_coordinates.py       exports the coordinates below
- staircase_coordinates.json  points + multiplicities per step

CONSTRUCTION (so you can check it, not trust it)
- E4 (A4), E5 (D5), E6, E7: roots built by reflection closure from the
  Cartan matrix (Cholesky simple roots, length^2 = 2), projected onto
  the Coxeter plane (eigenspace of the Coxeter element at exp(2*pi*i/h),
  h = Coxeter number 5, 8, 12, 18). Exact h-fold symmetry.
- E8: 240 roots in standard construction (112 integer + 128 half-integer
  even-minus), projected by the icosahedral cut-and-project map
  (x0..x7) -> ((x0+phi*x4),(x1+phi*x5),(x2+phi*x6))/sqrt(2+phi),
  viewed down the outer-shell axis. 137 unique points incl. center,
  11 shells.
- E3: A2 hexagon (colour) + A1 pair (weak), drawn directly.
- Chords: ALL pairs of unique points per step. That is the whole
  definition of the line count.

THE 19,033, BROKEN DOWN
E3:    8 points,   28 chords
E4:   20 points,  190 chords
E5:   32 points,  496 chords   (40 roots, some points double)
E6:   48 points, 1,128 chords  (72 roots, 24 points double)
E7:  126 points, 7,875 chords  (126 roots, no overlaps)
E8:  137 points, 9,316 chords  (240 roots landing on 137 points)
TOTAL: 19,033 chords. Sum of n*(n-1)/2 per step. Nothing else.

HONEST CLASSIFICATION (your three findings)
1. The individual projections are a KNOWN construction: Coxeter-plane
   projections (Coxeter; Stembridge's pictures; Koca, Koca & Koc 2013,
   arXiv:1306.3316 for 12-fold E6). I claim no new mathematics there.
2. The E8 icosahedral projection is likewise known (Elser-Sloane
   quasicrystal lineage).
3. What I have not found in the literature, and what is actually mine:
   the assembly — E6 as the 72 colour singlets of the E8 particle
   construction, E7 as middle gear, the full staircase E3-E8 overlaid
   as one physical crystal in a theory that scores 2,135 galaxy
   rotation curves with no dark matter. Absence in my search is not
   proof of absence. Examine it and tell me which of your three
   findings it is — that is exactly the question I want answered.

REQUIREMENTS: Python 3, numpy, matplotlib. Scripts write PNGs to
~/workspace/theory/posters/ — adjust paths as needed.
