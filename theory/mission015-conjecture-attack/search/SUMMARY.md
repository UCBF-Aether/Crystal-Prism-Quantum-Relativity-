# Mission 015 Child A — Counterexample Hunt Summary

Preregistered in `PREREG_SEARCH.md` before running. Atlas 1.0 frozen, DOI 10.5281/zenodo.25718183. Conjecture (M014): full color energy separates ordered maximal-subsystem configurations within single Weyl-class families in simply-laced systems.

## Headline

**COUNTEREXAMPLE FOUND**: 21 non-pooled config(s) with full-energy collisions between distinct W-orbits (details below, preserved exactly in `results.json`). The conjecture as stated is falsified.

Non-pooled collision-class classification (exact outer-image analysis): {'outer_fused': 1379, 'genuine_outer_fixed': 274, 'genuine_no_outer': 1, 'mixed': 0, 'outer_not_invariant': 26}. Genuine classes (outer-fixed or no outer automorphism) are not explained by outer fusion and falsify the conjecture even modulo Out. Outer-fused classes are the known Aut obstruction (M014 theorem 1) appearing inside single-class families. Outer-not-invariant configs have a role family moved by the outer automorphism.

Final assembly invocation 142.3s (search ran in checkpointed chunks after an external kill; see run.log); config loop 138.7s. Per-config state cap 40,000,000; wall guard 25 min. Skipped configs: 42,918 (Counter({'over_cap': 39656, 'over_budget': 3262})), listed exactly in `results.json`.

## Validation (M013/M014 known counts)

| system | roles | expected orbits | orbits | full distinct | reference cross-check |
|---|---|---:|---:|---:|---|
| E7 | E6|D6+A1|A7|D6+A1 | 49 | 49 | 49 | None |
| E7 | E6|D6+A1|A7|A7 | 27 | 27 | 27 | None |
| E7 | E6|D6+A1|A7|E6 | 27 | 27 | 27 | True |
| E6 | D5|A5+A1|A2+A2+A2|A2+A2+A2 | 66 | 66 | 66 | True |
| E6 | D5|A5+A1|A2+A2+A2|A5+A1 | 77 | 77 | 77 | True |
| D8 | D7|A7_a|D4+D4|A7_a | 10 | 10 | 10 | True |
| E6 | D5|A5+A1|A2+A2+A2|D5 | 61 | 61 | 61 | True |
| D8 | D7|A7_a|D4+D4|D4+D4 | 4 | 4 | 4 | True |
| D8 | D7|A7_a|D4+D4|D7 | 3 | 3 | 3 | True |
| E7 | E6|D6+A1|A7 | 5 | 5 | 5 | True |
| E6 | D5|A5+A1|A2+A2+A2 | 6 | 6 | 6 | True |
| D8 | D7|A7_a|D4+D4 | 1 | 1 | 1 | True |
- M014 pooled spot D6 D5|A5_pool|D4+A1+A1 + fourth: orbits 84, full distinct 42, expected [84, 42] — OK
- M014 pooled spot D8 D7|A7_pool|D4+D4 + fourth: orbits 78, full distinct 39, expected [78, 39] — OK
- M014 pooled spot E6 D5_pool|A5+A1_pool|A2+A2+A2 + fourth: orbits 204, full distinct 204, expected [204, 204] — OK

## Domain aggregates

| domain | system | k | configs | states | orbits | full distinct | full coll. classes | max coll. | outside-half coll. | block coll. | WL pair-discrete reps |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| boundary | A8 | 3 | 4 | 58,243,536 | 561 | 558 | 3 | 2 | 5 | 10 | 20/561 |
| boundary | A8 | 4 | 1 | 1,679,616 | 139 | 139 | 0 | 0 | 0 | 0 | 0/139 |
| boundary | D8 | 3 | 5 | 49,326,144 | 693 | 691 | 2 | 2 | 6 | 6 | 0/693 |
| boundary | D8 | 4 | 1 | 614,656 | 139 | 139 | 0 | 0 | 0 | 0 | 0/139 |
| boundary | E6 | 3 | 4 | 45,823,725 | 1,320 | 1,281 | 39 | 2 | 52 | 163 | 586/1,320 |
| boundary | E6 | 4 | 1 | 4,100,625 | 198 | 198 | 0 | 0 | 0 | 0 | 39/198 |
| boundary | E7 | 3 | 1 | 37,933,056 | 117 | 115 | 1 | 3 | 1 | 7 | 3/117 |
| k5_maximal | A7 | 5 | 5 | 69,978,112 | 5,125 | 5,125 | 0 | 0 | 58 | 0 | 362/5,125 |
| k5_maximal | A8 | 5 | 6 | 59,882,247 | 2,196 | 2,196 | 0 | 0 | 4 | 0 | 0/2,196 |
| k5_maximal | D6 | 5 | 8 | 159,995,616 | 19,353 | 17,912 | 1247 | 4 | 1276 | 1223 | 7188/19,353 |
| k5_maximal | D7 | 5 | 7 | 109,989,614 | 3,103 | 3,103 | 0 | 0 | 1 | 0 | 17/3,103 |
| k5_maximal | D8 | 5 | 7 | 109,961,216 | 625 | 625 | 0 | 0 | 0 | 0 | 1/625 |
| k5_maximal | E6 | 5 | 4 | 118,275,147 | 4,781 | 4,734 | 47 | 2 | 332 | 0 | 1040/4,781 |
| k5_maximal | E7 | 5 | 2 | 55,933,696 | 509 | 509 | 0 | 0 | 0 | 0 | 0/509 |
| larger | A10 | 3 | 9 | 54,831,876 | 233 | 233 | 0 | 0 | 0 | 0 | 0/233 |
| larger | A10 | 4 | 6 | 65,167,091 | 543 | 543 | 0 | 0 | 10 | 0 | 0/543 |
| larger | A9 | 3 | 18 | 20,188,651 | 325 | 325 | 0 | 0 | 2 | 0 | 0/325 |
| larger | A9 | 4 | 10 | 75,408,625 | 896 | 896 | 0 | 0 | 10 | 0 | 0/896 |
| larger | A9 | 5 | 2 | 24,400,000 | 483 | 483 | 0 | 0 | 0 | 0 | 0/483 |
| larger | D10 | 3 | 3 | 418,060 | 16 | 16 | 0 | 0 | 0 | 0 | 0/16 |
| larger | D10 | 4 | 5 | 109,581,400 | 228 | 228 | 0 | 0 | 0 | 0 | 0/228 |
| larger | D9 | 3 | 3 | 102,789 | 25 | 25 | 0 | 0 | 0 | 0 | 0/25 |
| larger | D9 | 4 | 6 | 109,896,993 | 597 | 597 | 0 | 0 | 9 | 0 | 0/597 |
| larger | E8 | 3 | 6 | 89,868,375 | 103 | 103 | 0 | 0 | 1 | 0 | 0/103 |
| omitted_maximal | D6 | 3 | 2 | 46,080 | 21 | 21 | 0 | 0 | 0 | 0 | 0/21 |
| omitted_maximal | D6 | 4 | 12 | 29,952,000 | 4,502 | 4,117 | 339 | 4 | 338 | 337 | 888/4,502 |
| omitted_maximal | D7 | 3 | 1 | 150,528 | 8 | 8 | 0 | 0 | 0 | 0 | 0/8 |
| omitted_maximal | D7 | 4 | 2 | 39,842,880 | 633 | 633 | 0 | 0 | 0 | 0 | 1/633 |
| omitted_maximal | D8 | 3 | 2 | 44,352 | 9 | 9 | 0 | 0 | 0 | 0 | 0/9 |
| omitted_maximal | D8 | 4 | 3 | 39,952,640 | 315 | 315 | 0 | 0 | 0 | 0 | 0/315 |
| omitted_maximal | E6 | 3 | 5 | 7,335,360 | 334 | 334 | 0 | 0 | 0 | 2 | 52/334 |
| omitted_maximal | E6 | 4 | 2 | 32,659,200 | 1,090 | 1,088 | 2 | 2 | 2 | 1 | 334/1,090 |
| omitted_maximal | E7 | 3 | 2 | 8,636,544 | 47 | 47 | 0 | 0 | 0 | 0 | 0/47 |
| omitted_maximal | E7 | 4 | 2 | 41,341,104 | 236 | 236 | 0 | 0 | 0 | 0 | 0/236 |
| pooled | D10 | 3 | 1 | 230,400 | 4 | 2 | 2 | 2 | 2 | 2 | 0/4 |
| pooled | D7 | 5 | 1 | 38,535,168 | 574 | 574 | 0 | 0 | 0 | 0 | 6/574 |
| pooled | D9 | 4 | 1 | 21,233,664 | 37 | 37 | 0 | 0 | 0 | 0 | 0/37 |
| validation | D6 | 4 | 4 | 181,440 | 84 | 42 | 42 | 2 | 42 | 42 | 0/84 |
| validation | D8 | 3 | 1 | 17,920 | 1 | 1 | 0 | 0 | 0 | 0 | 0/1 |
| validation | D8 | 4 | 8 | 11,056,640 | 95 | 56 | 39 | 2 | 39 | 39 | 0/95 |
| validation | E6 | 3 | 1 | 38,880 | 6 | 6 | 0 | 0 | 0 | 0 | 0/6 |
| validation | E6 | 4 | 6 | 8,009,280 | 408 | 408 | 0 | 0 | 4 | 0 | 42/408 |
| validation | E7 | 3 | 1 | 63,504 | 5 | 5 | 0 | 0 | 0 | 0 | 0/5 |
| validation | E7 | 4 | 3 | 8,065,008 | 103 | 103 | 0 | 0 | 2 | 0 | 0/103 |

Full distinct summed over configs; per-config distinct = orbits iff zero collision classes in that config. Outside-half = energy restricted to colors with last bit 0 (M013 outside-8 for k=4). Block = block-count matrix comparator (sha256 hash; exact matrix derivable from masks + root list).

## Collisions

### Non-pooled full-energy collisions (counterexamples)

- config 24 E6 A5+A1|A2+A2+A2|D5|D5|A5: 1241 orbits, 1238 distinct, 3 collision class(es), max size 2
  - row 553 selection [0, 6, 0, 5, 5] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0xffffffffff0000', '0x38fd1c787e1e38bf1c', '0x182678f0990f1e6418'] orbit_size 51840 energy [104, 128, 60, 0, 104, 96, 60, 56, 96, 104, 56, 60, 96, 68, 56, 0, 64, 0, 0, 0, 64, 96, 0, 56, 96, 64, 56, 0, 96, 168, 56, 0] sizes [4, 4, 2, 0, 4, 4, 2, 2, 4, 4, 2, 2, 4, 2, 2, 0, 2, 0, 0, 0, 2, 4, 0, 2, 4, 2, 2, 0, 4, 6, 2, 0] WL classes 36
  - row 555 selection [0, 6, 0, 5, 7] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0xffffffffff0000', '0x38fd1c787e1e38bf1c', '0x284ab5694296ad5214'] orbit_size 51840 energy [104, 128, 60, 0, 104, 96, 60, 56, 96, 104, 56, 60, 96, 68, 56, 0, 64, 0, 0, 0, 64, 96, 0, 56, 96, 64, 56, 0, 96, 168, 56, 0] sizes [4, 4, 2, 0, 4, 4, 2, 2, 4, 4, 2, 2, 4, 2, 2, 0, 2, 0, 0, 0, 2, 4, 0, 2, 4, 2, 2, 0, 4, 6, 2, 0] WL classes 36
  - row 904 selection [0, 6, 2, 4, 7] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0x96f2ddda5bbb4f690', '0x24db9b7718eed9db24', '0x284ab5694296ad5214'] orbit_size 51840 energy [104, 128, 60, 0, 96, 104, 56, 60, 104, 96, 60, 56, 96, 68, 56, 0, 64, 0, 0, 0, 96, 64, 56, 0, 64, 96, 0, 56, 96, 168, 56, 0] sizes [4, 4, 2, 0, 4, 4, 2, 2, 4, 4, 2, 2, 4, 2, 2, 0, 2, 0, 0, 0, 4, 2, 2, 0, 2, 4, 0, 2, 4, 6, 2, 0] WL classes 36
  - row 905 selection [0, 6, 2, 4, 8] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0x96f2ddda5bbb4f690', '0x24db9b7718eed9db24', '0x2db4095542aa902db4'] orbit_size 51840 energy [104, 128, 60, 0, 96, 104, 56, 60, 104, 96, 60, 56, 96, 68, 56, 0, 64, 0, 0, 0, 96, 64, 56, 0, 64, 96, 0, 56, 96, 168, 56, 0] sizes [4, 4, 2, 0, 4, 4, 2, 2, 4, 4, 2, 2, 4, 2, 2, 0, 2, 0, 0, 0, 4, 2, 2, 0, 2, 4, 0, 2, 4, 6, 2, 0] WL classes 36
  - row 1082 selection [0, 6, 2, 16, 1] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0x96f2ddda5bbb4f690', '0xb8e2e3b87e1dc7471d', '0xe31f847e21f8c700'] orbit_size 51840 energy [128, 104, 0, 60, 96, 104, 56, 60, 96, 104, 56, 60, 96, 68, 56, 0, 0, 64, 0, 0, 96, 64, 56, 0, 96, 64, 56, 0, 96, 168, 56, 0] sizes [4, 4, 0, 2, 4, 4, 2, 2, 4, 4, 2, 2, 4, 2, 2, 0, 0, 2, 0, 0, 4, 2, 2, 0, 4, 2, 2, 0, 4, 6, 2, 0] WL classes 36
  - row 1110 selection [0, 6, 2, 16, 29] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0x96f2ddda5bbb4f690', '0xb8e2e3b87e1dc7471d', '0xb18d319824198cb18d'] orbit_size 51840 energy [128, 104, 0, 60, 96, 104, 56, 60, 96, 104, 56, 60, 96, 68, 56, 0, 0, 64, 0, 0, 96, 64, 56, 0, 96, 64, 56, 0, 96, 168, 56, 0] sizes [4, 4, 0, 2, 4, 4, 2, 2, 4, 4, 2, 2, 4, 2, 2, 0, 0, 2, 0, 0, 4, 2, 2, 0, 4, 2, 2, 0, 4, 6, 2, 0] WL classes 36
- config 25 E6 A5+A1|A5+A1|A2+A2+A2|D5|D5: 1241 orbits, 1222 distinct, 19 collision class(es), max size 2
  - row 416 selection [0, 1, 13, 0, 1] masks ['0xe91d1e1a5878b8970', '0x1549aad2c34b5592a8', '0x21304a090090520c84', '0xffffffffff0000', '0x7fe03c3ffc3c07fe0'] orbit_size 51840 energy [96, 64, 64, 64, 56, 0, 0, 0, 96, 96, 96, 64, 56, 56, 56, 0, 96, 96, 96, 64, 56, 56, 56, 0, 64, 96, 96, 168, 0, 56, 56, 0] sizes [4, 2, 2, 2, 2, 0, 0, 0, 4, 4, 4, 2, 2, 2, 2, 0, 4, 4, 4, 2, 2, 2, 2, 0, 2, 4, 4, 6, 0, 2, 2, 0] WL classes 36
  - row 437 selection [0, 1, 13, 0, 22] masks ['0xe91d1e1a5878b8970', '0x1549aad2c34b5592a8', '0x21304a090090520c84', '0xffffffffff0000', '0xe3d978f0990f1e9bc7'] orbit_size 51840 energy [96, 64, 64, 64, 56, 0, 0, 0, 96, 96, 96, 64, 56, 56, 56, 0, 96, 96, 96, 64, 56, 56, 56, 0, 64, 96, 96, 168, 0, 56, 56, 0] sizes [4, 2, 2, 2, 2, 0, 0, 0, 4, 4, 4, 2, 2, 2, 2, 0, 4, 4, 4, 2, 2, 2, 2, 0, 2, 4, 4, 6, 0, 2, 2, 0] WL classes 36
  - row 417 selection [0, 1, 13, 0, 2] masks ['0xe91d1e1a5878b8970', '0x1549aad2c34b5592a8', '0x21304a090090520c84', '0xffffffffff0000', '0x96f2ddda5bbb4f690'] orbit_size 51840 energy [96, 96, 64, 64, 56, 56, 0, 0, 64, 96, 96, 64, 0, 56, 56, 0, 96, 64, 96, 64, 56, 0, 56, 0, 96, 96, 96, 168, 56, 56, 56, 0] sizes [4, 4, 2, 2, 2, 2, 0, 0, 2, 4, 4, 2, 0, 2, 2, 0, 4, 2, 4, 2, 2, 0, 2, 0, 4, 4, 4, 6, 2, 2, 2, 0] WL classes 36
  - row 439 selection [0, 1, 13, 0, 24] masks ['0xe91d1e1a5878b8970', '0x1549aad2c34b5592a8', '0x21304a090090520c84', '0xffffffffff0000', '0xed4856eec3776a12b7'] orbit_size 51840 energy [96, 96, 64, 64, 56, 56, 0, 0, 64, 96, 96, 64, 0, 56, 56, 0, 96, 64, 96, 64, 56, 0, 56, 0, 96, 96, 96, 168, 56, 56, 56, 0] sizes [4, 4, 2, 2, 2, 2, 0, 0, 2, 4, 4, 2, 0, 2, 2, 0, 4, 2, 4, 2, 2, 0, 2, 0, 4, 4, 4, 6, 2, 2, 2, 0] WL classes 36
  - row 418 selection [0, 1, 13, 0, 3] masks ['0xe91d1e1a5878b8970', '0x1549aad2c34b5592a8', '0x21304a090090520c84', '0xffffffffff0000', '0x12b756eec3776aed48'] orbit_size 51840 energy [96, 64, 96, 64, 56, 0, 56, 0, 64, 96, 96, 64, 0, 56, 56, 0, 96, 96, 64, 64, 56, 56, 0, 0, 96, 96, 96, 168, 56, 56, 56, 0] sizes [4, 2, 4, 2, 2, 0, 2, 0, 2, 4, 4, 2, 0, 2, 2, 0, 4, 4, 2, 2, 2, 2, 0, 0, 4, 4, 4, 6, 2, 2, 2, 0] WL classes 36
  - row 441 selection [0, 1, 13, 0, 26] masks ['0xe91d1e1a5878b8970', '0x1549aad2c34b5592a8', '0x21304a090090520c84', '0xffffffffff0000', '0xf6902ddda5bbb4096f'] orbit_size 51840 energy [96, 64, 96, 64, 56, 0, 56, 0, 64, 96, 96, 64, 0, 56, 56, 0, 96, 96, 64, 64, 56, 56, 0, 0, 96, 96, 96, 168, 56, 56, 56, 0] sizes [4, 2, 4, 2, 2, 0, 2, 0, 2, 4, 4, 2, 0, 2, 2, 0, 4, 4, 2, 2, 2, 2, 0, 0, 4, 4, 4, 6, 2, 2, 2, 0] WL classes 36
  - ... 16 further class(es) preserved exactly in results.json
- config 26 E6 A5+A1|A2+A2+A2|D5|D5|D5: 1014 orbits, 989 distinct, 25 collision class(es), max size 2
  - row 384 selection [0, 6, 0, 1, 4] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0xffffffffff0000', '0x7fe03c3ffc3c07fe0', '0x24db9b7718eed9db24'] orbit_size 51840 energy [96, 64, 56, 0, 96, 64, 56, 0, 96, 64, 56, 0, 64, 96, 0, 56, 64, 64, 0, 0, 96, 96, 56, 56, 96, 96, 56, 56, 96, 168, 56, 0] sizes [4, 2, 2, 0, 4, 2, 2, 0, 4, 2, 2, 0, 2, 4, 0, 2, 2, 2, 0, 0, 4, 4, 2, 2, 4, 4, 2, 2, 4, 6, 2, 0] WL classes 36
  - row 600 selection [0, 6, 0, 15, 3] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0xffffffffff0000', '0xb673cda62465b3ce6d', '0x12b756eec3776aed48'] orbit_size 51840 energy [96, 64, 56, 0, 96, 64, 56, 0, 96, 64, 56, 0, 64, 96, 0, 56, 64, 64, 0, 0, 96, 96, 56, 56, 96, 96, 56, 56, 96, 168, 56, 0] sizes [4, 2, 2, 0, 4, 2, 2, 0, 4, 2, 2, 0, 2, 4, 0, 2, 2, 2, 0, 0, 4, 4, 2, 2, 4, 4, 2, 2, 4, 6, 2, 0] WL classes 36
  - row 393 selection [0, 6, 0, 1, 15] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0xffffffffff0000', '0x7fe03c3ffc3c07fe0', '0xb673cda62465b3ce6d'] orbit_size 51840 energy [64, 64, 0, 0, 96, 64, 56, 0, 96, 64, 56, 0, 96, 96, 56, 56, 96, 64, 56, 0, 96, 96, 56, 56, 96, 96, 56, 56, 64, 168, 0, 0] sizes [2, 2, 0, 0, 4, 2, 2, 0, 4, 2, 2, 0, 4, 4, 2, 2, 4, 2, 2, 0, 4, 4, 2, 2, 4, 4, 2, 2, 2, 6, 0, 0] WL classes 36
  - row 598 selection [0, 6, 0, 15, 1] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0xffffffffff0000', '0xb673cda62465b3ce6d', '0x7fe03c3ffc3c07fe0'] orbit_size 51840 energy [64, 64, 0, 0, 96, 64, 56, 0, 96, 64, 56, 0, 96, 96, 56, 56, 96, 64, 56, 0, 96, 96, 56, 56, 96, 96, 56, 56, 64, 168, 0, 0] sizes [2, 2, 0, 0, 4, 2, 2, 0, 4, 2, 2, 0, 4, 4, 2, 2, 4, 2, 2, 0, 4, 4, 2, 2, 4, 4, 2, 2, 2, 6, 0, 0] WL classes 36
  - row 394 selection [0, 6, 0, 1, 16] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0xffffffffff0000', '0x7fe03c3ffc3c07fe0', '0xb8e2e3b87e1dc7471d'] orbit_size 51840 energy [64, 64, 0, 0, 96, 64, 56, 0, 96, 96, 56, 56, 64, 96, 0, 56, 96, 64, 56, 0, 96, 96, 56, 56, 96, 64, 56, 0, 96, 168, 56, 0] sizes [2, 2, 0, 0, 4, 2, 2, 0, 4, 4, 2, 2, 2, 4, 0, 2, 4, 2, 2, 0, 4, 4, 2, 2, 4, 2, 2, 0, 4, 6, 2, 0] WL classes 36
  - row 599 selection [0, 6, 0, 15, 2] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0xffffffffff0000', '0xb673cda62465b3ce6d', '0x96f2ddda5bbb4f690'] orbit_size 51840 energy [64, 64, 0, 0, 96, 64, 56, 0, 96, 96, 56, 56, 64, 96, 0, 56, 96, 64, 56, 0, 96, 96, 56, 56, 96, 64, 56, 0, 96, 168, 56, 0] sizes [2, 2, 0, 0, 4, 2, 2, 0, 4, 4, 2, 2, 2, 4, 0, 2, 4, 2, 2, 0, 4, 4, 2, 2, 4, 2, 2, 0, 4, 6, 2, 0] WL classes 36
  - ... 22 further class(es) preserved exactly in results.json
- config 48 D6 D4+A1+A1|A3+A2|A3+A1+A1|A5_a|A5_b: 4190 orbits, 4184 distinct, 6 collision class(es), max size 2
  - row 791 selection [0, 0, 16, 4, 7] masks ['0xc39f3909cf9c30', '0xc040fff020300', '0xc01c3108c38030', '0x4b65b459a2da6d2', '0x747a0b59ad05e2e'] orbit_size 5760 energy [72, 0, 200, 64, 0, 0, 0, 56, 224, 88, 0, 0, 0, 192, 0, 0, 224, 88, 0, 0, 0, 192, 0, 0, 72, 56, 200, 0, 0, 0, 0, 64] sizes [2, 0, 6, 2, 0, 0, 0, 2, 8, 4, 0, 0, 0, 6, 0, 0, 8, 4, 0, 0, 0, 6, 0, 0, 2, 2, 6, 0, 0, 0, 0, 2] WL classes 22
  - row 817 selection [0, 0, 16, 7, 4] masks ['0xc39f3909cf9c30', '0xc040fff020300', '0xc01c3108c38030', '0x787c0736ce03e1e', '0x4763b836c1dc6e2'] orbit_size 5760 energy [72, 0, 200, 64, 0, 0, 0, 56, 224, 88, 0, 0, 0, 192, 0, 0, 224, 88, 0, 0, 0, 192, 0, 0, 72, 56, 200, 0, 0, 0, 0, 64] sizes [2, 0, 6, 2, 0, 0, 0, 2, 8, 4, 0, 0, 0, 6, 0, 0, 8, 4, 0, 0, 0, 6, 0, 0, 2, 2, 6, 0, 0, 0, 0, 2] WL classes 22
  - row 792 selection [0, 0, 16, 4, 8] masks ['0xc39f3909cf9c30', '0xc040fff020300', '0xc01c3108c38030', '0x4b65b459a2da6d2', '0x87bc0736ce03de1'] orbit_size 5760 energy [224, 0, 0, 64, 0, 0, 0, 56, 72, 88, 200, 0, 0, 192, 0, 0, 72, 88, 200, 0, 0, 192, 0, 0, 224, 56, 0, 0, 0, 0, 0, 64] sizes [8, 0, 0, 2, 0, 0, 0, 2, 2, 4, 6, 0, 0, 6, 0, 0, 2, 4, 6, 0, 0, 6, 0, 0, 8, 2, 0, 0, 0, 0, 0, 2] WL classes 22
  - row 822 selection [0, 0, 16, 7, 11] masks ['0xc39f3909cf9c30', '0xc040fff020300', '0xc01c3108c38030', '0x787c0736ce03e1e', '0xb4a5b459a2da52d'] orbit_size 5760 energy [224, 0, 0, 64, 0, 0, 0, 56, 72, 88, 200, 0, 0, 192, 0, 0, 72, 88, 200, 0, 0, 192, 0, 0, 224, 56, 0, 0, 0, 0, 0, 64] sizes [8, 0, 0, 2, 0, 0, 0, 2, 2, 4, 6, 0, 0, 6, 0, 0, 2, 4, 6, 0, 0, 6, 0, 0, 8, 2, 0, 0, 0, 0, 0, 2] WL classes 22
  - row 2641 selection [0, 6, 6, 1, 6] masks ['0xc39f3909cf9c30', '0x44233909cc4220', '0x58905204a091a0', '0x19ccd9c639b3398', '0x6a7515a95a8ae56'] orbit_size 5760 energy [56, 0, 56, 184, 0, 0, 0, 88, 200, 72, 0, 0, 88, 56, 0, 0, 200, 72, 0, 0, 88, 56, 0, 0, 56, 88, 56, 120, 0, 0, 0, 64] sizes [2, 0, 2, 6, 0, 0, 0, 2, 8, 4, 0, 0, 4, 2, 0, 0, 8, 4, 0, 0, 4, 2, 0, 0, 2, 2, 2, 4, 0, 0, 0, 2] WL classes 22
  - row 2686 selection [0, 6, 6, 7, 0] masks ['0xc39f3909cf9c30', '0x44233909cc4220', '0x58905204a091a0', '0x787c0736ce03e1e', '0xbc5cb59ad3a3d0'] orbit_size 5760 energy [56, 0, 56, 184, 0, 0, 0, 88, 200, 72, 0, 0, 88, 56, 0, 0, 200, 72, 0, 0, 88, 56, 0, 0, 56, 88, 56, 120, 0, 0, 0, 64] sizes [2, 0, 2, 6, 0, 0, 0, 2, 8, 4, 0, 0, 4, 2, 0, 0, 8, 4, 0, 0, 4, 2, 0, 0, 2, 2, 2, 4, 0, 0, 0, 2] WL classes 22
  - ... 3 further class(es) preserved exactly in results.json
- config 49 D6 D5|D4+A1|A3+A2|A3+A1+A1|A5_a: 3400 orbits, 3393 distinct, 7 collision class(es), max size 2
  - row 524 selection [0, 0, 19, 3, 2] masks ['0x3fffffffffc00', '0x403fffffc0200', '0x1e00c10f0830078', '0x38603108c061c0', '0x2ad56aa9556ab54'] orbit_size 11520 energy [88, 80, 0, 132, 80, 48, 0, 60, 52, 48, 0, 44, 0, 0, 0, 56, 52, 80, 44, 184, 44, 48, 0, 60, 44, 48, 0, 48, 36, 0, 0, 0] sizes [4, 4, 0, 6, 4, 2, 0, 2, 2, 2, 0, 2, 0, 0, 0, 2, 2, 4, 2, 8, 2, 2, 0, 2, 2, 2, 0, 2, 2, 0, 0, 0] WL classes 30
  - row 736 selection [0, 0, 19, 84, 2] masks ['0x3fffffffffc00', '0x403fffffc0200', '0x1e00c10f0830078', '0x620611801886046', '0x2ad56aa9556ab54'] orbit_size 11520 energy [88, 80, 0, 132, 80, 48, 0, 60, 52, 48, 0, 44, 0, 0, 0, 56, 52, 80, 44, 184, 44, 48, 0, 60, 44, 48, 0, 48, 36, 0, 0, 0] sizes [4, 4, 0, 6, 4, 2, 0, 2, 2, 2, 0, 2, 0, 0, 0, 2, 2, 4, 2, 8, 2, 2, 0, 2, 2, 2, 0, 2, 2, 0, 0, 0] WL classes 30
  - row 531 selection [0, 0, 19, 3, 11] masks ['0x3fffffffffc00', '0x403fffffc0200', '0x1e00c10f0830078', '0x38603108c061c0', '0xb8a3b836c1dc51d'] orbit_size 11520 energy [52, 80, 44, 132, 44, 48, 0, 60, 44, 48, 0, 44, 36, 0, 0, 56, 88, 80, 0, 184, 80, 48, 0, 60, 52, 48, 0, 48, 0, 0, 0, 0] sizes [2, 4, 2, 6, 2, 2, 0, 2, 2, 2, 0, 2, 2, 0, 0, 2, 4, 4, 0, 8, 4, 2, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0] WL classes 30
  - row 743 selection [0, 0, 19, 84, 11] masks ['0x3fffffffffc00', '0x403fffffc0200', '0x1e00c10f0830078', '0x620611801886046', '0xb8a3b836c1dc51d'] orbit_size 11520 energy [52, 80, 44, 132, 44, 48, 0, 60, 44, 48, 0, 44, 36, 0, 0, 56, 88, 80, 0, 184, 80, 48, 0, 60, 52, 48, 0, 48, 0, 0, 0, 0] sizes [2, 4, 2, 6, 2, 2, 0, 2, 2, 2, 0, 2, 2, 0, 0, 2, 4, 4, 0, 8, 4, 2, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0] WL classes 30
  - row 2011 selection [0, 8, 5, 16, 1] masks ['0x3fffffffffc00', '0x3f0040fff0200fc', '0x3264c1083264c0', '0xc01c3108c38030', '0x19ccd9c639b3398'] orbit_size 5760 energy [72, 80, 52, 104, 0, 152, 52, 0, 0, 80, 56, 0, 0, 0, 0, 56, 72, 80, 52, 160, 0, 88, 52, 0, 0, 80, 56, 0, 0, 0, 0, 64] sizes [4, 4, 2, 4, 0, 6, 2, 0, 0, 4, 2, 0, 0, 0, 0, 2, 4, 4, 2, 6, 0, 4, 2, 0, 0, 4, 2, 0, 0, 0, 0, 2] WL classes 22
  - row 2017 selection [0, 8, 5, 16, 13] masks ['0x3fffffffffc00', '0x3f0040fff0200fc', '0x3264c1083264c0', '0xc01c3108c38030', '0xd91366c6366c89b'] orbit_size 5760 energy [72, 80, 52, 104, 0, 152, 52, 0, 0, 80, 56, 0, 0, 0, 0, 56, 72, 80, 52, 160, 0, 88, 52, 0, 0, 80, 56, 0, 0, 0, 0, 64] sizes [4, 4, 2, 4, 0, 6, 2, 0, 0, 4, 2, 0, 0, 0, 0, 2, 4, 4, 2, 6, 0, 4, 2, 0, 0, 4, 2, 0, 0, 0, 0, 2] WL classes 22
  - ... 4 further class(es) preserved exactly in results.json
- config 50 D6 D5|D4+A1|A3+A2|A3+A1+A1|A5_b: 3400 orbits, 3393 distinct, 7 collision class(es), max size 2
  - row 524 selection [0, 0, 19, 3, 2] masks ['0x3fffffffffc00', '0x403fffffc0200', '0x1e00c10f0830078', '0x38603108c061c0', '0x26d366c6366cb64'] orbit_size 11520 energy [88, 80, 0, 132, 80, 48, 0, 60, 52, 48, 0, 44, 0, 0, 0, 56, 52, 80, 44, 184, 44, 48, 0, 60, 44, 48, 0, 48, 36, 0, 0, 0] sizes [4, 4, 0, 6, 4, 2, 0, 2, 2, 2, 0, 2, 0, 0, 0, 2, 2, 4, 2, 8, 2, 2, 0, 2, 2, 2, 0, 2, 2, 0, 0, 0] WL classes 30
  - row 736 selection [0, 0, 19, 84, 2] masks ['0x3fffffffffc00', '0x403fffffc0200', '0x1e00c10f0830078', '0x620611801886046', '0x26d366c6366cb64'] orbit_size 11520 energy [88, 80, 0, 132, 80, 48, 0, 60, 52, 48, 0, 44, 0, 0, 0, 56, 52, 80, 44, 184, 44, 48, 0, 60, 44, 48, 0, 48, 36, 0, 0, 0] sizes [4, 4, 0, 6, 4, 2, 0, 2, 2, 2, 0, 2, 0, 0, 0, 2, 2, 4, 2, 8, 2, 2, 0, 2, 2, 2, 0, 2, 2, 0, 0, 0] WL classes 30
  - row 531 selection [0, 0, 19, 3, 11] masks ['0x3fffffffffc00', '0x403fffffc0200', '0x1e00c10f0830078', '0x38603108c061c0', '0xb4a5b459a2da52d'] orbit_size 11520 energy [52, 80, 44, 132, 44, 48, 0, 60, 44, 48, 0, 44, 36, 0, 0, 56, 88, 80, 0, 184, 80, 48, 0, 60, 52, 48, 0, 48, 0, 0, 0, 0] sizes [2, 4, 2, 6, 2, 2, 0, 2, 2, 2, 0, 2, 2, 0, 0, 2, 4, 4, 0, 8, 4, 2, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0] WL classes 30
  - row 743 selection [0, 0, 19, 84, 11] masks ['0x3fffffffffc00', '0x403fffffc0200', '0x1e00c10f0830078', '0x620611801886046', '0xb4a5b459a2da52d'] orbit_size 11520 energy [52, 80, 44, 132, 44, 48, 0, 60, 44, 48, 0, 44, 36, 0, 0, 56, 88, 80, 0, 184, 80, 48, 0, 60, 52, 48, 0, 48, 0, 0, 0, 0] sizes [2, 4, 2, 6, 2, 2, 0, 2, 2, 2, 0, 2, 2, 0, 0, 2, 4, 4, 0, 8, 4, 2, 0, 2, 2, 2, 0, 2, 0, 0, 0, 0] WL classes 30
  - row 2011 selection [0, 8, 5, 16, 1] masks ['0x3fffffffffc00', '0x3f0040fff0200fc', '0x3264c1083264c0', '0xc01c3108c38030', '0x15cad5a95ab53a8'] orbit_size 5760 energy [72, 80, 52, 104, 0, 152, 52, 0, 0, 80, 56, 0, 0, 0, 0, 56, 72, 80, 52, 160, 0, 88, 52, 0, 0, 80, 56, 0, 0, 0, 0, 64] sizes [4, 4, 2, 4, 0, 6, 2, 0, 0, 4, 2, 0, 0, 0, 0, 2, 4, 4, 2, 6, 0, 4, 2, 0, 0, 4, 2, 0, 0, 0, 0, 2] WL classes 22
  - row 2017 selection [0, 8, 5, 16, 13] masks ['0x3fffffffffc00', '0x3f0040fff0200fc', '0x3264c1083264c0', '0xc01c3108c38030', '0xd5156aa9556a8ab'] orbit_size 5760 energy [72, 80, 52, 104, 0, 152, 52, 0, 0, 80, 56, 0, 0, 0, 0, 56, 72, 80, 52, 160, 0, 88, 52, 0, 0, 80, 56, 0, 0, 0, 0, 64] sizes [4, 4, 2, 4, 0, 6, 2, 0, 0, 4, 2, 0, 0, 0, 0, 2, 4, 4, 2, 6, 0, 4, 2, 0, 0, 4, 2, 0, 0, 0, 0, 2] WL classes 22
  - ... 4 further class(es) preserved exactly in results.json
- config 51 D6 D4+A1+A1|D5|D4+A1|A3+A2|A3+A1+A1: 3407 orbits, 2542 distinct, 747 collision class(es), max size 4
  - row 6 selection [0, 0, 0, 0, 9] masks ['0xc39f3909cf9c30', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x7204036c0204e0'] orbit_size 5760 energy [256, 76, 136, 192, 0, 0, 136, 192, 76, 0, 0, 0, 76, 0, 96, 96, 104, 76, 0, 92, 0, 0, 0, 0, 0, 0, 0, 92, 0, 0, 96, 96] sizes [8, 2, 4, 8, 0, 0, 4, 8, 2, 0, 0, 0, 2, 0, 4, 2, 4, 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 4, 2] WL classes 18
  - row 7 selection [0, 0, 0, 0, 15] masks ['0xc39f3909cf9c30', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0xb204059a0204d0'] orbit_size 5760 energy [256, 76, 136, 192, 0, 0, 136, 192, 76, 0, 0, 0, 76, 0, 96, 96, 104, 76, 0, 92, 0, 0, 0, 0, 0, 0, 0, 92, 0, 0, 96, 96] sizes [8, 2, 4, 8, 0, 0, 4, 8, 2, 0, 0, 0, 2, 0, 4, 2, 4, 2, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 4, 2] WL classes 18
  - row 12 selection [0, 0, 0, 0, 62] masks ['0xc39f3909cf9c30', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x40838036c01c102'] orbit_size 5760 energy [284, 168, 64, 172, 0, 0, 136, 192, 0, 0, 0, 68, 76, 0, 96, 96, 104, 0, 64, 104, 0, 0, 0, 0, 104, 0, 0, 0, 0, 0, 96, 96] sizes [10, 4, 2, 6, 0, 0, 4, 8, 0, 0, 0, 2, 2, 0, 4, 2, 2, 0, 2, 4, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 4, 2] WL classes 18
  - row 13 selection [0, 0, 0, 0, 63] masks ['0xc39f3909cf9c30', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x40858059a01a102'] orbit_size 5760 energy [284, 168, 64, 172, 0, 0, 136, 192, 0, 0, 0, 68, 76, 0, 96, 96, 104, 0, 64, 104, 0, 0, 0, 0, 104, 0, 0, 0, 0, 0, 96, 96] sizes [10, 4, 2, 6, 0, 0, 4, 8, 0, 0, 0, 2, 2, 0, 4, 2, 2, 0, 2, 4, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 4, 2] WL classes 18
  - row 18 selection [0, 0, 0, 0, 88] masks ['0xc39f3909cf9c30', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x80400736ce00201'] orbit_size 5760 energy [276, 168, 168, 276, 0, 0, 56, 112, 68, 0, 0, 68, 0, 0, 96, 96, 120, 0, 0, 0, 0, 0, 56, 112, 0, 0, 0, 0, 120, 0, 96, 96] sizes [10, 4, 4, 10, 0, 0, 2, 4, 2, 0, 0, 2, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 2, 4, 0, 0, 0, 0, 2, 0, 4, 2] WL classes 18
  - row 19 selection [0, 0, 0, 0, 89] masks ['0xc39f3909cf9c30', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x80400b59ad00201'] orbit_size 5760 energy [276, 168, 168, 276, 0, 0, 56, 112, 68, 0, 0, 68, 0, 0, 96, 96, 120, 0, 0, 0, 0, 0, 56, 112, 0, 0, 0, 0, 120, 0, 96, 96] sizes [10, 4, 4, 10, 0, 0, 2, 4, 2, 0, 0, 2, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 2, 4, 0, 0, 0, 0, 2, 0, 4, 2] WL classes 18
  - ... 744 further class(es) preserved exactly in results.json
- config 52 D6 A3+A3|A3+A2|A3+A1+A1|A5_a|A5_b: 2702 orbits, 2698 distinct, 4 collision class(es), max size 2
  - row 1094 selection [0, 0, 42, 6, 5] masks ['0x1e30e10f0870c78', '0xc040fff020300', '0x21034606062c084', '0x667319c6398ce66', '0x596ca6c6365369a'] orbit_size 5760 energy [72, 0, 200, 64, 0, 0, 0, 56, 88, 224, 0, 0, 192, 0, 0, 0, 88, 224, 0, 0, 192, 0, 0, 0, 72, 56, 200, 0, 0, 0, 0, 64] sizes [2, 0, 6, 2, 0, 0, 0, 2, 4, 8, 0, 0, 6, 0, 0, 0, 4, 8, 0, 0, 6, 0, 0, 0, 2, 2, 6, 0, 0, 0, 0, 2] WL classes 22
  - row 1105 selection [0, 0, 42, 7, 4] masks ['0x1e30e10f0870c78', '0xc040fff020300', '0x21034606062c084', '0x787c0736ce03e1e', '0x4763b836c1dc6e2'] orbit_size 5760 energy [72, 0, 200, 64, 0, 0, 0, 56, 88, 224, 0, 0, 192, 0, 0, 0, 88, 224, 0, 0, 192, 0, 0, 0, 72, 56, 200, 0, 0, 0, 0, 64] sizes [2, 0, 6, 2, 0, 0, 0, 2, 4, 8, 0, 0, 6, 0, 0, 0, 4, 8, 0, 0, 6, 0, 0, 0, 2, 2, 6, 0, 0, 0, 0, 2] WL classes 22
  - row 1097 selection [0, 0, 42, 6, 9] masks ['0x1e30e10f0870c78', '0xc040fff020300', '0x21034606062c084', '0x667319c6398ce66', '0x99b319c6398cd99'] orbit_size 5760 energy [72, 104, 80, 64, 72, 0, 0, 56, 52, 64, 52, 0, 56, 0, 0, 0, 52, 64, 52, 0, 56, 0, 0, 0, 72, 160, 80, 0, 72, 0, 0, 64] sizes [4, 4, 4, 2, 4, 0, 0, 2, 2, 4, 2, 0, 2, 0, 0, 0, 2, 4, 2, 0, 2, 0, 0, 0, 4, 6, 4, 0, 4, 0, 0, 2] WL classes 22
  - row 1108 selection [0, 0, 42, 7, 8] masks ['0x1e30e10f0870c78', '0xc040fff020300', '0x21034606062c084', '0x787c0736ce03e1e', '0x87bc0736ce03de1'] orbit_size 5760 energy [72, 104, 80, 64, 72, 0, 0, 56, 52, 64, 52, 0, 56, 0, 0, 0, 52, 64, 52, 0, 56, 0, 0, 0, 72, 160, 80, 0, 72, 0, 0, 64] sizes [4, 4, 4, 2, 4, 0, 0, 2, 2, 4, 2, 0, 2, 0, 0, 0, 2, 4, 2, 0, 2, 0, 0, 0, 4, 6, 4, 0, 4, 0, 0, 2] WL classes 22
  - row 2388 selection [0, 9, 1, 1, 1] masks ['0x1e30e10f0870c78', '0x630e1060870c60', '0x2c142606428340', '0x19ccd9c639b3398', '0x15cad5a95ab53a8'] orbit_size 5760 energy [200, 0, 0, 184, 88, 0, 0, 88, 72, 56, 0, 56, 56, 0, 0, 0, 72, 56, 0, 56, 56, 0, 0, 0, 200, 88, 0, 120, 88, 0, 0, 64] sizes [8, 0, 0, 6, 4, 0, 0, 2, 4, 2, 0, 2, 2, 0, 0, 0, 4, 2, 0, 2, 2, 0, 0, 0, 8, 2, 0, 4, 4, 0, 0, 2] WL classes 22
  - row 2411 selection [0, 9, 1, 3, 3] masks ['0x1e30e10f0870c78', '0x630e1060870c60', '0x2c142606428340', '0x34da7459a2e5b2c', '0x38dc7836c1e3b1c'] orbit_size 5760 energy [200, 0, 0, 184, 88, 0, 0, 88, 72, 56, 0, 56, 56, 0, 0, 0, 72, 56, 0, 56, 56, 0, 0, 0, 200, 88, 0, 120, 88, 0, 0, 64] sizes [8, 0, 0, 6, 4, 0, 0, 2, 4, 2, 0, 2, 2, 0, 0, 0, 4, 2, 0, 2, 2, 0, 0, 0, 8, 2, 0, 4, 4, 0, 0, 2] WL classes 22
  - ... 1 further class(es) preserved exactly in results.json
- config 53 D6 A3+A3|D5|D4+A1|A3+A2|A3+A1+A1: 2181 orbits, 1629 distinct, 476 collision class(es), max size 4
  - row 6 selection [0, 0, 0, 0, 9] masks ['0x1e30e10f0870c78', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x7204036c0204e0'] orbit_size 5760 energy [204, 104, 176, 144, 0, 0, 176, 144, 72, 0, 0, 0, 72, 0, 96, 96, 60, 104, 0, 92, 0, 0, 0, 0, 0, 0, 0, 92, 0, 0, 96, 96] sizes [6, 4, 8, 4, 0, 0, 8, 4, 2, 0, 0, 0, 2, 0, 4, 2, 2, 4, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 4, 2] WL classes 18
  - row 7 selection [0, 0, 0, 0, 15] masks ['0x1e30e10f0870c78', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0xb204059a0204d0'] orbit_size 5760 energy [204, 104, 176, 144, 0, 0, 176, 144, 72, 0, 0, 0, 72, 0, 96, 96, 60, 104, 0, 92, 0, 0, 0, 0, 0, 0, 0, 92, 0, 0, 96, 96] sizes [6, 4, 8, 4, 0, 0, 8, 4, 2, 0, 0, 0, 2, 0, 4, 2, 2, 4, 0, 2, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 4, 2] WL classes 18
  - row 12 selection [0, 0, 0, 0, 62] masks ['0x1e30e10f0870c78', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x40838036c01c102'] orbit_size 5760 energy [208, 208, 88, 132, 0, 0, 176, 144, 0, 0, 0, 68, 72, 0, 96, 96, 96, 0, 88, 64, 0, 0, 0, 0, 96, 0, 0, 0, 0, 0, 96, 96] sizes [6, 8, 4, 4, 0, 0, 8, 4, 0, 0, 0, 2, 2, 0, 4, 2, 2, 0, 4, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 4, 2] WL classes 18
  - row 13 selection [0, 0, 0, 0, 63] masks ['0x1e30e10f0870c78', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x40858059a01a102'] orbit_size 5760 energy [208, 208, 88, 132, 0, 0, 176, 144, 0, 0, 0, 68, 72, 0, 96, 96, 96, 0, 88, 64, 0, 0, 0, 0, 96, 0, 0, 0, 0, 0, 96, 96] sizes [6, 8, 4, 4, 0, 0, 8, 4, 0, 0, 0, 2, 2, 0, 4, 2, 2, 0, 4, 2, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 4, 2] WL classes 18
  - row 18 selection [0, 0, 0, 0, 88] masks ['0x1e30e10f0870c78', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x80400736ce00201'] orbit_size 5760 energy [204, 208, 208, 204, 0, 0, 80, 72, 68, 0, 0, 68, 0, 0, 96, 96, 104, 0, 0, 0, 0, 0, 80, 72, 0, 0, 0, 0, 104, 0, 96, 96] sizes [6, 8, 8, 6, 0, 0, 4, 2, 2, 0, 0, 2, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 4, 2, 0, 0, 0, 0, 2, 0, 4, 2] WL classes 18
  - row 19 selection [0, 0, 0, 0, 89] masks ['0x1e30e10f0870c78', '0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x80400b59ad00201'] orbit_size 5760 energy [204, 208, 208, 204, 0, 0, 80, 72, 68, 0, 0, 68, 0, 0, 96, 96, 104, 0, 0, 0, 0, 0, 80, 72, 0, 0, 0, 0, 104, 0, 96, 96] sizes [6, 8, 8, 6, 0, 0, 4, 2, 2, 0, 0, 2, 0, 0, 4, 2, 2, 0, 0, 0, 0, 0, 4, 2, 0, 0, 0, 0, 2, 0, 4, 2] WL classes 18
  - ... 473 further class(es) preserved exactly in results.json
- config 63 E6 A5+A1|A2+A2+A2|A5|A2+A2+A1: 642 orbits, 640 distinct, 2 collision class(es), max size 2
  - row 188 selection [0, 0, 9, 23] masks ['0xe91d1e1a5878b8970', '0x990c0442422030990', '0x3092ce5a245a73490c', '0x90c0442422030900'] orbit_size 720 energy [1512, 1512, 328, 328, 1512, 0, 0, 0, 0, 0, 328, 0, 0, 0, 0, 1344] sizes [18, 18, 2, 2, 18, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 12] WL classes 7
  - row 192 selection [0, 0, 9, 39] masks ['0xe91d1e1a5878b8970', '0x990c0442422030990', '0x3092ce5a245a73490c', '0x190c0402402030980'] orbit_size 720 energy [1512, 1512, 328, 328, 1512, 0, 0, 0, 0, 0, 328, 0, 0, 0, 0, 1344] sizes [18, 18, 2, 2, 18, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 12] WL classes 7
  - row 354 selection [0, 6, 1, 228] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0xe31f847e21f8c700', '0x400849044220921002'] orbit_size 51840 energy [628, 636, 356, 352, 328, 464, 344, 0, 296, 116, 0, 0, 376, 112, 0, 0] sizes [12, 12, 6, 6, 6, 10, 6, 0, 4, 2, 0, 0, 6, 2, 0, 0] WL classes 36
  - row 357 selection [0, 6, 1, 232] masks ['0xe91d1e1a5878b8970', '0x115086108108610a88', '0xe31f847e21f8c700', '0x402849040020921402'] orbit_size 51840 energy [628, 636, 356, 352, 328, 464, 344, 0, 296, 116, 0, 0, 376, 112, 0, 0] sizes [12, 12, 6, 6, 6, 10, 6, 0, 4, 2, 0, 0, 6, 2, 0, 0] WL classes 36
- config 79 D6 D4+A1|A3+A2|A3+A1+A1|A5_a: 672 orbits, 671 distinct, 1 collision class(es), max size 2
  - row 344 selection [0, 2, 89, 2] masks ['0x403fffffc0200', '0x18f010f080f180', '0x80400b59ad00201', '0x2ad56aa9556ab54'] orbit_size 5760 energy [324, 112, 204, 64, 136, 112, 0, 72, 324, 184, 204, 0, 0, 248, 0, 64] sizes [10, 4, 6, 2, 2, 4, 0, 2, 10, 6, 6, 0, 0, 6, 0, 2] WL classes 22
  - row 345 selection [0, 2, 89, 3] masks ['0x403fffffc0200', '0x18f010f080f180', '0x80400b59ad00201', '0x34da7459a2e5b2c'] orbit_size 5760 energy [324, 112, 204, 64, 136, 112, 0, 72, 324, 184, 204, 0, 0, 248, 0, 64] sizes [10, 4, 6, 2, 2, 4, 0, 2, 10, 6, 6, 0, 0, 6, 0, 2] WL classes 22
- config 80 D6 D4+A1|A3+A2|A3+A1+A1|A5_b: 672 orbits, 671 distinct, 1 collision class(es), max size 2
  - row 335 selection [0, 2, 88, 2] masks ['0x403fffffc0200', '0x18f010f080f180', '0x80400736ce00201', '0x26d366c6366cb64'] orbit_size 5760 energy [324, 112, 204, 64, 136, 112, 0, 72, 324, 184, 204, 0, 0, 248, 0, 64] sizes [10, 4, 6, 2, 2, 4, 0, 2, 10, 6, 6, 0, 0, 6, 0, 2] WL classes 22
  - row 336 selection [0, 2, 88, 3] masks ['0x403fffffc0200', '0x18f010f080f180', '0x80400736ce00201', '0x38dc7836c1e3b1c'] orbit_size 5760 energy [324, 112, 204, 64, 136, 112, 0, 72, 324, 184, 204, 0, 0, 248, 0, 64] sizes [10, 4, 6, 2, 2, 4, 0, 2, 10, 6, 6, 0, 0, 6, 0, 2] WL classes 22
- config 81 D6 D4+A1+A1|D4+A1|A3+A2|A3+A1+A1: 663 orbits, 493 distinct, 148 collision class(es), max size 4
  - row 6 selection [0, 0, 0, 9] masks ['0xc39f3909cf9c30', '0x403fffffc0200', '0xc040fff020300', '0x7204036c0204e0'] orbit_size 5760 energy [520, 388, 160, 192, 80, 0, 248, 96, 128, 224, 0, 0, 0, 108, 128, 96] sizes [12, 10, 4, 8, 2, 0, 6, 2, 4, 4, 0, 0, 0, 2, 4, 2] WL classes 18
  - row 7 selection [0, 0, 0, 15] masks ['0xc39f3909cf9c30', '0x403fffffc0200', '0xc040fff020300', '0xb204059a0204d0'] orbit_size 5760 energy [520, 388, 160, 192, 80, 0, 248, 96, 128, 224, 0, 0, 0, 108, 128, 96] sizes [12, 10, 4, 8, 2, 0, 6, 2, 4, 4, 0, 0, 0, 2, 4, 2] WL classes 18
  - row 12 selection [0, 0, 0, 62] masks ['0xc39f3909cf9c30', '0x403fffffc0200', '0xc040fff020300', '0x40838036c01c102'] orbit_size 5760 energy [472, 444, 160, 192, 0, 76, 248, 96, 208, 136, 0, 0, 112, 0, 128, 96] sizes [12, 10, 4, 8, 0, 2, 6, 2, 4, 4, 0, 0, 2, 0, 4, 2] WL classes 18
  - row 13 selection [0, 0, 0, 63] masks ['0xc39f3909cf9c30', '0x403fffffc0200', '0xc040fff020300', '0x40858059a01a102'] orbit_size 5760 energy [472, 444, 160, 192, 0, 76, 248, 96, 208, 136, 0, 0, 112, 0, 128, 96] sizes [12, 10, 4, 8, 0, 2, 6, 2, 4, 4, 0, 0, 2, 0, 4, 2] WL classes 18
  - row 18 selection [0, 0, 0, 88] masks ['0xc39f3909cf9c30', '0x403fffffc0200', '0xc040fff020300', '0x80400736ce00201'] orbit_size 5760 energy [628, 628, 72, 112, 76, 76, 160, 96, 200, 0, 72, 112, 0, 0, 360, 96] sizes [14, 14, 2, 4, 2, 2, 4, 2, 2, 0, 2, 4, 0, 0, 6, 2] WL classes 18
  - row 19 selection [0, 0, 0, 89] masks ['0xc39f3909cf9c30', '0x403fffffc0200', '0xc040fff020300', '0x80400b59ad00201'] orbit_size 5760 energy [628, 628, 72, 112, 76, 76, 160, 96, 200, 0, 72, 112, 0, 0, 360, 96] sizes [14, 14, 2, 4, 2, 2, 4, 2, 2, 0, 2, 4, 0, 0, 6, 2] WL classes 18
  - ... 145 further class(es) preserved exactly in results.json
- config 82 D6 A3+A3|D4+A1|A3+A2|A3+A1+A1: 419 orbits, 312 distinct, 93 collision class(es), max size 4
  - row 6 selection [0, 0, 0, 9] masks ['0x1e30e10f0870c78', '0x403fffffc0200', '0xc040fff020300', '0x7204036c0204e0'] orbit_size 5760 energy [564, 384, 224, 144, 80, 0, 256, 96, 84, 284, 0, 0, 0, 124, 128, 96] sizes [14, 8, 8, 4, 2, 0, 6, 2, 2, 6, 0, 0, 0, 2, 4, 2] WL classes 18
  - row 7 selection [0, 0, 0, 15] masks ['0x1e30e10f0870c78', '0x403fffffc0200', '0xc040fff020300', '0xb204059a0204d0'] orbit_size 5760 energy [564, 384, 224, 144, 80, 0, 256, 96, 84, 284, 0, 0, 0, 124, 128, 96] sizes [14, 8, 8, 4, 2, 0, 6, 2, 2, 6, 0, 0, 0, 2, 4, 2] WL classes 18
  - row 12 selection [0, 0, 0, 62] masks ['0x1e30e10f0870c78', '0x403fffffc0200', '0xc040fff020300', '0x40838036c01c102'] orbit_size 5760 energy [448, 468, 224, 144, 0, 84, 256, 96, 248, 96, 0, 0, 112, 0, 128, 96] sizes [10, 12, 8, 4, 0, 2, 6, 2, 6, 2, 0, 0, 2, 0, 4, 2] WL classes 18
  - row 13 selection [0, 0, 0, 63] masks ['0x1e30e10f0870c78', '0x403fffffc0200', '0xc040fff020300', '0x40858059a01a102'] orbit_size 5760 energy [448, 468, 224, 144, 0, 84, 256, 96, 248, 96, 0, 0, 112, 0, 128, 96] sizes [10, 12, 8, 4, 0, 2, 6, 2, 6, 2, 0, 0, 2, 0, 4, 2] WL classes 18
  - row 18 selection [0, 0, 0, 88] masks ['0x1e30e10f0870c78', '0x403fffffc0200', '0xc040fff020300', '0x80400736ce00201'] orbit_size 5760 energy [620, 620, 112, 72, 84, 84, 160, 96, 200, 0, 112, 72, 0, 0, 360, 96] sizes [14, 14, 4, 2, 2, 2, 4, 2, 2, 0, 4, 2, 0, 0, 6, 2] WL classes 18
  - row 19 selection [0, 0, 0, 89] masks ['0x1e30e10f0870c78', '0x403fffffc0200', '0xc040fff020300', '0x80400b59ad00201'] orbit_size 5760 energy [620, 620, 112, 72, 84, 84, 160, 96, 200, 0, 112, 72, 0, 0, 360, 96] sizes [14, 14, 4, 2, 2, 2, 4, 2, 2, 0, 4, 2, 0, 0, 6, 2] WL classes 18
  - ... 90 further class(es) preserved exactly in results.json
- config 86 D6 D5|D4+A1|A3+A2|A3+A1+A1: 315 orbits, 233 distinct, 72 collision class(es), max size 4
  - row 3 selection [0, 0, 0, 9] masks ['0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x7204036c0204e0'] orbit_size 1920 energy [484, 432, 0, 432, 128, 0, 128, 288, 228, 156, 0, 0, 0, 156, 0, 288] sizes [10, 12, 0, 12, 2, 0, 2, 6, 6, 2, 0, 0, 0, 2, 0, 6] WL classes 12
  - row 4 selection [0, 0, 0, 15] masks ['0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0xb204059a0204d0'] orbit_size 1920 energy [484, 432, 0, 432, 128, 0, 128, 288, 228, 156, 0, 0, 0, 156, 0, 288] sizes [10, 12, 0, 12, 2, 0, 2, 6, 6, 2, 0, 0, 0, 2, 0, 6] WL classes 12
  - row 7 selection [0, 0, 0, 62] masks ['0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x40838036c01c102'] orbit_size 1920 energy [632, 332, 0, 432, 0, 116, 128, 288, 176, 216, 0, 0, 176, 0, 0, 288] sizes [14, 8, 0, 12, 0, 2, 2, 6, 2, 6, 0, 0, 2, 0, 0, 6] WL classes 12
  - row 8 selection [0, 0, 0, 63] masks ['0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x40858059a01a102'] orbit_size 1920 energy [632, 332, 0, 432, 0, 116, 128, 288, 176, 216, 0, 0, 176, 0, 0, 288] sizes [14, 8, 0, 12, 0, 2, 2, 6, 2, 6, 0, 0, 2, 0, 0, 6] WL classes 12
  - row 11 selection [0, 0, 0, 88] masks ['0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x80400736ce00201'] orbit_size 1920 energy [620, 620, 0, 216, 116, 116, 0, 288, 200, 0, 0, 216, 0, 0, 200, 288] sizes [14, 14, 0, 6, 2, 2, 0, 6, 2, 0, 0, 6, 0, 0, 2, 6] WL classes 12
  - row 12 selection [0, 0, 0, 89] masks ['0x3fffffffffc00', '0x403fffffc0200', '0xc040fff020300', '0x80400b59ad00201'] orbit_size 1920 energy [620, 620, 0, 216, 116, 116, 0, 288, 200, 0, 0, 216, 0, 0, 200, 288] sizes [14, 14, 0, 6, 2, 2, 0, 6, 2, 0, 0, 6, 0, 0, 2, 6] WL classes 12
  - ... 69 further class(es) preserved exactly in results.json
- config 89 D6 D4+A1+A1|A3+A3|A3+A2|A3+A1+A1: 231 orbits, 207 distinct, 24 collision class(es), max size 2
  - row 6 selection [0, 0, 0, 9] masks ['0xc39f3909cf9c30', '0x1e30e10f0870c78', '0xc040fff020300', '0x7204036c0204e0'] orbit_size 5760 energy [512, 208, 72, 400, 264, 80, 80, 0, 88, 0, 72, 272, 112, 80, 80, 144] sizes [14, 8, 2, 10, 6, 2, 2, 0, 2, 0, 2, 4, 2, 2, 2, 2] WL classes 19
  - row 7 selection [0, 0, 0, 15] masks ['0xc39f3909cf9c30', '0x1e30e10f0870c78', '0xc040fff020300', '0xb204059a0204d0'] orbit_size 5760 energy [512, 208, 72, 400, 264, 80, 80, 0, 88, 0, 72, 272, 112, 80, 80, 144] sizes [14, 8, 2, 10, 6, 2, 2, 0, 2, 0, 2, 4, 2, 2, 2, 2] WL classes 19
  - row 14 selection [0, 0, 0, 62] masks ['0xc39f3909cf9c30', '0x1e30e10f0870c78', '0xc040fff020300', '0x40838036c01c102'] orbit_size 11520 energy [484, 152, 120, 508, 188, 64, 64, 84, 192, 48, 0, 72, 232, 64, 64, 0] sizes [12, 6, 4, 12, 4, 2, 2, 2, 4, 2, 0, 2, 4, 2, 2, 0] WL classes 24
  - row 15 selection [0, 0, 0, 63] masks ['0xc39f3909cf9c30', '0x1e30e10f0870c78', '0xc040fff020300', '0x40858059a01a102'] orbit_size 11520 energy [484, 152, 120, 508, 188, 64, 64, 84, 192, 48, 0, 72, 232, 64, 64, 0] sizes [12, 6, 4, 12, 4, 2, 2, 2, 4, 2, 0, 2, 4, 2, 2, 0] WL classes 24
  - row 29 selection [0, 0, 3, 6] masks ['0xc39f3909cf9c30', '0x1e30e10f0870c78', '0x2412d606b48240', '0x58905204a091a0'] orbit_size 5760 energy [396, 208, 212, 376, 228, 0, 76, 96, 112, 104, 0, 104, 128, 104, 0, 96] sizes [10, 8, 6, 10, 6, 0, 2, 2, 4, 2, 0, 2, 4, 2, 0, 2] WL classes 18
  - row 32 selection [0, 0, 3, 12] masks ['0xc39f3909cf9c30', '0x1e30e10f0870c78', '0x2412d606b48240', '0x98909402909190'] orbit_size 5760 energy [396, 208, 212, 376, 228, 0, 76, 96, 112, 104, 0, 104, 128, 104, 0, 96] sizes [10, 8, 6, 10, 6, 0, 2, 2, 4, 2, 0, 2, 4, 2, 0, 2] WL classes 18
  - ... 21 further class(es) preserved exactly in results.json
- config 168 E6 b:A2+A1+A1|b:A2+A2|b:A3+A1+A1: 947 orbits, 922 distinct, 25 collision class(es), max size 2
  - row 6 selection [0, 0, 20] masks ['0x447e22000000', '0x300047e2000c000', '0x110c2182418430880'] orbit_size 25920 energy [6984, 544, 792, 1216, 2672, 0, 0, 432] sizes [44, 2, 4, 6, 14, 0, 0, 2] WL classes 26
  - row 10 selection [0, 0, 35] masks ['0x447e22000000', '0x300047e2000c000', '0x318808818110118c0'] orbit_size 25920 energy [6984, 544, 792, 1216, 2672, 0, 0, 432] sizes [44, 2, 4, 6, 14, 0, 0, 2] WL classes 26
  - row 42 selection [0, 1, 13] masks ['0x447e22000000', '0x5000b18d000a000', '0x50921500a8490a00'] orbit_size 51840 energy [5712, 928, 1224, 304, 1920, 376, 320, 0] sizes [40, 6, 8, 2, 12, 2, 2, 0] WL classes 36
  - row 78 selection [0, 1, 63] masks ['0x447e22000000', '0x5000b18d000a000', '0xa0091610086890050'] orbit_size 51840 energy [5712, 928, 1224, 304, 1920, 376, 320, 0] sizes [40, 6, 8, 2, 12, 2, 2, 0] WL classes 36
  - row 77 selection [0, 1, 62] masks ['0x447e22000000', '0x5000b18d000a000', '0x98884840021211190'] orbit_size 51840 energy [5032, 904, 1520, 336, 2288, 352, 0, 0] sizes [38, 6, 10, 2, 14, 2, 0, 0] WL classes 36
  - row 84 selection [0, 1, 69] masks ['0x447e22000000', '0x5000b18d000a000', '0xa9080c08103010950'] orbit_size 51840 energy [5032, 904, 1520, 336, 2288, 352, 0, 0] sizes [38, 6, 10, 2, 14, 2, 0, 0] WL classes 36
  - ... 22 further class(es) preserved exactly in results.json
- config 169 E6 b:A4|b:A2+A1+A1|b:D4: 333 orbits, 319 distinct, 14 collision class(es), max size 2
  - row 1 selection [0, 0, 3] masks ['0x3ffffc000000', '0x447e22000000', '0xe3b87e1dc70000'] orbit_size 8640 energy [5632, 720, 296, 296, 1416, 648, 0, 768] sizes [38, 6, 2, 2, 12, 6, 0, 6] WL classes 16
  - row 4 selection [0, 0, 9] masks ['0x3ffffc000000', '0x447e22000000', '0x7e00003ffc00007e0'] orbit_size 8640 energy [5632, 720, 296, 296, 1416, 648, 0, 768] sizes [38, 6, 2, 2, 12, 6, 0, 6] WL classes 16
  - row 13 selection [0, 5, 4] masks ['0x3ffffc000000', '0x7009900e00000', '0xfc03ffc03f0000'] orbit_size 12960 energy [4976, 912, 496, 0, 1040, 832, 272, 480] sizes [36, 8, 4, 0, 10, 8, 2, 4] WL classes 19
  - row 93 selection [0, 121, 9] masks ['0x3ffffc000000', '0x2003009900c00400', '0x7e00003ffc00007e0'] orbit_size 12960 energy [4976, 912, 496, 0, 1040, 832, 272, 480] sizes [36, 8, 4, 0, 10, 8, 2, 4] WL classes 19
  - row 17 selection [0, 5, 10] masks ['0x3ffffc000000', '0x7009900e00000', '0x86d0c58241a30b610'] orbit_size 51840 energy [3392, 1016, 448, 480, 1648, 536, 240, 0] sizes [30, 10, 4, 4, 16, 6, 2, 0] WL classes 36
  - row 94 selection [0, 121, 10] masks ['0x3ffffc000000', '0x2003009900c00400', '0x86d0c58241a30b610'] orbit_size 51840 energy [3392, 1016, 448, 480, 1648, 536, 240, 0] sizes [30, 10, 4, 4, 16, 6, 2, 0] WL classes 36
  - ... 11 further class(es) preserved exactly in results.json
- config 172 E7 b:A5_b|b:A5_b|b:A5_b: 117 orbits, 115 distinct, 1 collision class(es), max size 3
  - row 66 selection [0, 31, 227] masks ['0x7c1ffffe0f80000000000', '0xe00f20083803f00704013c01c000', '0x14086430184004c120c800860309840a'] orbit_size 725760 energy [13664, 5504, 5504, 992, 5504, 992, 992, 512] sizes [52, 20, 20, 4, 20, 4, 4, 2] WL classes 47
  - row 67 selection [0, 31, 228] masks ['0x7c1ffffe0f80000000000', '0xe00f20083803f00704013c01c000', '0x140e040301c30401200830e030081c0a'] orbit_size 725760 energy [13664, 5504, 5504, 992, 5504, 992, 992, 512] sizes [52, 20, 20, 4, 20, 4, 4, 2] WL classes 47
  - row 70 selection [0, 31, 237] masks ['0x7c1ffffe0f80000000000', '0xe00f20083803f00704013c01c000', '0x15a0130000103418c60b02000032016a'] orbit_size 725760 energy [13664, 5504, 5504, 992, 5504, 992, 992, 512] sizes [52, 20, 20, 4, 20, 4, 4, 2] WL classes 47
- config 174 D8 b:D4+A1+A1|b:D5+A1+A1|b:D4+A3: 588 orbits, 586 distinct, 2 collision class(es), max size 2
  - row 122 selection [0, 5, 135] masks ['0x40000100ffffff00800002000', '0x1009fe00ffffff007f9008000', '0x478800078c3843c21c31e00011e2'] orbit_size 40320 energy [6912, 896, 2224, 1920, 3200, 0, 848, 1280] sizes [44, 4, 12, 16, 20, 0, 8, 8] WL classes 19
  - row 123 selection [0, 5, 136] masks ['0x40000100ffffff00800002000', '0x1009fe00ffffff007f9008000', '0x4788c307800843c21001e0c311e2'] orbit_size 40320 energy [6912, 896, 2224, 1920, 3200, 0, 848, 1280] sizes [44, 4, 12, 16, 20, 0, 8, 8] WL classes 19
  - row 194 selection [0, 6, 135] masks ['0x40000100ffffff00800002000', '0x17e9027e03ffc07e4097e8000', '0x478800078c3843c21c31e00011e2'] orbit_size 80640 energy [4096, 1568, 3760, 704, 3304, 480, 552, 640] sizes [28, 12, 28, 8, 24, 4, 4, 4] WL classes 24
  - row 195 selection [0, 6, 136] masks ['0x40000100ffffff00800002000', '0x17e9027e03ffc07e4097e8000', '0x4788c307800843c21001e0c311e2'] orbit_size 80640 energy [4096, 1568, 3760, 704, 3304, 480, 552, 640] sizes [28, 12, 28, 8, 24, 4, 4, 4] WL classes 24
- config 180 A8 b:A5+A1|b:A4+A2|b:A2+A2+A2: 327 orbits, 324 distinct, 3 collision class(es), max size 2
  - row 96 selection [0, 63, 98] masks ['0x207ffffffe04000', '0x504f01da5b80f20a0', '0x18a08a044220510518'] orbit_size 181440 energy [640, 664, 520, 328, 480, 184, 80, 88] sizes [16, 16, 12, 10, 10, 4, 2, 2] WL classes 29
  - row 106 selection [0, 63, 245] masks ['0x207ffffffe04000', '0x504f01da5b80f20a0', '0x88308a208104510c11'] orbit_size 181440 energy [640, 664, 520, 328, 480, 184, 80, 88] sizes [16, 16, 12, 10, 10, 4, 2, 2] WL classes 29
  - row 192 selection [0, 92, 142] masks ['0x207ffffffe04000', '0xf0e18407e021870f0', '0x300d8040990201b00c'] orbit_size 90720 energy [608, 832, 536, 312, 344, 120, 176, 288] sizes [16, 20, 12, 6, 8, 2, 4, 4] WL classes 23
  - row 196 selection [0, 92, 202] masks ['0x207ffffffe04000', '0xf0e18407e021870f0', '0x600d2042244204b006'] orbit_size 90720 energy [608, 832, 536, 312, 344, 120, 176, 288] sizes [16, 20, 12, 6, 8, 2, 4, 4] WL classes 23
  - row 260 selection [0, 129, 127] masks ['0x207ffffffe04000', '0x1d1cc0c424230338b8', '0x2488a1210084851124'] orbit_size 362880 energy [624, 728, 456, 320, 272, 280, 276, 0] sizes [16, 18, 12, 8, 6, 6, 6, 0] WL classes 36
  - row 275 selection [0, 129, 234] masks ['0x207ffffffe04000', '0x1d1cc0c424230338b8', '0x8428a4090090251421'] orbit_size 362880 energy [624, 728, 456, 320, 272, 280, 276, 0] sizes [16, 18, 12, 8, 6, 6, 6, 0] WL classes 36
### Pooled configs (outer-class fusions expected)

| system | roles | orbits | full distinct | coll. classes | max coll. | energy+parity distinct | outer image same/different |
|---|---|---:|---:|---:|---:|---:|---|
| D8 | D7|A7_pool|D4+D4|A7_pool | 40 | 20 | 20 | 2 | 40 | 0/40 |
| D8 | D7|A7_pool|D4+D4|D5+A3 | 14 | 7 | 7 | 2 | 14 | 0/14 |
| E6 | D5_pool|A5+A1_pool|A2+A2+A2|A2+A2+A2 | 66 | 66 | 0 | 0 | 66 | 66/0 |
| E6 | D5_pool|A5+A1_pool|A2+A2+A2|A5+A1_pool | 77 | 77 | 0 | 0 | 77 | 77/0 |
| D8 | D7|A7_pool|D4+D4|D4+D4 | 8 | 4 | 4 | 2 | 8 | 0/8 |
| E6 | D5_pool|A5+A1_pool|A2+A2+A2|D5_pool | 61 | 61 | 0 | 0 | 61 | 61/0 |
| D8 | D7|A7_pool|D4+D4|D6+A1+A1 | 10 | 5 | 5 | 2 | 10 | 0/10 |
| D8 | D7|A7_pool|D4+D4|D7 | 6 | 3 | 3 | 2 | 6 | 0/6 |
| D6 | D5|A5_pool|D4+A1+A1|A5_pool | 44 | 22 | 22 | 2 | 44 | 0/44 |
| D6 | D5|A5_pool|D4+A1+A1|D4+A1+A1 | 18 | 9 | 9 | 2 | 18 | 0/18 |
| D6 | D5|A5_pool|D4+A1+A1|A3+A3 | 10 | 5 | 5 | 2 | 10 | 0/10 |
| D6 | D5|A5_pool|D4+A1+A1|D5 | 12 | 6 | 6 | 2 | 12 | 0/12 |
| D7 | D6|A6_pool|D5+A1+A1|A6_pool|A6_pool | 574 | 574 | 0 | 0 | 574 | 574/0 |
| D9 | D8|A8_pool|D7+A1+A1|A8_pool | 37 | 37 | 0 | 0 | 37 | 37/0 |
| D10 | D9|A9_pool|D8+A1+A1 | 4 | 2 | 2 | 2 | 4 | 0/4 |

Energy+parity distinct = orbits means the parity (seed-class) label resolves every pooled collision in that config.

## System-wide pools (exploratory, across role assignments)

| kind | system | k/base | configs | orbit-rows | distinct | coll. classes | max coll. |
|---|---|---|---:|---:|---:|---:|---:|
| system_wide | A10 | 3 | 9 | 233 | 233 | 0 | 0 |
| system_wide | A10 | 4 | 6 | 543 | 543 | 0 | 0 |
| system_wide | A7 | 5 | 5 | 5,125 | 5,125 | 0 | 0 |
| system_wide | A8 | 3 | 4 | 561 | 558 | 3 | 2 |
| system_wide | A8 | 4 | 1 | 139 | 139 | 0 | 0 |
| system_wide | A8 | 5 | 6 | 2,196 | 2,196 | 0 | 0 |
| system_wide | A9 | 3 | 18 | 325 | 325 | 0 | 0 |
| system_wide | A9 | 4 | 10 | 896 | 896 | 0 | 0 |
| system_wide | A9 | 5 | 2 | 483 | 483 | 0 | 0 |
| system_wide | D10 | 3 | 3 | 16 | 16 | 0 | 0 |
| system_wide | D10 | 4 | 5 | 228 | 221 | 7 | 2 |
| system_wide | D6 | 3 | 2 | 21 | 21 | 0 | 0 |
| system_wide | D6 | 4 | 12 | 4,502 | 2,898 | 1556 | 4 |
| system_wide | D6 | 5 | 8 | 19,353 | 14,519 | 4626 | 4 |
| system_wide | D7 | 3 | 1 | 8 | 8 | 0 | 0 |
| system_wide | D7 | 4 | 2 | 633 | 633 | 0 | 0 |
| system_wide | D7 | 5 | 7 | 3,103 | 3,103 | 0 | 0 |
| system_wide | D8 | 3 | 8 | 703 | 701 | 2 | 2 |
| system_wide | D8 | 4 | 7 | 471 | 471 | 0 | 0 |
| system_wide | D8 | 5 | 7 | 625 | 625 | 0 | 0 |
| system_wide | D9 | 3 | 3 | 25 | 25 | 0 | 0 |
| system_wide | D9 | 4 | 6 | 597 | 597 | 0 | 0 |
| system_wide | E6 | 3 | 10 | 1,660 | 1,621 | 39 | 2 |
| system_wide | E6 | 4 | 6 | 1,492 | 1,490 | 2 | 2 |
| system_wide | E6 | 5 | 4 | 4,781 | 4,734 | 47 | 2 |
| system_wide | E7 | 3 | 4 | 169 | 167 | 1 | 3 |
| system_wide | E7 | 4 | 5 | 339 | 339 | 0 | 0 |
| system_wide | E7 | 5 | 2 | 509 | 509 | 0 | 0 |
| system_wide | E8 | 3 | 6 | 103 | 103 | 0 | 0 |
| pooled_by_base | D6 | k=4 D5|A5_pool|D4+A1+A1 | 4 | 84 | 42 | 42 | 2 |
| pooled_by_base | D7 | k=5 D6|A6_pool|D5+A1+A1 | 1 | 574 | 574 | 0 | 0 |
| pooled_by_base | D8 | k=4 D7|A7_pool|D4+D4 | 5 | 78 | 39 | 39 | 2 |
| pooled_by_base | D9 | k=4 D8|A8_pool|D7+A1+A1 | 1 | 37 | 37 | 0 | 0 |
| pooled_by_base | E6 | k=4 D5_pool|A5+A1_pool|A2+A2+A2 | 3 | 204 | 204 | 0 | 0 |

System-wide collisions fuse outer classes across configs (e.g. A7_a-role vs A7_b-role configs in D8) and do not falsify the single-class conjecture; exact rows in `results.json`.

## Families

### A10 (roots 110, |W| 39,916,800)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A5+A4 | maximal | A5+A4 | s4 | 462 | 50 |
| A6+A3 | maximal | A6+A3 | s3 | 330 | 54 |
| A7+A2 | maximal | A7+A2 | s2 | 165 | 62 |
| A8+A1 | maximal | A8+A1 | s1 | 55 | 74 |
| A9 | maximal | A9 | s0 | 11 | 90 |

### A7 (roots 56, |W| 40,320)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A3+A3 | maximal | A3+A3 | s3 | 35 | 24 |
| A4+A2 | maximal | A4+A2 | s2 | 56 | 26 |
| A5+A1 | maximal | A5+A1 | s1 | 28 | 32 |
| A6 | maximal | A6 | s0 | 8 | 42 |

### A8 (roots 72, |W| 362,880)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A4+A3 | maximal | A4+A3 | s3 | 126 | 32 |
| A5+A2 | maximal | A5+A2 | s2 | 84 | 36 |
| A6+A1 | maximal | A6+A1 | s1 | 36 | 44 |
| A7 | maximal | A7 | s0 | 9 | 56 |
| b:A2+A2+A2 | boundary | A2+A2+A2 | s25 | 280 | 18 |
| b:A3+A2+A1 | boundary | A3+A2+A1 | s14 | 1260 | 20 |
| b:A3+A3 | boundary | A3+A3 | s04 | 315 | 24 |
| b:A4+A1+A1 | boundary | A4+A1+A1 | s13 | 378 | 24 |
| b:A4+A2 | boundary | A4+A2 | s03 | 504 | 26 |
| b:A5+A1 | boundary | A5+A1 | s02 | 252 | 32 |
| b:A6 | boundary | A6 | s01 | 36 | 42 |

### A9 (roots 90, |W| 3,628,800)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A4+A4 | maximal | A4+A4 | s4 | 126 | 40 |
| A5+A3 | maximal | A5+A3 | s3 | 210 | 42 |
| A6+A2 | maximal | A6+A2 | s2 | 120 | 48 |
| A7+A1 | maximal | A7+A1 | s1 | 45 | 58 |
| A8 | maximal | A8 | s0 | 10 | 72 |

### D10 (roots 180, |W| 1,857,945,600)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A5+D4 | maximal | A5+D4 | s5 | 6720 | 54 |
| A6+A3 | maximal | A6+A3 | s6 | 7680 | 54 |
| A7+A1+A1 | maximal | A7+A1+A1 | s7 | 5760 | 60 |
| A9_a | maximal | A9 | s8 | 256 | 90 |
| A9_b | maximal | A9 | s9 | 256 | 90 |
| A9_pool | pool | A9 | s8,s9 | 512 | 90 |
| D5+A4 | maximal | D5+A4 | s4 | 4032 | 60 |
| D5+D5 | maximal | D5+D5 | e4 | 126 | 80 |
| D6+A3 | maximal | D6+A3 | s3 | 1680 | 72 |
| D6+D4 | maximal | D6+D4 | e3 | 210 | 84 |
| D7+A2 | maximal | D7+A2 | s2 | 480 | 90 |
| D7+A3 | maximal | D7+A3 | e2 | 120 | 96 |
| D8+A1 | maximal | D8+A1 | s1 | 90 | 114 |
| D8+A1+A1 | maximal | D8+A1+A1 | e1 | 45 | 116 |
| D9 | maximal | D9 | s0 | 10 | 144 |

### D6 (roots 60, |W| 23,040)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A3+A1+A1 | maximal | A3+A1+A1 | s3 | 120 | 16 |
| A3+A2 | maximal | A3+A2 | s2 | 80 | 18 |
| A3+A3 | maximal | A3+A3 | e2 | 10 | 24 |
| A5_a | maximal | A5 | s4 | 16 | 30 |
| A5_b | maximal | A5 | s5 | 16 | 30 |
| A5_pool | pool | A5 | s4,s5 | 32 | 30 |
| D4+A1 | maximal | D4+A1 | s1 | 30 | 26 |
| D4+A1+A1 | maximal | D4+A1+A1 | e1 | 15 | 28 |
| D5 | maximal | D5 | s0 | 6 | 40 |

### D7 (roots 84, |W| 322,560)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A3+A3 | maximal | A3+A3 | s3 | 280 | 24 |
| A4+A1+A1 | maximal | A4+A1+A1 | s4 | 336 | 24 |
| A6 | maximal | A6 | s5 | 64 | 42 |
| A6_pool | pool | A6 | s5,s6 | 64 | 42 |
| D4+A2 | maximal | D4+A2 | s2 | 140 | 30 |
| D4+A3 | maximal | D4+A3 | e2 | 35 | 36 |
| D5+A1 | maximal | D5+A1 | s1 | 42 | 42 |
| D5+A1+A1 | maximal | D5+A1+A1 | e1 | 21 | 44 |
| D6 | maximal | D6 | s0 | 7 | 60 |

### D8 (roots 112, |W| 5,160,960)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A4+A3 | maximal | A4+A3 | s4 | 896 | 32 |
| A5+A1+A1 | maximal | A5+A1+A1 | s5 | 896 | 34 |
| A7_a | maximal | A7 | s6 | 64 | 56 |
| A7_b | maximal | A7 | s7 | 64 | 56 |
| A7_pool | pool | A7 | s6,s7 | 128 | 56 |
| D4+A3 | maximal | D4+A3 | s3 | 560 | 36 |
| D4+D4 | maximal | D4+D4 | e3 | 35 | 48 |
| D5+A2 | maximal | D5+A2 | s2 | 224 | 46 |
| D5+A3 | maximal | D5+A3 | e2 | 56 | 52 |
| D6+A1 | maximal | D6+A1 | s1 | 56 | 62 |
| D6+A1+A1 | maximal | D6+A1+A1 | e1 | 28 | 64 |
| D7 | maximal | D7 | s0 | 8 | 84 |
| b:A2+A2+A1+A1 | boundary | A2+A2+A1+A1 | s25 | 4480 | 16 |
| b:A3+A1+A1+A1 | boundary | A3+A1+A1+A1 | s15 | 6720 | 18 |
| b:A3+A1+A1+A1+A1 | boundary | A3+A1+A1+A1+A1 | e15 | 1680 | 20 |
| b:A3+A2+A1 | boundary | A3+A2+A1 | s14 | 4480 | 20 |
| b:A3+A2+A1+A1 | boundary | A3+A2+A1+A1 | e14 | 2240 | 22 |
| b:A3+A3+A1 | boundary | A3+A3+A1 | e24 | 560 | 26 |
| b:A3+A3_a | boundary | A3+A3 | s04 | 2240 | 24 |
| b:A3+A3_b | boundary | A3+A3 | s36 | 1120 | 24 |
| b:A3+A3_c | boundary | A3+A3 | s37 | 1120 | 24 |
| b:A4+A1+A1 | boundary | A4+A1+A1 | s05 | 2688 | 24 |
| b:A4+A2 | boundary | A4+A2 | s26 | 3584 | 26 |
| b:A5+A1_a | boundary | A5+A1 | s16 | 896 | 32 |
| b:A5+A1_b | boundary | A5+A1 | s17 | 896 | 32 |
| b:A6 | boundary | A6 | s06 | 512 | 42 |
| b:D4+A1+A1 | boundary | D4+A1+A1 | s13 | 840 | 28 |
| b:D4+A1+A1+A1 | boundary | D4+A1+A1+A1 | e13 | 840 | 30 |
| b:D4+A2 | boundary | D4+A2 | s03 | 1120 | 30 |
| b:D4+A3 | boundary | D4+A3 | e23 | 280 | 36 |
| b:D5+A1 | boundary | D5+A1 | s02 | 336 | 42 |
| b:D5+A1+A1 | boundary | D5+A1+A1 | e12 | 168 | 44 |
| b:D6 | boundary | D6 | s01 | 28 | 60 |

### D9 (roots 144, |W| 92,897,280)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A4+D4 | maximal | A4+D4 | s4 | 2016 | 44 |
| A5+A3 | maximal | A5+A3 | s5 | 2688 | 42 |
| A6+A1+A1 | maximal | A6+A1+A1 | s6 | 2304 | 46 |
| A8 | maximal | A8 | s7 | 256 | 72 |
| A8_pool | pool | A8 | s7,s8 | 256 | 72 |
| D5+A3 | maximal | D5+A3 | s3 | 1008 | 52 |
| D5+D4 | maximal | D5+D4 | e3 | 126 | 64 |
| D6+A2 | maximal | D6+A2 | s2 | 336 | 66 |
| D6+A3 | maximal | D6+A3 | e2 | 84 | 72 |
| D7+A1 | maximal | D7+A1 | s1 | 72 | 86 |
| D7+A1+A1 | maximal | D7+A1+A1 | e1 | 36 | 88 |
| D8 | maximal | D8 | s0 | 9 | 112 |

### E6 (roots 72, |W| 51,840)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A2+A2+A1 | maximal | A2+A2+A1 | s3 | 360 | 14 |
| A2+A2+A2 | maximal | A2+A2+A2 | e3 | 40 | 18 |
| A4+A1 | maximal | A4+A1 | s2 | 216 | 22 |
| A5 | maximal | A5 | s1 | 36 | 30 |
| A5+A1 | maximal | A5+A1 | e1 | 36 | 32 |
| A5+A1_pool | pool | A5+A1 | e1,e2,e4 | 36 | 32 |
| D5 | maximal | D5 | s0 | 27 | 40 |
| D5_pool | pool | D5 | s0,s5 | 27 | 40 |
| b:A2+A1+A1 | boundary | A2+A1+A1 | s03 | 1080 | 10 |
| b:A2+A2 | boundary | A2+A2 | s13 | 120 | 12 |
| b:A3+A1 | boundary | A3+A1 | s04 | 540 | 14 |
| b:A3+A1+A1 | boundary | A3+A1+A1 | e12 | 270 | 16 |
| b:A4 | boundary | A4 | s01 | 216 | 20 |
| b:D4 | boundary | D4 | s05 | 45 | 24 |

### E7 (roots 126, |W| 2,903,040)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A3+A2+A1 | maximal | A3+A2+A1 | s3 | 5040 | 20 |
| A3+A3+A1 | maximal | A3+A3+A1 | e3 | 630 | 26 |
| A4+A2 | maximal | A4+A2 | s4 | 2016 | 26 |
| A5+A1 | maximal | A5+A1 | s2 | 1008 | 32 |
| A5+A2 | maximal | A5+A2 | e2 | 336 | 36 |
| A6 | maximal | A6 | s1 | 288 | 42 |
| A7 | maximal | A7 | e1 | 36 | 56 |
| D5+A1 | maximal | D5+A1 | s5 | 378 | 42 |
| D6 | maximal | D6 | s0 | 63 | 60 |
| D6+A1 | maximal | D6+A1 | e0 | 63 | 62 |
| E6 | maximal | E6 | s6 | 28 | 72 |
| b:A2+A1+A1+A1 | boundary | A2+A1+A1+A1 | s35 | 5040 | 12 |
| b:A2+A2+A1 | boundary | A2+A2+A1 | s24 | 10080 | 14 |
| b:A2+A2+A2 | boundary | A2+A2+A2 | e24 | 1120 | 18 |
| b:A3+A1+A1 | boundary | A3+A1+A1 | s03 | 7560 | 16 |
| b:A3+A1+A1+A1 | boundary | A3+A1+A1+A1 | e03 | 3780 | 18 |
| b:A3+A2 | boundary | A3+A2 | s04 | 5040 | 18 |
| b:A3+A3 | boundary | A3+A3 | e13 | 630 | 24 |
| b:A4+A1 | boundary | A4+A1 | s12 | 6048 | 22 |
| b:A5+A1 | boundary | A5+A1 | e01 | 1008 | 32 |
| b:A5_a | boundary | A5 | s01 | 1008 | 30 |
| b:A5_b | boundary | A5 | s02 | 336 | 30 |
| b:D4+A1 | boundary | D4+A1 | s05 | 945 | 26 |
| b:D4+A1+A1 | boundary | D4+A1+A1 | e05 | 945 | 28 |
| b:D5 | boundary | D5 | s06 | 378 | 40 |

### E8 (roots 240, |W| 696,729,600)

| family | kind | type | seeds | count | subsystem roots |
|---|---|---|---|---:|---:|
| A4+A2+A1 | maximal | A4+A2+A1 | s3 | 241920 | 28 |
| A4+A3 | maximal | A4+A3 | s4 | 120960 | 32 |
| A4+A4 | maximal | A4+A4 | e4 | 12096 | 40 |
| A5+A2+A1 | maximal | A5+A2+A1 | e3 | 40320 | 38 |
| A6+A1 | maximal | A6+A1 | s2 | 34560 | 44 |
| A7 | maximal | A7 | s1 | 8640 | 56 |
| A7+A1 | maximal | A7+A1 | e2 | 4320 | 58 |
| A8 | maximal | A8 | e1 | 960 | 72 |
| D5+A2 | maximal | D5+A2 | s5 | 30240 | 46 |
| D5+A3 | maximal | D5+A3 | e5 | 7560 | 52 |
| D7 | maximal | D7 | s0 | 1080 | 84 |
| D8 | maximal | D8 | e0 | 135 | 112 |
| E6+A1 | maximal | E6+A1 | s6 | 3360 | 74 |
| E6+A2 | maximal | E6+A2 | e6 | 1120 | 78 |
| E7 | maximal | E7 | s7 | 120 | 126 |
| E7+A1 | maximal | E7+A1 | e7 | 120 | 128 |

## Skipped configs

| domain | system | k | reason | configs |
|---|---|---:|---|---:|
| boundary | A8 | 3 | over_budget | 43 |
| boundary | A8 | 3 | over_cap | 37 |
| boundary | A8 | 4 | over_budget | 5 |
| boundary | A8 | 4 | over_cap | 204 |
| boundary | D8 | 3 | over_budget | 148 |
| boundary | D8 | 3 | over_cap | 1618 |
| boundary | D8 | 4 | over_budget | 15 |
| boundary | D8 | 4 | over_cap | 10610 |
| boundary | E6 | 3 | over_budget | 36 |
| boundary | E6 | 3 | over_cap | 16 |
| boundary | E6 | 4 | over_budget | 4 |
| boundary | E6 | 4 | over_cap | 121 |
| boundary | E7 | 3 | over_cap | 559 |
| boundary | E7 | 4 | over_cap | 2380 |
| k5_maximal | A7 | 5 | over_budget | 33 |
| k5_maximal | A7 | 5 | over_cap | 18 |
| k5_maximal | A8 | 5 | over_budget | 11 |
| k5_maximal | A8 | 5 | over_cap | 39 |
| k5_maximal | D6 | 5 | over_budget | 608 |
| k5_maximal | D6 | 5 | over_cap | 176 |
| k5_maximal | D7 | 5 | over_budget | 138 |
| k5_maximal | D7 | 5 | over_cap | 647 |
| k5_maximal | D8 | 5 | over_budget | 180 |
| k5_maximal | D8 | 5 | over_cap | 2816 |
| k5_maximal | E6 | 5 | over_budget | 13 |
| k5_maximal | E6 | 5 | over_cap | 235 |
| k5_maximal | E7 | 5 | over_budget | 4 |
| k5_maximal | E7 | 5 | over_cap | 2997 |
| larger | A10 | 3 | over_budget | 23 |
| larger | A10 | 3 | over_cap | 3 |
| larger | A10 | 4 | over_budget | 17 |
| larger | A10 | 4 | over_cap | 47 |
| larger | A10 | 5 | over_budget | 2 |
| larger | A10 | 5 | over_cap | 18 |
| larger | A9 | 3 | over_budget | 17 |
| larger | A9 | 4 | over_budget | 29 |
| larger | A9 | 4 | over_cap | 31 |
| larger | A9 | 5 | over_budget | 1 |
| larger | A9 | 5 | over_cap | 17 |
| larger | D10 | 3 | over_budget | 237 |
| larger | D10 | 3 | over_cap | 320 |
| larger | D10 | 4 | over_budget | 131 |
| larger | D10 | 4 | over_cap | 2244 |
| larger | D10 | 5 | over_budget | 4 |
| larger | D10 | 5 | over_cap | 2062 |
| larger | D9 | 3 | over_budget | 168 |
| larger | D9 | 3 | over_cap | 115 |
| larger | D9 | 4 | over_budget | 118 |
| larger | D9 | 4 | over_cap | 877 |
| larger | D9 | 5 | over_budget | 7 |
| larger | D9 | 5 | over_cap | 504 |
| larger | E8 | 3 | over_budget | 22 |
| larger | E8 | 3 | over_cap | 788 |
| larger | E8 | 4 | over_cap | 3876 |
| larger | E8 | 5 | over_cap | 4442 |
| omitted_maximal | D6 | 3 | over_budget | 62 |
| omitted_maximal | D6 | 4 | over_budget | 186 |
| omitted_maximal | D6 | 4 | over_cap | 6 |
| omitted_maximal | D7 | 3 | over_budget | 84 |
| omitted_maximal | D7 | 4 | over_budget | 140 |
| omitted_maximal | D7 | 4 | over_cap | 118 |
| omitted_maximal | D8 | 3 | over_budget | 198 |
| omitted_maximal | D8 | 3 | over_cap | 30 |
| omitted_maximal | D8 | 4 | over_budget | 275 |
| omitted_maximal | D8 | 4 | over_cap | 597 |
| omitted_maximal | E6 | 3 | over_budget | 30 |
| omitted_maximal | E6 | 3 | over_cap | 1 |
| omitted_maximal | E6 | 4 | over_budget | 39 |
| omitted_maximal | E6 | 4 | over_cap | 50 |
| omitted_maximal | E7 | 3 | over_budget | 127 |
| omitted_maximal | E7 | 3 | over_cap | 122 |
| omitted_maximal | E7 | 4 | over_budget | 50 |
| omitted_maximal | E7 | 4 | over_cap | 879 |
| pooled | D10 | 4 | over_budget | 4 |
| pooled | D10 | 4 | over_cap | 1 |
| pooled | D10 | 5 | over_budget | 1 |
| pooled | D10 | 5 | over_cap | 14 |
| pooled | D6 | 3 | over_budget | 1 |
| pooled | D6 | 4 | over_budget | 1 |
| pooled | D6 | 5 | over_budget | 15 |
| pooled | D7 | 3 | over_budget | 1 |
| pooled | D7 | 4 | over_budget | 5 |
| pooled | D7 | 5 | over_budget | 14 |
| pooled | D8 | 3 | over_budget | 1 |
| pooled | D8 | 5 | over_budget | 7 |
| pooled | D8 | 5 | over_cap | 8 |
| pooled | D9 | 3 | over_budget | 1 |
| pooled | D9 | 4 | over_budget | 4 |
| pooled | D9 | 5 | over_budget | 2 |
| pooled | D9 | 5 | over_cap | 13 |

Every skipped config with exact roles/sizes/states is listed in `results.json` (`skipped_configs`). No completeness claim covers skipped configs.

## Budgets spent

| budget | cap (states) | spent (states) |
|---|---:|---:|
| boundary_A8 | 60,000,000 | 59,923,152 |
| boundary_D8 | 50,000,000 | 49,940,800 |
| boundary_E6 | 50,000,000 | 49,924,350 |
| boundary_E7 | 60,000,000 | 37,933,056 |
| k5_A7 | 70,000,000 | 69,978,112 |
| k5_A8 | 60,000,000 | 59,882,247 |
| k5_D6 | 160,000,000 | 159,995,616 |
| k5_D7 | 110,000,000 | 109,989,614 |
| k5_D8 | 110,000,000 | 109,961,216 |
| k5_E6 | 130,000,000 | 118,275,147 |
| k5_E7 | 70,000,000 | 55,933,696 |
| larger_A10 | 120,000,000 | 119,998,967 |
| larger_A9 | 120,000,000 | 119,997,276 |
| larger_D10 | 110,000,000 | 109,999,460 |
| larger_D9 | 110,000,000 | 109,999,782 |
| larger_E8 | 90,000,000 | 89,868,375 |
| omitted_D6 | 30,000,000 | 29,998,080 |
| omitted_D7 | 40,000,000 | 39,993,408 |
| omitted_D8 | 40,000,000 | 39,996,992 |
| omitted_E6 | 40,000,000 | 39,994,560 |
| omitted_E7 | 50,000,000 | 49,977,648 |
| pooled | 60,000,000 | 59,999,232 |


## Supplement (prereg amendment 3)

53 configs, 51,217,782 states, 4,562 orbits, runtime 27.2s. Exact rows in `supplement_results.json`.

| domain | system | roles | orbits | full distinct | coll. classes | energy+parity distinct | block coll. | outer same/different |
|---|---|---|---:|---:|---:|---:|---:|---|
| supplement_boundary | D8 | b:D6|b:D6|b:A3+A3_c | 11 | 11 | 0 | 11 | 0 | n/a |
| supplement_boundary | D8 | b:D6|b:D6|b:D4+A2 | 45 | 45 | 0 | 45 | 0 | 45/0 |
| supplement_boundary | D8 | b:D6|b:D5+A1+A1|b:D5+A1+A1 | 126 | 125 | 1 | 125 | 0 | 126/0 |
| supplement_boundary | D8 | b:D6|b:D6|b:A5+A1_a | 16 | 16 | 0 | 16 | 0 | n/a |
| supplement_boundary | D8 | b:D6|b:D6|b:A5+A1_b | 16 | 16 | 0 | 16 | 0 | n/a |
| supplement_boundary | D8 | b:D6|b:D6|b:D4+A1+A1 | 32 | 32 | 0 | 32 | 0 | 32/0 |
| supplement_boundary | D8 | b:D6|b:D6|b:D4+A1+A1+A1 | 57 | 57 | 0 | 57 | 0 | 57/0 |
| supplement_boundary | A8 | b:A6|b:A6|b:A4+A2 | 45 | 45 | 0 | 45 | 0 | 45/0 |
| supplement_boundary | E6 | b:D4|b:A2+A2|b:A2+A2 | 41 | 41 | 0 | 41 | 2 | 41/0 |
| supplement_boundary | E6 | b:D4|b:D4|b:A3+A1+A1 | 38 | 38 | 0 | 38 | 0 | 38/0 |
| supplement_boundary | A8 | b:A6|b:A6|b:A4+A1+A1 | 32 | 32 | 0 | 32 | 0 | 32/0 |
| supplement_boundary | D8 | b:D6|b:D6|b:A3+A3+A1 | 33 | 33 | 0 | 33 | 0 | 33/0 |
| supplement_boundary | E6 | b:A4|b:D4|b:D4 | 29 | 29 | 0 | 29 | 0 | 29/0 |
| supplement_boundary | D8 | b:D6|b:D6|b:A6 | 9 | 9 | 0 | 9 | 0 | 9/0 |
| supplement_boundary | A8 | b:A6|b:A6|b:A2+A2+A2 | 14 | 14 | 0 | 14 | 0 | 14/0 |
| supplement_boundary | A8 | b:A6|b:A6|b:A5+A1 | 40 | 40 | 0 | 40 | 0 | 40/0 |
| supplement_boundary | D8 | b:D6|b:D6|b:D5+A1 | 40 | 40 | 0 | 40 | 0 | 40/0 |
| supplement_boundary | D8 | b:D6|b:D6|b:D4+A3 | 45 | 45 | 0 | 45 | 0 | 45/0 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|D6|A6_pool | 103 | 103 | 0 | 103 | 0 | 103/0 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|D5+A1+A1|D5+A1+A1 | 66 | 66 | 0 | 66 | 0 | 66/0 |
| supplement_pooled | D9 | D8|A8_pool|D7+A1+A1|D7+A1+A1 | 9 | 9 | 0 | 9 | 0 | 9/0 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|A5_pool|A5_pool | 680 | 340 | 340 | 680 | 340 | 0/680 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|D6|D5+A1 | 70 | 70 | 0 | 70 | 0 | 70/0 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|A5_pool|D4+A1 | 592 | 296 | 296 | 592 | 296 | 0/592 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|D4+A1|D4+A1 | 520 | 260 | 260 | 520 | 260 | 0/520 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|D6|D4+A3 | 41 | 41 | 0 | 41 | 0 | 41/0 |
| supplement_pooled | D10 | D9|A9_pool|D8+A1+A1|D9 | 12 | 6 | 6 | 12 | 6 | 0/12 |
| supplement_pooled | D8 | D7|A7_pool|D4+D4|D7|D7 | 22 | 11 | 11 | 22 | 11 | 0/22 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|D6|D5+A1+A1 | 35 | 35 | 0 | 35 | 0 | 35/0 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|A5_pool|D4+A1+A1 | 296 | 148 | 148 | 296 | 148 | 0/296 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|D4+A1+A1|D4+A1 | 260 | 130 | 130 | 260 | 130 | 0/260 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|A5_pool|A3+A3 | 176 | 88 | 88 | 176 | 88 | 0/176 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|A3+A3|D4+A1 | 156 | 78 | 78 | 156 | 78 | 0/156 |
| supplement_pooled | D9 | D8|A8_pool|D7+A1+A1|D8 | 6 | 6 | 0 | 6 | 0 | 6/0 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|D4+A1+A1|D4+A1+A1 | 130 | 65 | 65 | 130 | 65 | 0/130 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|A6_pool | 27 | 27 | 0 | 27 | 0 | 27/0 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|D5|A5_pool | 164 | 82 | 82 | 164 | 82 | 0/164 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|D5|D4+A1 | 140 | 70 | 70 | 140 | 70 | 0/140 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|D6|D6 | 21 | 21 | 0 | 21 | 0 | 21/0 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|D4+A1+A1|A3+A3 | 78 | 39 | 39 | 78 | 39 | 0/78 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|D5+A1 | 18 | 18 | 0 | 18 | 0 | 18/0 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|D4+A3 | 10 | 10 | 0 | 10 | 0 | 10/0 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|A3+A3|A3+A3 | 48 | 24 | 24 | 48 | 24 | 0/48 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|D5|D4+A1+A1 | 70 | 35 | 35 | 70 | 35 | 0/70 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|D5+A1+A1 | 9 | 9 | 0 | 9 | 0 | 9/0 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|D5|A3+A3 | 40 | 20 | 20 | 40 | 20 | 0/40 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|D5|D5 | 42 | 21 | 21 | 42 | 21 | 0/42 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1|D4+A1 | 36 | 18 | 18 | 36 | 18 | 0/36 |
| supplement_pooled | D9 | D8|A8_pool|D7+A1+A1 | 2 | 2 | 0 | 2 | 0 | 2/0 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1|D6 | 6 | 6 | 0 | 6 | 0 | 6/0 |
| supplement_pooled | D8 | D7|A7_pool|D4+D4 | 2 | 1 | 1 | 2 | 1 | 0/2 |
| supplement_pooled | D7 | D6|A6_pool|D5+A1+A1 | 2 | 2 | 0 | 2 | 0 | 2/0 |
| supplement_pooled | D6 | D5|A5_pool|D4+A1+A1 | 4 | 2 | 2 | 4 | 2 | 0/4 |

Supplement non-pooled collision classification: {'outer_fused': 0, 'genuine_outer_fixed': 1, 'genuine_no_outer': 0, 'mixed': 0, 'outer_not_invariant': 0}.

