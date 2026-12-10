# CPQR Particles — runnable artifacts

The particle structure of Crystal Prism Quantum Relativity, built from the
E8 root lattice in CPQR's own icosahedral projection. Every script here
runs with `python3 <script>` (Python 3 + numpy) and exits 0. Run them and
check the numbers yourself — that is the point.

## What is claimed, and what is not

CLAIMED (derived, script-checked):
- Colour: SU(3) is an A2 root subsystem of E8. 81 roots in **3**, 81 in
  **3-bar**, 6 gluons, 72 singlets. Every A2 gives this split.
- Generations: D4 triality gives exactly three generations. The 48
  leptons match 2×(8_V + 8_S+ + 8_S-) exactly — 16 leptons per
  generation, each appearing twice (leptons + antileptons).
- Centralizer: the colour centralizer is E6, not Lisi's F4. Route is
  E6×SU(3). Decomposition: 248 = (78,1) + (1,8) + (27,3) + (27-bar,3-bar).
- Hypercharge: Y(f) = <f,w_R> + B−L gives the exact Standard Model
  values (1/3, 4/3, −2/3 for quarks; −1, −2, 0 for leptons) in every
  generation, for all four w_R candidates.
- Charge quantization frame: the four w_R fall in a single W(D5) orbit
  (|W(D5)| = 1920). The hypercharge frame is unique up to symmetry.
  (Crew 421, 2026-12-10.)
- Full label table: all 240 roots carry shell radius, colour, colour
  weight, generation, D4 labels, D2 labels, and role
  (`cpqr_seam4_labels.json`).

NOT CLAIMED (settings, still open):
- Mass VALUES and the charge VALUE e/alpha are settings, not derived.
  E8 geometry spans at most ~24x; mu/e is 206.768, tau/e is 3477.44.
  Barut's formula reproduces the ratios using measured alpha and a
  postulated n^4; triality solves only the truncation at N=2 (exactly
  three generations, so no fourth charged lepton).
- Koide Q = 2/3 holds exactly as a constraint, not a derivation.

## The scripts

| Script | What it proves |
|---|---|
| `cpqr_seam4_our_strategy.py` | Colour in CPQR's own basis. 1120 A2 subsystems; 16 pass divisibility; 8 pass divisibility + adjoint-in-one-shell. |
| `cpqr_seam4_centralizer.py` | Centralizer is E6 (72 singlets, rank 6). Two families are a phi-partner pair. |
| `cpqr_seam4_d4.py` | D4 subsystems in the 72 singlets; best D4 spans 2 shells (12 roots at r=0.8507, 12 at r=1.203). |
| `cpqr_seam4_triality.py` | Triality exact: 48 leptons = 2x(8_V+8_S+ +8_S-), 24 distinct labels, 48 total. |
| `cpqr_seam4_d2.py` | D2xD2 split; frame-Higgs 16 splits 8+8 across two shells. |
| `cpqr_seam4_labels.py` | Full 240-root label table -> `cpqr_seam4_labels.json`. |
| `cpqr_seam4_d5.py` | SO(10) D5 concentrated in 3 shells (r=0: 4, r=0.8507: 24, r=1.203: 12). |
| `cpqr_seam4_su5.py` | SU(5) existence is generic (all 12 weak-A1 candidates admit A4); it does NOT select weak SU(2). |
| `cpqr_seam4_hypercharge.py` | Naive SU(5) hypercharge FAILS (0/72 pass). Closed route. |
| `cpqr_seam4_bl.py` | B-L does NOT lie in the D4 commutant. Closed route. |
| `cpqr_seam4_y.py` | Hypercharge SOLVED: Y = <f,w_R> + B-L, exact SM values every generation. |

## The Lisi route (failed alignment, kept for honesty)

| Script | What it shows |
|---|---|
| `cpqr_seam4_lisi_test.py` | Lisi's raw basis is NOT a permutation of CPQR's standard E8 basis (best 72/240). Genuine rotation. |
| `cpqr_seam4_lisi_table9.py` | Table 9 extraction: 19 multiplets, 240 roots. |
| `cpqr_seam4_lisi_quantum.py` | Quantum-number expansion -> `cpqr_seam4_lisi_quantum.json`. 240/240 distinct 8-tuples. |
| `cpqr_seam4_lisi_metric.py` | Direct registration FAILS: metric fit residual 0.727, scale-invariant. Structural, not a scale error. |

Lisi's Table 9 quantum numbers are embedded in `cpqr_seam4_lisi_quantum.py`,
sourced from arXiv:0711.0770 (Garrett Lisi, "An Exceptionally Simple Theory
of Everything"). No Lisi source files are needed to run these scripts.

## Key numbers to check

- `cpqr_seam4_our_strategy.py`: "A2s passing divisibility AND adjoint-in-one-shell: 8"
- `cpqr_seam4_triality.py`: "total expected 48, total got 48"
- `cpqr_seam4_y.py`: "gen 8a ok=True", "gen 8b ok=True", "gen 8c ok=True"
- `cpqr_seam4_labels.py`: "unlabelled (generation None): 48"

## Status

Seam 4 (particles) is closed as STRUCTURE. Mass values and charge value
are settings. Work by Cory Brent and KURO, 2026-12-09/10. Source paper for
the comparison route: Lisi, arXiv:0711.0770.
