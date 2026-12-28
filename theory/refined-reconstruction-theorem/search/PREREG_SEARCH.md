# Mission 016 Child A — Refined-Theorem Search Preregistration

Written BEFORE running the Mission 016 search script. Parent prereg:
`../PREREG.md`. Atlas 1.0 frozen, DOI 10.5281/zenodo.25718183.
Ledger untouched. No contact, no Kit. STATUS/SOLVED not edited here.

## Conjecture under attack (refined, from Mission 015)

Full color energy `E_b = sum_{r in color b} sum_c n(r,c)^2`
(`n(r,c) = #{s in color c : (r,s)=1}`, colors = membership bitmasks in
role order, all `2^k` colors) separates ordered maximal-rank subsystem
configurations with `k<=4`, within single Weyl-class families, in
simply-laced root systems, subject to the outer-automorphism proviso
(no separation claimed across Aut-fused Weyl orbits).

Operational definitions, fixed here:
- Maximal family = W-orbit of a single-deletion seed subsystem
  (extended-diagram deletion, rank `n`, or simple-diagram deletion,
  rank `n-1`), full system excluded — exactly the M015 construction.
- Maximal-rank family = maximal family whose type ranks sum to `n`
  (equivalently extended-deletion type). A config is maximal-rank iff
  every role family is. (A_n has no proper maximal-rank families from
  single deletions: every maximal family has rank `n-1`; A-system
  configs below are therefore broader-than-refined tests, flagged
  `maximal_rank=false` per config.)
- Falsification: one full-energy collision between distinct W-orbits in
  a non-pooled maximal-rank `k<=4` config, classified genuine
  (outer-fixed or no-outer, M015 taxonomy) — not outer-fused, not
  outer-not-invariant. Collisions outside that domain (k=5, rank n-1
  roles, boundary, pooled) are preserved and classified but do not by
  themselves falsify the refined statement. Zero collisions = finite
  certificate on tested domains only, never universality.

## Machinery (reused/adapted from M015 `counterexample_search015.py`)

Roots by reflection closure; families = W-orbits of diagram-deletion
seeds; masks = root bitmasks over sorted root list. Orbit partition =
exact blockwise label propagation under simple-reflection generators
(int32 labels only, block 2,000,000 elements, convergence by exact
label-sum invariance; reps extracted chunkwise, orbit sizes by one
whole-array bincount, peak at the 80M cap labels 320 MB + int64
counts 640 MB, within the 6.4 GB cell limit).
Exact integer arithmetic throughout (int64 matmuls; no float rounding
path). Per orbit representative: full energy E (all `2^k`), outside-half
energy (last bit 0, comparator), color sizes, block-count matrix
`B_{b,c}=sum_{r in b} n(r,c)` (sha256[:16] hash per row; exact matrix
stored for every row in any E-, B-, or hybrid-collision), scaled
variance `W_b = n_b*E_b - sum_c B_{b,c}^2 = n_b*V_b >= 0` (V_b the M014
fiber variance; `W_b=0` iff equitable at color b), equitable flag
(all `W_b=0`), 1-WL stable coloring from membership colors in the
plus-graph (class count, max class, pair-discrete flag), outer-image
same/different orbit where every role family is outer-invariant.
Analyses per config: distinct/collision counts for E alone, B alone,
hybrid `H=(B,E)` (equivalently `(B,V)` given sizes in B's row sums),
sizes, outside-half, E+class-labels (parity). Equitable reps flagged
per config (row indices, B hash, E); equal-B equitable pairs reported
(automatic E collisions, M015 F2). E- and H-collision classes
classified outer-fused / genuine-outer-fixed / genuine-no-outer /
mixed / outer-not-invariant by exact outer-image analysis (M015
taxonomy). Every collision preserved exactly: config, selection
indices, masks hex, E, B (exact matrix), sizes, W, WL, orbit size,
outer image row. Checkpoint JSONL appended per config; resume by
(system, sorted roles); per-invocation deadline chunks; final
invocation assembles results.json/SUMMARY.md and lists any unrun
configs skipped over_time.

Role-order note (as M015): configs are multisets of families; other
orderings are related by a fixed bit permutation, so collision
existence for ordered tuples is covered by the multiset representative.

## Caps, budgets, ordering (fixed before running)

Hard per-config state cap: **80,000,000 states** (product of family
sizes; raised from M015's 40M; RAM checked: 7.8 GiB total, an 800 MB
allocation succeeds, peak label+counts at cap ~640 MB int32).
Configs over cap are skipped and listed with exact state counts.
Within each budget group, configs run hardest-first (states descending,
ties lexicographic by roles), tier order where stated (Tier 1:
base-triple extensions, all-distinct-family tuples, pure powers;
Tier 2: remaining multisets — M015 definition), greedy fit against the
group state budget (a config larger than the remaining budget is
skipped over_budget, later smaller configs may still fit). Global
wall-clock guard: **35 minutes** of config loop across invocations;
remaining configs then skipped over_time and listed. Validation and
fixed-rerun configs always run (no budget).

Domains, in run order:

1. **validation** (always): the 12 M013 configs with known orbit counts
   (asserted, E distinct = orbits asserted), M014 pooled spot configs
   (D6/D8/E6 pooled base + fourth; totals (84,42), (78,39), (204,204)
   asserted), M014/M015 family-size spot checks (asserted),
   label-propagation cross-check vs the M014 reference implementation
   on validation configs with states <= 2,000,000 (asserted).
2. **hybrid_rerun** (always): 7 representative M015 non-pooled
   collision configs rerun for hybrid/equitable analysis, expected
   orbits/E-distinct/E-collision-classes/B-collision-classes asserted
   from M015 results:
   E6 k5 `A5+A1|A5+A1|A2+A2+A2|D5|D5` (1241/1222/19/0, the clean
   counterexample), E6 k5 `A5+A1|A2+A2+A2|D5|D5|A5` (1241/1238/3/0),
   D6 k5 `D4+A1+A1|D5|D4+A1|A3+A2|A3+A1+A1` (3407/2542/747/747),
   D6 k5 `D4+A1+A1|A3+A2|A3+A1+A1|A5_a|A5_b` (4190/4184/6/0),
   E6 k4 `A5+A1|A2+A2+A2|A5|A2+A2+A1` (642/640/2/0),
   D6 k4 `D4+A1+A1|D4+A1|A3+A2|A3+A1+A1` (663/493/148/148),
   E7 boundary k3 `b:A5_b|b:A5_b|b:A5_b` (117/115/1/7).
   Hybrid distinct/collisions are the new measurement (not asserted).
3. **skipped_maxrank_k4**: every config in M015 `results.json`
   `skipped_configs` with k=4, domain in {omitted_maximal, larger},
   and all roles maximal-rank (379 configs: E8 330, D10 35, D9 14 —
   extracted before this preregistration from M015 data). Those with
   states <= 80,000,000 (21 configs, 671,020,281 states: D9 11,
   D10 10) always run, hardest-first. The other 358 are listed
   still-skipped over_cap with exact states (E8 330, D10 25, D9 3).
4. **maxrank_small** (budget 520,000,000 states, order k=4 then k=3,
   hardest-first within k): all multisets of maximal-rank families,
   k=3 and k=4, in E6/E7/D6/D7/D8, plus k=3 in D9/D10 (their k=4
   maximal-rank multisets are covered by domain 3 plus the one D9
   config M015 ran; E8 maximal-rank is inside domain 6). Sized to run
   every under-cap config in this domain (under-cap total ~503M states
   by M015 family counts); over-cap configs listed exactly.
5. **larger** A11, A12, D11, D12 (new systems; maximal families,
   k=3 and k=4 multisets; per-system order k=4 Tier1, k=3 Tier1,
   k=4 Tier2, k=3 Tier2; base triples A11 (A10, A9+A1, A8+A2),
   A12 (A11, A10+A1, A9+A2), D11/D12 three smallest maximal families
   resolved at runtime). Budgets (states): A11 250,000,000;
   A12 250,000,000; D11 300,000,000; D12 300,000,000.
6. **e8_maximal** (budget 450,000,000 states): all k=3 multisets of
   E8 maximal families (16 families, incl. beyond-Atlas E7+A1, E6+A2,
   A4+A4 types as constructed), Tier1 then Tier2, hardest-first;
   plus all k=4 multisets listed (minimum k=4 product 120^4 =
   207,360,000 > cap, so every E8 k=4 config is over_cap and listed
   exactly, none run). Families too large for any under-cap k>=3
   config (count > 80M/(120*120) = 5,555: A7, D5+A3, A4+A4, D5+A2,
   A6+A1, A5+A2+A1, A4+A3, A4+A2+A1) occur only in over_cap listings;
   their generator perms are not stored (memory rule: perms/bits
   skipped only for family count > 100,000, i.e. E8 A4+A3/A4+A2+A1;
   masks omitted from results.json above count 20,000).

Amendment (before any config ran; first invocation killed during
family construction after D11 family counts printed, no orbits/
energies computed): the M015 perms threshold of 20,000 would have
left D11 families A6+D4/A7+A3 (count 21,120) without generator perms
although they are usable under cap with tiny partners
(21,120*11*11 = 2,555,520 states), crashing the runner. Threshold
raised to 100,000 as above; caps/budgets/domains unchanged.

Total budgeted/fixed states ~3.2B. Equitable (domain 5 of parent
prereg) and hybrid (domain 6) analyses run on **every** config above,
not as separate domains.

## Assertions / failure rules

Any assertion failure aborts and is reported as failure, not patched
silently: seed type/subsystem-root consistency, theta root + affine
adjacency, family count divides |W|, orbit sizes sum to states and
divide |W|, WL antipode symmetry, equitable flag iff WL class count
equals number of nonempty colors, `W_b>=0`, sizes sum to root count,
hybrid distinct >= max(E distinct, B distinct), validation counts
above. Skipped configs (over_cap / over_budget / over_time) listed
exactly in results.json and counted in SUMMARY.md; no completeness
claim covers them.

Deliverables in this directory: `PREREG_SEARCH.md` (this file),
`counterexample_search016.py`, `results.json`, `SUMMARY.md`,
`checkpoint.jsonl`, `run.log`.

Transparency: before this preregistration, M015 results.json was
inspected to extract domain-3 configs and expected counts, and budget
sizes were computed arithmetically from M015 family counts. No
Mission 016 energies, orbits, or collision outcomes were computed.

Amendment 2 (machinery bug, before any config ran): domain-3
extraction crashed on M015 A9/A10 skipped configs (systems not built
here). Rank is now parsed from the type name and cross-asserted
against built families where present; A_n contributes no maximal-rank
configs. Caps/budgets/domains unchanged; asserted counts 379/21 and
671,020,281 feasible states unchanged.

Amendment 3 (machinery speed, after validation + 3 hybrid configs
checkpointed, outcomes identical by construction): chunked
bincount(minlength=total) orbit-size extraction ran ~1.2M states/s,
threatening the 35-min guard; replaced by M015's whole-array bincount
(peak memory as amended above). Checkpointed configs retained;
caps/budgets/domains unchanged.
