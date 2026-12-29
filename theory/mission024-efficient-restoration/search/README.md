# Mission 024 SEARCH arm — joint split-probe detector, efficient supplements, complexity

## Verdict (scoped; zero = corroboration only, not a completeness proof)

**No joint-detector chirality-zero example was found** in any searched
domain below. The joint detector (both split families, and all split
families among maximal+boundary) separated **12,852 / 12,852** outer
pairs across the combined domains (M023 exhaustive pairs + new
exhaustive pairs + random larger-k chiral sample + the 2 M023
counterexamples), and 11 annealing jobs at k=8–16 with repeated
outer-invariant types found no zero (best tuples all chiral, distances
below). This corroborates joint-detector completeness; it does not
prove it.

**Efficient supplement candidate:** R2 — multiset over probes in the
first two split families of pairwise probe–role intersection vectors
`(|P ∩ Φ_j ∩ Φ_l|)_{j≤l}` — also separated **12,852 / 12,852**,
including both M023 counterexamples, and no chiral R2-zero was found in
annealing (D6 k12, best objective 2.667). R1 (single intersections),
weighted-sum multisets (Wsum/W3), and Wpop are **incomplete**: R1-both
missed 50/12,852, Wpop-both missed 283/12,852, and explicit chiral
supplement-zero examples are preserved in `collisions.json`
(R1: D6 k8; Wpop: D6 k12, D8 k12; all joint-detector separated,
independently re-verified by `verify_collisions.py`).

## Split families (exact classification, maximal+boundary universe)

Tau-images of every maximal (delete-1) and boundary (delete-2) family
were computed exactly (set equality) in D6/D8/D10
(`split_families.json`). Split pairs — there are **three** in D8 and
D10, not two:

- D6: `A5_a/b` (16), `b:A3+A1_b/c` (120; `b:A3+A1_a` tau-fixed)
- D8: `A7_a/b` (64), `b:A5+A1_a/b` (896), `b:A3+A3_b/c` (1120;
  `b:A3+A3_a` tau-fixed)
- D10: `A9_a/b` (256), `b:A7+A1_a/b` (5760), `b:A5+A3_b/c` (26880;
  `b:A5+A3_a` tau-fixed)

Note: M015's `outer_perm is None` flag also fires for D10 families
with >20,000 masks (perms skipped); several such families are in fact
tau-fixed (e.g. `b:A5+A3_a`, `b:A4+D4`). Classification here is by exact
tau-image set equality, not that flag. Deeper-than-boundary subsystem
split families were **not** classified (cap/disclosure).

Detector encoding used: multiset over probes of the sorted list of
colors of roots in the probe — exactly equivalent to the M018/M023
ext-vector multiset (histogram + color sizes; sizes recoverable from
the multiset by root-transitivity). Self-test vs ext equality:
D6 120/120, D8 180/180, D10 60/60 (ext check capped at ≤1200 probes).
Distance = Hamming sum between lex-sorted sorted-color matrices;
0 iff detector equal. Chirality by M023 signed-permutation parity test.

M023 counterexamples under joint detector: D6 distances `[0, 256]`,
D8 `[0, 1792, 2304]` — second (and third) family separates both.

## Domains and counts

### (a) M023 exhaustive outer pairs re-evaluated: 8,975
Joint both/all **8,975/8,975** (D6 8,924, D8 44, D10 7). Each single
family also separated all pairs in its system (family 2: 8,975/8,975).
R2-first/R2-both/R3-first: 8,975/8,975. R1-both/Wsum-both/W3-both:
8,926/8,975. Wpop-both: 8,749/8,975. Fixed-probe F_m1: 8,955/8,975;
F_m4/F_m8: 8,975/8,975 (frame-dependent, see below).

### (b) New exhaustive configs: 13 configs, 330,011,632 states, 47,277 orbits, 2,890 outer pairs
Joint both/all zero: **0** (joint separated 2,890/2,890; D6 2,870
pairs in 3 generic k5 configs, D8 20, D10 0). Larger-k configs
(k6–k7, tiny families) and all D10 configs yielded 0 outer pairs
(all tau-fused) — exhaustive larger-k coverage is weak, as in
M022/M023; annealing is the larger-k evidence. R2-both 2,890/2,890;
R1-both 2,889/2,890; Wpop-both 2,842/2,890.
Caps: 60,000,000 states/config, 700 s wall (used 167 s). One planned
config skipped over cap: D6 `[A3+A1+A1,A3+A2,D4+A1,D4+A1,A3+A3,D5]`
= 518,400,000 states.

### (c) Joint annealing, larger k repeated types: 11 jobs, 842,195 iterations, 0 zeros
3 restarts/job; objective = sum over split families of
distance/probe-count (D10: first two families in objective, third
evaluated on the best tuple — 26,880-probe family cap). Best tuples
(all chiral; distances per family):

| job | k | cap s | iters | best distances |
|---|---|---|---|---|
| D6 CE roles | 8 | 30 | 125,226 | [0, 64] |
| D6 A3+A1+A1×6,A3+A2×3,D4+A1×3 | 12 | 60 | 242,794 | [32, 48] |
| D6 ×8/×4/×4 | 16 | 60 | 240,512 | [32, 96] |
| D6 boundary mix | 12 | 45 | 177,246 | [32, 176] |
| D8 CE roles | 8 | 45 | 9,201 | [0, 448, 832] |
| D8 D5+A2×6,A4+A3×3,D4+D4×3 | 12 | 75 | 14,567 | [256, 832, 832] |
| D8 ×8/×4/×4 | 16 | 75 | 14,463 | [256, 1280, 1344] |
| D8 A5+A1+A1×4,D4+A3×4,D5+A2×4 | 12 | 60 | 11,640 | [256, 2176, 2304] |
| D10 D7+A2×3,D5+D5×2,D9,D8+A1,b:A8 | 8 | 45 | 1,543 | [512, 7936, 34088] |
| D10 D7+A2×6,D5+D5×3,D8+A1×3 | 12 | 60 | 2,539 | [512, 1792, 4096] |
| D10 ×8/×4/×4 | 16 | 60 | 2,464 | [1024, 2304, 6656] |

Single-family zeros were re-found at k8 (first distance 0, chiral) in
D6/D8 — the M023 phenomenon — but the second family stayed positive.

### (d) Random larger-k sample: 1,100 trials, 985 chiral
D6/D8/D10, k12/k16 repeated types. Joint both/all, R2, R1-both,
Wsum-both: **985/985** chiral separated. Wpop-both 977/985.
Fused tuples never separated (asserted).

### (e) Supplement annealing (seek chiral supplement-zero)
R1 D6 k8: **zero found** (21,038 iters; masks in `collisions.json`).
Wpop D6 k12: **zero found** (321 iters). Wpop D8 k12: **zero found**
(612 iters). R2 D6 k12: no zero (best 2.667, 14,441 iters).
R1 D8 k8: no zero (best 0.379). R1 D10 k8: no zero (best 0.831, only
268 iters in 35 s — 26,880-probe family makes R1 evaluation slow).

## Supplements: definitions and invariance warning

Invariant coarsenings (multiset over F_a vs F_b; W-invariant):
Wsum/Wpop/W3 per-probe weighted color sums; R1 role-intersection
vectors; R2 pairwise; R3 triple (k≤8 only, cap). "first/both/all" =
first split family / first two / all. Any coarsening of family 1 alone
necessarily fails both M023 counterexamples (family-1 detector = 0
there); R2-first nevertheless separated all 8,975 exhaustive pairs.

Fixed-probe tests (F_ext, F_m4, F_m8, F_R1, F_R2, F_Wcmp, F_Wpopcmp)
compare a fixed probe P0 with tau P0. They separate pairs well
(F_m4: 12,852/12,852 combined) but are **not W-invariant functions**
of S — they use a chosen frame, so they are not valid J*-type layers
unless canonicalized or averaged over the family (which returns the
detector/coarsenings above). Reported as pair tests only.

Encoding sizes (D8, all split families, 2,080 probes): R1-both
960·k entries, R2-both 960·k(k+1)/2 (k=8: 34,560; k=12: 74,880),
joint detector sorted-color 59,136 entries independent of k.

## Complexity benchmarks (E8/D8; exact counts, measured times)

One tuple per (system,k), seeded random selection; scalar counts exact;
J_Phi bits = per root k color bits + r inner products × 3 bits.
Full J_Phi time is **extrapolated** (median per-frame E_w time × |W|,
200 sampled frames), not enumerated. Triple time measured only for
2^k ≤ 64 (cap); counts exact always. Detector time = ext-matrix
construction (sorted-color evaluation is far cheaper; see annealing
iteration rates).

| tuple | Hist | Step2 | Triple | Det ext (all) | Det sorted | J* total | J_Phi root entries | J_Phi bits | 1 frame bits |
|---|---|---|---|---|---|---|---|---|---|
| E8 k3 | 1,920 | 5,760 | 512 | — | — | 8,192 | 167,215,104,000 | 4.51e12 | 6,480 |
| E8 k5 | 7,680 | 17,040 | 32,768 | — | — | 57,488 | 167,215,104,000 | 4.85e12 | 6,960 |
| E8 k8 | 61,440 | 29,040 | 16,777,216 | — | — | 16,867,696 | 167,215,104,000 | 5.35e12 | 7,680 |
| D8 k3 | 896 | 3,024 | 512 | 33,280 | 59,136 | 37,712 | 578,027,520 | 1.56e10 | 3,024 |
| D8 k5 | 3,584 | 2,688 | 32,768 | 133,120 | 59,136 | 172,160 | 578,027,520 | 1.68e10 | 3,248 |
| D8 k8 | 28,672 | 5,264 | 16,777,216 | 1,064,960 | 59,136 | 17,876,112 | 578,027,520 | 1.85e10 | 3,584 |
| D8 k12 | 458,752 | 5,824 | 68,719,476,736 | 17,039,360 | 59,136 | 68,736,980,672 | 578,027,520 | 2.09e10 | 4,032 |

Times (median): Hist+Step2 E8 k8 47.9 ms, D8 k12 253 ms; Triple
(as implemented, M022 loop) E8 k5 1.16 s, D8 k5 0.105 s; detector ext
all-split D8 k8 134 ms, k12 4.03 s; single frame E_w E8 ~67 µs,
D8 ~32–37 µs; extrapolated full J_Phi E8 ~46,300–47,000 s (~13 h),
D8 ~162–189 s per tuple, single-threaded as coded.

Reading: (i) Triple (2^{3k} entries) dominates J* and makes it
infeasible at k=12, while Hist+Step2+joint-detector(sorted) is
~5.2e5 entries at D8 k12. (ii) Sorted-color detector encoding is
k-independent (59,136 entries D8 all families) vs ext encoding
17.0M entries at k12 (288×). (iii) A single frame is tiny
(≤7,680 bits here); full J_Phi is |W| frames — the cost is
canonization search, not frame size. Naive canonical min-frame search
has the same extrapolated order as full enumeration; smarter
canonization was not benchmarked. E8 has no split detector (Aut = W).

## Caps / disclosures summary

- Split classification: maximal+boundary families only.
- D10 annealing objective: both families; third family checked on
  best/sample/pairs/exhaustive, not in objective.
- Exhaustive: 60M states/config cap, 1 config skipped (518.4M),
  D10/larger-k configs gave 0 outer pairs.
- Annealing: per-job second caps in table, 3 restarts, seeds in code
  (24024–24027); fused-zero barrier via parity test.
- R3: k≤8 only; random sample R3 not computed.
- Benchmarks: one tuple per (system,k); Triple time cap 2^k≤64;
  J_Phi time extrapolated; encoding widths as stated.
- Zero joint collisions = corroboration only. No completeness proof
  for joint detector or R2 is claimed. R1/Wpop incompleteness is
  by explicit preserved examples + missed pairs.
- No contact / GitHub / Academia.

## Files

- `search024.py` — all stages (`splitfull|selftest|pairs|exhaustive|anneal|supp|bench`),
  reuses M023 engine + M015 orbit machinery; checkpoint JSON per stage/config/job.
- `verify_collisions.py`, `verify_results.json` — re-verification from masks.
- `split_families.json`, `selftest_results.json`, `pairs_results.json`,
  `exhaustive_results.json`, `anneal_results.json`,
  `supplements_results.json`, `benchmark_results.json`,
  `summary_results.json` — results.
- `collisions.json` — preserved masks: joint zero list empty;
  3 supplement-zero chiral examples.
- `SUMMARY.log` — checkpoint log; `stage1_stdout.log` — splitfull+pairs stdout.
