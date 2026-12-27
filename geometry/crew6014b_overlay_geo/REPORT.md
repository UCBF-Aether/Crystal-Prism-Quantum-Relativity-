# Crew 6014B — Staircase overlay geometry: exact counts and intersections E0–E8

Date: 2026-12-26. Script: `crew6014b.py` (stdlib only, exact integer/Fraction
arithmetic, no floats, no RNG), output in `run.log`, rerun identical.
**ALL CHECKS PASS.**

Grade: **EXACT known mathematics + a new exact census in the CPQR record.**
Not a physics solve; ledger untouched (84). No "first / never done" claim:
the staircase, node-deletion chain, subsystem counts, and branching counts
are prior art (see Prior art). The entry-layer chord census and the
translate-intersection distributions below were not found in the sources
searched for this crew; absence in searched sources is not proof of novelty.

## Construction: all steps overlaid in one ambient E8

240 E8 roots in scaled ×2 integer coordinates (norm² = 8; original inner
product = scaled/4). Bourbaki simple roots α1…α8, Gram verified in-script
(edges α1–α3–α4–α5–α6–α7–α8, α2–α4). Canonical nested chain by Dynkin
node deletion:

E8 {1,2,3,4,5,6,7,8} ⊃ E7 {1..7} ⊃ E6 {1..6} ⊃ E5=D5 {1..5}
⊃ E4=A4 {1,3,4,5} ⊃ E3=A2×A1 {1,3,5} ⊃ E2 span {1,5} ⊃ E1 span {1} ⊃ E0 {}.

Each step's root set = E8 roots lying in that span, by exact rational
reconstruction. **E1/E2 warning:** CPQR convention E1=U1, E2=U1×U1 has
zero algebra roots, but the spans contain ±α1 (and ±α5), so span-root
counts are 2 and 4. The two counts are never conflated below.

| step | algebra | alg. roots | span roots | orth. roots | orth. type | mixed | entry layer |
|---|---|---:|---:|---:|---|---:|---:|
| E0 | 0 | 0 | 0 | 240 | E8 | 0 | 0 |
| E1 | U1 | 0 | 2 | 126 | E7 | 112 | 2 |
| E2 | U1×U1 | 0 | 4 | 60 | D6 | 176 | 2 |
| E3 | A2×A1 | 8 | 8 | 30 | A5 | 202 | 4 |
| E4 | A4 | 20 | 20 | 20 | A4 | 200 | 12 |
| E5 | D5 | 40 | 40 | 12 | A3 | 188 | 20 |
| E6 | E6 | 72 | 72 | 6 | A2 | 162 | 32 |
| E7 | E7 | 126 | 126 | 2 | A1 | 112 | 54 |
| E8 | E8 | 240 | 240 | 0 | 0 | 0 | 114 |

- **Entry layers** (first span containing the root):
  E1:2, E2:2, E3:4, E4:12, E5:20, E6:32, E7:54, E8:114; sum 240.
  Algebra entry increments E3→E8: **8, 12, 20, 32, 54, 114**
  (positive-root increments 4, 6, 10, 16, 27, 57; the 10/16/27 are the
  known minuscule dimensions, see Prior art).
- **Orthogonal complements** walk their own staircase:
  E7, D6, A5, A4, A3, A2, A1, 0 (rank, root count, connectedness verified).
  Mixed roots (neither in step nor orthogonal to it): 112, 176, 202, 200,
  188, 162, 112, 0 for E1..E8. The E6 mixed count 162 is the known
  (27,3)+(27̄,3̄) bifundamental sector.
- Nested intersections are the smaller set; union E0..E8 = 240;
  common intersection E3..E8 = 8 (the E3 set).
- Root multiplicity across algebra steps E3..E8:
  {6 steps: 8 roots, 5: 12, 4: 20, 3: 32, 2: 54, 1: 114}.
- Chords counted with overlay multiplicity: Σ C(r,2) over E3..E8 =
  **40,109** (E1..E8 spans: 40,116) vs 28,680 distinct E8 chords.

`|S_i ∩ (S_j)^⊥|` (roots of step i orthogonal to all of step j), E3..E8 rows:
E3: 8,2,0,0,0,0 · E4: 20,6,0,0,0,0 · E5: 40,14,4,2,0,0 ·
E6: 72,30,12,6,2,0 · E7: 126,60,26,12,6,2 · E8: 240,126,60,30,20,12,6,2
(columns E1..E8 for the last row; full matrix in `run.log`).

## Chord census by entry layer

All 28,680 unordered root pairs classified by entry layers of both
endpoints and inner product (full 36-cell table in `run.log`). Highlights:

- Chords by smallest algebra step containing both roots:
  **E3:28, E4:162, E5:590, E6:1,776, E7:5,319, E8:20,805** (sum 28,680).
- Antipodal pairs by entry layer: E1:1, E2:1, E3:2, E4:6, E5:10, E6:16,
  E7:27, E8:57 (sum 120).
- Cross-layer dot census is always symmetric (+1 count = −1 count, by the
  antipodal map); e.g. E7–E8 layers: 6,156 chords = 1,296 (+1) + 3,564 (0)
  + 1,296 (−1); E6–E7: 1,728 = 384 + 960 + 384; E5–E6: 640 = 160+320+160.
- Within-layer: E8 layer 6,441 = 1,680/3,024/1,680/57 (dot +1/0/−1/−2);
  E7 layer 1,431 = 432/540/432/27; E6 layer 496 = 160/160/160/16;
  E5 layer 190 = 60/60/60/10.

## All translates: E7 and E6 subsystem intersections

**E7 translates:** orthogonal complement of a root line gives **120**
distinct 126-root sets. Pairwise intersections take only two values:

| intersection | type | defining-root \|dot\| | pairs |
|---:|---|---:|---:|
| 60 | D6 | 0 | 3,780 |
| 72 | E6 | 1 | 3,360 |

**E6 translates:** orthogonal complement of an A2 subsystem gives **1,120**
distinct 72-root sets (= 1,120 A2 subsystems). Pairwise intersections take
only four values (component partition verified for every pair; rank verified
on representatives):

| intersection | type | pairs |
|---:|---|---:|
| 40 | D5 | 45,360 |
| 24 | D4 | 151,200 |
| 20 | A4 | 362,880 |
| 12 | A2×A2 | 67,200 |

(Total C(1120,2) = 626,640 pairs.)

**Canonical step vs all translates** (intersection-size distributions):
canonical E6 sits inside only **3** of the 120 E7 translates
({30:36, 40:81, 72:3}) and equals 1 of the 1,120 E6 translates
({12:120, 20:648, 24:270, 40:81, 72:1}); canonical E7 vs E7 translates
{60:63, 72:56, 126:1}, vs E6 translates {30:336, 40:756, 72:28};
canonical E5 vs E7 {14:20, 20:64, 24:30, 40:6}, vs E6
{4:40, 8:320, 12:600, 20:96, 24:60, 40:4}; canonical E4 vs E7
{6:10, 8:50, 12:50, 20:10}, vs E6 {2:160, 4:300, 6:400, 8:100, 12:150, 20:10};
canonical E3 vs E7 {2:39, 4:45, 6:21, 8:15}, vs E6
{0:216, 2:604, 4:180, 6:100, 8:20}.

## Prior art check

- **Node-deletion staircase is classical del Pezzo geometry:** root systems
  R8=E8 down to A2+A1 by chopping nodes off the long end of the E8 Dynkin
  diagram; exceptional-curve / minuscule dimensions 10, 16, 27, 56.
  https://arxiv.org/html/math/0611737v2
- **E7/E6 as subsystems generated by subsets of E8 simple roots** is
  textbook (their simple-root numbering differs from Bourbaki here).
  https://ocw.mit.edu/courses/18-745-lie-groups-and-lie-algebras-i-fall-2020/mit18_745_f20_lec23.pdf
- **1,120 A2 subsystems of E8** is published (Shi, 1993).
  https://msp.org/pjm/1993/160-1/pjm-v160-n1-p12-p.pdf
  Reflection-subgroup tables likewise list 120 A1 and 1,120 E6 subsystems.
  https://ia800500.us.archive.org/13/items/arxiv-1101.5893/1101.5893.pdf
- **E_n naming with E0/E1/E2** comes from Seiberg's E_n theories, but the
  low-end convention differs: there E3=SU(3)×SU(2), E2=SU(2)×U(1),
  E1=SU(2) (later also a U(1) E1), E0 no symmetry — not CPQR's
  U1 / U1×U1. Flagged, not harmonized.
  https://inis.iaea.org/records/73m22-98z39
- Searches for the entry-layer chord census and the E6/E7
  translate-intersection distributions above found no exact matching table;
  that is a search result, not a novelty proof. The counts themselves are
  forced by the root geometry and are reproducible from `crew6014b.py`.

## Honest boundary

Exact geometry of known root systems, overlaid in one ambient E8.
CPQR content is the staircase identification/convention only. No coupling
between steps derived, no physical claim, no ledger change (84).
