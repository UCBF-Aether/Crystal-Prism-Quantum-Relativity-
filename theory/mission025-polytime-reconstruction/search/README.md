# Mission 025 SEARCH arm — scoped poly-time reconstruction (k≤2, fixed rank)

## Verdict (scoped; corroboration/counterexamples, not a completeness proof)

**Projection-profile invariant L5 separates every W-orbit in the tested
k≤2 domain except exactly the outer-automorphism (chirality/triality)
pairs.** Over A2–A6, D4–D6, E6 (maximal+boundary+deep-targeted family
universe, ordered tuples, k=1 and k=2: 1,689 k=2 configs, 32,811,834
states, 9,085 k=2 orbits, 101 k=1 orbits, 0 configs skipped), L5 pooled
collision pairs are: A2–A6, D5, E6 **0**; D4 231 and D6 960 — and the
autcheck stage verifies **all 231/231 (D4) and 960/960 (D6) are
Aut-explained** (second tuple W-conjugate to g·first for g in Aut(Φ)/W
representatives; D4 triality S3, D6 Z/2). L7 (L5+WL) is identical to L5
on this domain. So on this domain L5 is complete modulo Aut, and the
only missing layer is the chirality label, which the split-probe
detector supplies in every preserved split example (R1 separates
28/28 genuinely split examples). This is evidence for — not a proof of —
poly-time reconstruction at k≤2 via L5 + detector; no census claim
(family universe and ranks capped, below).

**Weaker candidates fail by explicit preserved counterexamples**, several
already at A4/A5 with no outer-automorphism explanation: types+intersection
size (L1), +intersection/generated types (L2, first failure A4),
+Gram pair counts (L3) and full color-pair Step2 (L4, first non-Aut
failure A5, 2 pairs; A6 13, D5 89, E6 158 pooled pairs, all
Aut-unexplained in autcheck). Gram-WL (L6) is complete on A/D5/E6 here
but has **26 Aut-unexplained pooled collision pairs in D6** — WL is
strictly weaker than the projection profile on this domain.

**Algebraic moments fail at every tested degree, with saturation.**
Projection spectrum moments Pmom_d (tr((P1P2)^m), m≤d): collisions drop
from d=1 to d=2, barely move at d=3 (D6 6525→6521, E6 1318→1316 pooled
pairs), and Pmom_full (all r moments = full principal-angle spectrum)
still collides massively (A4 4, A5 20, A6 128, D5 307, E6 1316 pooled
pairs, 0 Aut-explained outside D4/D6). Plus-graph energy moments
Emom_d (1_cᵀA₊^m1_d): improve to d=2 then **saturate exactly**
(Emom2 = Emom3 = Emom4 collision counts in every system) while still
colliding (A5 6, A6 32, D5 5, E6 298 pooled pairs at d=4, unexplained).
Gram-matrix moments vanish identically for m≥1 (color classes are
antipode-symmetric, G·1_c = 0; selftest-verified) — a degree-free
algebraic failure. Moment degree is not the bottleneck; the moment
families themselves are incomplete at k=2.

**Chirality at k≤2 is confined to D_even/triality in this universe.**
Split families: D4 (A3_b/c, b:A1+A1_b/c), D6 (A5_a/b, b:A3+A1_b/c,
deep:A1+A1+A1_a/b); none in A4/A5/A6/D5/E6. Split orbits among
outer-invariant-role k=2 configs: D4 18/96 orbits, D6 636/3078
(= 318 pairs, exactly the L5 within-config collision pairs); **0** in
A4 (67 orbits), A5 (258), A6 (854), D5 (703), E6 (2610) — every k≤2
tuple there is tau-fused in this universe. D6 split-role configs
(A5_a, F): 100% of a-side states split for all 22 outer-invariant F
(as they must: W preserves A5_a). All ladder/moment invariants agree on
every split pair (Aut-invariance, verified); detector R1/R2 separates
every preserved split example.

**Fixed rank: frame canonization is poly in k with constant |W|, and the
constant is the whole story.** Single-frame encoding is
|Φ|·(k+3r) bits (E8 k=2: 6,240 bits; k=32: 13,440 bits), per-frame
encode time ~k-independent as coded (color packed in one int; bit cost
O(|Φ|(k+r))). Naive min-frame search = |W| frames: measured A6 0.51 s,
D6 3.40 s, E6 8.94 s at k=2; extrapolated A8 ~69 s, D8 ~1,542 s,
E7 ~962 s, E8 ~475,816 s (~5.5 days) per tuple, single-threaded as
coded. Fixed r ⇒ O(|W|·|Φ|·(k+r)) with |W|,|Φ|,r constant: poly in k,
exponential constant in r. Smarter canonization (Babai quasipoly, M024)
not benchmarked here.

## Candidate invariants (ordered pair S=(S1,S2); k=1 analogues)

- L0 types; L1 +|S1∩S2| (=Hist given types); L2 +type(S1∩S2),
  type(⟨S1∪S2⟩), dim span(S1∪S2); L3 +Gram counts #{(α,β)∈S1×S2:(α,β)=v};
  L4 +Step2 color-pair Gram counts; **L5 projprof** = L4 + sorted multiset
  over α∈Φ of (color α, |P1α|², |P2α|², (P1α,P2α)), Pi projection onto
  span Si, exact Fractions; L6 = L2 + stable Gram-WL signature multiset
  (edge labels = inner products); L7 = L5+WL.
- Pmom_d / Emom_d as above. All are Aut(Φ)-invariant, poly-size in
  N=k|Φ| at k=2 (L5: |Φ| rational tuples; denominators det² of subsystem
  Cartan matrices), poly-time computable by construction (exact integer /
  Fraction arithmetic; grouping keys are exact tuples, SHA-256 only
  fingerprints preserved examples).

## Domain and counts

Systems A2,A3,A4,A5,A6,D4,D5,D6,E6. Families per system (maximal
delete-1 + boundary delete-2 + deep keep-1/2/3 seeds, deduped, empty
subsystem excluded): A2 1, A3 3, A4 5, A5 9, A6 13, D4 10, D5 14, D6 28,
E6 18. All ordered family pairs at k=2 (1,689 configs, 32,811,834
states, 9,085 orbits) and all families at k=1 (101 orbits); ground truth
= exact W-orbit partition per config (M015 label propagation, validated
against brute W enumeration in A4/D4 selftest); invariants evaluated on
orbit representatives (generator-invariance spot-checked A5/D6/E6).
Two scopes: within-config and pooled-by-type (split families pool).
**0 configs skipped** (largest E6 config 1,166,400 states ≤ 1.2M cap).

Pooled k=2 collision pairs (within-config in `summary_results.json`):

| system | orbits | L1 | L2 | L3 | L4 | L5 | L6 WL | L7 | Pmom1 | Pmom_full | Emom1 | Emom2=3=4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A3 | 17 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A4 | 67 | 12 | 4 | 0 | 0 | 0 | 0 | 0 | 4 | 4 | 0 | 0 |
| A5 | 258 | 100 | 29 | 3 | 2 | 0 | 0 | 0 | 24 | 20 | 6 | 6 |
| A6 | 854 | 666 | 215 | 24 | 13 | 0 | 0 | 0 | 153 | 128 | 32 | 32 |
| D4 | 212 | 299 | 231 | 231 | 231 | 231 | 231 | 231 | 326 | 272 | 249 | 249 |
| D5 | 703 | 585 | 219 | 94 | 89 | 0 | 0 | 0 | 352 | 307 | 112 | 5 |
| D6 | 4362 | 14609 | 6263 | 3010 | 2819 | 960 | 986 | 960 | 8279 | 6521 | 3624 | 1212 |
| E6 | 2610 | 4834 | 2007 | 241 | 158 | 0 | 0 | 0 | 1602 | 1316 | 298 | 298 |

Autcheck (pooled k=2, Aut-explained / total): L5 and L7 — D4 231/231,
D6 960/960, all other systems 0 pairs. L6 WL — D6 960/986 (26 genuine
WL failures; preserved example D6 (b:A1+A1+A1+A1, b:A3+A1_b) sel
[0,4] vs [0,6]). L4 — unexplained A5 2, A6 13, D5 89, E6 158, D6 1859
(of 2819). Pmom_full unexplained: A5 20, A6 128, D4 41, D5 307,
D6 5561, E6 1316. Emom4 unexplained: A5 6, A6 32, D4 18, D5 5,
D6 252, E6 298. k=1 pooled: L5 collisions only D4 6, D6 3, all
Aut-explained (split families); L4 k=1 already fails D5 (2 unexplained).

Minimal preserved counterexamples (masks/sel in `collisions.json`,
677 examples capped 3 per level/system/scope, all re-verified):
L2/Pmom_full first fail A4 (A2+A1, b:A2) sel [0,1] vs [0,4];
L3/L4/Emom4 first non-Aut fail A5 (b:A2+A1, b:A2+A1) sel [0,11] vs
[0,41] — note the same pair defeats Gram counts, Step2, and degree-4
energy moments, but L5/L6 separate it.

## Chirality detail

Tau-image classification of every family computed exactly (set equality)
in A4/A5/A6/D4/D5/D6/E6 (`chirality_results.json`). Split examples
preserved: 29 (28 genuinely split + 1 tau-fused control, D4 A3_a fixed
by tau, cycled by triality), each with ladder-equality flags (all equal)
and detector R1/R2 separation per split probe family (all separate).
D6 k=2 outer-invariant split orbits 636 = 2×318 L5 within-config pairs:
the L5 within-config collisions in D6 are exactly the chirality pairs.
No split orbit at k≤2 in A/D5/E6 universe — consistent with k=2 being
below the GI/chirality threshold that bites at k=3 (M024), but scoped
to this universe; deeper subsystems and larger rank untested.

## Fixed-rank frame cost

| system | \|W\| | roots | k=2 bits | µs/frame | naive min-frame |
|---|---|---|---|---|---|
| A4 | 120 | 20 | 280 | 46 | 0.005 s measured |
| A5 | 720 | 30 | 510 | 69 | 0.050 s measured |
| A6 | 5,040 | 42 | 840 | 101 | 0.51 s measured |
| A7 | 40,320 | 56 | 1,288 | 146 | 5.59 s measured |
| A8 | 362,880 | 72 | 1,872 | 189 | ~69 s extrapolated |
| D4 | 192 | 24 | 336 | 53 | 0.010 s measured |
| D5 | 1,920 | 40 | 680 | 91 | 0.175 s measured |
| D6 | 23,040 | 60 | 1,200 | 142 | 3.40 s measured |
| D7 | 322,560 | 84 | 1,932 | 227 | ~73 s extrapolated |
| D8 | 5,160,960 | 112 | 2,912 | 299 | ~1,542 s extrapolated |
| E6 | 51,840 | 72 | 1,440 | 174 | 8.94 s measured |
| E7 | 2,903,040 | 126 | 2,898 | 331 | ~962 s extrapolated |
| E8 | 696,729,600 | 240 | 6,240 | 683 | ~475,816 s extrapolated |

Frames enumerated exactly for |W|≤51,840 (count asserted = |W|);
2,000 sampled frames (random generator words, seed 25025) above that;
extrapolation = median per-frame time × |W|. Tuple = seeded members of
largest maximal family, k=2/8/32 (`framebench_results.json`); per-frame
time ~flat in k as coded (packed color int), encoding bits linear in k.
Reading: at fixed rank the min-frame canonical form (complete, M022)
costs a rank-dependent constant × poly(k); the constant is already
~9 s at E6 and astronomically impractical at E8 by naive search — the
scoped poly-time claim is about k, not about rank, and L5+detector is
the candidate that avoids the |W| constant at k≤2.

## Caps / disclosures

- Family universe: maximal+boundary+deep-targeted (keep-1/2/3) only —
  not all closed subsystems (e.g. rank-4 subsystems of E6 beyond
  boundary/deep seeds, most rank≥4 subsystems of D6, are absent).
  Empty subsystem excluded (A2 boundary). No census claim.
- Ranks ≤6 exhaustive; A7/A8/D7/D8/E7/E8 frame-cost only.
- Config state cap 1.2M (never hit), family count cap 2,000 (never hit).
- Invariants on orbit representatives only; W-invariance by construction
  + generator spot-checks, not per-state evaluation.
- Emom degree ≤4, Pmom degree ≤r; saturation observed, not proved.
- Detector evaluated on preserved split examples only, not all split
  orbits (M024 joint-detector evidence covers larger k).
- Frame times single-threaded Python as coded; extrapolation disclosed.
- Zero L5 collisions outside Aut pairs = corroboration on this domain,
  not a k≤2 completeness proof. No contact / GitHub / Academia.

## Files

- `search025.py` — stages `selftest|exhaustive|chirality|autcheck|framebench`
  (reuses M015 System/orbit machinery by import).
- `verify_collisions.py`, `verify_results.json` — re-verification from
  preserved masks: collisions 677/677, split examples 29/29.
- `exhaustive_results.json`, `chirality_results.json`,
  `autcheck_results.json`, `framebench_results.json`,
  `selftest_results.json`, `summary_results.json` — results.
- `collisions.json` — preserved collision example pairs (masks hex, sel,
  invariant fingerprint).
- `SUMMARY.log`, `*_stdout.log` — run logs.
