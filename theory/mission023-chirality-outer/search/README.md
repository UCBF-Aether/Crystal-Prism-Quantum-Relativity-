# Mission 023 computation arm — detector chirality in D_{2m}

## Verdict: chirality-zero counterexamples FOUND (D6 and D8)
Detector = multiset over split probe family F_a = A_{2m-1,a} of extended
color-size vectors; Det_b(S) = Det_a(tau S). Both examples below are
ordered tuples of outer-invariant closed-subsystem types, S not
W-conjugate to tau S, Det_a(S) = Det_b(S) exactly, and
labels/Hist/Step2/Triple equal — i.e. **J\* collisions**. Verified
independently (`verify_counterexample.py`, certificates JSON): exact
detector equality, signed-permutation parity chirality test, and exact
W-orbit BFS (tau S not in orbit).

### Counterexample 1 (D8, k=8, repeated types)
- roles: `['D5+A2','D5+A2','D5+A2','D5+A2','A4+A3','A4+A3','D4+D4','D4+D4']`
- sel: `[170, 63, 77, 196, 52, 762, 3, 22]`
- tau sel: `[169, 63, 78, 196, 32, 763, 3, 22]`
- masks: `0xacd566920661242486604966ab35, 0x2802bd57a02783c1e405eabd4014,
  0x3cf008410e7ce4273e7082100f3c, 0xd32e995320630420c604ca9974cb,
  0x2c98182c8101668081341819340, 0x9024812545402a5402a2a4812409,
  0x1ce318e3118ce4273188c718c738, 0x8cc4663339932424c99ccc662331`
- W-orbit size 2,580,480 (= |W|/2); tau S not in orbit; Det dist 0.

### Counterexample 2 (D6, k=8, repeated types)
- roles: `['A3+A1+A1','A3+A1+A1','A3+A1+A1','A3+A1+A1','A3+A2','A3+A2','D4+A1','D4+A1']`
- sel: `[99, 102, 116, 4, 48, 54, 10, 15]`
- tau sel: `[102, 99, 117, 10, 47, 55, 10, 16]`
- masks in `anneal_results.json` / `counterexample_certificate_D6.json`.
- W-orbit size 11,520 (= |W|/2); tau S not in orbit; Det dist 0.
- No D10 counterexample found (anneal best positive dist 2048; one D10
  role set was all-fused in sample+anneal).

## Classification of the detector
- **Insufficient (incomplete) in general** for subsystem tuples in
  D_{2m}: the two counterexamples above (D6, D8). Also insufficient for
  arbitrary antipode-closed subset tuples, much more easily: random D6
  k=1 subsets 13 chirality-zero of 155 chiral; subset annealing found
  chirality-zero at D6 k=2, D6 k=3, D8 k=3.
- **Complete on the exhaustive domain searched** (below): separated
  8,975/8,975 outer pairs. Failures appeared only at larger k with
  repeated generic types (k=8 annealing), outside that domain.
- **Not redundant**: Hist/Step2/Triple/labels are Aut-invariant and
  cannot separate any outer pair (verified equal on both
  counterexamples); the detector separated 8,975 exhaustive pairs they
  cannot. It is the only non-Aut-invariant J\* layer, but one split
  family does not suffice.

## One-bit supplement tests (not assumed; measured)
Separation counts over the 8,975 exhaustive outer pairs
(D6 8,924 + D8 44 + D10 7), and on both counterexamples (CE):
- B1 second split-probe detector (D6 b:A3+A1_b/c; D8 b:A5+A1_a/b):
  8,968/8,968 (D6+D8); separates both CE. **Detector + B1 complete on
  all data here.**
- B2 fixed probe P0 in F_a, ext_{P0} vector comparison:
  8,955/8,975; separates both CE. Detector+B2 also complete here;
  B2 alone misses 20 D6 pairs.
- B5cmp one bit [sum_c c|P0 cap Phi_c| compared S vs tau S]:
  7,557/8,975; separates both CE. Not complete alone.
- B4 one bit [|P0 cap Phi_full| comparison]: 1,146/8,975; fails both CE.
- B3/B5 parity bits: 0/8,975; fail both CE. Insufficient/redundant.
- Recommendation (completeness over compactness): add the **full second
  split-probe detector**, not a one-bit supplement; no tested one-bit
  supplement is complete even on the exhaustive domain.

## Exhaustive search (exact, checkpointed)
- **50 configs, 1,458,600,392 states, 196,274 W-orbits, 8,975 outer
  pairs, chirality-zero 0.** D6: 16 configs, 414,540,576 states,
  182,240 orbits, 8,924 pairs. D8: 18 configs, 498,466,816 states,
  12,129 orbits, 44 pairs. D10: 16 configs, 545,593,000 states,
  1,905 orbits, 7 pairs.
- Domain: ordered tuples of outer-invariant maximal + boundary
  (delete-2-node) W-orbit families; k=3..10 incl. repeated, balanced,
  boundary types. Pilot lesson: 12 small-family (large symmetric
  subsystem) configs gave 0 outer pairs (all tau-fused); generic large
  families (small subsystems, e.g. D6 A3+A1+A1=120) pin chirality.
  Plan revised after pilot; pilot configs retained in totals.
- Caps: per-config state cap 120,000,000; wall budget 1100 s
  (finished 574 s). One planned balanced D6 config skipped over cap
  (552,960,000 states: [A3+A1+A1,A3+A2]×2 + [D5]).
- Caveat: targeted D10 boundary family labels `b:D6+A3` / `b:D7+A1+A1`
  are misnamed — actual types D6+A2 (3,360) / D6+A1+A1 (2,520),
  genuine outer-invariant W-orbits; `b:D8` (45) and `b:A8` (2,560)
  are as named. Results valid as orbit families.
- Method: M015 `orbit_labels_block` exact orbit partition; detector
  hash grouping with exact re-verification of any equality candidate.
  Exact integer arithmetic throughout.

## Annealing hunt (larger k, repeated generic types)
Objective: detector L1 distance between lex-sorted ext matrices
(0 iff multisets equal), with fused-zero barrier (fused ⇒ dist 0, so
dist>0 ⇒ chiral; dist 0 checked by parity test). 6 jobs, 320 s budget:
D8 k8 generic best dist 512; **D8 k8 repeated: chirality-zero**;
D10 k8 (one role set all-fused; other best 2048); D6 k8 generic best
64; **D6 k8 repeated: chirality-zero**.

## Random sample (generic tuples, parity chirality test)
Chiral separated / chiral-zero / fused: D6 k5 170/0/30; D8 k8 162/0/38;
D8 k6 195/0/5; D10 k8 0/0/200 (all fused); D10 k6 99/0/101.
Fused never separated (as required). Parity test validated against
orbit tau-fusion 300/300 on a D6 config.

## Orbit-splitting brute force (small cases)
- D6: A5_a/A5_b = 16+16, disjoint, tau swaps them, pooled 32 masks =
  2 W-orbits of 16. b:A3+A1_a/b/c = 120 each, tau fixes a, swaps b/c.
- D8: A7_a/A7_b = 64+64 (probe); b:A5+A1_a/b = 896 each, tau-swapped
  (second probe). D10: A9_a/A9_b = 256+256.
- D4 triality: A3_a/b/c = 4+4+4, disjoint, pooled 12; this tau fixes
  a, swaps b/c. Ordered triple (A3_a,A3_b,A3_c): 64 states, **2
  W-orbits** (sizes 16, 48), detector (probe A3_a) takes 2 distinct
  values. The parent verifier's "6 W-classes" was **not reproduced**
  for this triple or variants tried (`d4_variants.json`: (A3_a)^3 → 5
  orbits; pooled-A3 triple → 22); 6 is the |Out(D4)|=|S3| max-fiber
  bound, not this triple's count.

## Files
- `search023.py` — all search code (split/exhaustive/anneal/subsets/
  sample/supplements), reuses M015/M018 machinery.
- `verify_counterexample.py`, `counterexample_certificate.json`,
  `counterexample_certificate_D6.json` — preserved counterexamples.
- `exhaustive_results.json` (per-config + all outer-pair records),
  `anneal_results.json`, `subsets_results.json`, `sample_results.json`,
  `split_results.json`, `supplements_results.json`,
  `supplements2_results.json`, `summary_results.json`.
- Logs: `search023.log` (checkpoint log), `*_stdout.log`,
  `explore_families.log`.
