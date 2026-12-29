# Mission 022 — bounded counterexample search (checkpoint, partial)

Stopped early on instruction after config 93 of a planned 375. All counts
below are **completed configs only**, from `search022_results.json`
(checkpointed after every config; log line count = JSON config count = 93).

## Question
(a) Chirality-zero outer pair in D8/D10/D12: ordered tuple S of
outer-invariant subsystem types beyond the 13 M018 configs, S not
W-conjugate to tau S, labels equal by construction, Hist/Step2/Triple
auto-equal (Aut-invariance), Detector size-vector multiset equal
(probe A7_a / A9_a / A11_a respectively).
(b) Genuine Hist/J* collision: distinct W-orbits in one config, not
tau-related, Hist equal exactly, then Step2/Triple/Detector exact.

Definitions: M018 `DEFINITIONS.md`; detector = M018 `detector018.py`
definition (verified identical in self-test); Hist/Step2/Triple = M017
`evaluate_layers.py` definitions. Exact integer arithmetic; SHA-256
hashes used only for grouping, every candidate pair re-verified exactly.
Nonconjugacy = distinct labels in the exact W-orbit partition
(M015 `orbit_labels_block`) of the full state product.

## Result (zero scoped, weak outer-pair coverage)
- Completed: **93 configs** (D8: 39, D10: 31, D12: 23; k=3:15, k=4:39,
  k=5:21, k=6:13, k=7:5), **225,338,206 states**, **19,918 W-orbits**.
- Outer pairs (S not W-conj tau S): **1** total (D8, in
  `(D6+A1)^4`, 274 orbits). Detector separated it.
  **Chirality-zero: 0 of 1.** This is far weaker than M018's 0 of 190;
  in the completed subset almost every tuple was tau-fused
  (tau S W-conjugate S), so (a) is essentially untested here beyond
  that single pair.
- Hist collision pairs total: 34 (= 1 outer pair, auto-equal, +
  33 genuine). **Genuine Hist pairs: 33**, concentrated in repeated-type
  configs: D8 `(D6+A1)^4` 31, D8 `(D6+A1)^3` 1, D10 `(D8+A1)^3` 1.
  All 33 Hist-equal exactly; Step2 also equal in 33/33 (Step2 does
  **not** separate these); Triple equal in 3/33; Detector equal in
  **0/33** (Detector separates every genuine Hist pair found).
  **Genuine J* collisions: 0.**
- No collision certificate to preserve (none found); the 33 genuine
  pairs are preserved with sel/masks-hex and exact layer-equality flags
  in `search022_results.json`.

## Caps / scope disclosed
- Plan: 375 configs / 1,539,842,646 states, generated deterministically
  (seed 22022): exhaustive multisets for D8 maximal k=4 (states
  <=3.5M), D10 maximal k=4 (<=3.5M), D12 maximal k=3 (<=3.5M);
  seeded genericity-ranked samples (distinct types, A-containing,
  boundary roles preferred) for maximal+boundary k=4..7 slices;
  repeated-type tuples. M018's 13 configs excluded by sorted-role key.
- Per-config state cap 12,000,000; total state budget 260,000,000;
  wall budget 1500 s (not reached; stopped at ~224 s elapsed by
  checkpoint instruction, after finishing the current config).
- Execution order: round-robin across slices, smallest states first
  within each slice. Completed 93 are therefore biased toward
  smaller-state configs in every slice; 282 planned configs unrun.
- Families: maximal (rank n-1) + boundary (delete-2-node, prefix `b:`)
  W-orbits from M015 machinery, restricted to outer-invariant families
  with generator perms (family count <=20,000 in M015 construction;
  larger families, e.g. D12 D6+A5=29,568, excluded and their outer
  invariance not assessed). D12 boundary restricted to 5 targeted
  small-orbit families: b:D10 (66), b:D9+A1 (1320), b:D8+A1+A1 (5940),
  b:D8+A2 (7920), b:A10 (12288), all outer-invariant. Split families
  (A7_a/b, A9_a/b, A11_a/b) used only as detector probe, never as roles.
- Self-test passed before search: detector == M018 implementation on
  random selections in D8/D10/D12; Hist/Step2/Triple tau-invariant;
  det(tau S, F_a) == det(S, F_b).

## Files
- `search022.py` — search code (reuses M015/M017/M018 code by import).
- `search022_results.json` — per-config records + totals + caps.
- `search022.log` — run log (93 config lines).
- `dry_run.log` — plan generation (375 configs, slice counts).
- `explore_families.log` — family enumeration D8/D10 maximal+boundary,
  D12 maximal + targeted boundary candidates.
- Boundary-family pickle caches (31 MB) deleted per checkpoint
  instruction; rerunning `search022.py` rebuilds them (~2 min, mostly
  D10 boundary) and re-caches.

## Caveat for follow-up
The promising direction for (a) is configs with many outer pairs —
M018 found 187 in one D6 k=6 small-family config and only 3 elsewhere;
here 1 in 93 configs. Larger-k tuples of small/generic boundary types
(the unrun tail of the plan, and beyond the 12M state cap) are where
outer pairs should concentrate. Genuine Hist collisions, by contrast,
appear readily in repeated `(D_{n-2}+A1)^k` configs but were all
Detector-separated.
