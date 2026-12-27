# Crew 6013B — Staircase geometry E0–E8, chords and dimensions (exact)

Date: 2026-12-26. Script: `crew6013b.py` (stdlib only, integer arithmetic,
no floats, no RNG), output in `run.log`. **ALL CHECKS PASS.**

Grade: exact known mathematics, script-verified. This is architecture
bookkeeping, not a new solve; ledger untouched (84). The E_n staircase is
already mapped in prior literature (M-theory U-duality, del Pezzo geometry,
GUT chains) — no novelty claimed. CPQR convention: E1 = U1, E2 = U1×U1,
E3 = A2×A1, E4 = A4, E5 = D5, then E6, E7, E8.

## The staircase

| step | algebra | rank | roots | dim | pos. roots | Coxeter h | det Cartan | \|Weyl\| | root chords C(roots,2) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| E0 | 0 | 0 | 0 | 0 | 0 | — | — | — | 0 |
| E1 | U1 | 1 | 0 | 1 | 0 | — | — | — | 0 |
| E2 | U1×U1 | 2 | 0 | 2 | 0 | — | — | — | 0 |
| E3 | A2×A1 | 3 | 8 | 11 | 4 | 3 | 6 | 12 | 28 |
| E4 | A4 | 4 | 20 | 24 | 10 | 5 | 5 | 120 | 190 |
| E5 | D5 | 5 | 40 | 45 | 20 | 8 | 4 | 1,920 | 780 |
| E6 | E6 | 6 | 72 | 78 | 36 | 12 | 3 | 51,840 | 2,556 |
| E7 | E7 | 7 | 126 | 133 | 63 | 18 | 2 | 2,903,040 | 7,875 |
| E8 | E8 | 8 | 240 | 248 | 120 | 30 | 1 | 696,729,600 | 28,680 |

Identities asserted in-script:

- dim = rank + roots at every step.
- roots = rank × h for every irreducible step (A4 4×5=20, D5 5×8=40,
  E6 6×12=72, E7 7×18=126, E8 8×30=240).
- **det(Cartan) = 9 − n for n = 3..8**: 6, 5, 4, 3, 2, 1 — a clean countdown
  to the unimodular E8 lattice (det 1 = self-dual). Computed by exact
  fraction-free (Bareiss) determinants of the Dynkin-diagram Cartan matrices.
- |W| = product of (exponent+1) over the standard exponent lists.
- Dimensions E0..E8: 0, 1, 2, 11, 24, 45, 78, 133, 248;
  jumps 1, 1, 9, 13, 21, 33, 55, 115.

## Explicit root construction and chord census

E8 roots built as integer vectors (×2 scaling, norm² = 8):
112 integer-type (±2,±2,0⁶) + 128 half-integer-type (±1⁸, even sign) = 240.

All C(240,2) = 28,680 root chords, by inner product (original scaling):

| dot | chords |
|---:|---:|
| +1 | 6,720 |
| 0 | 15,120 |
| −1 | 6,720 |
| −2 (antipodal) | 120 |

Fixed-root census: 240 = 1 (itself) + 56 (dot +1) + **126 (orthogonal)** +
56 (dot −1) + 1 (antipode). The 126 orthogonal roots are exactly the E7 root
system sitting inside E8 — the staircase step E7 ⊂ E8 seen geometrically.

Roots orthogonal to an A2 pair (two roots at dot −1): exactly **72** = E6.
Branching check: 240 = 72 (E6) + 6 (A2) + 162, and 162 = 27×3×2, the
(27,3) + (27̄,3̄) bifundamental roots of E8 ⊃ E6×A2.

D5 (40 roots) and A4 (20 roots) also constructed explicitly and counted.

## Overlay chord ledger (prior CPQR count, arithmetic re-verified)

28 + 190 + 496 + 1,128 + 7,875 + 9,316 = **19,033**, with each term a pair
count: C(8,2), C(20,2), C(32,2), C(48,2), C(126,2), C(137,2).
Bases identified: 8 = E3 roots, 20 = E4 roots, 126 = E7 roots,
137 = E8 projected positions + origin. The 32 and 48 bases are prior-ledger
overlay counts whose origin was **not** re-derived in this crew — flagged,
not asserted.

## Honest boundary

Exact geometry of known root systems; exponents are standard table data
cross-checked by identities, everything else constructed/counted in-script.
No physical claim, no coupling between steps derived, no ledger change.
