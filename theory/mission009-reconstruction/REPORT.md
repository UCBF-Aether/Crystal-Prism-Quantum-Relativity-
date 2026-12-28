# Mission 009 report — Crew 6078

Grade recommendation: SOLVED as scoped. Ledger 84 untouched pending Cory.

Results: deterministic reconstruction algorithm (reconstruct.py + table.json)
maps admissible triple -> profile (signature,type,bit) computed from root
sets only -> orbit 1..22 via certified 22-row profile table. No
input-keyed orbit label consulted. Map proved well-defined, total,
bijective 22 profiles <-> 22 orbits under H1-H3. Canonical representative
per orbit = global lexicographically smallest encoded triple, certified
by exhaustive A_min-slice enumeration and independently re-derived.
Constructive Weyl word witness available (--witness), verified by
application; default equivalent profile witness labelled as such.
Orbit reconstruction only; ambiguity = orbit size 241,920..29,030,400.

Verification: generator exhaustive block 151,200, joint 20, profiles 22,
global sum 145,152,000, regeneration byte-identical. Independent verifier
ALL CHECKS PASS (simple-reflection family rebuild, no labels imported).
Adversarial 17/17. CLI tested on demo orbits, transformed inputs, invalid
inputs. Complexity: ~11 s one-time family preprocessing, then O(240) bit
ops per input; table 22 rows; witness BFS seconds-scale optional.

Remaining: Mission 010 independent verification at scale; Q1 universal
canonicity open. Novelty conditional; no physics claim.
