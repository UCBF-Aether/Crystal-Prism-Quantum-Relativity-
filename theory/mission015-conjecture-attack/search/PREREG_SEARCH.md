# Mission 015 Child A — Counterexample Hunt Preregistration

Written BEFORE running the search script. Atlas 1.0 frozen,
DOI 10.5281/zenodo.25718183. Ledger untouched. No contact.

## Conjecture under attack (from Mission 014)

Full color energy `E_b = tr(P_b A D A)` (one-step 1-WL histogram energy,
all `2^k` membership colors, `E_b = sum_{r in color b} sum_c n(r,c)^2`,
`n(r,c) = #{s in color c : (r,s)=1}`) separates ordered
maximal-subsystem configurations within single Weyl-class families in
simply-laced systems. M013: full-16 separates E6/E7/D8 quadruples,
outside-8 fails. M014: 133 configs, 3,108 reps, A7/A8/D6/D7/D8/E6/E7,
zero non-pooled full-energy collisions; pooled outer D6/D8 collide
exactly 2-to-1; conditional reconstruction via discrete signed WL.

**Falsification criterion:** one full-energy collision between two
distinct W-orbits in a non-pooled config (every role a single Weyl
class) falsifies the conjecture as stated. Pooled-family collisions
fusing outer-automorphism classes do NOT falsify it (known obstruction);
they are checked separately with a parity label (domain 4).
Zero collisions = finite completeness on the tested domain only, never
universality. Every collision is preserved exactly (config, selection
indices, subsystem masks as hex, energy, sizes, block counts, WL data).

## Machinery (reused/adapted from crew6083 search/counterexample_search.py)

- Roots by reflection closure; subsystem families = W-orbits of seed
  subsystems from diagram deletions; masks are root bitmasks over the
  sorted root list. Exact integer arithmetic (float64 only in matmuls
  of small integers, rounded and asserted).
- Orbit partition: exact label propagation over the full tuple state
  space under simple-reflection generators, blockwise (labels int32
  only, no old-copy; convergence by exact label-sum invariance under
  monotone decrease). Cross-validated against the M014 reference
  implementation on small configs and against M013/M014 known counts.
- Per orbit representative: full energy (all `2^k`), outside-half energy
  (last bit 0, comparator), color sizes, block-count matrix
  `B_{b,c} = sum_{r in b} n(r,c)` (comparator; stored as sha256 hash,
  full matrix stored for any row in an energy or block collision),
  1-WL stable coloring from membership colors (plus-graph; equals
  signed WL by antipode symmetry, M014 argument): class count, max
  class, pair-discrete flag (discrete impossible, `c(-r)=c(r)`).
- Outer-automorphism image same/different orbit per rep when every
  role family is outer-invariant; parity label = tuple of seed-class
  labels for pooled roles; energy+parity distinctness checked.
- Role-order note: configs are multisets of families (sorted role
  tuples, repetition allowed). Any other ordering of the same multiset
  is related by a fixed bit permutation, a bijection on orbits mapping
  energy vectors componentwise, so collision existence for all ordered
  tuples is covered by the multiset representative. System-wide pools
  (below) additionally compare energy vectors across different role
  assignments, as in M014.

## Family definitions

For every system, maximal families = all deduped W-orbits of
single-deletion seeds: extended-diagram deletions (rank n) and
simple-diagram deletions (rank n-1), excluding the full system.
This strictly extends the M014 family lists (e.g. it adds rank-n
extended families M014 omitted such as E6 D5+A1, and both outer
classes wherever they occur, e.g. D7 A6_a/A6_b). Same-type distinct
orbits get `_a`/`_b` suffixes in seed order. Pooled families
(`*_pool`) are unions of the two outer-fused classes, used only in
domain 4. Boundary families (domain 3) = deduped W-orbits of
delete-two-node seeds (simple diagram: rank n-2; extended diagram:
rank n-1), excluding any orbit already a maximal family.

Systems: E6, E7, D8, A7, A8, D6, D7 (M014 systems), plus A9, A10,
D9, D10, E8 (new). E8 diagram/theta in the same node convention as
M014 E6/E7 (chain 0-2-3-4-5-6-7, branch 1-3, theta coefficients
[2,3,4,6,5,4,3,2]); script asserts theta is a root, affine adjacency,
and every seed type/subsystem-root-count consistency, failing loudly
otherwise.

## Domains, caps, budgets (fixed before running)

Hard per-config state cap: **40,000,000 states** (product of family
sizes; labels array 160 MB). Configs over cap are skipped and listed
with exact state counts. Within each (domain, system, k) group,
configs run in tier order — Tier 1: base-triple extensions (M013/M014
base where defined), all-distinct-family tuples, pure powers `F^k`;
Tier 2: remaining multisets — each tier sorted by states descending
(hardest first), ties lexicographic by roles — until the group's
state budget (sum of states of run configs) is exhausted; configs
beyond budget are skipped and listed (greedy fit: a config larger
than the remaining budget is skipped, later smaller configs may
still fit). Budgets apply to all tiers; tier is ordering only.
Validation configs always run. Global wall-clock
guard: 25 minutes for the config loop; remaining configs are then
skipped and listed as skipped-time. Checkpoint JSONL is appended per
config so partial progress survives a kill.

1. **Validation** (always run, no budget): the 12 M013 configs with
   known orbit counts (asserted), M014 pooled spot configs
   (D6/D8/E6 pooled base quadruples with known collision counts,
   asserted), label-propagation cross-check vs M014 reference on
   small configs, M014 family-size spot checks.
2. **k=5 maximal** (full-32 energy), systems E6/E7/D8/A7/A8/D6/D7,
   multisets of 5 maximal families. State budgets (millions):
   E6 130, E7 70, D8 110, A7 70, A8 60, D6 160, D7 110.
2b. **Omitted maximal families** (amendment before running, after
   family-landscape construction showed M014-omitted maximal families
   are too large to appear in any under-cap k=5 config): E6/E7/D8/D6/D7
   triples and quadruples of maximal families containing at least one
   family absent from the M014 family lists. Budgets (millions,
   k=3+k=4 combined, order k=4 Tier1, k=3 Tier1, k=4 Tier2, k=3
   Tier2): E6 40, E7 50, D8 40, D6 30, D7 40. Also noted from the
   landscape: D7/D9 `A_{n-1}` is a single Weyl class (pooling there
   is trivial, parity vacuous); genuine outer-fused pairs occur in
   D_even (D6/D8/D10). E8 families with count > 20,000 cannot occur
   in any under-cap k>=3 config; their masks/perms are not stored.
3. **Larger systems**: E8 triples (k=4 only if min family size makes
   it under cap; otherwise all k=4 multisets listed skipped-over-cap),
   A9/A10/D9/D10 triples, quadruples, and k=5 spot configs
   (Tier 1 only for k=5). Budgets (millions, k=3+k=4+k=5 combined
   per system, order k=4 Tier1, k=3 Tier1, k=5 Tier1, k=4 Tier2,
   k=3 Tier2): E8 90, A9 120, A10 120, D9 110, D10 110.
4. **Pooled outer + parity**: D6 A5_pool, D8 A7_pool, D7 A6_pool,
   D9 A8_pool, D10 A9_pool base-triple + extension configs (k=3,4,5
   under cap, Tier 1 style), E6 pooled spot configs; A9/A10 outer
   behaviour read off domain-3 configs. Budget 60M states total.
   Checks: energy collision classes, energy+parity distinctness,
   outer-image same/different orbit counts.
5. **Nonmaximal boundary**: E6/E7/D8/A8, triples and quadruples of
   boundary families. Budgets (millions, k=3+k=4 combined, order
   k=4 Tier1, k=3 Tier1, k=4 Tier2, k=3 Tier2): E6 50, E7 60,
   D8 50, A8 60.

Exploratory comparators computed from stored rows: per-config
distinct/collision counts for full energy, outside-half energy,
sizes, block counts, energy+block; system-wide pools by (system, k)
over non-pooled configs across domains (energy vectors compared
across role assignments, M014-style; outer-class fusions expected
there for D6/D7/D8/D9/D10).

## Failure / reporting rules

- Any assertion failure (seed type, root counts, orbit-size sum,
  stabilizer divisibility, WL antipode symmetry, validation counts)
  aborts the run and is reported as failure, not patched silently.
- Skipped configs (over-cap, over-budget, over-time) are listed
  exactly in results.json and counted in SUMMARY.md; no completeness
  claim covers them.
- Deliverables in this directory: `counterexample_search015.py`,
  `results.json`, `run.log`, `SUMMARY.md`, `checkpoint.jsonl`.
- Machinery benchmark note (transparency): before this preregistration,
  orbit-label-propagation timing was benchmarked on three configs
  (E7 M013 quadruple, one E6 k=5 multiset, one D6 k=5 multiset);
  only orbit counts/timing were observed, no energies or collision
  outcomes, and selection rules above do not depend on them.

## Amendment 2 (after external kill, before completion)

First invocation was killed externally (SIGTERM) at 429s with 98
configs checkpointed (947,697,008 states). Remaining domains are
completed by checkpoint-resume invocations with a per-invocation
deadline (default 300s of config loop); plan order, caps, and budget
accounting are unchanged and deterministic across chunks. A final
invocation assembles results.json/SUMMARY.md; any configs still
unrun at that point are listed skipped over_time. Family construction
is cached to `families_cache.pkl` between invocations (same code).
Expanded collision rows store selection/masks/energy/sizes/WL/block
hash; the exact block matrix is derivable from masks + root list and
is not duplicated per row (checkpoint retains it where computed).
Collision classes are additionally classified in SUMMARY.md as
outer-fused (closed under outer-automorphism image) vs genuine.

## Amendment 3 (supplement, before running it)

Hardest-first budget order left pooled parity coverage thin (3 pooled
configs beyond validation) and boundary coverage at 16 configs.
Supplement, fixed before running: every config listed in
results.json as skipped over_budget in domain `pooled` with
states <= 5,000,000 (35 configs) and domain `boundary` with
states <= 1,000,000 (18 configs), run exactly as in the main search
via `supplement_search.py`, results in `supplement_results.json`,
section appended to SUMMARY.md. No other selection.
